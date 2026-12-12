"""Deterministic examples for the optional v1 convention, using synthetic facts."""
import unittest
from copy import deepcopy
from dataclasses import replace

from example import (APPROVED, BUNDLE, INVENTORY, SCHEMA, VALIDATOR, Approval, Request,
                     decide, digest, effective, unique_keys)


def rule(bundle, rule_id):
    return next(r for s in bundle["sources"] for r in s["rules"] if r["id"] == rule_id)


class GovernanceTests(unittest.TestCase):
    def setUp(self):
        self.bundle = deepcopy(BUNDLE)
        self.request = Request()
        self.approval = Approval(self.request, frozenset({"BUY-3"}))

    def simulate_review(self, **kwargs):
        # Isolate semantic checks by simulating a separately reviewed test variant.
        return decide(self.request, bundle=self.bundle, approved=digest(self.bundle), **kwargs)

    def test_schema_and_reviewed_translation(self):
        VALIDATOR.check_schema(SCHEMA)
        VALIDATOR.validate(BUNDLE)
        self.assertEqual(digest(BUNDLE), APPROVED)
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            unique_keys([("scope", "local"), ("scope", "subtree")])

    def test_invalid_schema_variants(self):
        for name, changes in [
            ("BUY-1", {"grant": ""}), ("BUY-2", {"above": {"minor": -1, "currency": "USD"}}),
            ("BUY-3", {"type": "permit"}), ("SEC-1", {"overridable": True}),
            ("SEC-1", {"scope": "everyone"}), ("LOG-1", {"requires": []}),
            ("LOG-1", {"on_failure": "ignore"}), ("LANG-2", {"action": "purchase.submit"})
        ]:
            with self.subTest(name=name, changes=changes):
                bad = deepcopy(BUNDLE)
                rule(bad, name).update(changes)
                self.assertFalse(VALIDATOR.is_valid(bad))
        self.assertFalse(VALIDATOR.is_valid({**BUNDLE, "version": "2.0"}))

    def test_empty_charter_cannot_drop_gate(self):
        self.bundle["sources"][2]["rules"] = []
        result = self.simulate_review()
        self.assertEqual(result["decision"], "escalate")
        self.assertEqual(result["reason"], "invalid schema")

    def test_duplicate_id_or_missing_charter(self):
        rule(self.bundle, "BUY-3")["id"] = "BUY-2"
        self.assertEqual(self.simulate_review()["reason"], "duplicate rule ID")
        self.bundle = deepcopy(BUNDLE)
        self.bundle["sources"][2]["kind"] = "policy"
        self.assertEqual(self.simulate_review()["reason"], "missing or duplicate charter")

    def test_bad_ancestry(self):
        for parent in ("studio", "unknown", None):
            with self.subTest(parent=parent):
                result = decide(self.request, parents={"root": None, "studio": parent})
                self.assertEqual(result["decision"], "escalate")

    def test_override_and_provenance(self):
        self.assertEqual(effective(BUNDLE, "root")[2]["language"], "Python")
        _, sources, defaults = effective(BUNDLE, "studio")
        self.assertEqual(defaults["language"], "TypeScript")
        self.assertEqual(sources["LANG-1"]["revision"], "p3")
        self.assertEqual(sources["LANG-2"]["revision"], "p1")
        self.assertEqual(decide(self.request, overrides=set())["decision"], "escalate")
        rule(self.bundle, "LANG-1")["overridable"] = False
        self.assertEqual(self.simulate_review()["reason"], "unauthorized override")

    def test_ambiguous_or_binding_override(self):
        policy = self.bundle["sources"][-1]["rules"]
        policy.append(dict(policy[0], id="LANG-3", value="Rust"))
        self.assertEqual(self.simulate_review()["reason"], "ambiguous default")
        policy.pop()
        policy[0]["overrides"] = "BUY-2"
        self.assertEqual(self.simulate_review()["reason"], "unauthorized override")

    def test_reordering_does_not_change_meaning(self):
        self.bundle["sources"].reverse()
        for source in self.bundle["sources"]:
            source["rules"].reverse()
        self.assertEqual(effective(BUNDLE, "studio"),
                         effective(self.bundle, "studio", approved=digest(self.bundle)))

    def test_child_thresholds_and_grant_ceiling(self):
        for minor, gates in [(5000, []), (5001, ["BUY-3"]), (7500, ["BUY-3"]),
                             (10000, ["BUY-3"]), (10001, ["BUY-2", "BUY-3"]),
                             (20000, ["BUY-2", "BUY-3"])]:
            with self.subTest(minor=minor):
                result = decide(replace(self.request, minor=minor))
                self.assertEqual(result["approvals"], gates)
                self.assertEqual(result["decision"], "require_approval" if gates else "allow")
        self.assertEqual(decide(replace(self.request, domain="root"))["decision"], "allow")
        self.assertEqual(decide(replace(self.request, minor=20001))["decision"], "deny")

    def test_child_cannot_relax_ancestor_or_extend_verified_grant(self):
        rule(self.bundle, "BUY-3")["above"]["minor"] = 50000
        rule(self.bundle, "BUY-1")["ceiling"]["minor"] = 50000
        self.request = replace(self.request, minor=15000)
        self.assertEqual(self.simulate_review()["approvals"], ["BUY-2"])
        self.request = replace(self.request, minor=21000)
        self.assertEqual(self.simulate_review()["decision"], "deny")

    def test_contradictory_duty_and_prohibition(self):
        ban = dict(rule(self.bundle, "SEC-1"), id="BAN-2", scope="local")
        self.bundle["sources"][2]["rules"].append(ban)
        ban["action"] = "work.record"
        self.assertEqual(self.simulate_review()["reason"], "conflicting duty")
        ban["action"] = "purchase.submit"
        self.assertEqual(self.simulate_review(approval=self.approval)["decision"], "deny")

    def test_unknown_units_and_undelegated_requests(self):
        for request in (replace(self.request, currency="EUR"), replace(self.request, minor=-1),
                        replace(self.request, minor=True), replace(self.request, minor=50.1)):
            self.assertEqual(decide(request)["decision"], "escalate")
        for field in ("actor", "role", "principal", "target", "action"):
            request = replace(self.request, **{field: "other"})
            self.assertEqual(decide(request, approval=replace(self.approval, request=request))
                             ["decision"], "deny")
        self.assertEqual(decide(self.request, grant_current=False)["decision"], "escalate")

    def test_explicit_and_partial_approval(self):
        checked = decide(self.request, request_id="check-2", approval=self.approval)
        self.assertEqual(checked["decision"], "allow")
        self.assertEqual(checked["request_id"], "check-2")
        self.assertEqual(checked["operation_id"], self.request.operation_id)
        refused = replace(self.approval, refused=True)
        self.assertEqual(decide(self.request, approval=refused)["decision"], "deny")
        large = replace(self.request, minor=15000)
        partial = replace(self.approval, request=large)
        self.assertEqual(decide(large, approval=partial)["approvals"], ["BUY-2"])
        full = replace(partial, gates=frozenset({"BUY-2", "BUY-3"}))
        self.assertEqual(decide(large, approval=full)["decision"], "allow")

    def test_stale_or_wrong_approval(self):
        for change in (dict(current=False), dict(approver="worker"), dict(snapshot="old"),
                       dict(request=replace(self.request, payload_revision="different"))):
            decision = decide(self.request, approval=replace(self.approval, **change))
            self.assertEqual(decision["decision"], "require_approval")

    def test_omitted_policy_and_unapproved_translation(self):
        self.bundle["sources"].pop()
        self.assertEqual(self.simulate_review()["reason"], "stale source inventory")
        rule(self.bundle, "BUY-3")["above"]["minor"] = 50000
        self.assertEqual(decide(self.request, bundle=self.bundle)["reason"], "unreviewed translation")

    def test_resume_after_root_change(self):
        inventory = {**INVENTORY, "root-charter": "r8"}
        self.assertEqual(decide(self.request, inventory=inventory, approval=self.approval)
                         ["decision"], "escalate")
        self.bundle["sources"][0]["revision"] = "r8"
        rule(self.bundle, "BUY-2")["above"]["minor"] = 6000
        resumed = self.simulate_review(inventory=inventory, approval=self.approval)
        self.assertEqual(resumed["decision"], "require_approval")
        self.assertEqual(resumed["approvals"], ["BUY-2", "BUY-3"])
        self.assertEqual(resumed["source_map"]["BUY-2"]["revision"], "r8")


if __name__ == "__main__":
    unittest.main()
