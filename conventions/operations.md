# Operations, safety and quality

## Authority and approvals

Use least privilege. Identify the acting agent, domain, service principal, target and permitted operation. Domain Primaries, Secondaries, task requests, skills, connector availability and plugin installation do not independently grant permissions. Approval gates MUST be explicit and enforced for actions outside delegated authority. External communications, financial commitments, permission and credential changes, publication, destructive operations and production changes SHOULD default to explicit human approval unless a governing authority has defined a bounded authorized procedure.

An approval records approver, action or bounded scope, target, applicable constraints, validity and decision. Material payload changes or expired/revoked approval require renewed authorization. Never route around a refusal. Scheduled workflows may operate under explicitly preapproved bounds; a schedule does not grant permission. Use narrowly scoped accounts and credentials, never store secrets in prompts, logs or repositories.

For organizational work, follow [durable checkpoints](recoverability.md#durable-checkpoints) around actions with external side effects. If a worker stops between sending a request and recording the outcome, reconcile the original operation with the provider before any retry. An absent local receipt cannot establish that the action failed.

## Verification and activity logs

Distinguish planned, attempted, executed, verified and accepted work. Do not claim an external action succeeded without reliable evidence of the result. Verify material mutable facts using appropriate sources and label assumptions, stale information and uncertainty; do not require an external tool for every reasoning or general-knowledge statement. Preserve evidence references (artifact, task, commit, receipt or execution result) in the relevant record. High-risk outputs SHOULD receive independent review where practical.

Keep attributable records of material actions, approvals, failures, handoffs and changes. Operational activity logs may record job/run IDs, timestamps, agent identities, domain, outcome and a related task ID where one exists. They are distinct from the organizational work record: do not create a task for every logged job or model call. Avoid logging raw prompts, credentials and unnecessary personal data. Record model or tool usage and cost at a level appropriate to the deployment, subject to privacy and platform capabilities. Use timestamps with timezone or offset. Preserve audit event history with append-only or tamper-evident records where appropriate; handle retention and authorized corrections explicitly. Validate chronological ordering and placement against the chosen log format. For shared mutable storage, avoid destructive resets or overwrites and protect concurrent work with isolated edits, optimistic concurrency or equivalent controls; verify changes and actor attribution before publication.

## Routines and efficiency

A routine is an authorized recurring or event-driven workflow with an owner, purpose, trigger, inputs, permitted outputs, failure handling and observable run status. It does not imply a particular scheduler, agent invocation or schedule. Use deterministic steps for filtering, deduplication, computation and scheduling when possible. Invoke a model only when needed. Avoid redundant polling and duplicate workers. Apply execution budgets, bounded retries, idempotency and explicit escalation for persistent failures.

Workspaces SHOULD adopt useful [recommended routines](../routines/README.md) to review work, unblock agents, audit governance and operational health, maintain knowledge and improve efficiency. Choose frequency and owners according to workload, risk and resources. Record findings and follow-up tasks only where actionable. Routines may propose improvements, but MUST NOT self-amend governance or expand authority.

## Dialogue execution

Implement [dialogue](dialogue.md) using durable state, meaningful event-driven continuation, bounded retries, duplicate suppression and independent review. Keep the Primary independently schedulable; idle waiting is not inference. Use deterministic procedural checks where possible and stop on budget exhaustion, unresolved authority or acceptance. The feedback collector remains separately consented and zero-token.

## Change propagation

A standards or workflow change is not deployed merely because a file was edited. Review changes, update canonical sources, dependent skills, live instructions, runtime controls, affected routines and documentation. Validate compatibility, migrate records where necessary, notify affected owners and confirm deployment state. Use evidence for each applicable step. Preserve audit history; no release numbering system or archive directory is mandated.

Periodically audit access, governance drift, abandoned work, failed routines, duplication and resource cost. Frequency, reviewer roles and reporting channels belong in local policy or implementation guidance.
