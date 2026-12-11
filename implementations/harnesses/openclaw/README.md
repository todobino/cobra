# COBRA for OpenClaw

**Profile:** Organizational  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

Persistent agents in a Gateway; native templates are a proposed distribution path. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/openclaw/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Open the configured Gateway Control UI and select its existing primary agent. Complete native initial setup if needed. Treat the Gateway deployment as a candidate COBRA workspace, not each agent directory as a separate organizational domain.
2. Run the shared root charter interview. Store the approved root charter and manifest in a private durable store; record their revision. Propose a minimal approved change to the primary agent's AGENTS.md. Keep persona in SOUL.md, identity in IDENTITY.md and user preferences separate. Do not replace these files or the native BOOTSTRAP.md automatically.
3. Start a new session and test the effective governance pointer. OpenClaw injects workspace bootstrap files and can truncate them; verify the complete applicable rules are accessible and material restrictions are not lost. Keep the full conventions on demand rather than loading the entire repository.
4. Create a persistent agent for a child-domain Primary only when authorized; in Control UI use the agent selector's creation flow, or an administrator may use the documented agents command. Record the agent ID, domain ID, parent, approved charter and workspace. Keep the agentDir, authentication state and session store distinct. Channel bindings route messages but are not governance.
5. Configure per-agent tools, sandboxing and channel bindings with administrator review; verify actual filesystem and external-service permissions. Use an external tracker and knowledge store with scoped credentials. Adopt skills and automations selectively after approval.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Gateway deployment plus approved COBRA manifest |
| Domain lead | Configured persistent agent; one lead per domain |
| Governance | AGENTS.md pointer plus approved charter/policy revision |
| Temporary execution | Delegated subagent; not automatically a domain |
| Records | External work and knowledge stores; native sessions/logs are evidence |
| Controls | Gateway tool policies, sandboxing and actual service permissions |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Fresh session retrieves the approved root charter; prove a child cannot weaken a binding inherited rule.
- Verify agent-to-agent handoff and channel routing using a non-sensitive fixture; inspect effective tool restrictions independently.
- Test one external task and one authorized scheduled review; verify attribution, trigger and output.
- Prepare a clean native Template only after validation. Inspect workspace files, plugins, MCP dependencies and automations; test preview and fresh adoption before approved distribution.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

Separate workspaces and agent state do not automatically prove OS-level or service-level isolation. A native Template is not a live governance updater. Do not install a duplicate agent to upgrade an existing one.

## Documentation

- [Agent workspace](https://docs.openclaw.ai/concepts/agent-workspace)
- [Multi-agent routing](https://docs.openclaw.ai/multi-agent)
- [Agents and templates](https://docs.openclaw.ai/concepts/agents-and-templates)
- [Agent runtime](https://docs.openclaw.ai/concepts/agent)
- [Template commands](https://docs.openclaw.ai/cli/templates)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For organizational adoption, follow the [dialogue convention](../../../conventions/dialogue.md) and designate one distinct Primary and Secondary per domain. Verify independent scheduling, durable state, meaningful completion/failure callbacks or an approved deterministic queue/timer and independent review. Do not infer these capabilities from the existence of multiple agents or chat messages. If unavailable, report partial adoption. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
