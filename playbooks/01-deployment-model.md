# 01 — Self-hosted vs SaaS deployment model

**Goal:** determine which work moves to a managed service and which work remains with customer teams.

| Decision area | Self-hosted reference | Privilege Cloud planning |
|---|---|---|
| Service platform | Customer plans and runs its supported core PAM deployment | SaaS service operations per contract; customer still governs tenant usage |
| Target access | Customer plans password/session components and target network | Confirm supported access pathways and local integration needs |
| Identity | Review local and federated sign-in options | Review tenant identity integration, MFA and lifecycle |
| Maintenance | Customer plans component versions, upgrades and recovery | Confirm service release process and assigned connector maintenance |
| Business continuity | Customer owns recovery design and tests | Review provider commitments and customer dependency continuity |
| Audit | Customer manages configured access and audit storage/retention | Review tenant audit visibility, retention and integrations |

Use the service agreement, current product documentation and accountable technical/business owners to validate every assumption. The comparison is intentionally high-level; it does not assert specific availability commitments or exact feature parity.

**Deliverables:** scope, supported capability matrix, inventory of dependencies, review ownership, data-handling requirements and risk acceptance plan.
