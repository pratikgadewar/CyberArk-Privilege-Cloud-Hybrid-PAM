# 04 — Safe, policy and account mapping

Account onboarding is more than importing a record. The planning inventory records fictional account tags, supported target/platform review, owner approval, Safe-policy mapping, required access workflows and dependencies.

| Review gate | Why it matters |
|---|---|
| Owner approval | Establish authorized scope and acceptance |
| Platform review | Match supported target and password/session behavior |
| Safe policy review | Preserve least privilege, approvals and audit intent |
| Dependency review | Avoid moving dependent accounts independently |
| Validation plan | Define positive/negative functional outcomes and recovery review |

Assess account groups with application owners. Include service-account consumers, scheduled workloads and access dependencies in the authorized discovery phase. Use synthetic identifiers only in public documentation. Actual transfer, credential handling, reconciliation and coexistence require the applicable vendor-supported process.

The planner rejects undeclared fields and never accepts passwords or other credential values. It uses only DEMO labels. Use [account mapping register](../templates/account-mapping.csv).
