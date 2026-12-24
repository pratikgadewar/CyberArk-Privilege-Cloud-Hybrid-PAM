# Hybrid PAM architecture — logical reference

Privilege Cloud is a SaaS PAM offering. The customer still must establish appropriate identity, access, target and integration controls. Some access paths can require customer-side connectors or components; the exact options and ownership depend on the contracted capabilities and tenant architecture.

| Logical layer | Planning responsibility |
|---|---|
| User and identity provider | Authentication design, MFA and group lifecycle; verify supported integration options |
| Privilege Cloud service | Tenant capabilities, service boundary, policy model, supported interfaces |
| Customer integration zones | Approved connector placement and connectivity; local component maintenance as assigned |
| Protected systems | Application dependencies, target support, account ownership and business service tests |
| Security operations | audit visibility, incident ownership and escalation, evidence retention |

The diagram illustrates logical relationships, not actual network routes. It does not prescribe connector counts, exact ports, certificates, software versions, private tunnels or SaaS internals. The planner's ROTATION and SESSION labels are fictional abstractions of workflow needs, not vendor-defined connector attributes. An attestation of PASS is not a network test.

Reference the [deployment model](../playbooks/01-deployment-model.md) and [connector readiness](../playbooks/02-connectors.md) playbooks. The static PNG can be regenerated with `python3 architecture/draw-architecture.py` if matplotlib is installed; the demo itself only uses the standard library.
