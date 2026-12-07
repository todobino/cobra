<p align="center"><img src="assets/cora-mark.svg" width="96" alt="CORA mark"></p>

# CORA

**Conventions for Organizing and Running Agents**

Open, harness-independent conventions for agentic systems.

CORA is a practical reference for people and agents organizing work across different models, harnesses and tools. It defines a common vocabulary, a governance architecture and operating practices without requiring a particular vendor, model, task tracker or software stack.

## Get started

Use the [installation guide](INSTALL.md) to choose prompt-only onboarding, a portable skill or a local reference checkout.

For compatible Agent Skills harnesses, install the bootstrap skill:

```sh
npx skills add todobino/cora --skill cora-bootstrap
```

Then ask your agent to use the cora-bootstrap skill. This installs an onboarding reference, not a runtime or permissions. It does not enable CORA feedback. Review the [installer requirements and limitations](INSTALL.md).

### Get started with one message

Open your primary agent (or the agent you want to lead your workspace) and paste:

> Help me adopt CORA (https://github.com/todobino/cora). Read README.md and SETUP.md, identify my harness, and follow its implementation in implementations/README.md. Determine whether I am establishing a root domain or attaching an executor to an existing organization, then guide me through the applicable setup. Ask me for missing decisions, propose changes for approval, and verify what was actually configured. Do not create extra agents, enable automations or expand permissions without authorization.

You do not need a GitHub account just to read the public conventions. If the agent cannot access GitHub, provide the relevant files directly. Existing workspaces should use migration mode rather than overwrite their rules.

| Platform | Adoption profile | Guide |
| --- | --- | --- |
| Grok Bot | Organizational | [Start](implementations/harnesses/grokbot/README.md) |
| OpenClaw | Organizational | [Start](implementations/harnesses/openclaw/README.md) |
| Hermes Agent | Organizational | [Start](implementations/harnesses/hermes/README.md) |
| Buzz | Organizational / coordination | [Start](implementations/harnesses/buzz/README.md) |
| DeepSeek Harness | Execution; organizational candidate | [Start](implementations/harnesses/deepseek/README.md) |
| Goose | Execution | [Start](implementations/harnesses/goose/README.md) |
| Claude Code | Execution | [Start](implementations/harnesses/claude-code/README.md) |
| Codex | Execution | [Start](implementations/harnesses/codex/README.md) |
| Google Antigravity | Execution | [Start](implementations/harnesses/antigravity/README.md) |
| ChatGPT Work | Execution | [Start](implementations/harnesses/chatgpt-work/README.md) |
| Personal agents | Lightweight | [Start](implementations/harnesses/personal-agents/README.md) |
| Other harness | Select after discovery | [Start](implementations/harnesses/generic.md) |

These guides are documentation-backed proposals or illustrative mappings, not live-validated support. See [profiles and acceptance criteria](implementations/profiles.md), the [implementation directory](implementations/README.md) and [roadmap](implementations/roadmap.md). An execution worker can attach to an existing CORA domain without creating its own root.

The agent guides the setup. You approve your charter and any changes to permissions, agents or automations.

## Start here

| Reference | Purpose |
| --- | --- |
| [Concepts](CONCEPTS.md) | Canonical vocabulary |
| [Setup](SETUP.md) | Guided bootstrap and migration |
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


### Recursive domains

A domain can contain other domains, regardless of depth. Each domain has its own charter and designated lead; roles may be combined in a single agent. Binding governance is inherited, but access to data and tools is not automatically inherited.

```mermaid
flowchart TD
    W["Workspace"] --> R["Root domain"]
    R --> RG["Root charter + optional policies"]
    R --> RL["Root Domain Lead"]
    RL -. "May also hold" .-> RM["Workspace Manager / Knowledge Manager"]
    R --> A["Company domain"]
    R --> B["Personal domain"]
    A --> AG["Charter + Domain Lead"]
    B --> BG["Charter + Domain Lead"]
    A --> C["Project domain"]
    C --> CG["Charter + Domain Lead"]
    C --> SA["Specialist agents"]
    R -. "Inherited governance" .-> A
    A -. "Inherited governance" .-> C
```

This is an illustrative workspace, not a required roster. Knowledge bases, work records and other resources can be linked to each domain within its authorized scope. See [architecture](conventions/architecture.md) and [governance](conventions/governance.md).

### Organizational work and agent execution

Organizational work describes intended outcomes and accountable plans. Agent execution describes the jobs, runs and actions that realize them.

```mermaid
flowchart TD
    subgraph Strategy["Organizational work"]
        M["Mission"] --> V["Vision"]
        V --> I["Initiatives"]
        I --> P["Programs"]
        P --> PJ["Projects"]
        PJ --> WS["Workstreams"]
        WS --> T["Tasks"]
        T --> S["Steps"]
        G["Goals"] -. "Outcome" .-> PJ
        G -. "Outcome" .-> T
        G --> D["Definition of Done"]
    end
    subgraph Execution["Agent execution"]
        J["Jobs"] --> U["Runs"]
        U --> A["Actions"]
    end
    T -. "Implemented by" .-> J
    S -. "Realized by" .-> A
    A -. "Evidence for acceptance" .-> D
```

The hierarchy is illustrative: intermediate levels may be omitted, and goals can exist independently or link to work at any level. Sprints organize work by time, milestones mark achievements and operations sustain ongoing work. Not every job is an organizational task; a question may require execution without creating a task. A goal is complete only when its Definition of Done is verified.

See [work management](conventions/work.md) for the full vocabulary and relationships.

## Repository structure

- [conventions/](conventions/architecture.md): normative conventions. MUST means required for conformance; SHOULD means recommended unless a justified exception applies; MAY means optional.
- [implementations/](implementations/README.md): illustrative implementation mappings.
- [resources/](resources/README.md): reusable templates and examples.
- [skills/](skills/README.md): optional, domain-agnostic skills.
- [routines/](routines/README.md): recommended recurring workflows.


### How CORA fits together

```mermaid
flowchart TD
    B["Bootstrap"] --> H["Harness implementation"]
    C["Concepts + conventions"] --> H
    H --> G["Approved local governance"]
    R["Templates + examples"] --> B
    R --> G
    G --> E["Agent operation"]
    S["Selected skills + routines"] --> E
    E --> V["Conformance checks + setup receipt"]
```

CORA provides shared conventions and implementation guidance. The user's approved local charter and policies govern actual operation; resources support execution without becoming permanent context.

CORA is a living reference, not a runtime, formal standards body or certification program. Applying instructions alone does not enforce access controls. Implementers must accurately describe the controls they support.

## Help improve CORA

During setup, your agent can offer an optional [daily local feedback review](routines/cora-feedback.md). Participation is voluntary and off by default. External sharing requires separate explicit consent and a reviewed receiving service; no receiver or automatic uploader is currently available. See [CORA Feedback](feedback/README.md) for the proposed privacy-conscious reporting format.

## Related work

[Kimble Work Theory (KWT)](https://github.com/todobino/work-theory) explores the broader organizational and work-management concepts that inform CORA. CORA remains usable independently.

Created by Brian Kimble. Contributions and constructive criticism are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

Licensed under [CC BY 4.0](LICENSE).
