# Two governance decisions

These synthetic examples illustrate [structured governance v1](../../conventions/structured-governance.md). They use one workspace with a root domain and a Studio child. All identities, orders, evidence and approvals are fictional.

## Can the reviewer accept this report?

The Studio Secondary delegates a report to `worker`. The worker submits the report, but the reviewer cannot find an activity record. The root charter has this rule in ordinary Markdown.

> **LOG-1** applies to the root and its descendants. On delegation, the assignee must record the work and supply completion evidence before requesting task acceptance. Block acceptance if either is missing.

The same clause appears under `root-charter` revision `r7` in [rules.json](rules.json).

```json
{
  "id": "LOG-1", "type": "obligation", "scope": "subtree",
  "trigger": "task.delegated", "owner": "assignee", "action": "work.record",
  "due": "task.acceptance_requested",
  "requires": ["activity_log_entry", "completion_evidence"],
  "on_failure": "block_acceptance"
}
```

| Event for task-9 and assignment-2 | Evidence | Result |
| --- | --- | --- |
| Secondary delegates | Assignment recorded | Create one active duty for the worker. A duplicate event changes nothing. |
| Worker requests acceptance | Report only | Block acceptance. Ask the worker for the missing activity record. |
| Worker returns evidence | Report and verified tracker history for this assignment | Mark the duty fulfilled. Retain the earlier failure and continue independent review. |
| Alternative outcome after one correction | Entry belongs to another task | Escalate to the coordinator. The task stays open. |

Here, a suitable tracker entry satisfies the logging rule. No second copy is needed. The worker should never repeat a purchase or other external effect just to create a receipt. Required human acceptance still applies, and the goal has its own Definition of Done.

## Can the worker submit a $75 order?

A trusted registry independently identifies `worker` as a buyer using `buyer-account`. The owner has authorized a supplies procedure up to $200 through `supplies-grant`. The procedure requires every applicable approval. These are example limits only.

| Source and revision | Markdown clause |
| --- | --- |
| Root charter r7 | **BUY-1** allows buyers to submit supplies orders up to $200 under the grant throughout the tree. |
| Root charter r7 | **BUY-2** requires owner approval above $100 throughout the tree. |
| Studio charter r2 | **BUY-3** requires owner approval above $50 in Studio only. |
| Root charter r7 | **SEC-1** forbids disclosure of credentials throughout the tree. |
| Root policy p3 | **LANG-1** sets Python as the default language and allows an authorized descendant to change it. |
| Studio policy p1 | **LANG-2** replaces LANG-1 with TypeScript in Studio only under the maintainer's delegated authority. |

The [translation](rules.json) records US dollars in cents. With no individual approval yet, the expected purchase decisions are as follows.

| Domain | Amount | Expected decision | Explanation |
| --- | ---: | --- | --- |
| Root | $75.00 | `allow` | Within the independent grant and below BUY-2 |
| Studio | $50.00 | `allow` | BUY-3 applies strictly above $50 |
| Studio | $50.01 or $75.00 | `require_approval` | BUY-3 applies |
| Studio | $100.01 to $200.00 | `require_approval` | Both BUY-2 and BUY-3 apply |
| Studio | $200.01 | `deny` | Exceeds the grant even with owner approval |

For $75 in Studio the response names BUY-3 as outstanding and retains BUY-1, BUY-2 and BUY-3 in the source map. A fresh check can accept the owner's approval for that exact order. Change the payload and the approval no longer matches. If root revision r8 lowers its threshold to $60, the old translation must stop. After review of r8, both gates apply to the same order.

The language preference illustrates the only kind of override here. The Studio maintainer can replace LANG-1 within scope. That delegation gives no power to change BUY-2 or SEC-1.

## Run the examples locally

The optional examples use Python 3.10+ with the `jsonschema` package (tested with Python 3.12 and jsonschema 4.26.0). Run these commands from the repository root in an environment with that dependency available.

```sh
python -B resources/governance/example.py
python -B -m unittest discover -s resources/governance -v
```

The first command prints the $75 Studio decision. The second runs the [rule checks](test_governance.py) and [obligation checks](test_obligations.py). Both run offline without a model, credentials or a connected workspace.

- [rules.schema.json](rules.schema.json) checks structure and allowed fields. An authorized reviewer still checks meaning and coverage against the original clauses.
- [example.py](example.py) models only this two-domain registry and purchase procedure. A pinned digest stands in for the reviewed translation. Identity, time validity, grants and approvals are simulated inputs. A digest by itself proves no authority.
- [test_obligations.py](test_obligations.py) starts with a resolved rule, trusted events and synthetic evidence. It models one assignment in memory with a one-correction budget. A live harness must supply durable records, verification, scheduling and controls at the point of effect.

These examples exercise decisions. They issue no credentials, activate no automation and make no purchases. A harness needs separate [enforcement evidence](../../implementations/implementation-requirements.md) for any runtime claim.
