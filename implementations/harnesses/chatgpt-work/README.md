# COBRA for ChatGPT Work

**Profile:** Execution  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

Hosted general-purpose work and project execution; not Codex or Dots. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/chatgpt-work/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Start a Work conversation in the intended authorized project if available. Identify project instructions, attached files, connected apps and actual execution environment.
2. Use root bootstrap for standalone work if persistence can be verified, or attach to an existing COBRA domain via the assignment packet. Keep approved charter and canonical records in a private authorized store; project instructions may contain a concise pointer.
3. Use Work for bounded goals and deliverables; request parallel delegation only where available. Keep the original goal and Definition of Done separate from progress updates. Connected apps require explicit authorization.
4. Use scheduled tasks only after scope, owner, trigger and outputs are approved. Record actual connector permissions, tool limitations and user approval requirements; do not assume cross-project or cross-agent access.
5. Return evidence and record links to the coordinating lead; do not create a duplicate tracker or claim a persistent multi-agent roster.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Authorized Work project or conversation surface |
| Governance | Approved project instructions and private reference |
| Job | Work execution / delegated work where available |
| Records | External canonical tracker and evidence |
| Controls | Account, connector and platform approval boundaries |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Verify project instruction and charter retrieval in a fresh Work conversation.
- Test a harmless sample task and verify deliverable acceptance.
- Check actual connector/approval availability and record unsupported capabilities.
- If attached, return the receipt to the existing coordinating lead.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

Work is not assumed to offer a persistent organizational agent roster or user-configurable hard isolation. Access and features depend on the account.

## Documentation

- [ChatGPT Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
- [Dots and Work comparison](https://learn.chatgpt.com/docs/dots?nav=overview)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For attached execution, preserve the assigning participant's dialogue ID, canonical task ID, permitted scope, return event and next-action owner; return evidence or an actionable blocker. Do not invent a persistent second agent. Standalone execution or personal adoption may use one Primary and disclose limitations. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
