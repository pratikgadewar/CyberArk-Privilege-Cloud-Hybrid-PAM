# 03 — Authentication and role design

Define identity sources, group ownership and the tenant-supported sign-in integration. Plan least privilege before enabling access.

- Confirm supported SSO/federation, MFA and identity lifecycle options with the tenant and identity owners.
- Map authorized business groups to only the required Safe and workflow permissions. Separate administrators, operators, auditors and requesters.
- Define joiner/mover/leaver ownership, access review cadence, session/approval conditions and controlled emergency access.
- Validate authorized sign-in, expected entitlement and denied access for an unassigned identity in an approved test environment.
- Test revocation, audit visibility and the recovery path for authentication outages under approved procedures.

Do not configure unverified IdP settings or publish assertion/token contents, secrets or live identity mappings. The simulated planner's identity_review input is simply a declared preparation check.

Use [identity access matrix](../templates/identity-access.csv).
