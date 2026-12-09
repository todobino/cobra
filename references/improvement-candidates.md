# Improvement candidates from external standards review

Reviewed December 9, 2026. These are proposed goals and acceptance criteria, not authorized implementation tasks, new mandatory conventions or live compatibility claims. Priorities reflect dependencies and impact rather than a market ranking. See [comparison](comparison.md).

| Priority | Candidate | Rationale | Definition of Done |
| --- | --- | --- | --- |
| P1 | Formal governance representation | Moise demonstrates the value of machine-readable organizational norms; COBRA currently requires a resolver but supplies prose guidance. | A minimal versioned representation with rule IDs, scope, obligations, permissions, prohibitions, explicit overrides, delegated authority and source revisions; deterministic fixtures for inheritance, conflicting obligations, stale authorization, denial and re-resolution. Existing Markdown authoring can remain. |
| P1 | Executable conformance fixtures | COBRA's acceptance receipts and scenarios are not yet a repeatable executable suite. | Publish a versioned test catalog, synthetic fixtures and expected results; distinguish configuration checks, model behavior, verified runtime controls and human gates; no claim of certification until an actual assessment process exists. |
| P1 | Cross-harness A2A mapping | Established remote agent protocol could carry scoped assignments and results. | Demonstrate a synthetic authorized exchange between two independent implementations; preserve canonical task ID and remote task ID, verify scope/approval, handle failures and artifacts, and prove goal acceptance remains separate. |
| P2 | Manifest schema and portable runtime mapping | Oracle Agent Spec provides detailed construction semantics; Standard Agents provides installable executable definitions. | Define and validate the minimal COBRA organizational manifest schema; map one synthetic archetype to at least one reviewed external runtime format; distinguish requested versus granted access, document mapping loss and test material changes. Do not require a particular runtime. |
| P2 | Public discovery projection | OASF taxonomy and A2A Agent Cards offer existing discovery mechanisms. | Map approved public descriptors and skill/expertise codes to a pinned external schema; validate with official tooling where available; test redaction, ensure no unauthorized publication or privilege inference. |
| P2 | Versioned capability and dependency review | Agent Skills and Standard Agents provide complementary packaging and composition patterns. | Define optional package provenance, version compatibility, dependency checks, explicit native prerequisites and bounded termination; test rejection of unsafe or unauthorized capabilities. Preserve existing Agent Skills installation. |

## Review gates

1. Assign a human owner and establish the actual need using evidence from reference implementations.
2. Choose the smallest useful change; document external source/version, tradeoffs and non-goals.
3. Review effects on existing users, permissions, context costs, migration and privacy. No new model usage for automatic feedback.
4. Implement in an isolated branch or supporting test environment, use synthetic data and test negative cases.
5. Obtain authorized maintainer review, then update the relevant conventions, implementation guides and migration notes.

Start with one validated workspace and a minimal governance/acceptance fixture before expanding to full adapters. The public reference framework must remain usable without optional hosted services or a specific model, protocol or runtime.
