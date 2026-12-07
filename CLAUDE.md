# CLAUDE.md

Claude Code entry point for this project. The project is shared by Claude and
OpenAI (Codex) agents. [AGENTS.md](./AGENTS.md) is the single source of
project guidance for both. This file only adapts that guidance to Claude Code.
Do not copy rules from AGENTS.md into this file; edit AGENTS.md instead.

@AGENTS.md

## Shared assets

- Skills live in `.agents/skills/` and stay there. `.claude/skills` is a
  symlink to `../.agents/skills`, so Claude Code discovers the same skills.
  Add, edit or delete skills only under `.agents/skills/`.
- `agents/openai.yaml` inside a skill is Codex metadata. Claude ignores it,
  except for the explicit-only rule below.
- Role pairs in `Roles/<role>/` (`AGENTS.md` + `ROLE.md`) and any nested
  `AGENTS.md` are not auto-loaded by Claude Code. Read them explicitly when a
  workflow, role or directory requires them.
- Task, TRD, plan, memory, ontology and goal state is shared on disk. Claude
  and Codex use the same helpers and records. Never fork state per vendor.

## Invoking skills

- `$skill-name` in project guidance means the Claude `/skill-name` command or
  the Skill tool with that name.
- These skills are explicit-only (`allow_implicit_invocation: false` for
  Codex). Use them only when the user names them: `task`, `agent-task`,
  `to-trd`, `to-implementation-plan`, `pursue-goal`.
- Run skill scripts with the project interpreter the skill names (for example
  `.venv*/bin/python`). Paths in skills are relative to the project root.

## Tool mapping

Guidance written for Codex names native tools. Use the Claude equivalents:

| Codex term | Claude Code |
|---|---|
| `spawn_agent` | Agent tool (fresh or `fork` subagent) |
| `send_message`, `followup_task` | SendMessage to the running agent |
| `list_agents` | ListAgents |
| `wait_agent` | wait for the agent's completion notification |
| `interrupt_agent` | TaskStop |
| `request_user_input` | AskUserQuestion |
| `update_plan` | the session task list |
| `apply_patch` | Edit / Write |

Model and effort inheritance: a Claude subagent inherits the session model when
no `model` override is passed. Pass no `model` or `effort` override to
role-based children. Record the actual session model as evidence.

## Codex-only receipt gates

Some helpers accept only Codex native receipts, for example
`{"tool":"collaboration.spawn_agent", ...}`. They include:

- `agent-task` orchestration (`orchestration_state.py`: manager launch,
  activation and team dispatch)
- `pursue-goal` native host (`goal_native_host.py`)
- `project-commit` reviewer flow (`project_commit_flow.py`,
  `project_commit_review_correction.py`)
- `ontology` proposal generation (`ontology_generation.py`)

Never fabricate, relabel or hand-write a Codex receipt from a Claude agent
result. When a step needs one, stop at that gate and tell the user. They can
run that step in Codex. Read-only status, list, show and validate commands,
and all skills without these gates, work normally in Claude Code.

## Claude Code specifics

- Claude's file memory under `~/.claude/` is separate from project `MEMORY/`.
  Project knowledge goes through the `memory` skill, never Claude memory.
- Do not commit `.claude/settings.local.json`. Shared Claude settings, if
  needed, go in `.claude/settings.json`.
