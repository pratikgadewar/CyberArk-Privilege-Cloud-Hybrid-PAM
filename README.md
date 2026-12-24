# CyberArk Privilege Cloud & Hybrid PAM Architecture

### Cloud adoption · Connector readiness · Controlled migration waves

**Portfolio:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Scope:** Independent architecture and offline migration-planning reference

![Domain](https://img.shields.io/badge/Domain-CyberArk%20PAM-245A75)
![Focus](https://img.shields.io/badge/Focus-Privilege%20Cloud-188076)
![Tests](https://img.shields.io/badge/Python%20Tests-22%20Passed-16825D)
![PowerShell](https://img.shields.io/badge/PowerShell-Runtime%20Verified-16825D)
![Scope](https://img.shields.io/badge/Scope-Synthetic%20Planning-D47A36)

## Project Overview

A hybrid PAM architecture reference connecting SaaS adoption, access governance, connector planning, identity integration, operational ownership and controlled migration.

The offline planner models account groups, connector evidence, approved policy mappings, pilot readiness, migration dependencies and wave capacity using synthetic metadata.

**Scope boundary:** No Privilege Cloud subscription, live tenant, connector, identity provider or real account was used. No sign-in, deployment, credential handling or account migration was performed. This is an independent technical reference project, not an implementation record or vendor migration procedure.

## Logical Architecture

![Conceptual Privilege Cloud and hybrid access planning](architecture/hybrid-reference.png)

[Architecture notes](architecture/README.md) distinguish the SaaS service, identity and customer-managed dependencies.

The diagram is not a product topology, an entitlement statement or a connectivity specification. Consult applicable vendor documentation and the customer's service agreement before designing a real deployment.

## Technical Playbooks

| Area | Documentation | Outcome |
|---|---|---|
| Deployment model | [01 — Self-hosted vs SaaS](playbooks/01-deployment-model.md) | Ownership and architecture comparison |
| Connector readiness | [02 — Zone and connectivity planning](playbooks/02-connectors.md) | Supported access paths and evidence |
| Identity integration | [03 — Authentication and roles](playbooks/03-identity.md) | SSO/MFA design and access governance |
| Account onboarding | [04 — Safe, policy and account mapping](playbooks/04-onboarding.md) | Permission and platform reviews |
| Migration | [05 — Pilot and wave planning](playbooks/05-migration-waves.md) | Dependency-aware grouping and validation |
| Security governance | [06 — Shared responsibility](playbooks/06-governance.md) | Ownership, audit and service continuity |
| Operational support | [07 — Troubleshooting and handover](playbooks/07-operations.md) | Triage and escalation boundary |

## Offline Migration-Wave Planning

The planner validates fictional inventory and connector evidence. It keeps application groups atomic, checks zone and requested capability coverage, and places explicitly declared dependencies in earlier proposed waves.

Each group requires appropriate account-level evidence. A missing global review or blocked pilot prevents later waves.

The example limit of three records per wave is a planning assumption, not a product limit.

| Scenario | Proposed groups | Held groups | Proposed accounts | Held accounts | Waves | Decision |
|---|---:|---:|---:|---:|---:|---|
| [A — Complete input](scenarios/A-ready.md) | 4 | 0 | 7 | 0 | 3 | REVIEW_READY |
| [B — Partial hold](scenarios/B-partial-hold.md) | 1 | 3 | 2 | 5 | 1 | HOLD |
| [C — Pilot blocked](scenarios/C-pilot-hold.md) | 0 | 4 | 0 | 7 | 0 | HOLD |

A partial plan does not approve any group for production. Even REVIEW_READY means input completeness for human review, not authorization to migrate.

Pilot completion and each prior wave's acceptance require human decisions outside the tool.

### Automation Resources

- [Python planner](automation/plan_migration.py)
- [PowerShell reporting wrapper](automation/Test-HybridMigrationPlan.ps1)
- [Demo guide and input contract](docs/Run-the-Demo.md)
- [Automated tests](tests/test_migration.py)
- [Python test output](docs/python-test-output.txt)
- [Ready output](docs/ready-result.json)
- [Partial hold output](docs/partial-hold-result.json)
- [Pilot hold output](docs/pilot-hold-result.json)

## Verified Runtime Execution

**Execution date:** 25 December 2026  
**Environment:** macOS, Python and PowerShell

| Verification | Result |
|---|---|
| Automated Python tests | 22/22 Passed |
| PowerShell runtime validation | Successfully executed |
| Complete migration readiness | REVIEW_READY |
| Partial migration readiness | HOLD |
| Blocked pilot scenario | HOLD |
| Synthetic accounts evaluated | 7 per scenario |
| Migration groups evaluated | 4 per scenario |

### Scenario A — Complete Migration Readiness

- Proposed groups: 4
- Held groups: 0
- Proposed accounts: 7
- Held accounts: 0
- Proposed migration waves: 3
- Decision: REVIEW_READY

### Scenario B — Partial Migration Hold

- Proposed groups: 1
- Held groups: 3
- Proposed accounts: 2
- Held accounts: 5
- Proposed migration waves: 1
- Decision: HOLD

The planner identified pending ownership approval, incomplete connector reviews and blocked group dependencies.

### Scenario C — Pilot Migration Blocked

- Proposed groups: 0
- Held groups: 4
- Proposed accounts: 0
- Held accounts: 7
- Proposed migration waves: 0
- Decision: HOLD

A failed Safe policy review in the fictional pilot prevented all subsequent migration groups from being proposed.

### Execution Evidence

- [Python Automated Test Results](docs/evidence/python-test-results.txt)
- [PowerShell — Migration Ready](docs/evidence/powershell-ready.txt)
- [PowerShell — Partial Hold](docs/evidence/powershell-partial-hold.txt)
- [PowerShell — Pilot Hold](docs/evidence/powershell-pilot-hold.txt)

All observed outcomes matched the expected offline migration-planning results.

The execution demonstrates connector readiness assessment, account approval validation, dependency-aware migration planning, pilot controls and migration wave scheduling using synthetic data.

**Scope:** No live CyberArk Privilege Cloud tenant was accessed, deployed or migrated.

## Reusable Templates

| Template | Purpose |
|---|---|
| [Connector inventory](templates/connector-inventory.csv) | Zone, capabilities and supporting evidence |
| [Identity access matrix](templates/identity-access.csv) | Group mapping, least privilege and validation |
| [Account mapping register](templates/account-mapping.csv) | Synthetic policy and application dependencies |
| [Shared responsibility matrix](templates/responsibility.csv) | Assign accountable customer/provider contacts |
| [Pilot and wave decision record](templates/wave-decision.md) | Review controls before each wave |
| [Functional acceptance matrix](templates/validation.csv) | Positive, negative and rollback review |
| [Synthetic planner input](templates/planner-input.json) | Offline JSON template |
| [Operational handover](templates/handover.md) | Monitoring, contacts and exceptions |

## Quick Start

### Requirements

- Python 3.10+
- Optional PowerShell 7+
- No CyberArk installation or subscription required
- No credentials or network access required

### Python Automated Tests

```bash
python3 -m unittest discover -s tests -v
```

### Python Migration Planner

```bash
python3 automation/plan_migration.py sample-data/ready.json
python3 automation/plan_migration.py sample-data/partial-hold.json
python3 automation/plan_migration.py sample-data/pilot-hold.json
```

### PowerShell Execution

```bash
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/ready.json
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/partial-hold.json
pwsh -NoProfile -File ./automation/Test-HybridMigrationPlan.ps1 -InputPath ./sample-data/pilot-hold.json
```

### Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | REVIEW_READY — Ready for human review |
| 2 | HOLD — Intentional readiness hold |
| 3 | Invalid input |

No network requests or real account changes occur.

For detailed instructions, see [Run the Demo](docs/Run-the-Demo.md).

## References and Related Portfolio Projects

[Reference sources and boundaries](docs/References.md)

- [Enterprise PAM Lab](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab)
- [Troubleshooting & RCA Handbook](https://github.com/pratikgadewar/CyberArk-PAM-Troubleshooting-RCA-Handbook)
- [REST API & PowerShell Automation](https://github.com/pratikgadewar/CyberArk-PAM-REST-API-PowerShell-Automation)
- [Enterprise Upgrade & Migration](https://github.com/pratikgadewar/CyberArk-PAM-Enterprise-Upgrade-Migration)
- [HA/DR & Business Continuity](https://github.com/pratikgadewar/CyberArk-PAM-HA-DR-Business-Continuity)

---

> Independent educational portfolio using fictional inputs and verified offline automation. Never publish real tenant URLs, account identifiers, credentials, session recordings or confidential customer architecture.
