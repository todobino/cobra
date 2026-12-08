# Architecture

## Workspace and domain graph

A conforming workspace MUST identify exactly one root domain. The root has no parent. All other domains MUST have exactly one parent in that workspace and a path to its root. Cycles, multiple parents and orphan domains are invalid. A domain is a recursive organizational object: the same entity at every depth, with no distinct subdomain type.

Every domain MUST have a stable identifier, a name, a designated Domain Lead, one authoritative charter and a recorded parent relationship (null only for the root). Policies and resources MAY be absent. A domain's identity MUST NOT depend on directory placement or display name. Storage may be flat, nested, relational or remote.

A project, company, team or event MAY be represented as a domain when independent governance or accountability is useful; not every project or task needs a domain.

Example:

```text
Workspace
  Personal (root domain)
    Software company (domain)
      Product Alpha (domain)
    Personal projects (domain)
```

## Agents and accountability

An agent MUST have a stable identity, a role or assigned responsibility, an authorized execution scope and a defined escalation path. A Domain Lead MUST coordinate work, maintain domain governance and ownership records, manage handoffs, follow up on blockers and escalate decisions outside its authority. A human with authority over the domain remains accountable for its authorization. Domain Lead is a role, not a model, credential or required bot name.

Build or materially modify agents using [construction](construction.md) and [agent lifecycle](agent-lifecycle.md). Organizational roles are distinct from reusable archetypes and concrete agent instances.

## Recommended workspace roles

A Root Domain Lead is mandatory because every workspace has a root domain. Workspaces SHOULD also assign the Workspace Manager and Knowledge Manager responsibilities. These are functions, not a prescribed number of agents.

| Role | Scope and responsibility |
| --- | --- |
| Root Domain Lead | Root-domain objectives, work coordination, delegation, communication with the accountable human and cross-domain handoffs. |
| Workspace Manager | Workspace operations, agent inventory and configuration, infrastructure, permissions drift, routine health, model and tool efficiency, incident escalation and operational improvement. |
| Knowledge Manager | Durable knowledge, canonical sources, indexing, provenance, documentation quality, resource discovery and context hygiene; coordinate domain-level knowledge owners where appropriate. |

A Workspace Manager is not automatically a Domain Lead or entitled to every domain's data. A Knowledge Manager is not automatically a governance author or privileged reader. Each role operates within delegated scope; governance changes and sensitive infrastructure changes need the appropriate authorization.

A single-agent workspace is valid: its agent leads the root and may also carry workspace and knowledge management responsibilities. Larger workspaces SHOULD separate these functions when it improves reliability, workload distribution or independent review. Domain-specific knowledge managers and specialist agents MAY be designated as needed. No fixed roster, personal title or model is required.

One agent MAY lead multiple domains if authorized and able to isolate context and permissions. A lead MAY delegate work, not unilaterally transfer its governing authority.

An agent acting in multiple domains MUST resolve the active domain for each run and cross-domain action. Do not combine unrelated domains' permissions or private context. If scope cannot be established, stop before domain-sensitive access or side effects.

## Boundaries

A domain is a governance boundary, not automatically a sandbox, filesystem boundary or security principal. The harness or external control layer MUST enforce corresponding access restrictions. A root lead does not automatically have credentials for every child. Child creation, reparenting, retirement and lead changes require authorization, impact review and governance re-resolution; never infer authority from organizational position alone.

Workspaces can collaborate without sharing one root or copying private context. See [collaboration](collaboration.md).
