"""Synthetic LOG-1 checks for one assignment with one corrective attempt.

Assume a resolved rule, trusted events, authorized cancellation and independently
verified facts. These checks authorize no actions and close no tasks or goals.
"""
import json
import unittest
from collections import namedtuple
from pathlib import Path


SOURCES = json.loads(Path(__file__).with_name("rules.json").read_text("utf-8"))["sources"]
SOURCE, RULE = next((s, r) for s in SOURCES for r in s["rules"] if r["id"] == "LOG-1")
REVISION = SOURCE["revision"]
TASK, ASSIGNMENT, OWNER = "task-9", "assignment-2", "worker"
Fact = namedtuple("Fact", "kind task assignment owner verifier verified")
Entry = namedtuple("Entry", "event_id state outcome")
LOG = Fact("activity_log_entry", TASK, ASSIGNMENT, OWNER, "reviewer", True)
PROOF = LOG._replace(kind="completion_evidence")


def advance(history, event_id, event, facts=(), revision=REVISION):
    """History is scoped to LOG-1 at REVISION for TASK, ASSIGNMENT and OWNER."""
    if any(entry.event_id == event_id for entry in history):
        return history
    if history and history[-1].state == "inactive":
        return history
    if not history and event != RULE["trigger"]:
        if event == RULE["due"]:
            return (Entry(event_id, "unfulfilled", "block_and_escalate"),)
        return history
    if revision != REVISION:
        state, outcome = (history[-1].state if history else "inactive"), "block_and_escalate"
    elif not history:
        state, outcome = "active", "await_review"
    elif event == "task.cancelled":
        state, outcome = "inactive", "cancelled"
    elif event != RULE["due"] or history[-1].outcome == "block_and_escalate":
        return history
    else:
        verified = {f.kind for f in facts if f.verified and f.verifier == "reviewer"
                    and f.verifier != f.owner
                    and (f.task, f.assignment, f.owner) == (TASK, ASSIGNMENT, OWNER)}
        if set(RULE["requires"]) <= verified:
            state, outcome = "fulfilled", "evidence_verified"
        elif not any(entry.outcome == "block_acceptance_and_correct" for entry in history):
            state, outcome = "unfulfilled", RULE["on_failure"] + "_and_correct"
        else:
            state, outcome = "unfulfilled", "block_and_escalate"
    return history + (Entry(event_id, state, outcome),)


class ObligationTests(unittest.TestCase):
    def setUp(self):
        self.active = advance((), "d1", "task.delegated")
        self.failed = advance(self.active, "r1", RULE["due"], (PROOF,))

    def test_only_delegation_activates_once(self):
        self.assertEqual(advance((), "x", "task.created"), ())
        self.assertEqual(self.active, (Entry("d1", "active", "await_review"),))
        for event_id in ("d1", "d2"):
            self.assertEqual(advance(self.active, event_id, RULE["trigger"]), self.active)

    def test_missing_activation_blocks_even_complete_evidence(self):
        result = advance((), "x", RULE["due"], (LOG, PROOF))
        self.assertEqual(result[-1].outcome, "block_and_escalate")

    def test_fulfillment_is_rechecked_before_acceptance(self):
        checked = advance(self.active, "r1", RULE["due"], (LOG, PROOF))
        stale = advance(checked, "r2", RULE["due"], (LOG, PROOF), revision="new")
        self.assertEqual(stale[-1].outcome, "block_and_escalate")
        withdrawn = advance(checked, "r2", RULE["due"], (PROOF,))
        self.assertEqual(withdrawn[-1].state, "unfulfilled")
        fixed = advance(withdrawn, "r3", RULE["due"], (LOG, PROOF))
        self.assertEqual(fixed[-1].state, "fulfilled")
        self.assertEqual(advance(fixed, "r4", RULE["due"])[-1].outcome, "block_and_escalate")

    def test_missing_log_blocks_until_independent_recheck(self):
        self.assertEqual(self.failed[-1], Entry("r1", "unfulfilled", "block_acceptance_and_correct"))
        self.assertEqual(advance(self.failed, "r1", RULE["due"]), self.failed)
        checked = advance(self.failed, "r2", RULE["due"], (LOG, PROOF))
        self.assertEqual(checked[-1], Entry("r2", "fulfilled", "evidence_verified"))
        self.assertEqual(checked[:-1], self.failed)

    def test_unrelated_or_unverified_evidence_cannot_satisfy(self):
        for invalid in (LOG._replace(task="other"), LOG._replace(assignment="other"),
                        LOG._replace(owner="other"), LOG._replace(verifier=OWNER),
                        LOG._replace(verified=False)):
            with self.subTest(invalid=invalid):
                self.assertEqual(advance(self.active, "r1", RULE["due"], (invalid, PROOF)), self.failed)
        self.assertEqual(advance(self.active, "r1", RULE["due"], (LOG,)), self.failed)

    def test_exhaustion_escalates_without_more_corrections(self):
        stopped = advance(self.failed, "r2", RULE["due"], (PROOF,))
        self.assertEqual(stopped[-1], Entry("r2", "unfulfilled", "block_and_escalate"))
        self.assertEqual(advance(stopped, "r3", RULE["due"]), stopped)

    def test_revision_change_blocks_even_complete_evidence(self):
        stale = advance(self.failed, "r2", RULE["due"], (LOG, PROOF), revision="changed")
        self.assertEqual(stale, self.failed + (Entry("r2", "unfulfilled", "block_and_escalate"),))
        self.assertEqual(advance(stale, "r3", RULE["due"], (LOG, PROOF)), stale)

    def test_cancellation_preserves_history_and_prevents_reactivation(self):
        cancelled = advance(self.failed, "c", "task.cancelled")
        self.assertEqual(cancelled, self.failed + (Entry("c", "inactive", "cancelled"),))
        self.assertEqual(advance(cancelled, "d2", RULE["trigger"]), cancelled)


if __name__ == "__main__":
    unittest.main()
