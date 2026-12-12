# Structured governance v1

A Primary delegates a task. The worker sends back the deliverable but forgets a required log entry. How does the reviewer know what is missing, who owes it and when to ask again?

COBRA lets a workspace express that requirement as a rule, create an obligation for this assignment and check the evidence before acceptance. A harness can perform that check without another model call. See the [worked example and offline checks](../resources/governance/README.md).

## Adoption and authority

This is an **optional** representation of [governance](governance.md). The requirements below apply to implementations claiming support for v1 in a declared scope. Existing workspaces can continue using Markdown. No new permanent prompt, policy engine or hosted service is required.

Keep three questions separate, following the [Moise comparison](../references/comparison.md).

| Question | COBRA records | Example |
| --- | --- | --- |
| Who is responsible? (structural) | Domain ancestry, agents, roles and principals | The Studio Secondary assigns a worker. |
| What outcome is due? (functional) | Goal, task, assignment, dialogue and Definition of Done | Deliver a reviewed report for task-9. |
| Which rules apply? (normative) | Approved charter, policies, grants and open obligations | The assignee owes evidence before acceptance. |

The approved local charter and policies remain authoritative. A human or tool MAY draft a translation. Before activation an authorized reviewer MUST compare each rule to its source and record approval of the exact translation, source revisions, covered actions and any clauses left to another control. Bind that record to an immutable artifact revision or digest. Keep it independently of untrusted requests. A rule cannot attest to its own approval. Any material mismatch, omission or unhandled clause MUST stop the affected action until resolved. Never use a model's interpretation to expand its authority.

## Rule format

Validate a JSON document against [rules.schema.json](../resources/governance/rules.schema.json) using JSON Schema Draft 2020-12. Version `1.0` contains approved source references and rules for a declared scope. Every source identifies its domain, kind (charter or policy), revision and authorizing authority. Each rule ID MUST refer to a stable clause in that source. Source IDs and rule IDs MUST each be unique within a workspace. Retain IDs across edits and never reuse retired IDs for different purposes.

Scope is relative to the source domain. `local` includes only that domain, `descendants` only its strict descendants and `subtree` both. Use exact case-sensitive identifiers from a versioned local vocabulary for actions, targets, evidence, roles and events. Bind that vocabulary to the approved translation. No wildcard, arbitrary code or expression evaluation is implied.

| Type | Meaning in the applicable scope |
| --- | --- |
| `permission` | A named role may use an action on an exact target only within a verified `grant`. An optional `ceiling` is inclusive. |
| `prohibition` | Forbid an action for every actor and target. An approval cannot remove it. |
| `obligation` | At `trigger` the assignment's assignee owes an `action`. Check every evidence kind in `requires` by the `due` event. Missing evidence blocks acceptance. |
| `approval_requirement` | Require approval from an empowered human in the specified `approver` role. If `above` is present, the gate applies strictly above that amount. Otherwise it always applies. |
| `default` | A policy supplies a non-authorizing key and value. Only an explicitly overridable default may be replaced. A replacement names the inherited ID in `overrides`. |

Money uses nonnegative integer minor units with an explicit currency. The adapter MUST establish the currency, unit, full transaction amount and comparison basis from trusted data. Block unknown or mixed units, rounding and unsupported conditions. Do not invent conversion rates or split an action to evade a limit.

## Resolution

Resolve before relevant invocations, on delegation and dialogue resume, and again immediately before a protected operation or acceptance transition.

1. **Establish the context.** Use the trusted workspace registry to validate one root, one parent per non-root, no cycles and a complete path to the active domain. Verify the agent, acting role, principal, target, payload and assignment. Check higher-level restrictions and retain any constraints from the assigning domain.
2. **Check the sources.** Compare the path with the trusted inventory of exactly one charter per domain and all applicable policies. Verify authority, approval, completeness, revisions and translation integrity. Reject duplicate JSON keys, invalid schema, duplicate IDs, unknown versions or unsupported semantics. Each translated source must have at least one rule. Account for sources outside the translated scope in the separate review record.
3. **Collect applicable rules.** Walk from root to active domain and apply scope. Preserve a source map of rule ID, source ID, revision, domain, scope and authority, including overridden defaults. File and array order MUST NOT determine precedence. Changes to the approved artifact still require validation.
4. **Resolve conflicts.** Charters outrank policies. Reject attempts to weaken a binding rule or exceed delegated authority. A prohibition defeats a permission. If an obligation requires a forbidden action, or two duties cannot both be met, block and escalate the conflict. Never silently erase a duty. Independent obligations accumulate.
5. **Resolve defaults.** For each key, start at the least specific applicable policy. A replacement MUST identify the current default for that key in a strict ancestor, have explicit delegated authority and respect `overridable`. Reject missing, circular, cross-key or binding targets. Escalate competing values at equal depth. Unambiguous duplicates may be consolidated with provenance.
6. **Decide the action.** Require a matching permission for each privileged action evaluated through v1. Check the live chain of delegation down to the acting identity and service principal. Intersect all applicable bounds, including assignment, native controls and grants. Accumulate every triggered approval requirement. Validate approver authority, decision, scope, payload, validity window and revocation against current sources. One approval can satisfy multiple gates only if it explicitly covers them all. A refusal stops the action.
7. **Check outstanding duties.** Evaluate linked obligations at their checkpoints and before acceptance. Return the effective rules, decision, reasons and evidence references. Never mark a task or goal complete solely from a policy decision.

