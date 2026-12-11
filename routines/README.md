# Recommended domain-agnostic routines

A routine is a recurring or event-triggered workflow. These recommendations describe operational outcomes, not vendor-specific prompts, cron expressions or fixed schedules. Adopt the routines that fit the workspace's scale, risks and workload. Combine them where efficient and assign an accountable owner; the owner need not perform every step.

| Routine collection | Recommended owner | Purpose |
| --- | --- | --- |
| [Domain work and coordination](domain-coordination.md) | Each Domain Primary and Secondary, including root | Follow through on work, handoffs, blockers and commitments |
| [Workspace health and improvement](workspace-management.md) | Workspace Manager | Governance compliance, logs, agent health, reliability and efficiency |
| [COBRA Feedback review](cobra-feedback.md) | Workspace Manager or combined Root Domain Primary | Optional local review of adoption friction and improvement opportunities; offered during bootstrap, off until approved |
| [Knowledge maintenance](knowledge-management.md) | Knowledge Manager or domain knowledge owner | Keep durable information discoverable, current and trustworthy |

Dialogue continuation is core coordination, not an optional periodic routine. See [dialogue](../conventions/dialogue.md). A watchdog can detect stalled work with deterministic checks; do not continuously invoke models to poll.

Frequency is local policy. Daily or weekly may be reasonable for active teams; smaller deployments may use less frequent or event-driven reviews. Use deterministic checks first, invoke models for judgment and report meaningful findings instead of repeating unchanged information.

Each adopted routine should declare its owner, trigger, authorized scope, sources, expected output, evidence, budget, failure handling and escalation route. Do not assume routine approval grants extra permission. A routine may create an organizational task for an actionable finding, not for every routine run.
