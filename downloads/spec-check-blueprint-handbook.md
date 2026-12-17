# Spec Check Blueprint — standalone handbook

Use this as your project planning procedure. Treat the following file sections as bundled references/templates, not as evidence. If you cannot access a repository, use only the supplied project files. Never claim a scaffold or test ran without observed execution.

# Spec Check Blueprint

Default to **Full** and **Plan** when the user asks for a complete blueprint. Use **Lite** when they ask for a small starter. Respond in the user's language. Do not confuse generated templates with approved project specifications.

## Discover before writing
Read applicable AGENTS.md, README, manifests, relevant code/tests and authoritative docs. Identify user goals, existing stack, constraints, environments, and owners. Mark Confirmed, Assumed and Unknown; resolve only consequential unknowns with the user. Link existing canonical docs instead of replacing or duplicating them. Preserve unrelated changes. 
   
Start with these five checks:
1. **Tujuan:** user and outcome in one sentence.
2. **Batasan:** scope, non-goals, stack and locked interfaces.
3. **Kasus gagal:** trigger, visible behavior, safe recovery.
4. **Contoh input dan output:** realistic synthetic success and failure.
5. **Cara mengetes selesai:** observable acceptance check with a command or user path.

## Select the mode
- **Plan:** generate and fill the project docs, not app code. See [workflow](references/workflow.md) and [the document catalog](references/catalog.md). For a new destination, optionally use `python3 scripts/scaffold.py <new-directory> --mode full`; for an existing repo incorporate just missing sections/files by hand. Templates are a starting point. Replace TBD with sourced facts, an owned unknown, or justified N/A.
- **Review:** inspect evidence and classify **PASS / FAIL / NOT RUN / BLOCKED / N/A**. Report why and the next action. Do not edit unless requested.
- **Execute:** act only within the implementation scope the user authorized after G1. Work through authorized phases in dependency order and record evidence. No external integrations, deploys or production data changes are authorized by this skill.

## Work within the available tools
The same workflow applies in a repository, native skill importer, or plain chat. If the agent lacks file access, ask for only the source files needed and return named Markdown documents rather than claiming writes. Use the optional scaffold only if it is present, a shell is available, and the target is a new directory. If shell or browser access is absent, mark the corresponding verification NOT RUN.

## Deliver and verify
Link each Must requirement (R-ID) to its acceptance (AC-ID) and phase (P-ID). Use project docs as the durable source of truth. A handoff includes phase, commit and environment when known, exact verified checks, unresolved decisions and one next action. Follow [the gate policy](references/gates.md) before executing or releasing. Use [this worked example](examples/appointment-reminders.md) for a concrete test and sign-off pattern. Do not mark a gate passed from prose alone.

---

# Bundled references and templates

## File: `assets/common/AGENTS.md`

# Repository guide

Read the applicable repository instructions and current status before proposing changes. Keep verified commands, stable boundaries, project decisions, and stage-specific approvals in their owning documents. Do not treat this starter as permission to publish or mutate infrastructure.

## Start here

- [Spec Check](docs/SPEC-CHECK.md)
- [Task phases](docs/TASKS.md)
- [Current status and handoff](docs/STATUS.md)

Use synthetic fixtures and update result, evidence, and the next action before handoff.

---

## File: `assets/common/docs/SPEC-CHECK.md`

# Spec Check

1. **Tujuan:** Who and what outcome, in one sentence.
2. **Batasan:** In/out of scope, stack, locked paths and interfaces.
3. **Kasus gagal:** Failure trigger, visible result, recovery and owner.
4. **Contoh input dan output:** Synthetic happy path and rejected input.
5. **Cara mengetes selesai:** Given/when/then, exact entry point and evidence.

| Requirement | Acceptance | Expected | Environment | Result |
| --- | --- | --- | --- | --- |
| R-NN | AC-NN | TBD | TBD | NOT RUN |

---

## File: `assets/common/docs/STATUS.md`

# Status

Current phase: P0 / Discovery. No implementation or runtime tests are assumed.

| Environment | Ref | Check | Result | Evidence |
| --- | --- | --- | --- | --- |
| TBD | TBD | Initial baseline | NOT RUN | TBD |

## Open decisions and blockers

Record who can resolve each blocker, and which phase is affected.

## Next action

Capture the five-point Spec Check and resolve the first blocking decision.

---

## File: `assets/common/docs/TASKS.md`

# Tasks

Track stable `P-NN`, `R-NN`, and `AC-NN` IDs. In full mode link each phase from [phase index](phases/README.md); in lite mode keep phases here and omit that link.

