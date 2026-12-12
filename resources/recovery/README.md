# Recover an interrupted assignment

An analyst uploads a draft. The host fails before the analyst can record the upload. Can a replacement recover the report, supply the missing log entry and request review without uploading it twice?

Run the [offline drill](test_recovery.py) from the repository root with Python 3.10 or later. It uses the standard library and temporary synthetic files only.

```sh
python -B -m unittest discover -s resources/recovery -v
```

## What happens

1. The test stores operational state for task T9, goal G1 and dialogue D2 alongside a separate copy of report revision 3, an authority record and an upload receipt.
2. The original temporary working directory disappears, including an unsaved edit. A clean directory replaces it. Only the last durable report is available.
3. The replacement checks the assignment, current authority, approval and artifact digest. It reconciles operation `upload-13` with the independent receipt. Missing or mismatched evidence stops progress.
4. The replacement records the verified upload in the activity history and queues review in one saved transition. The reviewer must still verify the evidence for LOG-1. The task and goal remain open.

## How to interpret the results

| [Recovery check](../templates/recovery-receipt.md) | What the example exercises |
| --- | --- |
| WR-01 | Clean start with a scoped grant. Missing or wrong authority stops recovery. |
| WR-02 | Recover the exact work record and saved bytes. Reject an absent or altered draft. |
| WR-03 | Reject changed governance and stale approval. Missing reviewer access or a failed checkpoint leaves the prior record intact. |
| WR-04 | Match an existing upload by operation ID and content digest. Hold an unknown result. |
| WR-05 | Reject stale versions and the old worker. Deduplicate a repeated event, preserve budgets and keep closed work closed. |
| WR-06 | Read back the durable next step and verify a single activity entry with a pending review. |

The fixture simulates the external stores with files outside the disposable directory. The authority and receipt inputs are synthetic. Updates run serially. A real deployment must demonstrate independent access, durable storage, concurrent ownership controls and event delivery using its actual integrations. The test grants no credentials and verifies no live deployment.

See [workspace recoverability](../../conventions/recoverability.md) and the [PostgreSQL and GitHub pattern](../../implementations/harnesses/grokbot/storage.md).
