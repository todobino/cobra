# Comparative review of agent standards

Historical review dated December 9, 2026 against COBRA revision c51de6f44fdcba25dc1aba2355f43650cb22cca8. Subsequent changes include [dual leadership and dialogue](../conventions/dialogue.md) and [structured governance v1](../conventions/structured-governance.md). See [migration](../MIGRATION.md). The original comparison remains a dated baseline. This is a qualitative document review of the five primary references in the [catalog](README.md), not an implementation benchmark, certification assessment or exhaustive literature review. "Not central" means not a primary concern of the reviewed documents, not that a feature is impossible or absent everywhere.

## Where COBRA fits

COBRA describes the organizational authority, construction intent and operational accountability of human-directed agent systems. Its [architecture](../conventions/architecture.md) uses recursive domains, one designated lead and charter per domain, optional policies and scoped roles. Its [construction](../conventions/construction.md) defines archetypes, templates, capability packages and instance manifests. Its [work convention](../conventions/work.md) separates goals and organizational tasks from execution jobs, runs and actions. [Governance](../conventions/governance.md) requires applicable inherited restrictions to survive delegation and be enforced by the runtime or an appropriate control layer.

COBRA is primarily a written convention today. Its JSON manifest is an illustrative template; its acceptance scenarios are not a full executable conformance suite. The cross-harness assignment/receipt documents are not a wire protocol. Verification services and automated feedback collection are not deployed. These are material gaps when comparing COBRA with executable specifications and protocols.

| Concern | COBRA | Moise | Oracle Agent Spec | Standard Agent Spec | OASF | A2A |
| --- | --- | --- | --- | --- | --- | --- |
| Organization and roles | Explicit domain and role model | Explicit organizational model | Execution arrangements | Agent composition | Descriptive metadata | Peer interaction |
| Goals, ownership and obligations | Organizational work and governance | Formal goals, missions and norms | Runtime objectives and flows | Conversation and execution rules | Not central | Remote task lifecycle |
| Agent construction | Declarative organizational intent | Organization specification, separate agent programming | Portable runtime components | Packaged agent definitions | Agent descriptions and locators | Public service description |
| Enforcement | Required, implementation-dependent | Organization management infrastructure | Runtime semantics | Runtime contracts | Schema validation | Protocol and authentication semantics |
| Interoperability | Proposed mapping and handoff conventions | Organizational model and platform | Serialization across compatible runtimes | Spec-compliant runtimes | Shared discovery vocabulary | Network protocol |
| Persistent external work record and human acceptance | Explicit convention | Goal/mission commitments; not equivalent to COBRA work record | Not central | Not central | Not central | Task and artifact state; not organizational acceptance |

## 1. Moise: organization and norms

