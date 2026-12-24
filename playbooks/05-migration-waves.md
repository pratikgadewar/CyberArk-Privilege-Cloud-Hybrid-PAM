# 05 — Pilot and wave planning

Goal: prepare a controlled proposal that preserves business dependencies and avoids splitting an application's account group.

1. Inventory scope and approve tenant, identity and audit readiness.
2. Review connectors, platform support, Safe permissions, ownership and dependency mapping.
3. Select explicitly low-criticality, dependency-free pilot groups for initial review.
4. Hold blocked groups and any group that depends on them. If a pilot group is held, do not propose later waves.
5. Propose capacity-bounded waves with dependencies in strictly earlier waves; leave each group intact.
6. Require human approval and accepted prior-wave evidence before progressing to the next wave.
7. Plan reconciliation, fallback and service continuity; avoid unapproved concurrent management of the same credential.

The code is a deterministic heuristic, not a schedule optimizer. It uses an example account-count cap; real cutover capacity depends on measured workload and owner agreement. A proposed wave is not execution permission, and no migration tool is invoked.

Use [wave decision record](../templates/wave-decision.md) and [validation matrix](../templates/validation.csv).
