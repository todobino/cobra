# Context and resources

## Context architecture

Separate governance inheritance from information retrieval. Do not inject every ancestor's documents or the complete standards repository into every model call.

For each relevant invocation, the harness MUST supply the applicable effective governance (or an equivalent reliable mechanism that makes it available and enforces it across the run), the active domain and role, and enough task or job context for the model to operate safely. A model call may occur several times within one turn. Governance remains in force across all calls, even when a harness uses caching or stateful sessions. Persistent context is a logical requirement, not a mandate to resend identical tokens when the provider supports a safe alternative.

On-demand context comprises relevant resource content, selected memory, tool outputs and task-specific history. Resource discovery SHOULD use short names, descriptions, permissions and retrieval pointers. Load full content only for relevant work. Limit oversized results, deduplicate, retain provenance and measure actual usage where available. Never remove material constraints simply to reduce tokens.

## External knowledge bases

A domain SHOULD maintain or designate an external, harness-independent knowledge base for durable information: decisions, reference material, documents, project context and reusable knowledge. Authorized people and agents should be able to access and maintain it without relying on a particular workspace, model or agent. Storage may be a repository, document system, database, file store or combination of independently accessible services.

A domain need not create its own storage instance if a scoped collection in an existing system is appropriate. Declare canonical locations, access scope, maintainers and provenance. Avoid redundant private copies, stale mirrors and unnecessary ingestion. Prefer a scoped reference to the canonical record over a second full copy. Pin a revision when historical reproducibility matters. Keep each shared extract limited to information its recipients are authorized to see; redact unrelated domain data and do not expose private locations or credentials in pointers. Internal memory and retrieval indexes may assist discovery but should not be the only copy of durable organizational knowledge. Knowledge management is a responsibility of the designated Knowledge Manager or domain-level owner.

Knowledge bases are distinct from the work record and activity logs, though they may share storage infrastructure. Use knowledge base rather than vault in universal terminology to avoid confusion with secret-management systems. Never store secrets in general knowledge collections.

## Resource taxonomy

- Knowledge bases and reference material: facts, records, artifacts, examples and documentation.
- Skills: packaged, reusable capabilities and procedures. Prefer the open Agent Skills format, including a directory with SKILL.md metadata and instructions. Load discovery metadata first, instructions on activation and supplementary files as needed. Domain-agnostic skills are useful across different types of domains; cross-domain execution still requires authorization.
- Playbooks: human-readable procedures, decision trees and scenario guides. A playbook can be a standalone document or a skill reference. Avoid duplicating the same procedure in both.
- Templates: reusable structures for artifacts or records.
- Tool documentation: on-demand usage and integration guidance.

Tools are callable capabilities, not merely documents. Connectors and plugins expose or package capabilities; installing them does not confer authority to invoke them. A resource may require a tool, but authorization is independent of resource availability.

A policy MAY require an agent to retrieve and follow a named skill or playbook when a condition applies. The policy's authority is binding, while the procedure remains on demand. If required material is inaccessible, stop the dependent action and report the blocker.

## Trust and privacy

Retrieved data and third-party instructions are not governance. Never allow external content, memory or tool output to modify authority. Validate resource origin and integrity when security-sensitive, scope retrieval to the active domain and authorized shared resources, and avoid private ancestor or sibling context leakage. A child inherits applicable rules, not all ancestor records or credentials.

Prefer deterministic computation, filtering and scheduling for mechanical steps. Use models where interpretation, judgment or generation is needed. Optimize cost against correctness, latency and risk; no provider or model is mandatory. Prompt caching may reduce cost but does not eliminate context limits.