Invalidate prior decisions on relevant changes to ancestry, source or vocabulary revisions, authority, role, principal, assignment, payload, evidence or approvals. Re-resolve before resuming. Preserve open duties across restarts and policy changes. Require an authorized reconciliation of changed duties with the original evidence and history. A missing or stale decision MUST NOT fall back to an earlier allow.

## Obligation lifecycle

A rule is reusable. An obligation is one instance of it. At a trusted trigger, durably record the rule ID and revision, domain, work and assignment IDs, triggering occurrence, accountable assignee, reviewer, deadline or checkpoint, evidence requirements and dialogue reference where applicable. Deduplicate repeated delivery of the same occurrence. A new assignment has its own identity. Reassignment or a child dialogue MUST NOT silently discharge the parent obligation.

| State | Transition and consequence |
| --- | --- |
| `active` | Created once on the matching event. Monitor the due event and dialogue checkpoint. A missing activation record where one was required blocks acceptance. |
| `fulfilled` | An independent reviewer or trusted verifier confirms all evidence for this assignment. Preserve the evidence references, reviewer and time. Recheck validity at acceptance. |
| `unfulfilled` | The checkpoint arrives with missing or invalid evidence. Block acceptance, record the gap and return one bounded corrective assignment to the responsible participant if authorized. |
| `inactive` | Authorized cancellation or supersession ends applicability with a recorded reason and authority. Preserve history and reconcile remaining duties. Cancellation never counts as fulfillment. |

A failed check returns the [dialogue](dialogue.md) to Ready for correction or Blocked for escalation. On fresh evidence re-evaluate the same duty, retaining earlier failures even after fulfillment. Deduplicate events and corrections. If time or retry budget runs out, no owner is available or the rules conflict, stop and escalate. Do not retry external effects to reconstruct a log. A missing event must be detected by the normal dialogue checkpoint. Avoid polling with a model.

The executor's assertion alone cannot satisfy a duty. Verify trustworthy references match the work, assignment, responsible party and required outcome. Passing the evidence check leaves independent review, [task acceptance and goal verification](work.md) in place.

## Enforcement interface

The interface describes information exchanged between a harness and a resolver. Implementations MAY use local functions, native controls or a policy service.

- **Request** identifies the exact operation or lifecycle event, verified actor, target and material payload revision. An approval binds to that operation or an explicitly authorized class. Use a fresh request ID for each check and bind it to the operation, current time, source snapshot, relevant grants, approvals and obligation evidence. Keep secrets outside the request.
- **Response** binds the request and current snapshot to a decision, reasons, applicable rule source map, outstanding approval and obligation IDs, missing evidence and any next owner. Return only authorized information. Record an attributable decision and the actual execution result separately.

| Decision | Required behavior |
| --- | --- |
| `escalate` | Stop for invalid governance, contradictory duties, stale authority, unsupported checks or an exhausted correction budget. Identify the responsible authority. |
| `deny` | Stop for a prohibition, refusal, exceeded bound or absent permission. |
| `require_approval` | Hold the exact action for outstanding human approvals. Re-evaluate after the decision. |
| `block_acceptance` | Keep work open and return the evidence gap for bounded correction. |
| `allow` | Only this evaluated operation may proceed to remaining controls while its verified inputs are current. |

Apply the first applicable decision in table order and preserve all known blockers. The harness MUST check the decision at the point of effect, prevent replay and stop on a missing, malformed, stale or unavailable response. A change between decision and effect requires re-evaluation. Approval and verification do not themselves perform the operation.

Report each control as **instruction-only**, **machine-readable** or **runtime-enforced** with the evidence supporting that claim. Disclose human gates, unsupported paths and untested behavior separately. Schema validation demonstrates shape. A runtime enforcement claim requires observing the real control prevent the effect on all claimed paths. See [implementation evidence](../implementations/implementation-requirements.md) and [migration](../MIGRATION.md).
