<p align="center"><img src="assets/cora-mark.svg" width="96" alt="CORA mark"></p>

# CORA

**Conventions for Organizing and Running Agents**

Open, harness-independent conventions for agentic systems.

CORA is a practical reference for people and agents organizing work across different models, harnesses and tools. It defines a common vocabulary, a governance architecture and operating practices without requiring a particular vendor, model, task tracker or software stack.

## Start here

| Reference | Purpose |
| --- | --- |
| [Concepts](CONCEPTS.md) | Canonical vocabulary |
| [Setup](SETUP.md) | Adopt CORA in a workspace |
| [Architecture](conventions/architecture.md) | Workspaces, recursive domains and agent roles |
| [Governance](conventions/governance.md) | Charters, policies, authority and inheritance |
| [Context and resources](conventions/context.md) | Effective governance, knowledge and on-demand resources |
| [Work management](conventions/work.md) | Goals, tasks, steps and execution |
| [Operations](conventions/operations.md) | Approvals, verification, logging and routines |
| [Collaboration](conventions/collaboration.md) | Independent workspaces and shared work |
| [Interoperability](conventions/interoperability.md) | Existing industry formats and terminology |
| [Conformance](conventions/conformance.md) | Acceptance scenarios and implementation limitations |

## Core architecture

A workspace contains one root domain. A domain is a recursive organizational object: every domain has one designated lead and one authoritative charter, and may contain other domains, agents, policies and resources.

Resolve applicable governance before execution, retrieve resources as needed and retain durable organizational records independently of the harness. Humans establish authorized goals; domain leads coordinate plans and specialists execute work. Completed tasks are not proof that the goal has been achieved.

## Repository structure

- [conventions/](conventions/architecture.md): normative conventions. MUST means required for conformance; SHOULD means recommended unless a justified exception applies; MAY means optional.
- [implementations/](implementations/README.md): illustrative implementation mappings.
- [resources/](resources/README.md): reusable templates and examples.
- [skills/](skills/README.md): optional, domain-agnostic skills.
- [routines/](routines/README.md): recommended recurring workflows.

CORA is a living reference, not a runtime, formal standards body or certification program. Applying instructions alone does not enforce access controls. Implementers must accurately describe the controls they support.

## Related work

[Kimble Work Theory (KWT)](https://github.com/todobino/work-theory) explores the broader organizational and work-management concepts that inform CORA. CORA remains usable independently.

Created by Brian Kimble. Contributions and constructive criticism are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

Licensed under [CC BY 4.0](LICENSE).
