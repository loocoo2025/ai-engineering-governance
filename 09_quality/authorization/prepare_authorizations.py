"""Expand approved facts or check complete contracts. No dispatch or state changes."""
import argparse
import json
from pathlib import Path
import re
import sys


SCHEMA = Path(__file__).resolve().parents[2] / "00_project/governance/GOVERNANCE_EXECUTION_CONTRACTS.yaml"


def declared_list(block, name):
    """Read only the contract's flat, JSON-quoted YAML lists. Reject other layouts."""
    matches = re.findall(rf"^ +{name}:\n((?: +-.+\n)+)", block, re.M)
    if len(matches) != 1:
        raise ValueError(f"unsupported contract list: {name}")
    return {json.loads(line.strip()[2:]) for line in matches[0].splitlines()}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def specified(value):
    return (isinstance(value, str) and value == value.strip() and
            value.upper() not in {"", "NOT_APPLICABLE", "UNKNOWN", "TBD", "N/A", "NONE", "NULL"} and
            "{{" not in value)


def expand(data, refs):
    if not isinstance(data, dict) or set(data) != {"common", "actions"}:
        raise ValueError("expected common and actions")
    common, actions = data["common"], data["actions"]
    if not isinstance(common, dict) or not isinstance(actions, dict) or actions.keys() != refs.keys():
        raise ValueError("approved actions do not match requested actions")
    result = []
    for action, fields in actions.items():
        if (not isinstance(fields, dict) or common.keys() & fields.keys()
                or {"action", "authorization_id"} & (common.keys() | fields.keys())):
            raise ValueError(f"{action}: conflicting fields")
        result.append(dict(common, **fields, action=action, authorization_id=refs[action]))
    return result


def preflight(data, target, refs, prepare=False):
    schema = SCHEMA.read_text(encoding="utf-8")
    block = schema.split("\nauthorization_contract:\n")[1].split("\n\n")[0]
    required = declared_list(block, "required_fields")
    classes = declared_list(block, "independent_action_classes")
    session = declared_list(block, "applies_to_action_classes")
    if not specified(target) or not refs or not refs.keys() <= classes:
        raise ValueError("missing target or invalid action class")
    if not all(map(specified, refs.values())) or len(set(refs.values())) != len(refs):
        raise ValueError("expected separate authorization IDs")
    contracts = expand(data, refs) if prepare else data
    if not isinstance(contracts, list) or len(contracts) != len(refs):
        raise ValueError("expected one contract per requested action")
    seen = set()
    for item in contracts:
        if not isinstance(item, dict):
            raise ValueError("expected a contract object")
        if item.keys() != required:
            raise ValueError(f"missing {sorted(required - item.keys())}, "
                             f"unexpected {sorted(item.keys() - required)}")
        for field, value in item.items():
            if field == "dispatch_limit":
                if type(value) is not int or value < 1:
                    raise ValueError("dispatch_limit must be a positive integer")
            elif field in {"allowed_side_effects", "forbidden_side_effects"} and isinstance(value, list):
                if not value or not all(map(specified, value)):
                    raise ValueError(f"invalid {field}")
            elif not specified(value):
                raise ValueError(f"invalid {field}")
        action = item["action"]
        if action in seen or refs.get(action) != item["authorization_id"]:
            raise ValueError(f"{action}: duplicate or mismatched authorization")
        seen.add(action)
        if item["target"] != target or item["status"] != "ISSUED_UNUSED":
            raise ValueError(f"{action}: target mismatch or authorization not unused")
        one_session = item["validity"] == "ONE_INDEPENDENT_SESSION"
        independent = "INDEPENDENT_SESSION_CREATION" in refs or "FORMAL_C04_DISPATCH" in refs
        if action in session and independent and not one_session:
            raise ValueError(f"{action}: expected ONE_INDEPENDENT_SESSION")
        if action in session and one_session and (
                item["dispatch_limit"] != 1 or item["retry_policy"] != "NO_AUTOMATIC_RETRY"):
            raise ValueError(f"{action}: invalid one-session authorization")
    return contracts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true", help="expand common and actions first")
    parser.add_argument("--target", required=True)
    parser.add_argument("refs", nargs="+", metavar="ACTION=AUTHORIZATION_ID")
    args = parser.parse_args()
    try:
        refs = unique(ref.split("=", 1) for ref in args.refs)
        result = preflight(json.load(sys.stdin, object_pairs_hook=unique), args.target, refs, args.prepare)
    except (ValueError, OSError, IndexError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.prepare else "STRUCTURE_VALID")


if __name__ == "__main__":
    main()