| Phase | Dependencies | Requirements | Checks | Status |
| --- | --- | --- | --- | --- |
| P-00 Discovery | None | Record project scope | Scope resolved or blockers listed | TODO |
| P-01 Specification | P-00 | Draft R-IDs | Spec and G1 sign-off | TODO |

Add real implementation phases, each with touched paths, exit criteria and explicit exclusions. Use TODO, IN PROGRESS, BLOCKED, DONE.

---

## File: `assets/full/docs/00-index.md`

# Project Index & Sign-off

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Which document owns each decision? For approvals record actor, date, scope and evidence; default Pending.

## Source map

TBD: complete from verified inputs or record why this section does not apply.

## Decision log

TBD: complete from verified inputs or record why this section does not apply.

## Requirement-to-phase matrix

TBD: complete from verified inputs or record why this section does not apply.

## Approval history

TBD: complete from verified inputs or record why this section does not apply.

## Open decisions

TBD: complete from verified inputs or record why this section does not apply.

## Canonical project documents

- [Business Requirements](01-brd.md)
- [Product Requirements](02-prd.md)
- [Software Requirements](03-srs.md)
- [System Architecture](04-architecture.md)
- [High-Level Design](05-high-level-design.md)
- [Low-Level Design](06-low-level-design.md)
- [Data Design & ERD](07-data-design.md)
- [API Specification](08-api-spec.md)
- [UI/UX Specification](09-design.md)
- [Technical Design & Decisions](10-technical-design.md)
- [Test Plan](11-test-plan.md)
- [Deployment & Rollback](12-deployment.md)
- [Operations Runbook](13-operations.md)
- [Disaster Recovery](14-disaster-recovery.md)
- [Roles and agent playbooks](agents/README.md)
- [Phases](phases/README.md)
- [Tasks](TASKS.md) · [Status](STATUS.md) · [Spec Check](SPEC-CHECK.md)

## Sign-off record

| Gate | Scope | Approver | Date | Evidence | Verdict |
| --- | --- | --- | --- | --- | --- |
| G1 | Specification before coding | TBD | TBD | TBD | PENDING |
| G2 | Release readiness and approval | TBD | TBD | TBD | PENDING |
| G3 | Production verification | TBD | TBD | TBD | PENDING |

---

## File: `assets/full/docs/01-brd.md`

# Business Requirements

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Separate measured baseline from target; assign an owner and measurement date.

## Business problem

TBD: complete from verified inputs or record why this section does not apply.

## Stakeholders and sponsor

TBD: complete from verified inputs or record why this section does not apply.

## Current workflow

TBD: complete from verified inputs or record why this section does not apply.

## Expected value

TBD: complete from verified inputs or record why this section does not apply.

## Constraints and exclusions

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/02-prd.md`

# Product Requirements

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Assign R-IDs and map each Must to AC-IDs; include one failure journey.

## Audience and jobs

TBD: complete from verified inputs or record why this section does not apply.

## User journeys

TBD: complete from verified inputs or record why this section does not apply.

## Must/Should/Later

TBD: complete from verified inputs or record why this section does not apply.

## MVP and non-goals

TBD: complete from verified inputs or record why this section does not apply.

## Success metrics

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/03-srs.md`

# Software Requirements

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Write input, preconditions, output, timeout and negative cases. Apply the five-point check.

## Functional behavior

TBD: complete from verified inputs or record why this section does not apply.

## Non-functional targets

TBD: complete from verified inputs or record why this section does not apply.

## External interfaces

TBD: complete from verified inputs or record why this section does not apply.

## Failure and recovery behavior

TBD: complete from verified inputs or record why this section does not apply.

## Spec Check

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/04-architecture.md`

# System Architecture

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Annotate who calls each boundary, which data crosses, and which identity is used.

## System context

TBD: complete from verified inputs or record why this section does not apply.

## Deployment boundaries

TBD: complete from verified inputs or record why this section does not apply.

## Data flow and trust boundaries

TBD: complete from verified inputs or record why this section does not apply.

## Decisions and alternatives

TBD: complete from verified inputs or record why this section does not apply.

## Risks

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/05-high-level-design.md`

# High-Level Design

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Draw success and one degraded sequence; indicate sync vs async and who owns retries.

## Components and responsibilities

TBD: complete from verified inputs or record why this section does not apply.

## Sequence diagrams

TBD: complete from verified inputs or record why this section does not apply.

## Integration contracts

TBD: complete from verified inputs or record why this section does not apply.

## Ownership map

TBD: complete from verified inputs or record why this section does not apply.

