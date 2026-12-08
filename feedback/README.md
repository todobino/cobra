# COBRA Feedback

An optional implementation-improvement program. Its purpose is to learn how COBRA fits real use cases, not to monitor people or collect their work. The public repository defines the reporting contract; no collection endpoint, automatic uploader or hosted analytics service is currently provided.

## Consent during bootstrap

The agent should offer the following choice once, without blocking setup:

> COBRA recommends an optional daily local review of how its conventions are working for you. It counts approved structured implementation observations and surfaces recurring friction, without waking an AI model or using your model allowance. It does not read your private conversations or files by default or send data externally. Would you like to enable the local review, defer it, or leave it off?

If the user enables local review, confirm owner, scope, schedule, retention, output location and resource limits. Automatic collection must consume zero user model tokens. A reviewed deterministic collector and supported non-inference scheduler are prerequisites; if unavailable, defer automatic setup and offer manual feedback. Do not activate without approval. Separately explain:

> COBRA may eventually offer voluntary sharing of small, structured implementation statistics to improve its conventions. No conversation text, file contents, names or account identifiers would be included. Sharing requires a separate opt-in and a published privacy notice identifying the receiving operator, destination, retention and withdrawal controls. This service is not available yet.

Modes: off (default), local-only (after approval), or external sharing (separate explicit opt-in when a reviewed service is available). Declining has no effect on COBRA conformance or ordinary use. Record the local choice privately in the bootstrap receipt; no external enrollment from the installer. Do not repeatedly prompt users who decline.

## Structured observations

Use a fixed vocabulary for implementation-level feedback. Examples: charter setup friction, governance resolution ambiguity, task/job terminology mismatch, handoff failure, record integration gap, context overhead, permission or approval limitation, missing harness capability, installation/update friction, routine reliability, successful use. Record only real observed outcomes; distinguish unknowns from zero. Classify locally as convention, harness, local configuration or unknown; do not export the source material. The default routine must not scan raw conversation transcripts, email, files or unrestricted logs. Capture only approved structured events without additional inference. Missing signals are unknown, not invented or classified using an extra model call.

## Proposed export format

- [Version 1 schema](schema.json)
- [Synthetic example](example.json)
- [Receiver and improvement pipeline requirements](service-requirements.md)

The schema uses bounded enums and count buckets, with unknown fields rejected. It deliberately excludes precise timestamps, persistent installation IDs, user/domain/agent names, account identifiers, IP addresses, task contents, text excerpts, URLs, secrets, tool arguments, customer data and free text. Release channel is coarse; no private commit hash, exact build identifier or machine fingerprint is sent. The recipient may still observe network metadata such as source IP; do not call this guaranteed anonymous. Use privacy-preserving aggregated feedback as the description. Small cohorts and unusual combinations may still be identifying.

Detailed qualitative feedback can be shared separately as an explicitly reviewed, sanitized issue or discussion by a willing contributor. Never generate public issues from private source material without approval.

## Before external sharing can be enabled

A real receiver, documented operator and privacy notice, published allowed fields, retention and deletion policies, explicit opt-in and withdrawal, independent validation, abuse protection and a tested disable path are required. Show the exact first outgoing payload and destination for approval. Never substitute a public GitHub issue, unverified URL or third-party service as the receiver.

The current release supports the recommended local review procedure and defines a proposed wire format; it contains no collector, endpoint or automatic upload code. No user data should be exported using this proposal.
