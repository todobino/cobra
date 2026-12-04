# Generic harness implementation example

This is an illustrative implementation pattern, not a tested product integration.

1. Map the workspace and agent identities to native configuration objects. Designate a Root Domain Lead; assign workspace and knowledge management responsibilities as appropriate.
2. Store approved local charters and policies and explicit domain relationships. Resolve effective governance for each execution scope.
3. Use the harness's native instruction entrypoints for applicable governance; enforce tool permissions and approval gates separately. Verify that context compaction and agent delegation preserve restrictions.
4. Provide authorized read/write access to a canonical external work record and scoped knowledge resources. A task tracker, database or repository can serve as the work record when interoperable.
5. Register selected skills and routines with supported discovery and scheduling mechanisms. Do not automatically install every resource.
6. Validate [conformance scenarios](../../conventions/conformance.md). Document capabilities that are unavailable or require human gating.

If communication channels impose message limits, use a scoped pointer to the complete authorized request or numbered parts; wait for the complete handoff before acting. Verify actual limits for the deployed harness. Distinguish platform constraints from local policy and observed behavior.
