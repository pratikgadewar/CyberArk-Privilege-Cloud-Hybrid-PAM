"""Plan hypothetical migration waves from fictional metadata only."""
import argparse
import json
import re
import sys
from pathlib import Path

DEMO = re.compile(r"DEMO-[A-Z0-9]+(?:-[A-Z0-9]+)*")
STATUSES = ("PASS", "FAIL", "PENDING")
CHECKS = ("owner_approval", "platform_review", "safe_policy_review",
          "dependency_review", "validation_plan")
CAPABILITIES = ("ROTATION", "SESSION")
ROOT_FIELDS = {"scenario_id", "max_accounts_per_wave", "tenant_review",
               "identity_review", "audit_review", "connectors", "groups"}


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def fields(obj, names, label):
    if not isinstance(obj, dict) or set(obj) != set(names):
        raise ValueError(f"{label}: missing or unknown fields")


def label(value):
    if not isinstance(value, str) or not DEMO.fullmatch(value):
        raise ValueError("Identifier must be a fictional DEMO label")
    return value


def status(value):
    if value not in STATUSES:
        raise ValueError("Expected PASS, FAIL or PENDING")
    return value


def listing(value, name, nonempty=True):
    if not isinstance(value, list) or (nonempty and not value):
        raise ValueError(f"{name}: expected {'nonempty ' if nonempty else ''}list")
    return value


def unique_strings(values, allowed=None):
    result = []
    for v in listing(values, "values", False):
        if allowed is None:
            label(v)
        elif v not in allowed:
            raise ValueError("Unknown capability")
        if v in result:
            raise ValueError("Duplicate list entry")
        result.append(v)
    return result


