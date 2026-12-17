# Full documentation catalog

Paths refer to generated project files. Pick the authoritative existing equivalent when onboarding an existing repo.

| Path | Document | What to decide |
| --- | --- | --- |
| `docs/00-index.md` | Project Index & Sign-off | Which document owns each decision? For approvals record actor, date, scope and evidence; default Pending. |
| `docs/01-brd.md` | Business Requirements | Separate measured baseline from target; assign an owner and measurement date. |
| `docs/02-prd.md` | Product Requirements | Assign R-IDs and map each Must to AC-IDs; include one failure journey. |
| `docs/03-srs.md` | Software Requirements | Write input, preconditions, output, timeout and negative cases. Apply the five-point check. |
| `docs/04-architecture.md` | System Architecture | Annotate who calls each boundary, which data crosses, and which identity is used. |
| `docs/05-high-level-design.md` | High-Level Design | Draw success and one degraded sequence; indicate sync vs async and who owns retries. |
| `docs/06-low-level-design.md` | Low-Level Design | Specify idempotency, timeout and failure behavior only where they change the outcome. |
| `docs/07-data-design.md` | Data Design & ERD | Include ERD cardinalities and invariants. For relational workloads assess 3NF/BCNF; justify exceptions with evidence. |
| `docs/08-api-spec.md` | API Specification | For each public operation include synthetic success and error examples, status, auth and compatibility. |
| `docs/09-design.md` | UI/UX Specification | Cover loading, empty, error and success as applicable, plus keyboard order and mobile behavior. Mark UI-less projects N/A. |
| `docs/10-technical-design.md` | Technical Design & Decisions | Record options rejected, why, owner, and what signal warrants revisiting. |
| `docs/11-test-plan.md` | Test Plan | Each check has AC-ID, R-ID, command or manual path, expected result, status and evidence pointer. |
| `docs/12-deployment.md` | Deployment & Rollback | Pin release identity. Record who may deploy, recovery thresholds, commands or runbook links, and required evidence. |
| `docs/13-operations.md` | Operations Runbook | Define alerts and first actions. Separate safe read-only checks from actions needing approval. |
| `docs/14-disaster-recovery.md` | Disaster Recovery | If applicable choose a 3-2-1-1-0 plan or document an alternative. Record restore time, integrity checks and observed errors; never infer recoverability from backups alone. |
