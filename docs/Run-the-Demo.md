# Run the offline hybrid migration planner

## Requirements

Python 3.10+ (standard library); optional PowerShell 7+ for formatted output. No tenant, subscription, connector, credentials, network access or actual migration is needed. Open Terminal in the repository root.

## Python test suite

```bash
python3 -m unittest discover -s tests -v
python3 automation/plan_migration.py sample-data/ready.json
python3 automation/plan_migration.py sample-data/partial-hold.json
python3 automation/plan_migration.py sample-data/pilot-hold.json
```

Expect 22 tests passing, plus these fixture results:

| Scenario | Proposed groups / accounts | Held groups / accounts | Waves | Result |
|---|---|---|---:|---|
| Ready | 4 / 7 | 0 / 0 | 3 | REVIEW_READY |
| Partial hold | 1 / 2 | 3 / 5 | 1 | HOLD |
| Pilot hold | 0 / 0 | 4 / 7 | 0 | HOLD |

Exit codes: 0 ready for review; 2 intentional hold; 3 invalid input. No output file is created unless stdout is redirected.

## PowerShell wrapper

```bash
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/ready.json
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/partial-hold.json
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/pilot-hold.json
```

On Windows specify `-PythonCommand python` if necessary. The wrapper invokes the same Python script, formats its output and returns the decision exit code. Python tests passed during preparation; PowerShell was not available there and runtime verification is pending.

## Input contract

Strict JSON: scenario_id (DEMO- label), max_accounts_per_wave (integer 1–1000), tenant_review, identity_review, audit_review (PASS/FAIL/PENDING), connectors (nonempty list), groups (nonempty list).

Each connector has connector_id, zone, capabilities (unique ROTATION and/or SESSION labels; empty allowed as an explicit lack of capability), connectivity_review. Each group has group_id, criticality (LOW/HIGH), pilot (boolean), depends_on (unique group IDs), accounts (nonempty list). Each account has account_id, connector_id, zone, required_capabilities (nonempty list), owner_approval, platform_review, safe_policy_review, dependency_review and validation_plan (PASS/FAIL/PENDING).

All IDs and zones are fictional DEMO-prefixed ASCII uppercase labels. Unknown fields, duplicate JSON keys, duplicate account/group/connector IDs, unknown references, invalid states, cyclic dependencies and high-criticality/dependent pilots are invalid. At least one pilot group is mandatory.

## Planning logic

- A non-PASS global review holds every group.
- Any failed/pending account review, missing capability, connector zone mismatch, non-PASS connector review or oversized group holds that entire group.
- A blocked pilot holds all nonpilot groups; held dependencies propagate to downstream groups.
- Eligible pilot groups go first. Subsequent waves use available groups with all dependencies in previous waves. LOW priority is considered before HIGH, then alphabetical group ID. Pack groups without exceeding the account cap. Groups remain atomic.
- All proposals require human approval and accepted prior-wave evidence. A partially eligible plan still returns HOLD globally. REVIEW_READY is not execution approval.

This is a deterministic educational scheduling heuristic rather than a migration system or an optimal packing solver. It does not verify attestations against a real tenant. All thresholds, labels and evidence gates are fictional planning choices.

## Record execution evidence

After local execution, store sanitized fictional output under docs/evidence and update runtime verification statements only after observing the results. No real tenant URLs, hostnames, credentials, logs or customer approval evidence should be included.