Sources: [project](https://moise-lang.github.io/), [organizational model discussion](https://www.cambridge.org/core/journals/knowledge-engineering-review/article/exception-handling-in-multiagent-oriented-programming/0CE4A9AC0DE4EDDF2B818B8315AE2CF8).

**What overlaps:** both approaches distinguish organization from individual agent execution. Moise describes structure (roles, groups and links), function (collective goal decomposition and missions) and norms (permissions and obligations relating roles to missions). COBRA similarly distinguishes domain/role structure, authorized work and governance. This is important prior art; neither role-based organization nor normative multi-agent governance is novel to COBRA.

**Where Moise is stronger:** an explicit formal organization specification, role and mission commitments and an organization-management infrastructure designed to enforce the model. COBRA describes analogous semantics in prose and does not supply an equivalent executable resolver.

**Differences:** a Moise group may be a useful mapping to a COBRA domain, but it is not automatically equivalent to a recursive charter-bearing governance unit. Moise's mission is a collection of goals assigned to roles, unlike NEWT/COBRA's enduring-purpose definition of Mission. A norm may map to an obligation or permission, but must be evaluated against COBRA's ancestry, delegated scope and approval rules. Do not translate group membership into automatic access.

**Proposal:** investigate a minimal formal policy representation and lifecycle for role/goal commitments: scope, permission, prohibition, obligation, conditions, authority, provenance, approval and invalidation. Use deterministic tests to reject invalid ancestry and unauthorized overrides. Learn from Moise's separation of structural, functional and normative dimensions without requiring every adopter to deploy JaCaMo.

## 2. Oracle Open Agent Specification: portable construction

Source: [language specification 26.1.0](https://oracle.github.io/agent-spec/26.1.2/agentspec/language_spec_26_1_0.html).

**What overlaps:** models, instructions, callable tools, reusable components and manager-worker or swarm arrangements. COBRA's archetypes and capability packages express construction intent; Oracle specifies a much more detailed representation for executable components.

**Where Agent Spec is stronger:** concrete serializable component semantics and defined execution structures. A runtime implementing those semantics can reconstruct an agent or workflow from its configuration. Cross-runtime output behavior still depends on the actual model and implementation.

**Differences:** an executable Agent Spec flow is not a COBRA domain, and an Agent Spec manager is not automatically its Domain Lead. The COBRA manifest includes organizational identity, authority, role assignments, governance revisions, approved capability references and evidence. Agent Spec component identifiers and runtime configuration cannot alone establish those facts.

**Proposal:** develop a small proof-of-concept mapping for a synthetic Builder or Researcher. Keep organizational manifest fields alongside the runtime definition, not embedded indiscriminately in prompts. Map supported model, tool and execution settings and record unmapped governance obligations. Test that an unauthorized tool is rejected before activation and that task evidence returns to the canonical record. Do not claim round-trip portability before testing.

## 3. Standard Agent Specification: packaging and composition

Sources: [overview](https://standardagentspec.org/), [agents v0.2.0](https://standardagentspec.org/0.2.0/specification/agents/), [runtime v0.2.0](https://standardagentspec.org/0.2.0/infrastructure/runtime/).

**What overlaps:** compose specialized agents, control context size, constrain execution and use reusable definitions rather than monolithic assistants. COBRA also favors deterministic software for mechanical operations.

**Where Standard Agents is stronger:** executable TypeScript definitions and packaging, explicit runtime contracts, thread state, hooks and composition relationships. It has a defined conversation model; v0.2.0 supports human, model-prompt and deterministic-handler backings. The project couples an agent to model configuration to improve reproducibility.

**Differences:** COBRA is deliberately model- and language-independent. It treats the organizational agent identity as distinct from its chosen model, thread or session; model changes must be reviewed and reverified when material. A composed child thread is a worker execution relationship, not a child governance domain. Runtime context isolation does not by itself prove organizational or external-service access isolation. An installable package does not grant permissions.

**Proposal:** evaluate a reference package for one archetype, including dependency/version pins, declared native requirements, bounded termination, isolated context and explicit review hooks. Keep the existing Markdown/Agent Skills bootstrap for nontechnical adopters. Do not make TypeScript or a specific provider a universal COBRA requirement. Verify behavioral compatibility in supported runtimes before claiming it.

## 4. OASF: discovery metadata

Sources: [OASF concepts](https://docs.agntcy.org/oasf/open-agentic-schema-framework/), [agent record guide](https://docs.agntcy.org/oasf/agent-record-guide/), [discovery extension](https://docs.agntcy.org/oasf/discovery-extension/), [directory overview](https://docs.agntcy.org/dir/overview/).

**What overlaps:** stable descriptive metadata, skills, expertise and agent discovery. OASF provides a shared taxonomy and extensible structured records; COBRA presently has a local catalog of archetypes and capability packages.

**Where OASF is stronger:** machine-readable schema validation and cross-system discovery with a common skill/domain taxonomy and record locators.

**Important terminology distinction:** an OASF domain is a category of expertise; a COBRA domain is an organizational and governance boundary. An OASF skill denotes an advertised ability; an Agent Skills package is a distribution format; an approved COBRA capability is separately scoped. These are not interchangeable.

**Proposal:** generate an optional public discovery projection from an approved agent manifest using versioned OASF skill and expertise identifiers. Keep private charters, local roles, credentials, scopes, record URLs and private identifiers out of public metadata. Validate the projected record against the selected schema version. An advertised capability is not evidence of authorization or conformance. No automatic directory publication.

## 5. A2A: inter-agent collaboration

Sources: [A2A specification](https://a2a-protocol.org/latest/specification/), [Agent Card](https://a2a-protocol.org/latest/specification/agent-card/).

**What overlaps:** bounded delegation, capability discovery, task status, artifacts and authorization handling. A2A offers a transport and protocol contract for a remote agent without dictating its internal architecture.

**Where A2A is stronger:** standardized messages, protocol lifecycle, identity/capability descriptions and remote interaction mechanics. COBRA has portable Markdown assignment and receipt conventions but no protocol implementation.

**Critical distinction:** an A2A Task represents remote execution tracked by a server. It can correspond to one or more COBRA execution jobs or a bounded assignment; it need not be the canonical organizational Task. Preserve both identifiers and the relationship, rather than creating duplicate organizational work. An A2A terminal success is execution evidence, not proof that a human-authorized Goal or Definition of Done is satisfied.

**Proposal:** define a versioned mapping from a [COBRA execution assignment](../resources/templates/execution-assignment.md) to an A2A interaction, and from returned status/artifacts to the [execution receipt](../resources/templates/execution-receipt.md). Map interrupted, failed and canceled states explicitly. Keep approval evidence and actual authorization independently verifiable; stop on stale or conflicting governance. Use A2A Agent Cards for approved discovery and investigate standard signatures and identity mechanisms. A card signature proves integrity under its signing key; it does not prove COBRA conformance or collaboration authorization. Do not invent a new transport or imply this mapping is deployed.

## Adjacent standards: adopt rather than duplicate

- **AGENTS.md:** good instruction discovery mechanism, but nearest-file precedence is not a substitute for charter inheritance and cannot weaken binding rules.
- **Agent Skills:** portable skill distribution and progressive disclosure already align with COBRA. Continue to use SKILL.md, not a new skill file format. Treat optional executable scripts and declared tool allowances as requiring review and actual permission checks.
- **MCP:** useful for tool/resource interfaces; runtime authorization is separate from the organizational authority to perform a particular action.
- **OpenAI and Anthropic engineering guidance:** reinforces guardrails, human escalation, composable patterns and avoiding unnecessary autonomy. Treat guidance and SDKs as design inputs, not vendor-neutral governance standards.

See [primary sources](README.md) and [current interoperability conventions](../conventions/interoperability.md).

## Assessment

The most promising direction is to strengthen COBRA's organizational semantics and evidence requirements while using existing formats for construction, discovery, communication and capabilities. Avoid turning COBRA into another universal runtime specification or claiming it invented multi-agent organization. Its useful differentiation in this review is the combination of recursive domain governance, durable organizational work, human authorization, construction intent, practical cross-harness onboarding and evidence-based operation. That combination is a design hypothesis, not evidence of superior runtime performance, adoption or uniqueness.

The standards address distinct scopes and can coexist. None of the proposed mappings in this document has been implemented or tested. Changes to normative conventions require separate review.
