# Spec Check Blueprint

A repository-first skill for turning a product brief or an existing codebase into a documented, verifiable project plan. The Full edition is inspired by [ZeeMaicee’s Project Blueprint](https://github.com/ZeeMaicee/project-blueprint). The templates, workflow wording, and implementation in this package were written independently.

## Full or Lite

| Mode | Contents |
| --- | --- |
| Full (default) | 15 core documentation templates (including the index), 21 role/workflow playbooks, phase template and index, AGENTS.md, Spec Check, task tracker, status, and .env.example/.gitignore starter files |
| Lite | 5 templates: AGENTS.md, PRD, Spec Check, TASKS and STATUS |

Full covers business, product, specifications, architecture (high/low level), data/ERD, API, UI/UX, engineering decisions, QA, release, operations and disaster recovery. Entries must be filled for the actual project; human sign-off and production tests cannot be generated from a template.

## Use in any agent

Read [INSTALL.md](INSTALL.md) for Codex, Claude Code, Gemini CLI, Copilot, OpenCode and chat/web fallback. Agent Skills discovery is optional; cite the path to SKILL.md when your agent does not auto-load it.

For a **new** project folder (optional, Python 3 standard library only), run `python3 scripts/scaffold.py ./new-project --mode full` from the skill folder. Add `--dry-run` to preview paths. For existing repos, merge only missing information; the scaffold refuses existing destinations.

## Validation

Run `python3 -m unittest discover -s scripts -p 'test_*.py'` to check the scaffold.
