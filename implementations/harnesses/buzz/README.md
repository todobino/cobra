# COBRA for Buzz

**Profile:** Organizational  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

Block's desktop collaboration layer with pluggable execution harnesses. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/buzz/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Create or select the authorized community in Buzz. Use Agents to select or create the primary agent and select an available harness (Goose, Claude, Codex or Pi depending on platform and installed integration). Confirm provider authorization and cost before connecting it.
2. Identify the accountable human and conduct the root charter interview in a private authorized conversation. Store the charter and domain manifest in a durable private store, not a broadly visible channel. Propose a concise governance pointer in the primary agent's instructions.
3. Map communities, channels and threads to collaboration surfaces, not automatically to COBRA domains. Use explicit domain IDs, parent links and a distinct Primary and Secondary per organizational domain. Create additional persistent agent identities only when approved and choose a suitable execution harness per agent.
4. Apply the relevant execution guide for the underlying harness (Goose, Claude Code or Codex). For Pi or another unlisted runtime use the generic execution guidance. Verify whether Buzz transmits agent instructions to that harness and whether delegated work retains scope.
5. Keep work and knowledge records external and authoritative. A message, channel or audit event is not automatically a task. Verify community visibility, local execution access and underlying permissions before allowing confidential work.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Authorized Buzz community/agent environment plus COBRA manifest |
| Persistent agent | Buzz agent identity with selected underlying harness |
| Domain | Logical governed unit; channels are optional communication views |
| Handoff | Scoped thread/message with canonical assignment ID |
| Execution | Underlying harness; use its COBRA execution guide |
| Controls | Community access plus actual local and harness permissions |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Verify agent instructions persist across conversations and the selected harness sees approved governance.
- Route a test assignment across two agent identities and verify the same canonical task ID and acceptance evidence.
- Test community visibility and local tool restrictions separately; document unsupported approvals or scheduling.
- Test replacing one execution harness while preserving the domain and work record.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

Buzz is a collaboration layer, not proof of sandboxing. Agent availability and authentication depend on OS and selected harness. Do not assume scheduled routines, security controls or private channels beyond verified capabilities.

## Documentation

- [Buzz application repository](https://github.com/block/buzz-app)
- [Setup and harness options](https://github.com/block/buzz-app/blob/main/README.md)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For organizational adoption, follow the [dialogue convention](../../../conventions/dialogue.md) and designate one distinct Primary and Secondary per domain. Verify independent scheduling, durable state, meaningful completion/failure callbacks or an approved deterministic queue/timer and independent review. Do not infer these capabilities from the existence of multiple agents or chat messages. If unavailable, report partial adoption. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
