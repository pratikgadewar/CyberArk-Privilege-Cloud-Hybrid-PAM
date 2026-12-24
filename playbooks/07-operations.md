# 07 — Troubleshooting and handover

Triage business impact first and collect authorized evidence before changing components.

| Symptom | Initial review | Escalation owner |
|---|---|---|
| User cannot sign in | Scope of impact, identity service status, authorized sign-in events | Identity owner |
| Account not visible | Expected Safe/role mapping, lifecycle changes, approved permissions | PAM governance owner |
| Target workflow fails | Scope by target group, connector health, supported access path, recent changes | Connector/target owner |
| Password workflow failure | Approved test account, target support, sanitized errors and dependency owner | PAM operations |
| Session or recording issue | Session eligibility, supported connection path, evidence continuity | Session/security owner |
| SaaS service concern | Confirm scope and authorized provider service information | Incident lead/provider support |

Avoid blanket component restarts, disabling security controls or exporting raw secrets. Escalate if service, audit or security controls are affected. For actual incidents use the organization's procedures and current vendor documentation.

Capture scope, impact, UTC observation, evidence source, hypotheses, owner, approved remediation outcome and validation. Complete [operational handover](../templates/handover.md).