def plan(data):
    fields(data, ROOT_FIELDS, "Input")
    scenario_id = label(data["scenario_id"])
    cap = data["max_accounts_per_wave"]
    if type(cap) is not int or not 1 <= cap <= 1000:
        raise ValueError("Wave capacity must be an integer 1–1000")
    global_checks = {k: status(data[k]) for k in ("tenant_review", "identity_review", "audit_review")}
    connectors = {}
    for conn in listing(data["connectors"], "connectors"):
        fields(conn, {"connector_id", "zone", "capabilities", "connectivity_review"}, "Connector")
        cid = label(conn["connector_id"])
        label(conn["zone"])
        unique_strings(conn["capabilities"], CAPABILITIES)
        status(conn["connectivity_review"])
        if cid in connectors:
            raise ValueError("Duplicate connector ID")
        connectors[cid] = conn
    groups, account_ids = {}, set()
    for group in listing(data["groups"], "groups"):
        fields(group, {"group_id", "criticality", "pilot", "depends_on", "accounts"}, "Group")
        gid = label(group["group_id"])
        if gid in groups:
            raise ValueError("Duplicate group ID")
        if group["criticality"] not in ("LOW", "HIGH") or type(group["pilot"]) is not bool:
            raise ValueError("Invalid group classification")
        unique_strings(group["depends_on"])
        if group["pilot"] and (group["criticality"] != "LOW" or group["depends_on"]):
            raise ValueError("Pilot must be LOW criticality with no dependencies")
        for acct in listing(group["accounts"], "accounts"):
            fields(acct, {"account_id", "connector_id", "zone", "required_capabilities", *CHECKS}, "Account")
            aid = label(acct["account_id"])
            if aid in account_ids:
                raise ValueError("Duplicate account ID")
            account_ids.add(aid)
            cid = label(acct["connector_id"])
            if cid not in connectors:
                raise ValueError("Unknown connector reference")
            label(acct["zone"])
            if not unique_strings(acct["required_capabilities"], CAPABILITIES):
                raise ValueError("Account requires at least one capability")
            for check in CHECKS:
                status(acct[check])
        groups[gid] = group

    # Validate the dependency graph, including blocked groups.
    pilot_ids = sorted(g for g, item in groups.items() if item["pilot"])
    if not pilot_ids:
        raise ValueError("At least one pilot group required")
    for group in groups.values():
        if any(dep not in groups for dep in group["depends_on"]):
            raise ValueError("Unknown group dependency")
    remaining = set(groups)
    order = []
    while remaining:
        next_ids = sorted(g for g in remaining if all(d in order for d in groups[g]["depends_on"]))
        if not next_ids:
            raise ValueError("Cyclic group dependencies")
        order.extend(next_ids)
        remaining.difference_update(next_ids)

    reasons = {}
    for gid, group in groups.items():
        blocked = [f"{k}: {v}" for k, v in global_checks.items() if v != "PASS"]
        if len(group["accounts"]) > cap:
            blocked.append("Group exceeds wave capacity; do not split")
        for acct in group["accounts"]:
            aid = acct["account_id"]
            conn = connectors[acct["connector_id"]]
            if acct["zone"] != conn["zone"]:
                blocked.append(f"{aid}: connector zone mismatch")
            if conn["connectivity_review"] != "PASS":
                blocked.append(f"{aid}: connector review {conn['connectivity_review']}")
            missing = sorted(set(acct["required_capabilities"]) - set(conn["capabilities"]))
            if missing:
                blocked.append(f"{aid}: missing capabilities {','.join(missing)}")
            blocked += [f"{aid}: {check} {acct[check]}" for check in CHECKS if acct[check] != "PASS"]
        reasons[gid] = blocked

    # Pilot proposal is a prerequisite for later planning. A blocked pilot
    # stops all nonpilot groups in this model, even independent ones.
    if any(reasons[g] for g in pilot_ids):
        for gid in groups:
            if not groups[gid]["pilot"]:
                reasons[gid].append("Pilot readiness incomplete")
    for gid in order:
        for dep in groups[gid]["depends_on"]:
            if reasons[dep]:
                reasons[gid].append(f"Dependency {dep} held")

    # One atomic group per position within a capacity-bounded wave.
    # Pilot waves are isolated from subsequent proposed waves, and each
    # dependency must be assigned to a strictly earlier wave.
    wave_for = {}
    waves = []
    for phase in ("PILOT", "FOLLOW_UP"):
        pending = {g for g in groups if not reasons[g] and
                   groups[g]["pilot"] == (phase == "PILOT")}
        while pending:
            candidates = sorted(
                (g for g in pending if all(d in wave_for for d in groups[g]["depends_on"])),
                key=lambda g: (groups[g]["criticality"] == "HIGH", g))
            selected = []
            count = 0
            # At least one available candidate always fits because oversized
            # groups were held. Snapshot candidates before assigning wave.
            for gid in candidates:
                size = len(groups[gid]["accounts"])
                if count + size <= cap:
                    selected.append(gid)
                    count += size
            if not selected:
                raise RuntimeError("Internal scheduling inconsistency")
            number = len(waves) + 1
            for gid in selected:
                wave_for[gid] = number
                pending.remove(gid)
            waves.append({"wave": number, "phase": phase, "groups": selected,
                          "account_count": count,
                          "condition": "Human approval and validation of all prior waves required"})

    outcomes = []
    for gid in sorted(groups):
        group = groups[gid]
        outcomes.append({"group_id": gid, "account_count": len(group["accounts"]),
                         "decision": "HOLD" if reasons[gid] else "PROPOSED",
                         "wave": wave_for.get(gid), "reasons": reasons[gid]})
    planned = sum(w["account_count"] for w in waves)
    return {"scenario_id": scenario_id,
            "scope": "Fictional offline plan only; no migration performed or authorized",
            "decision": "HOLD" if any(reasons.values()) else "REVIEW_READY",
            "summary": {"groups_total": len(groups), "groups_proposed": len(wave_for),
                        "groups_held": len(groups) - len(wave_for),
                        "accounts_total": len(account_ids), "accounts_proposed": planned,
                        "accounts_held": len(account_ids) - planned, "waves": len(waves)},
            "waves": waves, "groups": outcomes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = plan(json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=strict_object))
    except (OSError, TypeError, ValueError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 3
    print(json.dumps(result, indent=2))
    return 2 if result["decision"] == "HOLD" else 0


if __name__ == "__main__":
    sys.exit(main())
