# Organizational work and agent execution

These are illustrative examples, not prescribed schemas or real authorizations.

## Construction hierarchy

- Mission: provide suitable housing.
- Vision: accessible, reliable homes.
- Initiative: develop a housing site.
- Project: construct a house within an agreed scope, budget and timeline.
- Workstream: foundation construction.
- Goal: deliver a foundation ready for the next construction phase.
- Milestone: foundation accepted.
- Tasks: select contractor; finalize design; procure materials; construct foundation; verify acceptance.
- Steps within finalize design: draft design; obtain review; address feedback; secure approval.
- Deliverable: approved foundation design.
- Definition of Done: agreed design approval, required inspections and acceptance evidence for the completed foundation.

A sprint, if used, would be a time-boxed iteration spanning some of this work rather than another name for the foundation workstream.

## Agent-directed software goal

Domain: software company. Human request: migrate a database to support a new capability; the goal is complete when an agreed integration test passes and required data integrity and operational checks are satisfied.

The Domain Primary records a goal, confirms the test and migration constraints and initiates a dialogue with the Secondary, which coordinates the following tasks:
1. Assess current schema and define migration plan.
2. Implement migration and rollback procedure.
3. Test in a permitted environment.
4. Obtain required production approval and execute the authorized migration.
5. Verify the acceptance criteria and report results.

Within task 2, steps might include drafting the schema change, writing the rollback and reviewing the diff. The specialist's code-generation job may use several model runs; a deterministic test job may need no model. A casual question about the database can be answered without creating an organizational task.

If three of five required tasks are accepted, display 3/5 tasks complete (60% by task count). If all tasks are checked off but the agreed test fails, the goal remains incomplete. Record the failed test and next actions rather than claiming success.

The canonical work record remains independent of the harness. A chat, goal card or thread may display its status without becoming a competing record.

The Secondary returns test evidence or blockers through the dialogue. The Primary reviews the evidence and procedural obligations, obtains required acceptance and closes the dialogue only after the authorized outcome is verified. A failed test triggers a bounded correction rather than a success report.
