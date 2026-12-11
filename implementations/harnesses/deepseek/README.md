# COBRA for DeepSeek Harness

**Profile:** Execution; organizational candidate  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

Open-source public-preview Cordis-based general-purpose harness. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/deepseek/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Open the installed DeepSeek Harness desktop app or configured web UI. Identify its actual version and available plugins, sessions and workspace objects. Do not infer plugin availability from a source tree alone.
2. Choose standalone execution or attach to an existing COBRA organization. For standalone use the shared charter interview and root bootstrap. For attachment, retrieve the authorized assignment packet and current governance without creating another root charter.
3. Identify a supported durable instruction mechanism in the installed release and propose a concise governance reference. Store canonical records externally. If persistence cannot be verified, limit operation to explicitly scoped sessions and report the gap.
4. Use native subagents for bounded execution jobs. Agent teams, scheduled tasks and automatic approval review are advertised as experimental; do not enable them without authorization. Treat native goals and to-do state as execution coordination unless deliberately mapped to an authoritative work record.
5. Inspect installed plugins and their permissions. Keep tool guards, external service access and human approvals independently enforced; do not self-modify the harness or create plugins merely to complete onboarding. A COBRA plugin is a future deliverable, not a prerequisite.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Configured native workspace/session environment |
| Governance | Approved private charter reference via verified instruction mechanism |
| Delegation | Subagents and optional experimental teams |
| Jobs | Background execution and session runs |
| Resources | Selected reviewed plugins and skills |
| Controls | Available guard/approval settings and scoped external permissions |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Test persistence of approved governance across a new session; record exact mechanism and version.
- Delegate a read-only sample job, verify scoped instruction transfer and acceptance evidence.
- If approved, test experimental teams/scheduling in a sandbox; distinguish supported features from source-code-only possibilities.
- Do not claim organizational validation until distinct independently schedulable Primary/Secondary identities per domain, root/child-domain governance and durable event-driven dialogue are verified.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

Public preview interfaces are evolving; stable persistent team governance and a native COBRA plugin have not been verified. Begin with the execution profile.

## Documentation

- [DeepSeek Harness](https://www.deepseek.com/harness/en/)
- [Source repository](https://github.com/deepseek-ai/deepseek-harness)
- [Repository architecture guidance](https://github.com/deepseek-ai/deepseek-harness/blob/master/AGENTS.md)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For attached execution, preserve the assigning participant's dialogue ID, canonical task ID, permitted scope, return event and next-action owner; return evidence or an actionable blocker. Do not invent a persistent second agent. Standalone execution or personal adoption may use one Primary and disclose limitations. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
