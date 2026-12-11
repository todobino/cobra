# Generic harness implementation

Use this when a dedicated harness guide is unavailable. It is an illustrative mapping, not a tested integration.

## Starter prompt

> Adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read SETUP.md and implementations/harnesses/generic.md. Identify my workspace and available capabilities, interview me to create a root charter, and propose a minimum viable setup. Ask before making consequential changes. Verify the actual configuration and disclose unsupported controls.

## Setup mapping

Select the [implementation profile](../profiles.md). For standalone workspaces follow [COBRA Bootstrap](../../SETUP.md) in order. For an attached executor verify the [assignment packet](../../resources/templates/execution-assignment.md), map applicable steps to existing governance, and use the [execution receipt](../../resources/templates/execution-receipt.md) instead of creating a duplicate root domain.

1. Map workspace and agent identities to native configuration objects. Designate a Root Domain Primary and, for organizational adoption, a distinct independently schedulable Secondary. Combine management responsibilities only where capacity and review are preserved.
2. Use the [root charter questionnaire](../../resources/templates/root-charter-interview.md), [root charter](../../resources/templates/root-charter.md) and [domain manifest](../../resources/templates/domain.json). Store approved local governance outside the public COBRA repo.
3. Use native persistent instructions or an approved startup mechanism for applicable effective governance. Verify access and revision in a new invocation. Enforce tool permissions and approval gates separately.
4. Provide authorized read/write access to a canonical external work record and scoped knowledge resources. If unavailable, document limitations.
5. Register selected skills and routines using supported discovery and scheduling. Do not automatically install everything.
6. Complete the [bootstrap receipt](../../resources/templates/bootstrap-receipt.md) and applicable [conformance scenarios](../../conventions/conformance.md). Record untested capabilities rather than claiming success.

If communication channels impose message limits, use a scoped pointer to the complete authorized request or numbered parts; wait for the complete handoff before acting. Verify actual limits. Distinguish platform constraints from local policy and observed behavior.

For existing workspaces use the migration section of [SETUP.md](../../SETUP.md). Do not overwrite existing governance or credentials.

For individual agents use the [agent creation checklist](../../resources/templates/agent-creation.md) and [agent acceptance receipt](../../resources/templates/agent-acceptance.md). Map approved manifests to native capabilities; do not infer permissions or persistent roles.

## Dialogue and delegation-first coordination

For organizational adoption, follow the [dialogue convention](../../conventions/dialogue.md) and designate one distinct Primary and Secondary per domain. Verify independent scheduling, durable state, meaningful completion/failure callbacks or an approved deterministic queue/timer and independent review. Do not infer these capabilities from the existence of multiple agents or chat messages. If unavailable, report partial adoption. Apply relevant [dialogue acceptance checks](../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
