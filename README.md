# CyberArk Privilege Cloud & Hybrid PAM Architecture

### Cloud adoption · Connector readiness · Controlled migration waves

**Portfolio:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Scope:** Independent architecture and offline migration-planning reference

![Domain](https://img.shields.io/badge/Domain-CyberArk%20PAM-245A75)
![Focus](https://img.shields.io/badge/Focus-Privilege%20Cloud-188076)
![Tests](https://img.shields.io/badge/Python%20Tests-22%20Passed-16825D)
![Scope](https://img.shields.io/badge/Scope-Synthetic%20Planning-D47A36)

## Project overview

A hybrid PAM architecture reference connecting SaaS adoption, access governance, connector planning, identity integration, operational ownership and controlled migration. The offline planner models account groups, connector evidence, approved policy mappings, pilot readiness, migration dependencies and wave capacity using synthetic metadata.

**Scope boundary:** No Privilege Cloud subscription, live tenant, connector, identity provider or real account was used. No sign-in, deployment, credential handling or account migration was performed. This is a technical learning/reference project, not an implementation record or vendor migration procedure.

## Logical architecture

![Conceptual Privilege Cloud and hybrid access planning](architecture/hybrid-reference.png)

[Architecture notes](architecture/README.md) distinguish the SaaS service, identity and customer-managed dependencies. The diagram is not a product topology, an entitlement statement or a connectivity specification. Consult applicable vendor documentation and the customer's service agreement before designing a real deployment.

## Technical playbooks

| Area | Documentation | Outcome |
|---|---|---|
| Deployment model | [01 — Self-hosted vs SaaS](playbooks/01-deployment-model.md) | Ownership and architecture comparison |
| Connector readiness | [02 — Zone and connectivity planning](playbooks/02-connectors.md) | Supported access paths and evidence |
| Identity integration | [03 — Authentication and roles](playbooks/03-identity.md) | SSO/MFA design and access governance |
| Account onboarding | [04 — Safe, policy and account mapping](playbooks/04-onboarding.md) | Permission and platform reviews |
| Migration | [05 — Pilot and wave planning](playbooks/05-migration-waves.md) | Dependency-aware grouping and validation |
| Security governance | [06 — Shared responsibility](playbooks/06-governance.md) | Ownership, audit and service continuity |
| Operational support | [07 — Troubleshooting and handover](playbooks/07-operations.md) | Triage and escalation boundary |

## Offline migration-wave planning

The planner validates fictional inventory and connector evidence. It keeps application groups atomic, checks zone and requested capability coverage, and puts explicitly declared dependencies in earlier proposed waves. Each group requires appropriate account-level evidence. A missing global review or blocked pilot prevents later waves. The example limit of three records per wave is a planning assumption, not a product limit.

| Scenario | Proposed groups | Held groups | Proposed accounts | Held accounts | Waves | Decision |
|---|---:|---:|---:|---:|---:|---|
| [A — Complete input](scenarios/A-ready.md) | 4 | 0 | 7 | 0 | 3 | REVIEW_READY |
| [B — Partial hold](scenarios/B-partial-hold.md) | 1 | 3 | 2 | 5 | 1 | HOLD |
| [C — Pilot blocked](scenarios/C-pilot-hold.md) | 0 | 4 | 0 | 7 | 0 | HOLD |

A partial plan does not approve any group for production. Even REVIEW_READY means input completeness for review, not authorization to migrate. Pilot completion and each prior wave's acceptance require human decisions outside the tool.

- [Python planner](automation/plan_migration.py)
- [PowerShell reporting wrapper](automation/Test-HybridMigrationPlan.ps1)
- [Demo guide and input contract](docs/Run-the-Demo.md)
- [Automated tests](tests/test_migration.py) and [actual Python test output](docs/python-test-output.txt)
- [Ready output](docs/ready-result.json) · [Partial hold output](docs/partial-hold-result.json) · [Pilot hold output](docs/pilot-hold-result.json)

**Runtime status:** 22 automated Python tests passed in the preparation environment. PowerShell wrapper runtime testing is pending local execution. No live Privilege Cloud testing has been performed.

## Reusable templates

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

## Quick start

With Python 3.10+ from the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 automation/plan_migration.py sample-data/ready.json
python3 automation/plan_migration.py sample-data/partial-hold.json
python3 automation/plan_migration.py sample-data/pilot-hold.json
```

Exit codes: 0 = REVIEW_READY; 2 = intentional HOLD; 3 = invalid input. No network requests or real account changes occur. PowerShell usage is in [Run the demo](docs/Run-the-Demo.md).

## References and related portfolio projects

[Reference sources and boundaries](docs/References.md)

- [Enterprise PAM Lab](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab)
- [Troubleshooting & RCA Handbook](https://github.com/pratikgadewar/CyberArk-PAM-Troubleshooting-RCA-Handbook)
- [REST API & PowerShell Automation](https://github.com/pratikgadewar/CyberArk-PAM-REST-API-PowerShell-Automation)
- [Enterprise Upgrade & Migration](https://github.com/pratikgadewar/CyberArk-PAM-Enterprise-Upgrade-Migration)
- [HA/DR & Business Continuity](https://github.com/pratikgadewar/CyberArk-PAM-HA-DR-Business-Continuity)

> Independent educational portfolio using fictional inputs. Never publish real tenant URLs, account identifiers, credentials, session recordings or customer architecture.
