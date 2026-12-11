# COBRA for Hermes Agent

**Profile:** Organizational  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

Nous Research Hermes Desktop/Webapp Bot Mode and persistent profiles. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/hermes/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Select the primary Bot in Desktop or Webapp, or choose the existing Hermes profile. A Bot is a persistent profile, while a delegated subagent is a fresh execution context. Identify the configured profile and working directory before adoption.
2. Interview the user and approve the root charter/manifest. Store it externally where possible. Propose a concise role and governance reference using the profile's SOUL.md or relevant AGENTS.md in its working directory. Preserve existing content and verify effective instructions in a new ordinary session; do not assume a persistent Bot chat reloads an edited file.
3. For organizational adoption, propose distinct root Primary and Secondary profiles. After approval, designate or create a new Bot/profile for the missing role through the supported UI; a technical administrator may use the documented profile create command. Do not clone secrets, memories or old configuration by default. Record profile-to-domain mappings explicitly.
4. Review each profile's config.yaml, toolsets, terminal backend and cwd with the user; never read or paste .env secret values. A profile is not a sandbox. Use scoped service credentials and actual separate security principals or isolated execution for sensitive domains.
5. Use Bot-to-Bot messaging for persistent roles and delegate_task for bounded jobs. Configure approved work-record and knowledge integrations. Register selected skills and owner-specific cron routines; confirm time zone, delivery target and review gates.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Configured Hermes deployment and profile roster |
| Persistent agent | Named Bot backed by its own profile |
| Governance | Approved charter/manifest plus SOUL.md or scoped AGENTS.md pointers |
| Job execution | Delegated subagent or bounded run |
| Routines | Per-profile cron jobs |
| Controls | Profile config, toolsets, execution backend and external ACLs |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Confirm approved governance is reloaded in a new session, and a separate Bot has the correct role and scope.
- Test a persistent Bot-to-Bot handoff and a temporary delegated job without creating duplicate organizational tasks.
- Confirm profile separation versus actual filesystem isolation; use only test fixtures.
- Verify a cron job's owning profile, fresh-session governance, time zone and delivery. Test fresh onboarding independently.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

Profiles separate application state, but local terminal access can extend beyond a profile's directory. Cross-machine relay may need a connected client or documented peer mechanism; verify availability. No native COBRA package is published.

## Documentation

- [Hermes documentation](https://hermes-agent.nousresearch.com/docs)
- [Bot Mode](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/bot-mode.md)
- [Profiles](https://hermes-agent.nousresearch.com/docs/user-guide/profiles)
- [Delegation](https://hermes-agent.nousresearch.com/docs/guides/delegation-patterns)
- [Cron](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For organizational adoption, follow the [dialogue convention](../../../conventions/dialogue.md) and designate one distinct Primary and Secondary per domain. Verify independent scheduling, durable state, meaningful completion/failure callbacks or an approved deterministic queue/timer and independent review. Do not infer these capabilities from the existence of multiple agents or chat messages. If unavailable, report partial adoption. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
