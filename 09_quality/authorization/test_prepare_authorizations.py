"""Only exercise local contract preparation. No session or model is invoked."""
import unittest

from prepare_authorizations import preflight, unique


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        self.target = "a" * 40
        self.refs = {
            "INDEPENDENT_SESSION_CREATION": "test-create",
            "FORMAL_C04_DISPATCH": "test-dispatch",
            "REAL_MODEL_INVOCATION": "test-invoke",
        }
        self.approved = {
            "common": {
                "authority_owner": "Test Owner",
                "audit_reference": "test-only approval",
                "scope": "Review the frozen delta, read only",
                "target": self.target,
                "validity": "ONE_INDEPENDENT_SESSION",
                "consumption_event": "SESSION_DISPATCHED",
                "terminal_state": "EXECUTION_COMPLETED",
                "retry_policy": "NO_AUTOMATIC_RETRY",
                "dispatch_limit": 1,
                "forbidden_side_effects": ["write", "push"],
                "escalation": "Return to caller",
                "status": "ISSUED_UNUSED",
            },
            "actions": {
                "INDEPENDENT_SESSION_CREATION": {"allowed_side_effects": "create one session"},
                "FORMAL_C04_DISPATCH": {"allowed_side_effects": "dispatch review once"},
                "REAL_MODEL_INVOCATION": {"allowed_side_effects": "one model call"},
            },
        }

    def prepare(self):
        return preflight(self.approved, self.target, self.refs, prepare=True)

    def test_expand_and_recheck(self):
        contracts = self.prepare()
        self.assertEqual({c["action"]: c["authorization_id"] for c in contracts}, self.refs)
        self.assertTrue(all(len(c) == 15 for c in contracts))
        self.assertEqual(preflight(contracts, self.target, self.refs), contracts)

    def test_only_explicit_actions_with_unique_ids(self):
        self.refs["REAL_MODEL_INVOCATION"] = "test-create"
        with self.assertRaises(ValueError):
            self.prepare()
        del self.refs["REAL_MODEL_INVOCATION"]
        with self.assertRaises(ValueError):
            self.prepare()
        del self.approved["actions"]["REAL_MODEL_INVOCATION"]
        self.assertEqual([c["action"] for c in self.prepare()], list(self.refs))

    def test_missing_authority_or_override(self):
        with self.assertRaises(ValueError):
            unique([("scope", "one"), ("scope", "two")])
        actions = self.approved["actions"]
        actions["FORMAL_C04_DISPATCH"]["scope"] = "changed"
        with self.assertRaises(ValueError):
            self.prepare()
        del actions["FORMAL_C04_DISPATCH"]
        with self.assertRaises(ValueError):
            self.prepare()

    def test_check_never_repairs_missing_fields(self):
        for key in self.prepare()[0]:
            with self.subTest(field=key), self.assertRaises(ValueError):
                contracts = self.prepare()
                del contracts[1][key]
                preflight(contracts, self.target, self.refs)

    def test_reject_invalid_or_mismatched_authority(self):
        for key, value in [
            ("dispatch_limit", True), ("dispatch_limit", 2), ("retry_policy", "AUTO"),
            ("scope", "{{SCOPE}}"), ("audit_reference", " "), ("status", "CONSUMED"),
            ("status", "EXPIRED"), ("validity", "UNLIMITED"), ("target", "b" * 40),
            ("action", "PUSH"), ("authorization_id", "test-create"),
        ]:
            with self.subTest(field=key, value=value), self.assertRaises(ValueError):
                contracts = self.prepare()
                contracts[1][key] = value
                preflight(contracts, self.target, self.refs)
