# Gates and evidence

Verdicts: PASS (observed), FAIL (observed mismatch), NOT RUN, BLOCKED (named prerequisite), or N/A (reason). Save commands/paths and results with commit, environment, and date. A missing test, a pending exception, or a checkbox alone is not a pass.

## G1: Before coding

- Business objective, scoped flows and exclusions approved by the product owner.
- Security/data boundaries, relevant contracts and handling of failure reviewed; synthetic input available.
- Each Must links a phase and objective check. Resolve blockers and record approved doc revision and scope in the index.
- When a requirement changes materially, re-review that portion before implementing it.

## G2: Before production

- Preview and exact release artifact identified. Run applicable build, test, user-flow and defensive checks.
- Document least-privilege grants, service/user identity separation, MFA for privileged access, secret storage/rotation, and checks for accidental credential exposure where relevant. No credentials in artifacts or reports.
- Cover data minimization, tenant isolation, auth failure, error visibility and limits where relevant. For relational models document normal form decisions, including any deliberate denormalization.
- Define health criteria, rollback owner and safe migration/restore approach. For recoverable persistent data, evaluate backups with 3 copies, 2 media types, 1 offsite, 1 immutable/offline, and a tested restore with 0 observed errors; use an explicitly justified alternative if applicable. Verify access separation and restoration to a non-production destination where feasible.
- Get explicit approval to release. Neither merging nor a green CI run authorizes deployment.

## G3: After authorized production release

- Verify deployed revision, public critical path and configured observability using read-only or authorized synthetic checks.
- For systems with recovery obligations, record current restore evidence, actual duration/point vs RTO/RPO, integrity and errors. No restore into live production from this checklist alone. If the release fails the agreed health bar, report the regression and use only the authorized rollback procedure.
- Leave an owner and next action for every outstanding issue; report N/A when a control is genuinely irrelevant.
