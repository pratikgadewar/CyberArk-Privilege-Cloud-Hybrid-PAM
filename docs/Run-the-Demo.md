# Run the Offline Hybrid Migration Planner

## Requirements

- Python 3.10+ (standard library)
- Optional PowerShell 7+ for formatted reporting
- No CyberArk subscription, live tenant or connector required
- No credentials, network access or external dependencies required

Open Terminal in the repository root.

## Python Automated Testing

```bash
python3 -m unittest discover -s tests -v
```

All 22 automated Python tests were successfully executed on macOS on 25 December 2026.

## Python Migration Planning

```bash
python3 automation/plan_migration.py sample-data/ready.json
python3 automation/plan_migration.py sample-data/partial-hold.json
python3 automation/plan_migration.py sample-data/pilot-hold.json
```

### Expected Fixture Results

| Scenario | Proposed groups / accounts | Held groups / accounts | Waves | Result |
|---|---|---|---:|---|
| Ready | 4 / 7 | 0 / 0 | 3 | REVIEW_READY |
| Partial hold | 1 / 2 | 3 / 5 | 1 | HOLD |
| Pilot hold | 0 / 0 | 4 / 7 | 0 | HOLD |

## PowerShell Runtime Validation

### Scenario A — Complete Migration Readiness

```bash
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/ready.json
```

Observed result:

- Proposed groups: 4
- Held groups: 0
- Proposed accounts: 7
- Held accounts: 0
- Proposed migration waves: 3
- Decision: REVIEW_READY

### Scenario B — Partial Migration Hold

```bash
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/partial-hold.json
```

Observed result:

- Proposed groups: 1
- Held groups: 3
- Proposed accounts: 2
- Held accounts: 5
- Proposed migration waves: 1
- Decision: HOLD

The planner identified pending ownership approval, incomplete connector reviews and blocked group dependencies.

### Scenario C — Pilot Migration Blocked

```bash
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/pilot-hold.json
```

Observed result:

- Proposed groups: 0
- Held groups: 4
- Proposed accounts: 0
- Held accounts: 7
- Proposed migration waves: 0
- Decision: HOLD

The failed Safe policy review in the fictional pilot prevented all subsequent migration groups from being proposed.

On Windows specify `-PythonCommand python` if necessary. The wrapper invokes the same Python script, formats its output and returns the decision exit code.

## Verified Runtime Execution

**Execution date:** 25 December 2026  
**Environment:** macOS, Python and PowerShell

| Verification | Result |
|---|---|
| Automated Python tests | 22/22 Passed |
| PowerShell runtime execution | Successfully verified |
| Complete migration readiness | REVIEW_READY |
| Partial migration hold | HOLD |
| Blocked pilot scenario | HOLD |
| Expected scenario outcomes | 3/3 Matched |

All observed PowerShell outcomes matched the expected offline migration-planning results.

## Exit Codes

| Exit code | Meaning |
|---|---|
| 0 | REVIEW_READY — Ready for human review |
| 2 | HOLD — Intentional readiness hold |
| 3 | Invalid input |

A HOLD decision is an expected outcome when mandatory evidence or migration dependencies are incomplete.

No output file is created unless stdout is redirected.

## Input Contract

Strict JSON: scenario_id (DEMO- label), max_accounts_per_wave (integer 1–1000), tenant_review, identity_review, audit_review (PASS/FAIL/PENDING), connectors (nonempty list), groups (nonempty list).

Each connector has connector_id, zone, capabilities (unique ROTATION and/or SESSION labels; empty allowed as an explicit lack of capability), connectivity_review.

Each group has group_id, criticality (LOW/HIGH), pilot (boolean), depends_on (unique group IDs), accounts (nonempty list).

Each account has account_id, connector_id, zone, required_capabilities (nonempty list), owner_approval, platform_review, safe_policy_review, dependency_review and validation_plan (PASS/FAIL/PENDING).

All IDs and zones are fictional DEMO-prefixed ASCII uppercase labels.

Unknown fields, duplicate JSON keys, duplicate account/group/connector IDs, unknown references, invalid states, cyclic dependencies and high-criticality/dependent pilots are invalid.

At least one pilot group is mandatory.

## Planning Logic

- A non-PASS global review holds every group.
- Any failed/pending account review, missing capability, connector zone mismatch, non-PASS connector review or oversized group holds that entire group.
- A blocked pilot holds all nonpilot groups; held dependencies propagate to downstream groups.
- Eligible pilot groups go first.
- Subsequent waves use available groups with all dependencies in previous waves.
- LOW priority is considered before HIGH, then alphabetical group ID.
- Groups are packed without exceeding the account cap.
- Groups remain atomic.
- All proposals require human approval and accepted prior-wave evidence.
- A partially eligible plan still returns HOLD globally.
- REVIEW_READY is not execution approval.

This is a deterministic educational scheduling heuristic rather than a migration system or an optimal packing solver.

It does not verify attestations against a real tenant. All thresholds, labels and evidence gates are fictional planning choices.

## Execution Evidence

The following records document the observed local execution results:

- [Python Automated Test Results](evidence/python-test-results.txt)
- [PowerShell — Migration Ready](evidence/powershell-ready.txt)
- [PowerShell — Partial Hold](evidence/powershell-partial-hold.txt)
- [PowerShell — Pilot Hold](evidence/powershell-pilot-hold.txt)

## Security and Scope

The verified execution demonstrates offline migration readiness assessment, connector eligibility checks, dependency validation, pilot controls and migration wave planning using synthetic data.

No actual CyberArk Privilege Cloud tenant, connector, privileged account or production infrastructure was accessed, modified or migrated.

REVIEW_READY indicates completeness for human review only. It does not authorize production migration.

No real tenant URLs, hostnames, credentials, logs or customer approval evidence should be included.

---

> Independent technical portfolio using fictional data and verified offline Python and PowerShell execution.