## Change impact

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/06-low-level-design.md`

# Low-Level Design

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Specify idempotency, timeout and failure behavior only where they change the outcome.

## Module boundaries

TBD: complete from verified inputs or record why this section does not apply.

## State transitions

TBD: complete from verified inputs or record why this section does not apply.

## Validation rules

TBD: complete from verified inputs or record why this section does not apply.

## Retries/concurrency

TBD: complete from verified inputs or record why this section does not apply.

## Compatibility

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/07-data-design.md`

# Data Design & ERD

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Include ERD cardinalities and invariants. For relational workloads assess 3NF/BCNF; justify exceptions with evidence.

## Entities and relations

TBD: complete from verified inputs or record why this section does not apply.

## Keys and indexes

TBD: complete from verified inputs or record why this section does not apply.

## Lifecycle and retention

TBD: complete from verified inputs or record why this section does not apply.

## Tenancy and isolation

TBD: complete from verified inputs or record why this section does not apply.

## Migrations

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/08-api-spec.md`

# API Specification

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: For each public operation include synthetic success and error examples, status, auth and compatibility.

## Interfaces and versioning

TBD: complete from verified inputs or record why this section does not apply.

## Auth and scope

TBD: complete from verified inputs or record why this section does not apply.

## Requests and responses

TBD: complete from verified inputs or record why this section does not apply.

## Error catalog

TBD: complete from verified inputs or record why this section does not apply.

## Limits and retries

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/09-design.md`

# UI/UX Specification

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Cover loading, empty, error and success as applicable, plus keyboard order and mobile behavior. Mark UI-less projects N/A.

## Information architecture

TBD: complete from verified inputs or record why this section does not apply.

## User flows

TBD: complete from verified inputs or record why this section does not apply.

## Components and states

TBD: complete from verified inputs or record why this section does not apply.

## Responsive and accessibility

TBD: complete from verified inputs or record why this section does not apply.

## Evidence and review

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/10-technical-design.md`

# Technical Design & Decisions

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Record options rejected, why, owner, and what signal warrants revisiting.

## Engineering tradeoffs

TBD: complete from verified inputs or record why this section does not apply.

## Dependency constraints

TBD: complete from verified inputs or record why this section does not apply.

## Observability

TBD: complete from verified inputs or record why this section does not apply.

## Failure containment

TBD: complete from verified inputs or record why this section does not apply.

## ADRs

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/11-test-plan.md`

# Test Plan

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Each check has AC-ID, R-ID, command or manual path, expected result, status and evidence pointer.

## Traceability matrix

TBD: complete from verified inputs or record why this section does not apply.

## Fixtures and environments

TBD: complete from verified inputs or record why this section does not apply.

## Test levels

TBD: complete from verified inputs or record why this section does not apply.

## Negative scenarios

TBD: complete from verified inputs or record why this section does not apply.

## Exit criteria

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/12-deployment.md`

# Deployment & Rollback

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Pin release identity. Record who may deploy, recovery thresholds, commands or runbook links, and required evidence.

## Environment matrix

TBD: complete from verified inputs or record why this section does not apply.

## CI/CD checkpoints

TBD: complete from verified inputs or record why this section does not apply.

## Config and secrets ownership

TBD: complete from verified inputs or record why this section does not apply.

## Migration sequence

TBD: complete from verified inputs or record why this section does not apply.

## Rollback and health checks

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/13-operations.md`

# Operations Runbook

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: Define alerts and first actions. Separate safe read-only checks from actions needing approval.

## Ownership and escalation

TBD: complete from verified inputs or record why this section does not apply.

## Health and diagnostics

TBD: complete from verified inputs or record why this section does not apply.

## Incident triage

TBD: complete from verified inputs or record why this section does not apply.

## Routine checks

TBD: complete from verified inputs or record why this section does not apply.

## Communication and handoff

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/14-disaster-recovery.md`

# Disaster Recovery

Status: DRAFT • Owner: TBD • Evidence: not yet collected

> Authoring check: If applicable choose a 3-2-1-1-0 plan or document an alternative. Record restore time, integrity checks and observed errors; never infer recoverability from backups alone.

## Service priorities

TBD: complete from verified inputs or record why this section does not apply.

## RPO and RTO

TBD: complete from verified inputs or record why this section does not apply.

## Backup design

TBD: complete from verified inputs or record why this section does not apply.

## Restore rehearsal

TBD: complete from verified inputs or record why this section does not apply.

## Recovery evidence

TBD: complete from verified inputs or record why this section does not apply.

---

## File: `assets/full/docs/agents/00-project-rules.md`

# Project Rules

## Inputs
Scope, decisions, data restrictions, escalation.

## Work
Identify governing instructions and protected paths.

## Required handoff
Scope and unresolved approvals. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Cannot approve its own exception.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/01-system-overview.md`

