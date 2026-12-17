# Workflow, ownership and phase transitions

| Step | Agent work | Exit evidence |
| --- | --- | --- |
| 0 Discovery | Record problem, users, current process, data classification, approved or proposed stack, lifecycle/operations and known constraints. Fill the five-point check. | A source-linked brief plus owners for material unknowns. |
| 1 Scaffold | Reuse existing sources. For a new project choose Full or Lite and materialize only the documented destination. Identify canonical files before generating prose. | A doc map. No runtime changes. |
| 2 Specification | Full: fill core docs and adapt agent playbooks to actual team roles; justify N/A. Lite: fill the five templates. Separate current behavior from proposed decisions. | Each Must has measurable acceptance; request G1 sign-off for the exact doc revision. |
| 3 Breakdown | Identify independent and sequential increments. Give each P-ID dependencies, touched paths, check IDs, owner, rollback needs and exit criteria. | Link R → AC → P; no orphan Musts and no cyclic dependencies. |
| 4 Implementation | Once explicitly directed, take the next eligible phase; scope changes to it. Use fixtures and verify via test runner and user entry point. | Evidence attached to phase, pending work recorded in STATUS; no invented PASS. |
| 5 Pre-release | Review G2 and collect deployment approval separately from code merge. | Exact artifact and rollback plan; each release blocker cleared or explicitly accepted by authorized owner where safe. |
| 6 Post-release | Verify approved read-only production checks, monitoring and recovery evidence relevant to the project. | G3 records what was actually exercised and who owns remaining work. |

## Handoff record

```text
Phase and revision:
What changed / out of scope:
Evidence [AC-ID, command or UI route, environment, observed result]:
Decision still needed [actor, deadline only if known]:
Next authorized task:
```

Use lightweight planning for low-risk edits; do not require a full new suite for every bug fix. Record waivers in the sign-off index with their scope and owner; they do not turn a NOT RUN check into a PASS.
