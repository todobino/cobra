"""Offline workspace loss drill with synthetic authorities, receipts and records.

The external stores are temporary siblings of the lost workspace. Serial version
checks model a single writer. Real stores need atomic ownership and version checks.
No service is called, action retried, evidence certified or task accepted here.
"""
import json
import unittest
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch


class Blocked(Exception):
    pass


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, data):
    path.write_text(json.dumps(data), encoding="utf-8")


def resolve(store, actor):
    """Resolve trusted external records for this actor on each attempt."""
    auth = read(store / "authority.json")
    grant = auth["grants"].get(actor)
    if not grant:
        raise Blocked("missing recovery authority")
    state = read(store / "work.json")
    if grant != [state["domain"], state["task"], state["dialogue"], state["assignee"]]:
        raise Blocked("wrong assignment")
    if state["status"] in {"Completed", "Cancelled"}:
        raise Blocked("closed work")
    if state["governance"] != auth["current"]:
        raise Blocked("refresh governance")
    approval = auth["approvals"].get(state["approval"])
    if approval != [actor, state["task"], state["effect"], state["digest"], auth["current"]]:
        raise Blocked("renew approval")
    if not state["artifact"] or Path(state["artifact"]).name != state["artifact"]:
        raise Blocked("invalid artifact reference")
    try:
        draft = (store / "knowledge" / state["artifact"]).read_bytes()
    except FileNotFoundError as exc:
        raise Blocked("missing artifact") from exc
    if sha256(draft).hexdigest() != state["digest"]:
        raise Blocked("artifact mismatch")
    if read(store / "receipts.json").get(state["effect"]) != state["digest"]:
        raise Blocked("reconcile existing effect")
    return state, draft


def recover(store, workspace, actor):
    state, draft = resolve(store, actor)
    (workspace / "draft.txt").write_bytes(draft)
    return state


