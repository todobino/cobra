# Workspace recoverability

If the computer running a domain disappears mid-task, can an authorized replacement find the work, verify what already happened and take the next safe step?

For **full organizational conformance**, each domain MUST be able to resume all active work from durable records after loss of its execution environment. The replacement must be able to start without the old device, private agent memory, conversation, cached credentials or local scheduler. No item needed for continuity may exist solely in [working storage](architecture.md#three-storage-layers). This applies to the root and child domains, including delegated work in other harnesses.

Personal and standalone execution workspaces SHOULD use the same practices and disclose limitations. An attached executor MUST follow the assigning domain's checkpoint requirements and return durable evidence within its authorized scope. See [implementation profiles](../implementations/profiles.md).

## What must survive

Keep a trusted way to locate the workspace records and regain scoped access independently of the lost environment. Identify who can authorize a replacement. Record the following once in the appropriate authoritative stores and link by stable ID.

| Record | What the replacement needs |
| --- | --- |
| Domain | Workspace and domain IDs, ancestry, current approved governance sources, role assignments, access procedure and escalation route |
| Work | Original goal, Definition of Done, canonical task and assignment IDs, scope, owner, state, decisions, progress, blockers and next action |
| Dialogue | Coordinator, parent and child links, reviewer, waiting condition or trigger, pending events, checkpoint time, remaining budget and retries |
| Evidence | Durable artifact references with verifiable revisions, approval references, open obligations, verification results and unresolved external actions |

Preserve attribution, timestamps and revisions. Keep private records within their approved access and retention boundaries. Store references to credential provisioning procedures without secret values. An authorized replacement may need a human to restore access. Losing a machine never expands authority.

## Durable checkpoints

A durable checkpoint records enough verified progress for another participant to continue safely. Existing work history, dialogue events and versioned artifacts can satisfy this requirement together. A scheduled dialogue check is a time to inspect progress. A durable checkpoint is the saved state itself.

For organizational work the following checkpoints are required. One write can cover coincident events.

| When | What to preserve |
| --- | --- |
| Delegation or handoff | Save the assignment, constraints, next owner and return trigger before releasing work. Confirm receipt and prevent competing owners. |
| Material decision or significant progress | Record the decision or verified result, partial outputs worth retaining and the next step while work is still Doing. Set a maximum interval or milestone for long jobs based on tolerable rework. |
| Action with an external side effect | Before sending, publishing or otherwise changing external state, save intent, a stable operation ID, target, payload reference and any required approval reference. Record the outcome, receipt or uncertainty immediately afterward. |
| Block, suspension or exit from Doing | Save partial work, reason, owner and resumption condition before a planned transition. Record an unexpected interruption at recovery. |
| Submission for Review | Verify that the reviewer can retrieve the exact deliverables and required evidence from durable storage. |
| Acceptance or cancellation | Record the authorized decision, actor, evidence or reason and stop pending reactivation. Verify goal acceptance separately. |

Read-only retrieval needs no separate intent checkpoint. An atomic record update can serve as its own checkpoint and receipt.

Publish changed artifacts first to a versioned location that a stale worker cannot overwrite. Verify their durable location and revision, then update the canonical record with those references and the expected prior record revision. An equivalent atomic transition is valid. A local commit, pending upload or successful tool invocation alone cannot establish durability. If publication, verification or a concurrent update fails, keep the last verified checkpoint, surface the blocker and reconcile before advancing. Never report an unverified handoff or Review transition as successful.

## Resuming after loss

1. **Restore authorized access.** Establish the replacement's identity. Resolve current [governance](governance.md) and permissions from trusted sources. A pinned historical artifact establishes what was produced. Its old approval or instructions cannot authorize a new action.
2. **Reconstruct the assignment.** Read current operational state and only the linked knowledge needed for this step. Verify identity, revision and access for each required reference. Reconcile missing or conflicting facts with an authorized owner. Preserve open [obligations](structured-governance.md#obligation-lifecycle) and earlier failures.
3. **Prevent duplicate work.** Establish one active owner using a checked revision, lease or equivalent mechanism. Prevent a returning worker from acting on its stale assignment. Match pending operations against trusted receipts by operation ID and payload. If an effect is uncertain, hold that action and escalate until reconciled. Never infer failure from silence.
4. **Restore continuation.** Reconcile pending events, timers, deadlines, attempts and remaining budgets. Restore only approved triggers, deduplicate deliveries and keep closed work closed. Resume the next authorized action, wait for its event or report the specific blocker and owner. Record the recovery and its evidence.

Recovery resumes at the last verified checkpoint. An interrupted draft may require rework. Disclose that gap. Recovery does not guarantee that every keystroke survives.

## Demonstrating recoverability

Use a safe, isolated [workspace recovery drill](../resources/templates/recovery-receipt.md) for the declared scope. Demonstrate successful continuation as well as safe stops. Repeat after material changes affecting recovery. An inaccessible required record or untested recovery path leaves the affected organizational claim open.

See the [offline drill](../resources/recovery/README.md) and [PostgreSQL and GitHub example](../implementations/harnesses/grokbot/storage.md).
