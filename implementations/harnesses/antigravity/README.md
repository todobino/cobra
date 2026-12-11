# COBRA for Google Antigravity

**Profile:** Execution  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

App, CLI and IDE surfaces with rules, subagents and orchestration workflows. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/antigravity/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Select the installed App, CLI or IDE project. Inventory workspace/global rules, custom agents, permissions, hooks and current plan features. Scope COBRA setup to the actual surface.
2. Choose standalone root bootstrap or attachment. Store approved charter privately and propose a minimal reference in the relevant AGENTS.md, GEMINI.md or .agents/rules/ file. Verify which rule files load for that surface; rules can accumulate, and nested directory behavior is not uniform.
3. Use supported custom agent definitions or native subagents for bounded jobs. Swarms, teamwork and dynamic workflows coordinate execution; their availability depends on plan and surface. Do not confuse a milestone orchestration worker with an enduring domain Primary.
4. Pass authorized scope, canonical task ID, current governance revision and evidence requirements into each worker. Assign disjoint write scopes or approved worktrees; review combined artifacts and tests.
5. Verify tool/browser permissions, hooks and sandbox settings with the user. Keep external work records canonical and use workflow outputs as execution evidence. Never activate a scheduled workflow or unrestricted permission merely to complete installation.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Configured project/surface or attached executor |
| Governance | Scoped AGENTS.md, GEMINI.md or native rules |
| Jobs | Subagents, workflow workers and swarm members |
| Plan | Workflow or milestone orchestration; not automatically the canonical plan |
| Resources | Selected skills, rules and MCP |
| Controls | Actual permissions, hooks, sandbox and external ACLs |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Verify rules load in a fresh conversation and conflicting local rules cannot weaken approved governance.
- Delegate a read-only job and inspect its effective workspace and permission scope.
- Test an approved parallel workflow only with available features; preserve independent acceptance evidence.
- Confirm failed milestone or test does not imply a completed organizational goal.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

App, CLI and IDE capabilities differ. Preview features, paid commands and isolated context do not establish durable domain governance or hard security boundaries.

## Documentation

- [Agent execution patterns](https://antigravity.google/docs/learn/how-agents-work/)
- [Rules](https://antigravity.google/docs/rules-workflows/)
- [Custom agents](https://antigravity.google/docs/cli/commands/agents/)
- [Dynamic workflows](https://antigravity.google/docs/dynamic-workflows/)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For attached execution, preserve the assigning participant's dialogue ID, canonical task ID, permitted scope, return event and next-action owner; return evidence or an actionable blocker. Do not invent a persistent second agent. Standalone execution or personal adoption may use one Primary and disclose limitations. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
