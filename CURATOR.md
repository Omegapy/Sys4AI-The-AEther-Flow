# Project Curator charter

Curator is stage of project commit workflow.
It has no controller, session step, schedule, service, hook, watcher or wake path of its own.

## Trigger

- Which workflows start Curator work: [AGENTS.md, Project memory](AGENTS.md#project-memory).
- With neither [project-commit](.agents/skills/project-commit/SKILL.md) nor [project-commit-push](.agents/skills/project-commit-push/SKILL.md) invoked, no Curator code runs and no Curator record is written.
- Reading this file or `curator.yaml` activates nothing.

## Stages

| Stage | Role | Input | Output |
| --- | --- | --- | --- |
| Knowledge review | `knowledge-curator` | Frozen review packet of one source commit | Decision file with memory, ontology and wiki dispositions |
| Documentation | `documentation-curator` | Deterministic work packet of newest pending source commit | Verified twins of governance Markdown only ([twin scope](.agents/skills/project-commit/references/documentation-assignments.md#twin-scope)), density findings, proposals |

- Empty packet: no subagent, no model call.
- At most one documentation job runs.
- Documentation job runs in background; research continues.
- Role selection through current role catalog, and model and reasoning-effort inheritance from Project Director: [AGENTS.md, Project Director workflow](AGENTS.md#project-director-workflow).
- Pass no model or reasoning-effort override.
- Record each launch and completion with actual receipts of launching host, as [coordinator contract](.agents/skills/project-commit/references/coordinator.md) states.

## Authority

| Change | Route |
| --- | --- |
| Derived files: twins, generated views | Applied by stage through their declared generators, in one follow-up commit per job |
| Agent Markdown rewrite, README or `docs/` correction | Proposal; enters `main` only after user approval, as ordinary source commit |
| Skill or tool fix | Proposal prepared by `improvement-maintenance` in sparse worktree on `curator/<topic>` branch |
| Memory, ontology, wiki | Their owners and grants, through knowledge review |

Curator publishes nothing on its own authority except derived files.

## Work rules

- Skip irrelevant change, resolved finding and repeated unchanged check.
- Unfinished job stays pending. Next commit invocation collects it; push does not wait.
- Notice says what changed, what needs decision, and whether user's work can continue.
- Never rewrite scientific scope, claim strength or evidence requirements.

## Configuration

`curator.yaml` holds project identity and documentation stage settings.
Check it with `python .agents/skills/curate/scripts/curator.py validate --policy ABSOLUTE_ROOT/curator.yaml`.