# System Overview

## Inputs
Product purpose, entry points, domain vocabulary.

## Work
Map user entry points to source owners.

## Required handoff
A source-linked orientation. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Do not restate implementation contracts.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/02-architecture.md`

# Architecture Index

## Inputs
Links to architecture, HLD, LLD, data and ADRs.

## Work
Locate the owning design and verify its freshness.

## Required handoff
Canonical links and conflicts. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Do not create a second source of truth.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/03-orchestrator.md`

# Orchestrator

## Inputs
Authorized work, phase and dependencies.

## Work
Sequence tasks and reconcile conflicting evidence.

## Required handoff
One phase verdict and next step. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No cross-phase override.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/04-planner.md`

# Planner

## Inputs
Brief, existing docs and constraints.

## Work
Translate Musts into ordered phases with checks.

## Required handoff
Dependency graph and R/AC/P mapping. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No implementation or invented facts.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/05-architect.md`

# Architect

## Inputs
Workload, integrations, constraints.

## Work
Compare alternatives and document tradeoffs.

## Required handoff
Diagram, ADR and open risks. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No infrastructure provisioning.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/06-backend.md`

# Backend

## Inputs
Contracts, state, and data ownership.

## Work
Implement the approved server change and verify failure paths.

## Required handoff
Contract checks and migration implications. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No unauthorized schema or production mutation.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/07-frontend.md`

# Frontend

## Inputs
Approved flow, states and UI spec.

## Work
Implement the exact surface; check accessibility and responsive behavior.

## Required handoff
Browser and keyboard evidence. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No unrelated redesign.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/08-qa.md`

# QA

## Inputs
Acceptance IDs, build and synthetic fixtures.

## Work
Run checks from user entry points; preserve negative cases.

## Required handoff
Observed verdicts and reproducibility notes. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Cannot waive failure or mark unrun tests passed.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/09-debug.md`

# Debug

## Inputs
Symptoms, expected contract, environment.

## Work
Isolate the fault and verify a narrow fix.

## Required handoff
Cause, regression coverage and limits. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Do not change unrelated code or real customer data.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/10-security.md`

# Security Review

## Inputs
Threat model, diff, and intended permissions.

## Work
Review defensive controls and handling of auth, secrets and data.

## Required handoff
Findings with severity, owner, and remediation. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No exploit creation or tests against live targets.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/11-devops.md`

# DevOps

## Inputs
Approved release plan, artifact, rollback.

## Work
Check staging, configuration and change boundaries.

## Required handoff
Artifact identity, rollout evidence and rollback readiness. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No production change without explicit approval.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/12-reporter.md`

# Reporter

## Inputs
Actual check outputs and known gaps.

## Work
Distinguish observed result from inference.

## Required handoff
Concise verdict, blockers and next action. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Do not embellish results.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/13-communication.md`

# Agent Communication

## Inputs
Task, owner, scope, fixtures and validity window.

## Work
Use a handoff with paths, decisions, evidence and unknowns.

## Required handoff
A reproducible handoff. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Avoid sharing secrets or private input.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/14-project-memory.md`

# Project Memory

## Inputs
Latest decisions and phase evidence.

## Work
Update STATUS and archive superseded assumptions in owning docs.

## Required handoff
A fresh next action and decision provenance. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No duplicate task tracker.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/15-workflow.md`

# Workflow

## Inputs
Mode, authorized work and gate status.

## Work
Move from discovery to spec, phases, release, and follow-up.

## Required handoff
State and gate decision. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No automatic release.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/16-repository.md`

# Repository Map

## Inputs
Tree, manifests and existing conventions.

## Work
Map file ownership and test entry points.

## Required handoff
Paths and their owners or Unknown. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Do not assume a framework.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/17-coding-standard.md`

# Coding Standard

## Inputs
Existing lint, formatting and established conventions.

## Work
Identify existing conventions and only justified exceptions.

## Required handoff
Commands and scoped exceptions. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
Do not replace project conventions.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/18-testing-standard.md`

# Testing Standard

## Inputs
Checks, fixtures and environments.

## Work
Define status labels and evidence expectations.

## Required handoff
Verification commands and outcome vocabulary. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No simulated result reported as production evidence.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/19-deployment.md`

# Deployment Index

## Inputs
Links to release, operations and recovery docs.

## Work
Confirm environment and canonical runbook pointers.

