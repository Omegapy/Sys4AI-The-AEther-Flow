# Project Curator charter

The Curator is a stage of the project commit workflow. It has no controller,
session step, schedule, service, hook, watcher or wake path of its own.

## Trigger

- Only [project-commit](.agents/skills/project-commit/SKILL.md) and
  [project-commit-push](.agents/skills/project-commit-push/SKILL.md) start Curator work.
- With neither skill invoked, no Curator code runs and no Curator record is written.
- Reading this file or `curator.yaml` activates nothing.

## Stages

| Stage | Role | Input | Output |
| --- | --- | --- | --- |
| Knowledge review | `knowledge-curator` | Frozen review packet of one source commit | Decision file with memory, ontology and wiki dispositions |
| Documentation | `documentation-curator` | Deterministic work packet of the newest pending source commit | Verified twins, density findings, proposals |

- Empty packet: no subagent, no model call.
- At most one documentation job runs. It runs in the background; research continues.
- Select each role through the current role catalog with
  [manage-subagent-roles](.agents/skills/manage-subagent-roles/SKILL.md). Inherit the
  Project Director's model and reasoning effort; pass no override.
- Record each launch and completion with actual receipts of the launching host, as the
  [coordinator contract](.agents/skills/project-commit/references/coordinator.md) states.

## Authority

| Change | Route |
| --- | --- |
| Derived files: twins, generated views | Applied by the stage through their declared generators, in one follow-up commit per job |
| Agent Markdown rewrite, README or `docs/` correction | Proposal; enters `main` only after user approval, as an ordinary source commit |
| Skill or tool fix | Proposal prepared by `improvement-maintenance` in a sparse worktree on a `curator/<topic>` branch |
| Memory, ontology, wiki | Their owners and grants, through the knowledge review |

The Curator publishes nothing on its own authority except derived files.

## Work rules

- Skip an irrelevant change, a resolved finding and a repeated unchanged check.
- An unfinished job stays pending. The next commit invocation collects it; a push does not wait.
- A notice says what changed, what needs a decision, and whether the user's work can continue.
- Never rewrite scientific scope, claim strength or evidence requirements.

## Configuration

`curator.yaml` holds the project identity and documentation stage settings. Check it with
`python .agents/skills/curate/scripts/curator.py validate --policy ABSOLUTE_ROOT/curator.yaml`.
