"""Contract tests using a temporary caller and a stand-in CLI, no APLS installation."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import verify_apls as caller


class LocalCallerTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.state = self.root / "00_project/ai_context/CURRENT_STATE.md"
        self.state.parent.mkdir(parents=True)
        self.state.write_text("BEHAVIOR_SPECIFICATION_MODE: APLS_ENABLED\n", encoding="utf-8")
        self.req = dict(
            contract=1, root=str(self.root), project_id="sample", suite="scope",
            decision_source=dict(id="local", format="governance-index-md-v1", path="decisions.md"),
            run_id="R1", operation="rules", checks=["A"], requires=["rules"],
            inputs=dict.fromkeys(("rules", "manifest", "cases", "decisions"), "a" * 64),
            lock_sha256="b" * 64,
        )

    def report(self):
        checks = {k: dict(case={"编号": k, "预期": "禁止", "依据": "DEC-A", "决定摘要": "a" * 64}, candidate="禁止",
                          rule_ids=["rule"], verdict="符合", status=caller.OK) for k in self.req["checks"]}
        return dict(self.req, source=self.req["decision_source"], checks=checks, status=caller.OK,
                    request_sha256=caller.digest(caller.encode(self.req)))

    def test_local_entry_runs_only_for_approved_inputs_and_enabled_project(self):
        tool = self.root / caller.ENTRY
        marker = self.root / "called"
        tool.write_text(
            "from pathlib import Path\nimport sys\n"
            "assert sys.argv[1] == 'verify' and Path(sys.argv[sys.argv.index('--request')+1]).is_file()\n"
            f"Path({str(marker)!r}).touch()\n"
            f"print(Path({str(self.root / 'response')!r}).read_text(encoding='utf-8'))\n",
            encoding="utf-8",
        )
        lock = caller.encode(dict(contract=1, tool="apls-rules/1",
                                  capabilities=["rules", "governance-index-md-v1"],
                                  files={tool.name: caller.digest(tool.read_bytes())},
                                  compiler=caller.digest(b"stand-in")))
        (self.root / "lock").write_bytes(lock)
        (self.root / "compiler").write_bytes(b"stand-in")
        self.req["lock_sha256"] = caller.digest(lock)
        raw = json.dumps(self.req, indent=2).encode()
        (self.root / "request").write_bytes(raw)
        (self.root / "response").write_bytes(caller.encode(self.report()))

        def invoke(expected):
            run = subprocess.run(
                [sys.executable, "-B", caller.__file__, "--tool", str(tool), "--apls", "compiler",
                 "--lock", "lock", "--request", "request", "--request-sha256", caller.digest(raw)],
                cwd=self.root, capture_output=True,
            )
            self.assertEqual(run.returncode, caller.EXIT[expected], run.stdout + run.stderr)
            self.assertEqual(json.loads(run.stdout)["status"], expected)
            self.assertEqual(marker.exists(), expected == caller.OK)

        invoke(caller.OK)
        marker.unlink()
        (self.root / "request").write_bytes(raw + b"\n")
        invoke(caller.UNKNOWN)
        (self.root / "request").write_bytes(raw)
        enabled = self.state.read_bytes()
        self.state.write_bytes(enabled.replace(b"APLS_ENABLED", b"DOCUMENT_BASED"))
        invoke(caller.UNKNOWN)
        self.state.write_bytes(enabled)
        tool.write_bytes(tool.read_bytes() + b"\n")
        invoke(caller.UNKNOWN)

    def test_wrong_identity_empty_checks_or_contradictory_exit_cannot_pass(self):
        for change in (dict(project_id="B"), dict(run_id="old"), dict(checks={}),
                       dict(request_sha256="0" * 64), dict(operation="implementation")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                caller.check_report(self.req, dict(self.report(), **change), 0)
        with self.assertRaises(ValueError):
            caller.check_report(self.req, self.report(), 1)
        report = self.report()
        report["checks"]["A"]["case"]["依据"] = ""
        with self.assertRaises(ValueError):
            caller.check_report(self.req, report, 0)

    def test_contradictory_rule_evidence_is_not_a_violation(self):
        for verdict in ("符合", "相反"):
            report = self.report()
            report["status"] = caller.FAIL
            report["checks"]["A"].update(verdict=verdict, status=caller.FAIL)
            with self.subTest(verdict=verdict), self.assertRaises(ValueError):
                caller.check_report(self.req, report, 1)

        self.req.update(operation="implementation", requires=["rules", "implementation", "local-v2"])
        report = self.report()
        report["status"] = caller.FAIL
        report["checks"]["A"].update(status=caller.FAIL, rule_status=caller.FAIL,
                                     implementation=dict(status=caller.UNKNOWN, detail="未执行"))
        with self.assertRaises(ValueError):
            caller.check_report(self.req, report, 1, "local-v2", True)

    def test_pending_and_violation_remain_distinct(self):
        for verdict, candidate, status in (
            ("相反", "必须", caller.FAIL), ("遗漏", "未规定", caller.FAIL),
            ("冲突", "同时要求与禁止", caller.FAIL), ("待确认", "必须", caller.PENDING),
            ("依据缺失、已失效或已变动，需复核", "禁止", caller.PENDING),
        ):
            report = self.report()
            report["status"] = status
            item = report["checks"]["A"]
            item.update(verdict=verdict, candidate=candidate, status=status)
            if verdict == "待确认":
                item["case"]["预期"] = "待确认"
            caller.check_report(self.req, report, caller.EXIT[status])

    def test_adapter_declared_by_locked_tool(self):
        self.req.update(operation="implementation", requires=["rules", "implementation", "local-v2"])
        self.req["inputs"]["target"] = "e" * 64
        spec = {"source": "governance-index-md-v1", "evidence": "records-v1"}
        lock = {"adapters": {"local-v2": spec, "other": spec}}
        binding = caller.select_binding(self.req, lock)
        self.assertEqual(binding, "local-v2")
        report = self.report()
        report["checks"]["A"].update(rule_status=caller.OK,
                                      implementation=dict(status=caller.OK, detail="readback"))
        records = {"A": {"readback": 7}}
        report["observation"] = dict(binding=binding, run_id="R1", attempt=1,
                                     target_sha256="e" * 64, records=records,
                                     sha256=caller.digest(caller.encode(records)))
        caller.check_report(self.req, report, 0, binding, True)
        for change in ({"binding": "other"}, {"target_sha256": "0" * 64}, {"sha256": "0" * 64},
                       {"records": {"A": {}}, "sha256": caller.digest(caller.encode({"A": {}}))}):
            bad = dict(report, observation=dict(report["observation"], **change))
            with self.subTest(change=change), self.assertRaises(ValueError):
                caller.check_report(self.req, bad, 0, binding, True)

        # A matching rule can still have a failing implementation.
        report["status"] = caller.FAIL
        report["checks"]["A"].update(status=caller.FAIL, implementation=dict(status=caller.FAIL, detail="mismatch"))
        caller.check_report(self.req, report, 1, binding, True)

    def test_incompatible_or_ambiguous_binding_is_not_accepted(self):
        self.req.update(operation="implementation", requires=["rules", "implementation", "new"])
        self.req["inputs"]["target"] = "e" * 64
        spec = {"source": "governance-index-md-v1", "evidence": "records-v1"}
        for adapters in ({}, {"new": dict(spec, source="other")}, {"new": dict(spec, evidence="future")}):
            with self.subTest(adapters=adapters), self.assertRaises(ValueError):
                caller.select_binding(self.req, {"adapters": adapters})
        lock = {"adapters": {"new": spec, "other": spec}}
        for op, caps in (("rules", ["new"]), ("implementation", ["implementation"]),
                         ("implementation", ["implementation", "new", "other"])):
            req = dict(self.req, operation=op, requires=["rules"] + caps)
            with self.subTest(operation=op, requires=caps), self.assertRaises(ValueError):
                caller.select_binding(req, lock)

    def test_implementation_requires_complete_bound_observations(self):
        self.req.update(operation="implementation", project_id="ai-engineering-governance",
                        suite="trace", checks=["T1", "T2", "T3"],
                        requires=["rules", "implementation", caller.LEGACY_TRACE])
        self.req["decision_source"]["format"] = "governance-trace-cr-v1"
        self.req["inputs"].update(target="c" * 64, norm="d" * 64)
        caller.check_request(self.req)
        binding = caller.select_binding(self.req, {"contract": 1})
        self.assertEqual(binding, caller.LEGACY_TRACE)
        with self.assertRaises(ValueError):
            caller.select_binding(self.req, {"contract": 1, "adapters": {}})
        with self.assertRaises(ValueError):
            caller.select_binding(dict(self.req, inputs={"target": "c" * 64}), {"contract": 1})
        report = self.report()
        for item in report["checks"].values():
            item.update(rule_status=caller.OK, implementation=dict(status=caller.OK, detail="observed"))
        with self.assertRaises((ValueError, KeyError)):
            caller.check_report(self.req, report, 0, binding)
        records = {k: {"requirements": "", "matrix": "", "exit": 1, "stdout": "RESULT: FAIL",
                       "stderr": ""} for k in self.req["checks"]}
        records["T3"].update({"exit": 0, "stdout": "RESULT: PASS"})
        report["observation"] = dict(binding=binding, run_id="R1", attempt=1,
                                     target_sha256=self.req["inputs"]["target"], records=records,
                                     sha256=caller.digest(caller.encode(records)))
        caller.check_report(self.req, report, 0, binding)
        records.pop("T3")
        with self.assertRaises(ValueError):
            caller.check_report(self.req, report, 0, binding)


if __name__ == "__main__":
    unittest.main()