## Required handoff
Release and rollback links. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No parallel duplicate runbook.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/20-roadmap.md`

# Roadmap

## Inputs
User priorities and phase dependencies.

## Work
Sequence approved milestones and separate deferred work.

## Required handoff
Milestones with evidence and ownership. Include affected paths, observed evidence, unknowns, and the next action owner.

## Boundary
No invented deadlines.

Start from [the project index](../00-index.md) and read [current status](../STATUS.md). Do not infer approval from this playbook.

---

## File: `assets/full/docs/agents/README.md`

# Agent playbooks

Use only the playbooks the current phase needs; these are responsibility checklists, not a requirement to spawn 21 agents.

- [Project Rules](00-project-rules.md)
- [System Overview](01-system-overview.md)
- [Architecture Index](02-architecture.md)
- [Orchestrator](03-orchestrator.md)
- [Planner](04-planner.md)
- [Architect](05-architect.md)
- [Backend](06-backend.md)
- [Frontend](07-frontend.md)
- [QA](08-qa.md)
- [Debug](09-debug.md)
- [Security Review](10-security.md)
- [DevOps](11-devops.md)
- [Reporter](12-reporter.md)
- [Agent Communication](13-communication.md)
- [Project Memory](14-project-memory.md)
- [Workflow](15-workflow.md)
- [Repository Map](16-repository.md)
- [Coding Standard](17-coding-standard.md)
- [Testing Standard](18-testing-standard.md)
- [Deployment Index](19-deployment.md)
- [Roadmap](20-roadmap.md)

---

## File: `assets/full/docs/phases/README.md`

# Execution phases

P-00 discovery → P-01 scaffolding → P-02 specification and G1 → P-03 phase breakdown → P-04 approved implementation increments → P-05 G2 release decision → P-06 G3 production verification.

These are process stages, not fixed implementation increments. Add one file per implementation increment using [the phase template](TEMPLATE.md) and record it in [TASKS](../TASKS.md). A blocked dependency blocks its dependants; independent approved increments can still proceed.

---

## File: `assets/full/docs/phases/TEMPLATE.md`

# P-NN: Phase title

## Entry
Approved requirement IDs, dependent phase verdicts, environment and intended branch.

## Changes
In/out paths and contracts; ordered tasks; migration and rollback implications.

## Verification
Include acceptance IDs, command or user path, result environment and evidence. Treat NOT RUN separately from FAIL.

## Exit
Record verdict, blockers, who resolves them, and next authorized action in [STATUS](../STATUS.md).

---

## File: `assets/lite/docs/PRD.md`

# PRD

## User, problem and success
TBD. Name the user and outcome. Define how the outcome will be measured.

## Scope and flow
TBD. Give one normal flow, one failure, non-goals and the first milestone.

## Requirements
Assign stable R-IDs, mark Must/Should/Later, and link each Must to an acceptance check in [SPEC-CHECK](SPEC-CHECK.md).

---

## File: `examples/appointment-reminders.md`

# Worked example: dental appointment-reminder preview

Synthetic example, not a tested product. An operator previews and copies a reminder; no real patient data, accounts, database or automatic delivery. Record those exclusions in PRD, architecture, the data design and release plan instead of pretending each is a new subsystem. Core docs may use a justified N/A; no fake backup or SSO evidence is expected.

## Spec Check and traceability

| Point | Example |
| --- | --- |
| Tujuan | Clinic staff can preview a correct reminder before copying it. |
| Batasan | Local transient form, Indonesian, no storage or messaging. |
| Kasus gagal | Missing time disables Copy; write-denied clipboard still offers manual selection. |
| Contoh input dan output | Demo, 20 December 2026 at 09.00 WIB → “Halo Demo, pengingat janji temu Anda 20 Desember 2026 pukul 09.00 WIB.” Missing time → “Isi jam janji temu.” |
| Cara mengetes selesai | Run AC-01–03 on the preview with synthetic inputs. No real patient or chat account. |

| ID | Requirement | Verification | Phase |
| --- | --- | --- | --- |
| R-01 | Preview valid date/time; reject missing time | AC-01 valid exact preview; AC-02 missing time shows error and disables copy | P-01 |
| R-02 | Copy or manually select the valid text | AC-03 test scoped browser permission denied, then verify manual selection; separately verify successful copy in the same check | P-02 after P-01 |

G1: PENDING product review at this doc revision. AC-01–03: NOT RUN. G2/G3: PENDING. First action: confirm locale/timezone and exact fallback behavior; then authorize P-01. No launch evidence is implied.

---

## File: `references/catalog.md`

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

---

## File: `references/gates.md`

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

---

## File: `references/workflow.md`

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
