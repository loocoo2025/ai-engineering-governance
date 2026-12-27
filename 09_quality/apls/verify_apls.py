"""Opt-in local caller for the APLS v1 CLI. Never load project code as a plugin."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


OK, FAIL, UNKNOWN, PENDING = "符合要求", "违反要求", "证据不足", "需求尚未确认"
EXIT = {OK: 0, FAIL: 1, UNKNOWN: 2, PENDING: 3}
LEGACY_TRACE = "traceability-v0.3.2"
ENTRY = "apls_rules.py"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "JSON 键重复")
    return obj


def parse(data):
    obj = json.loads(data.decode("utf-8"), object_pairs_hook=unique)
    require(isinstance(obj, dict), "需要单个 JSON 对象")
    return obj


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode()


def digest(data):
    return sha256(data).hexdigest()


def verified_bytes(path, expected):
    data = path.read_bytes()
    require(digest(data) == expected, f"{path.name} 与核准摘要不符")
    return data


def names(items):
    return (isinstance(items, list) and items and
            all(isinstance(s, str) and s.strip() == s and s for s in items)
            and len(set(items)) == len(items))


def check_request(req):
    root = Path(req["root"])
    require(root.is_absolute() and root.resolve(strict=True) == root, "需要已登记的项目物理路径")
    state = (root / "00_project/ai_context/CURRENT_STATE.md").resolve(strict=True)
    require(state.is_relative_to(root), "项目状态文件越界")
    modes = re.findall(r"^[ \t]*BEHAVIOR_SPECIFICATION_MODE:[ \t]*(.*)$",
                       state.read_text(encoding="utf-8"), re.MULTILINE)
    require([m.strip() for m in modes] == ["APLS_ENABLED"], "项目未唯一启用 APLS，未运行工具")
    require(type(req["contract"]) is int and req["contract"] == 1, "不支持的请求版本")
    require(all(names([req[k]]) for k in ("project_id", "run_id", "suite")) and
            names(req["checks"]) and names(req["requires"]) and "rules" in req["requires"],
            "缺少项目、运行、场景或检查范围")
    inputs = req["inputs"]
    require(isinstance(inputs, dict) and {"manifest", "cases", "rules", "decisions"} <= inputs.keys()
            and all(re.fullmatch("[0-9a-f]{64}", v) for v in inputs.values()), "输入快照不完整")
    require(req["operation"] in ("rules", "implementation"), "不支持的核对操作")


def legacy_binding(req):
    """Only the original trace pilot had a known implementation contract before adapters."""
    if req["operation"] == "implementation":
        require(req["decision_source"]["format"] == "governance-trace-cr-v1" and
                req["project_id"] == "ai-engineering-governance" and req["suite"] == "trace" and
                req["checks"] == ["T1", "T2", "T3"] and {"target", "norm"} <= req["inputs"].keys() and
                {"implementation", LEGACY_TRACE} <= set(req["requires"]), "旧锁仅支持原追溯试点")
        return LEGACY_TRACE
    require(not {"implementation", LEGACY_TRACE}.intersection(req["requires"]), "规则请求混入实现绑定")


def select_binding(req, lock):
    if "adapters" not in lock:
        return legacy_binding(req)
    adapters = lock["adapters"]
    require(isinstance(adapters, dict), "适配器声明错误")
    selected = set(req["requires"]).intersection(adapters)
    if req["operation"] == "rules":
        require(not selected and "implementation" not in req["requires"], "规则请求混入实现绑定")
        return None
    require(len(selected) == 1 and "implementation" in req["requires"], "实现绑定缺失或不唯一")
    name = selected.pop()
    spec = adapters[name]
    source = req["decision_source"]["format"]
    require(name not in ("rules", "implementation", source) and isinstance(spec, dict)
            and spec.get("source") == source and spec.get("evidence") == "records-v1"
            and "target" in req["inputs"], "适配器来源、证据协议或目标不符")
    return name


def run_tool(args, req, work):
    # Use only the caller-approved source bytes, with no checkout modules or cached bytecode.
    lock = parse(verified_bytes(args.lock, req["lock_sha256"]))
    require(type(lock["contract"]) is int and lock["contract"] == 1 and
            lock["tool"] == "apls-rules/1" and names(lock["capabilities"]) and
            set(req["requires"] + [req["decision_source"]["format"]]) <= set(lock["capabilities"]),
            "工具版本或能力不匹配")
    binding = select_binding(req, lock)
    compiler = args.apls.resolve(strict=True)
    verified_bytes(compiler, lock["compiler"])
    require(args.tool.name == ENTRY and ENTRY in lock["files"], "未锁定 APLS 入口")
    for name, expected in lock["files"].items():
        require(re.fullmatch(r"[A-Za-z_]\w*\.py", name), "工具锁只支持同目录 Python 模块")
        (work / name).write_bytes(verified_bytes(args.tool.with_name(name), expected))
    request = work / "request.json"
    request.write_bytes(encode(req))
    result = subprocess.run(
        [sys.executable, "-E", "-S", "-B", str(work / ENTRY), "verify",
         "--request", str(request), "--apls", str(compiler)],
        cwd=work, capture_output=True, check=False,
    )
    return result, binding, "adapters" in lock


def check_observation(req, report, binding, declared):
    obs = report["observation"]
    records = obs["records"]
    require(obs["binding"] == binding and obs["target_sha256"] == req["inputs"]["target"]
            and obs["run_id"] == req["run_id"] and type(obs["attempt"]) is int and obs["attempt"] == 1
            and isinstance(records, dict) and set(records) == set(req["checks"])
            and obs["sha256"] == digest(encode(records)),
            "实现观察与目标、运行或记录摘要不符")
    if declared:
        # The locked adapter replays its own domain-specific evidence.
        require(all(isinstance(row, dict) and row for row in records.values()), "缺少逐项原始证据")
        return
    for key, row in records.items():
        require(type(row["exit"]) is int and
                all(isinstance(row[k], str) for k in ("requirements", "matrix", "stdout", "stderr")),
                "缺少实际执行记录")
        if report["checks"][key]["status"] == OK:
            require(row["exit"] >= 0 and row["stdout"].strip() and not row["stderr"],
                    "实现执行异常或缺少输出，无法支持符合结论")


def check_report(req, report, code, binding=None, declared=False):
    require(type(report["contract"]) is int and report["contract"] == 1 and
            report["request_sha256"] == digest(encode(req)), "报告与本次请求不匹配")
    if "error" in report:
        require(code == 2 and report.get("status") == UNKNOWN, "异常报告的状态或退出码有误")
        raise ValueError(str(report["error"]))
    require(all(report[k] == req[k] for k in ("project_id", "run_id", "operation", "suite",
                                             "inputs", "lock_sha256")) and
            report["source"] == req["decision_source"], "报告归属或输入快照不符")
    checks = report["checks"]
    require(isinstance(checks, dict) and set(checks) == set(req["checks"]), "报告检查项不完整或多余")
    implementation = req["operation"] == "implementation"
    require(binding in req["requires"] if implementation else binding is None, "报告缺少请求指定的绑定或操作不符")
    observed = implementation and all(item["rule_status"] == OK for item in checks.values())
    if observed:
        check_observation(req, report, binding, declared)
    else:
        require("observation" not in report, "未请求或不应执行实现验证")
    for key, item in checks.items():
        case = item["case"]
        rule = item["rule_status"] if implementation else item["status"]
        require(case["编号"] == key and item["status"] in EXIT and rule in EXIT, "检查项身份或状态异常")
        if rule == OK:
            require(item["verdict"] == "符合" and case["预期"] in ("必须", "禁止")
                    and names([case["依据"]]) and re.fullmatch("[0-9a-f]{64}", case["决定摘要"])
                    and item["candidate"] == case["预期"] and names(item["rule_ids"]), "缺少符合预期的规则")
        elif rule == FAIL:
            # The v1 rule verdict is independent of any adapter's implementation result.
            opposite = {"必须": "禁止", "禁止": "必须"}
            expected = case["预期"]
            require(expected in opposite and (item["verdict"], item["candidate"]) in (
                ("相反", opposite[expected]), ("遗漏", "未规定"), ("冲突", "同时要求与禁止"),
            ), "规则判词、候选与预期不能支持违反结论")
        if implementation:
            result = item["implementation"]
            require(result["status"] in EXIT and isinstance(result["detail"], str) and result["detail"]
                    and (observed or result["status"] == UNKNOWN)
                    and item["status"] == (result["status"] if rule == OK else rule), "实现分项结论不符")
        else:
            require("implementation" not in item and "rule_status" not in item, "规则报告混入实现结论")
    statuses = {item["status"] for item in checks.values()}
    status = next(s for s in (FAIL, PENDING, UNKNOWN, OK) if s in statuses)
    require(report["status"] == status and code == EXIT[status], "分项、汇总与退出码不一致")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True, help="已核准的 v1 请求")
    parser.add_argument("--request-sha256", required=True, help="调用方独立保留的请求文件 SHA-256")
    parser.add_argument("--lock", type=Path, required=True, help="该请求绑定的版本锁")
    parser.add_argument("--tool", type=Path, required=True, help="可信安装中的 apls_rules.py")
    parser.add_argument("--apls", type=Path, required=True, help="对应的 apls 编译器")
    args = parser.parse_args()
    try:
        req = parse(verified_bytes(args.request, args.request_sha256))
        check_request(req)
        with TemporaryDirectory(prefix="apls-caller-") as folder:
            result, binding, declared = run_tool(args, req, Path(folder).resolve())
        report = parse(result.stdout)
        check_report(req, report, result.returncode, binding, declared)
        output = encode(report)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError) as exc:
        report = {"contract": 1, "status": UNKNOWN, "error": str(exc)}
        output = encode(report)
    sys.stdout.buffer.write(output)
    return EXIT[report["status"]]


if __name__ == "__main__":
    sys.exit(main())
