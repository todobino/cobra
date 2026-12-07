# CORA Feedback review

Recommended during standalone bootstrap; optional to activate. Recommended owner: Workspace Manager (or Root Domain Lead holding that role). Suggested trigger: daily for an active workspace, with a configurable time, timezone and budget; combine with an existing improvement review rather than duplicate it. A manual or weekly review is appropriate for smaller or unsupported environments.

## Purpose

Identify where the adopted CORA conventions help, fail to fit or introduce unnecessary friction. Distinguish local configuration defects, harness limitations and possible improvements to CORA itself. The review is not a compliance surveillance system.

## Authorization and inputs

Offer the routine during bootstrap using [the feedback consent guide](../feedback/README.md). Default is off. Local review and external sharing are separate choices. Review only approved structured implementation observations and scoped operational metadata; never scrape all conversations, mail, files, browser activity, credentials or raw logs. No cross-domain access is implied. Where structured observations are missing, mark unknown or ask the owner for a manual observation. A separate local investigation requires its own authorized scope.

Each domain may contribute a minimal authorized structured observation to the Workspace Manager, which aggregates within the approved root scope. No raw domain evidence is transferred by default. An attached executor reports to its existing lead rather than creating an independent feedback collector.

## Daily workflow

1. Confirm current approved mode and scope; stop if consent or authorization is missing or withdrawn. Read only the approved structured observations since the last successful review.
2. Classify observations using the [feedback categories and schema](../feedback/README.md). Prefer deterministic counters and allowlists over model analysis. Never invent missing counts.
3. Produce a private summary: what worked, recurring friction, suspected local/harness/convention causes, evidence references within authorized access, possible actions and unknowns. Preserve sensitive details locally only where explicitly authorized. Do not create a task for every run.
4. Propose local corrections or changes to CORA. Create an accountable work item only for a meaningful approved finding. Never amend binding governance or change permissions autonomously.
5. If separate external sharing is explicitly approved and a vetted receiver exists, construct only the allowlisted aggregate payload. Validate it locally against the published schema and consent. Do not export free text or underlying evidence. If validation or consent is uncertain, do not send. No receiving service exists in this repository; current use is local only.
6. Record completion or failure locally; skip unchanged or empty reporting. Keep export status distinct from local review status.

## Disable and verify

Provide an accessible stop mechanism and review the outgoing payload before first approved transmission. Withdrawal disables further exports and clears unsent payloads; disabling the routine stops future collection/review. Existing local records follow approved retention policy. Test off, local-only, malformed input, missing receiver, withdrawal and duplicate schedule scenarios with synthetic data. No network transmission is required to complete bootstrap.
