---
name: pursue-goal
description: Pursue an explicitly selected project research goal through governed study cycles. Start, inspect, pause, resume, cancel or revoke an exact local goal on explicit request.
---

# Pursue goal

Pursue one research goal that user selected, study after study, under [goal policy](../../../Policies/goal-pursuit.md).
Read it in full, with `SOUL.md`, `AGENTS.md`, `ROLE.md` and `SPECS.md`; before choosing scientific work, research and publication policies too.

## Command

- Status: `scripts/goal_state.py` or `goal_cycle.inspect` on exact goal.
  Report criterion, cycle, evidence, pending operation, next action and blocker.
- Start, resume, control: [cycle contract](references/cycle-contract.md) and [goal state](references/goal-contract.md).
- Git: [delivery contract](references/selected-delivery.md).
  [Project commit](../project-commit/SKILL.md) when unfinished Task needs local commit; after its manager records completion, [project commit and push](../project-commit-push/SKILL.md) to authorized destination.

## What script checks

User's actual start, mandate and its limits, host session and role, goal revision, order of cycle, unchanged evidence files.

## What you judge

- Start. Opening Codex, status or unrelated input starts nothing.
  Saved Codex goal can serve as research brief: use it unchanged.
- Host. Project Director stays host in `goal-manager` role, selected with [roles skill](../manage-subagent-roles/SKILL.md#select-the-goal-host); each assignment gets its own native agent.
- Next study. Continue in same session while justified study fits mandate; on goal-triggered turn, take saved next action.
- Stop. User stops goal, or material gate is held: no new dispatch, and settle effects already admitted before retry or transfer.
- Resume. After closed app, reboot or lost session only user's explicit resume counts.
  `Resume` reuses matching saved goal and mandate; `Resume from` names checkpoint whose revision, project and chat you verify.
- Done. Each original criterion has current evidence and independent assessment.
  Scientific acceptance, local publication, Git delivery, Task and plan completion keep their owners.
