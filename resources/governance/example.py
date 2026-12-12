"""Offline example for the two domains in rules.json. No tools or live authority.

Only the synthetic registry, grants, actions and approval facts below are modeled.
The caller supplies trusted facts in these examples. Never use this as middleware.
"""
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

from jsonschema import Draft202012Validator


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def load(name):
    return json.loads(Path(__file__).with_name(name).read_text("utf-8"),
                      object_pairs_hook=unique_keys)


def digest(bundle):
    data = json.dumps(bundle, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode()).hexdigest()


SCHEMA = load("rules.schema.json")
VALIDATOR = Draft202012Validator(SCHEMA)
BUNDLE = load("rules.json")
# A fixed stand-in for independent review of the exact synthetic translation.
APPROVED = "8520fb17b57156b2d51d80d9e0a4913de6a9fb896beab1ac3b5cfdcbc8f6449c"
PARENTS = {"root": None, "studio": "root"}
INVENTORY = {"root-charter": "r7", "root-policy": "p3",
             "studio-charter": "r2", "studio-policy": "p1"}
OVERRIDES = {("studio-maintainer", "studio", "LANG-1")}


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def effective(bundle, domain, *, parents=PARENTS, inventory=INVENTORY,
              approved=APPROVED, overrides=OVERRIDES):
    """Resolve the example snapshot or stop. No digest alone proves authority."""
    check(VALIDATOR.is_valid(bundle), "invalid schema")
    check(digest(bundle) == approved, "unreviewed translation")
    check(set(parents) == set(PARENTS) and parents["root"] is None, "invalid registry")
    check(domain in parents, "unknown domain")
    path = []
    while domain is not None:
        check(domain in parents and domain not in path, "invalid ancestry")
        path.insert(0, domain)
        domain = parents[domain]
    check(parents["studio"] == "root", "invalid studio parent")
    sources = bundle["sources"]
    check(set(inventory) == set(INVENTORY) and len(sources) == len(inventory) and
          {s["id"]: s["revision"] for s in sources} == inventory, "stale source inventory")
    ids = [r["id"] for s in sources for r in s["rules"]]
    check(len(ids) == len(set(ids)), "duplicate rule ID")
    check(all(s["domain"] in parents for s in sources), "unknown source domain")

    rules, provenance, defaults = {}, {}, {}
    for d in path:
        local = [s for s in sources if s["domain"] == d]
        check(sum(s["kind"] == "charter" for s in local) == 1, "missing or duplicate charter")
        keys = set()
        for s in local:
            for r in s["rules"]:
                if r["scope"] == ("descendants" if d == path[-1] else "local"):
                    continue
                rules[r["id"]] = r
                provenance[r["id"]] = {**{k: v for k, v in s.items() if k != "rules"},
                                       "scope": r["scope"]}
                if r["type"] != "default":
                    continue
                key = r["key"]
                check(key not in keys, "ambiguous default")
                keys.add(key)
                previous = defaults.get(key)
                if previous:
                    check(previous["overridable"] and r.get("overrides") == previous["id"]
                          and (s["authority"], d, previous["id"]) in overrides,
                          "unauthorized override")
                else:
                    check("overrides" not in r, "unknown override")
                defaults[key] = r

    forbidden = {r["action"] for r in rules.values() if r["type"] == "prohibition"}
    required = {r["action"] for r in rules.values() if r["type"] == "obligation"}
    check(not forbidden & required, "conflicting duty")
    return rules, provenance, {k: r["value"] for k, r in defaults.items()}


@dataclass(frozen=True)
class Request:
    operation_id: str = "order-7"
    domain: str = "studio"
    actor: str = "worker"
    role: str = "buyer"
    principal: str = "buyer-account"
    target: str = "supplies"
    action: str = "purchase.submit"
    payload_revision: str = "order-v1"
    currency: str = "USD"
    minor: int = 7500


@dataclass(frozen=True)
class Approval:
    request: Request
    gates: frozenset
    snapshot: str = APPROVED
    approver: str = "owner"
    current: bool = True
    refused: bool = False


def decide(request, *, request_id="check-1", bundle=BUNDLE, approval=None,
           grant_current=True, **context):
    """Run the synthetic purchase check only. Every call resolves afresh."""
    snapshot = digest(bundle)
    sources = {}

    def result(decision, reason, gates=()):
        return dict(request_id=request_id, operation_id=request.operation_id,
                    snapshot=snapshot, decision=decision,
                    reason=reason, source_map=sources, approvals=sorted(gates),
                    obligations=[], missing_evidence=[])

    try:
        rules, provenance, _ = effective(bundle, request.domain, **context)
    except ValueError as error:
        return result("escalate", str(error))
    relevant = [r for r in rules.values() if r.get("action") == request.action]
    sources = {r["id"]: provenance[r["id"]] for r in relevant}
    if any(r["type"] == "prohibition" for r in relevant):
        return result("deny", "prohibited")
    permits = [r for r in relevant if r["type"] == "permission"
               and (r["role"], r["target"]) == (request.role, request.target)]
    # The independent fixture grant binds this actor, principal, role and target.
    if not permits or (request.actor, request.principal, request.role, request.action,
                       request.target) != ("worker", "buyer-account", "buyer",
                                           "purchase.submit", "supplies"):
        return result("deny", "no matching grant")
    if not grant_current or any(r["grant"] != "supplies-grant" for r in permits):
        return result("escalate", "grant not current")
    limits = [r["ceiling"] for r in permits if "ceiling" in r]
    checks = [r for r in relevant if r["type"] == "approval_requirement"]
    amounts = limits + [r["above"] for r in checks if "above" in r]
    if (request.currency != "USD" or type(request.minor) is not int or request.minor < 0
            or any(m["currency"] != "USD" for m in amounts)):
        return result("escalate", "invalid amount or currency")
    if request.minor > min([20000] + [m["minor"] for m in limits]):
        return result("deny", "over ceiling")

    gates = {r["id"] for r in checks if "above" not in r or request.minor > r["above"]["minor"]}
    if approval and approval.request == request and approval.refused:
        return result("deny", "refused")
    if (approval and approval.request == request and approval.snapshot == snapshot
            and approval.current and approval.approver == "owner"):
        gates -= {r["id"] for r in checks if r["approver"] == approval.approver
                  and r["id"] in approval.gates}
    if gates:
        return result("require_approval", "outstanding human approval", gates)
    return result("allow", "within verified example bounds")


if __name__ == "__main__":
    print(json.dumps(decide(Request()), indent=2, sort_keys=True))
