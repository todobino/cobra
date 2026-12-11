# COBRA for Goose

**Profile:** Execution  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

General-purpose execution harness, including use beneath Buzz. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/goose/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Open Goose Desktop or an authorized CLI session in the intended working directory. Check provider, installed extensions and current permission mode. Review native tool permissions before any writes: default autonomous mode may not ask for approval.
2. Use standalone root bootstrap or attach to an existing COBRA domain using its assignment packet. Preserve approved instructions; propose a concise instruction reference via a reviewed session recipe or an installed persistent-instruction mechanism. Verify the mechanism on the actual version.
3. Use recipes for reusable procedures and subagents for bounded jobs. Pass the current approved governance revision, scoped context and acceptance criteria into each delegated job. Subrecipes have independent context and documented nesting limits; do not model recursive domains as nested subrecipes.
4. Use approved extensions or MCP integrations for external work and knowledge records. Review extensions and recipe contents before adoption. Set sensitive tools to ask/deny as applicable and use a restricted execution environment for actual data isolation.
5. Do not treat native to-do lists as a second canonical tracker. A recurring recipe can implement a routine only after owner, trigger, permissions and outputs are approved. If running inside Buzz, keep organizational ownership in Buzz's COBRA manifest.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Configured Goose environment / standalone root or attached executor |
| Instructions | Reviewed recipe or verified native persistent instruction mechanism |
| Skill/workflow | Recipe, skill or subrecipe |
| Job/run | Session and delegated subagent |
| Work records | Approved external tracker/store |
| Controls | Permission mode, per-tool rules and external sandbox/ACL |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Confirm correct permission mode and test a harmless approval/denial boundary.
- Start a new session/recipe and verify governance references persist or require a fresh packet.
- Delegate a read-only task, verify context/permissions and return results to the existing work record.
- If invoked by Buzz, confirm the parent receives evidence and remains accountable.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

Separate subrecipe contexts are not proof of filesystem isolation. Experimental subrecipes and changing version-specific extensions need live validation. A reusable recipe is not a persistent domain Primary.

## Documentation

- [Goose source](https://github.com/aaif-goose/goose)
- [Permissions](https://goose-docs.ai/docs/guides/goose-permissions/)
- [Tool permissions](https://goose-docs.ai/docs/guides/managing-tools/tool-permissions/)
- [Subagents](https://goose-docs.ai/docs/guides/subagents/)
- [Subrecipes](https://goose-docs.ai/docs/guides/recipes/subrecipes/)
- [Extensions](https://goose-docs.ai/docs/getting-started/using-extensions/)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For attached execution, preserve the assigning participant's dialogue ID, canonical task ID, permitted scope, return event and next-action owner; return evidence or an actionable blocker. Do not invent a persistent second agent. Standalone execution or personal adoption may use one Primary and disclose limitations. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
