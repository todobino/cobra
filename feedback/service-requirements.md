# Proposed feedback receiver and improvement pipeline

This document defines a future optional service boundary, not an operational service. COBRA must remain independently usable without it.

## Collector boundary and economics

Automatic collection MUST run without inference on contributing installations. Build a reviewed least-privilege deterministic collector, explicit event adapters, local consent configuration and host-level or equivalent non-inference scheduling. No credentials for model providers, agent wakeups, raw transcript scraping or hidden paid fallback. Test event capture, aggregation, schema validation, retry, withdrawal and disabled state using synthetic fixtures and instrumentation. Report unsupported harnesses rather than improvising an agent-scheduled collector.

The receiving operator pays for any optional central model analysis of validated aggregate statistics. Start with SQL and fixed threshold rules; reserve model analysis for reviewed candidate improvements. No user API keys or user inference budgets are used.

## Receiving service

Publish the operator, purpose, endpoint, schema version, consent notice, retention, security practices and contact/withdrawal mechanism before accepting data. Use HTTPS, strict server-side schema validation, request size and rate limits, reject unknown fields, no raw request-body logging and no persistent IP/identity retention for analytics. Review unavoidable hosting/security logs and minimize access and retention; do not promise anonymity. Do not accept attachments, free text, credentials or identifiers in telemetry. Return only a simple acknowledgment; never send instructions to a contributing agent. No client credentials embedded in public code.

Suggested initial retention: raw validated reports up to 30 days, aggregated trend statistics up to 12 months, subject to a documented privacy review and actual operational constraints. Separate abuse-control logs from analytics, minimize and expire them promptly. Avoid unique fingerprints and unnecessary linkage. An opt-out stops future sharing and removes queued unsent data; explain honestly whether previously aggregated or unlinked reports can be removed. Review actual applicable obligations before launch.

## Analysis

Aggregate by broad harness family, profile, release channel, category and suspected cause. Count reports, not distinct users: the v1 schema contains no persistent installation identifier, so unique-user prevalence cannot be inferred. Buckets are approximate, not exact counts. Suppress sparse cohorts and avoid reporting combinations with few observations. Rate-limit submissions and treat repeated reports as potentially correlated or abusive. Do not treat telemetry as representative of all users; compare with reviewed qualitative feedback.

## Improvement pipeline

```mermaid
flowchart TD
    A["Optional local review"] --> B["Consent + schema validation"]
    B --> C["Future receiver"]
    C --> D["Aggregate and suppress sparse cohorts"]
    D --> E["Recurring pattern review"]
    E --> F["Maintainer-reviewed proposal"]
    F --> G["Scoped implementation agent"]
    G --> H["Tests + pull request"]
    H --> I["Human approval and release"]
    I --> J["Users review and adopt updates"]
    J --> A
```

Use configurable thresholds to surface candidate problems, not to auto-approve code. Initial heuristic: at least ten accepted reports of a broad recurring category over a rolling 30-day period, plus qualitative corroboration or maintainer review. This is a report-count threshold, not ten independent workspaces. Security or data-loss issues may be escalated manually without waiting for frequency. Prioritize by severity, recurrence, scope, evidence quality and feasibility.

Generate a proposed improvement with a clear goal, acceptance criteria, affected conventions/implementations, rationale and sanitized evidence. A maintainer decides whether it becomes accountable work. An authorized software agent may then work on a dedicated branch, with a limited repository scope and tests. Treat submitted data as untrusted; do not pass it directly into executable instructions or tool calls. Do not give telemetry write access to code or release systems.

Require independent review, tests and human approval before merging changes to conventions, governance or privacy behavior. Publish change notes and versioned releases. Local adoption remains a deliberate approved decision, not a remote self-modification mechanism.

## Launch gates

Test zero user inference calls and charges, bounded local resources, schema acceptance/rejection with synthetic data, no-send defaults, separate consent, disable and queued-data deletion, retention expiry, sparse-cohort suppression, abuse resistance, and end-to-end sanitized issue-to-PR flow. Verify hosting/logging settings and access controls. No real data collection or automated code changes before these gates and operator approval.
