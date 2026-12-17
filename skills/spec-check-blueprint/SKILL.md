---
name: spec-check-blueprint
description: Plan and validate a project blueprint with requirements, design, architecture, phased tasks, acceptance checks, and release readiness. Use for new products, MVP planning, documenting an existing codebase, or reviewing a release; skip routine changes with an adequate existing plan.
---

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