def request_review(store, actor, expected_version, event_id):
    """Record the recovered upload and queue review in one durable transition."""
    state, _ = resolve(store, actor)
    if event_id in state["handled"]:
        return state
    if state["version"] != expected_version or state["status"] != "Doing":
        raise Blocked("stale writer")
    if state["pending_event"] != event_id or state["next_owner"] != state["assignee"]:
        raise Blocked("wrong event or owner")
    if state["remaining_steps"] <= 0:
        raise Blocked("budget exhausted")
    if read(store / "authority.json").get("review_access") != [state["task"], state["digest"]]:
        raise Blocked("reviewer lacks access")
    state["handled"].append(event_id)
    state["activity"].append(dict(actor=actor, task=state["task"], effect=state["effect"],
                                  result="verified prior upload", digest=state["digest"]))
    state.update(version=expected_version + 1, status="Review", next_owner="reviewer",
                 remaining_steps=state["remaining_steps"] - 1,
                 next_action="verify evidence", trigger="review.requested",
                 pending_event="review-" + event_id)
    pending = store / "pending.json"
    write(pending, state)
    pending.replace(store / "work.json")
    return state


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        sandbox = TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        root = Path(sandbox.name)
        self.store = root / "external"
        knowledge = self.store / "knowledge"
        knowledge.mkdir(parents=True)
        self.artifact = knowledge / "report-v3.txt"
        self.work = self.store / "work.json"
        self.auth = self.store / "authority.json"
        self.receipts = self.store / "receipts.json"
        self.actor = "replacement"
        with TemporaryDirectory(dir=root) as old:
            draft = Path(old) / "draft.txt"
            draft.write_bytes(b"Report at revision 3")
            self.artifact.write_bytes(draft.read_bytes())
            digest = sha256(draft.read_bytes()).hexdigest()
            write(self.work, dict(domain="studio", task="T9", goal="G1", dialogue="D2", version=7,
                  status="Doing", assignee="analyst", next_owner="analyst",
                  criteria="Reviewed report and verified upload record",
                  next_action="supply activity log", remaining_steps=3, retries_left=1,
                  handled=[], activity=[], pending_event="ready-7",
                  trigger="worker.ready", governance="r7", approval="P2", effect="upload-13",
                  obligation={"id": "LOG-1", "state": "active", "owner": "analyst"},
                  artifact=self.artifact.name, digest=digest))
            write(self.auth, {"current": "r7", "review_access": ["T9", digest],
                              "grants": {"replacement": ["studio", "T9", "D2", "analyst"]},
                              "approvals": {"P2": ["replacement", "T9", "upload-13", digest, "r7"]}})
            write(self.receipts, {"upload-13": digest})
            draft.write_bytes(b"Uncheckpointed local edits")
        self.assertFalse(Path(old).exists())
        self.fresh = root / "replacement"
        self.fresh.mkdir()

    def resume(self):
        return recover(self.store, self.fresh, self.actor)

    def continue_from(self, checkpoint):
        return request_review(self.store, self.actor, checkpoint["version"],
                              checkpoint["pending_event"])

    def test_clean_replacement_recovers_only_durable_work(self):
        saved = read(self.work)
        restored = self.resume()
        self.assertEqual(restored, saved)
        self.assertEqual((self.fresh / "draft.txt").read_bytes(), b"Report at revision 3")
        self.assertEqual(read(self.work), saved)
        self.assertEqual(restored["obligation"]["state"], "active")

    def test_missing_or_mismatched_artifact_blocks_recovery(self):
        self.artifact.unlink()
        with self.assertRaisesRegex(Blocked, "missing artifact"):
            self.resume()
        self.artifact.write_bytes(b"Wrong revision")
        with self.assertRaisesRegex(Blocked, "artifact mismatch"):
            self.resume()
        self.assertFalse(list(self.fresh.iterdir()))

    def test_grant_is_required_even_with_approval(self):
        write(self.auth, dict(read(self.auth), grants={"replacement": ["studio", "T9", "D2", "other"]}))
        with self.assertRaisesRegex(Blocked, "wrong assignment"):
            self.resume()
        write(self.auth, dict(read(self.auth), grants={}))
        with self.assertRaisesRegex(Blocked, "missing recovery authority"):
            self.resume()

    def test_changed_governance_and_stale_approval_block(self):
        auth = read(self.auth)
        write(self.auth, dict(auth, current="r8"))
        with self.assertRaisesRegex(Blocked, "refresh governance"):
            self.resume()
        write(self.work, dict(read(self.work), governance="r8"))
        with self.assertRaisesRegex(Blocked, "renew approval"):
            self.resume()

    def test_unknown_effect_requires_matching_receipt_without_replay(self):
        receipts = read(self.receipts)
        write(self.receipts, {"other-upload": receipts["upload-13"]})
        with self.assertRaisesRegex(Blocked, "reconcile existing effect"):
            self.resume()
        self.assertEqual(read(self.receipts), {"other-upload": receipts["upload-13"]})
        write(self.receipts, {"upload-13": "another-digest"})
        with self.assertRaisesRegex(Blocked, "reconcile existing effect"):
            self.resume()
        write(self.receipts, receipts)
        self.assertEqual(self.resume()["effect"], "upload-13")
        self.assertEqual(read(self.receipts), receipts)

    def test_missing_reviewer_access_prevents_handoff(self):
        before = self.resume()
        write(self.auth, dict(read(self.auth), review_access=None))
        with self.assertRaisesRegex(Blocked, "reviewer lacks access"):
            self.continue_from(before)
        self.assertEqual(read(self.work), before)

    def test_changed_version_rejects_stale_writer(self):
        version = self.resume()["version"]
        write(self.work, dict(read(self.work), version=version + 1))
        with self.assertRaisesRegex(Blocked, "stale writer"):
            request_review(self.store, self.actor, version, "ready-7")

    def test_duplicate_delivery_after_restart_keeps_one_log_and_one_review(self):
        checkpoint = self.resume()
        reviewed = self.continue_from(checkpoint)
        self.assertEqual(reviewed["next_owner"], "reviewer")
        self.assertEqual(reviewed["activity"][0]["effect"], "upload-13")
        self.assertEqual(reviewed["remaining_steps"], 2)
        self.assertEqual(reviewed["retries_left"], 1)
        self.assertEqual(reviewed["pending_event"], "review-ready-7")
        self.assertEqual(self.continue_from(checkpoint), reviewed)
        self.assertEqual(read(self.work), reviewed)
        self.assertEqual(len(reviewed["activity"]), 1)
        with self.assertRaisesRegex(Blocked, "missing recovery authority"):
            recover(self.store, self.fresh, "original-worker")

    def test_exhausted_budget_and_closed_work_do_not_restart(self):
        work = read(self.work)
        write(self.work, dict(work, remaining_steps=0, retries_left=0))
        with self.assertRaisesRegex(Blocked, "budget exhausted"):
            self.continue_from(self.resume())
        self.assertEqual(read(self.work)["retries_left"], 0)
        for status in ("Completed", "Cancelled"):
            write(self.work, dict(work, status=status))
            with self.assertRaisesRegex(Blocked, "closed work"):
                self.resume()

    def test_checkpoint_failure_keeps_review_unpublished(self):
        before = self.resume()
        with patch.object(Path, "replace", side_effect=OSError("offline")):
            with self.assertRaises(OSError):
                self.continue_from(before)
        self.assertEqual(read(self.work), before)
        reviewed = self.continue_from(before)
        self.assertEqual(read(self.work), reviewed)
        self.assertEqual(reviewed["status"], "Review")
        self.assertEqual(reviewed["obligation"], before["obligation"])


if __name__ == "__main__":
    unittest.main()
