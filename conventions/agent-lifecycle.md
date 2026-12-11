# Agent lifecycle

The lifecycle applies to persistent agents and material reconfiguration. A bounded worker may use the lighter assignment/receipt path described in [construction](construction.md).

| State | Meaning | Exit condition |
| --- | --- | --- |
| Proposed | Need, owner, role and intended scope are documented. | Authorized construction decision. |
| Configured | Manifest and native configuration prepared within approved scope; sensitive capabilities remain disabled pending tests. | Applicable acceptance evidence collected. |
| Verified | Applicable required checks pass for the declared scope; limitations documented. | Authorized activation decision. |
| Active | Agent may execute approved work within its verified scope. | Change, suspension or retirement decision. |
| Suspended | Affected execution is stopped or restricted; records preserved. | Review, remediation and re-verification, or retirement. |
| Retired | Responsibilities transferred or concluded; obsolete access and routines removed. | Historical record retained under policy. |

States are evidence-backed logical states, not mandatory platform status fields. Native controls and accountable authorities decide when changes take effect. A manifest claiming "verified" is not proof of verification or a certification credential.

## Changes and review

- Record approved configuration revisions, provenance and material changes. New or broadened access, role assignments, model cost commitments, routines and external connections require appropriate authorization.
- Re-evaluate applicable governance when role or domain changes. Preserve identity only when it is the same agent; do not recycle identifiers for an unrelated agent.
- Test affected controls before activating material changes. A failed test restricts the affected capability or suspends it; do not silently degrade security.
- Preserve work records, knowledge references, logs and handoff continuity during migration. Do not treat the deletion of a conversation as retirement.
- On retirement or replacement, transfer open work and responsibilities, disable obsolete scheduled jobs, revoke unnecessary credentials/access and document the result. Do not destroy canonical records without authorization.
- Periodic review of agent inventory, role duplication, cost and access belongs to the Workspace Manager responsibility. Frequency follows local policy.

Use the [agent creation checklist](../resources/templates/agent-creation.md) and [agent acceptance receipt](../resources/templates/agent-acceptance.md).

Before suspending or retiring an organizational Primary or Secondary, transfer or safely pause active dialogues, preserve next-action ownership and verify the replacement pair. Do not silently leave an organizational domain without independent coordination. Reconcile pending events before resume.
