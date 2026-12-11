# COBRA Feedback review

Recommended during standalone bootstrap; optional to activate. Recommended owner: Workspace Manager (or Root Domain Primary or Secondary holding that role). Suggested trigger: daily for an active workspace, with a configurable time, timezone and budget; combine with an existing improvement review rather than duplicate it. A manual or weekly review is appropriate for smaller or unsupported environments.

## Purpose

Identify where the adopted COBRA conventions help, fail to fit or introduce unnecessary friction. Distinguish local configuration defects, harness limitations and possible improvements to COBRA itself. The review is not a compliance surveillance system.

## Execution and cost requirement

The optional automatic feedback path MUST be deterministic and consume zero model tokens from the contributing user's account, including event capture, daily scheduling, aggregation, validation, transmission and retries. Use an approved host timer, cron job or native non-inference scheduler and a reviewed script or small executable with bounded CPU, disk and network usage. Do not use a scheduled agent prompt that wakes a model, even a cheap one. No new paid model account or API key is required. If the environment does not expose an approved non-inference execution mechanism, leave automation unavailable and offer manual feedback; do not silently substitute an LLM routine.

Capture only allowlisted structured observations emitted by approved adapters or explicitly recorded by the user or agent during ordinary work. Do not add model calls, extend routine agent prompts for classification or infer missing facts by scraping raw logs. A deterministic adapter may translate known event codes; unknown or unavailable signals remain unknown. Do not claim coverage of observations the harness cannot produce.

Optional AI-assisted analysis is separate from automatic collection. Central analysis, if implemented, is funded by the receiving operator and uses validated, minimized aggregates only. Local on-demand qualitative review requires separate informed approval and is not part of the zero-token automatic routine.

A collector is not included in COBRA at present; this is a requirement for future implementation, not an installed service.

## Authorization and inputs

Offer the routine during bootstrap using [the feedback consent guide](../feedback/README.md). Default is off. Local review and external sharing are separate choices. Review only approved structured implementation observations and scoped operational metadata; never scrape all conversations, mail, files, browser activity, credentials or raw logs. No cross-domain access is implied. Where structured observations are missing, mark unknown or ask the owner for a manual observation. A separate local investigation requires its own authorized scope.

Each domain may contribute a minimal authorized structured observation to the Workspace Manager, which aggregates within the approved root scope. No raw domain evidence is transferred by default. An attached executor reports to its existing coordinator rather than creating an independent feedback collector.

## Daily workflow

1. Confirm current approved mode and scope; stop if consent or authorization is missing or withdrawn. Read only the approved structured observations since the last successful review.
2. Classify observations using the [feedback categories and schema](../feedback/README.md). Use deterministic counters and allowlists only; no inference. Never invent missing counts.
3. Produce a private deterministic summary of known event counts, recurring friction and unknowns. Use only already-authorized evidence references and predefined classifications. Preserve sensitive details locally only where explicitly authorized. Do not create a task for every run.
4. Surface a candidate finding for review; a human or separately authorized agent may propose local corrections or changes to COBRA outside the collector. Create an accountable work item only for a meaningful approved finding. Never amend binding governance or change permissions autonomously.
5. If separate external sharing is explicitly approved and a vetted receiver exists, construct only the allowlisted aggregate payload. Validate it locally against the published schema and consent. Do not export free text or underlying evidence. If validation or consent is uncertain, do not send. No receiving service exists in this repository; current use is local only.
6. Record completion or failure locally; skip unchanged or empty reporting. Keep export status distinct from local review status.

## Disable and verify

Provide an accessible stop mechanism and review the outgoing payload before first approved transmission. Withdrawal disables further exports and clears unsent payloads; disabling the routine stops future collection/review. Existing local records follow approved retention policy. Test off, local-only, malformed input, missing receiver, withdrawal and duplicate schedule scenarios with synthetic data. Verify zero model requests and zero user inference charges using instrumented tests and provider/harness usage evidence where available. Verify bounded runtime, storage, retries and no hidden inference fallback. No network transmission is required to complete bootstrap.
