# Rule account: `.agents/skills/pursue-goal/SKILL.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
32 rules: 25 kept, 7 moved, 0 enforced by a check, 0 retired.


## (frontmatter)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | name: pursue-goal | kept | (opening): "name: pursue-goal" |
| 2 | description: Pursue an explicitly selected project research goal through governed study cycles. Start, inspect, pause, resume, cancel or revoke an exact local goal on explicit request. | kept | (opening): "description: Pursue an explicitly selected project research goal through governed study cycles. Start, inspect, pause, resume, cancel or revoke an exact local goal on explicit request." |

## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 3 | Read project SOUL, AGENTS, ROLE, SPECS and [goal policy](../../../Policies/goal-pursuit.md). | kept | Pursue goal: "Read it in full, with `SOUL.md`, `AGENTS.md`, `ROLE.md` and `SPECS.md`" |
| 4 | Apply [Compact English](../../../Policies/agent-markdown.md) when writing agent guidance. | moved | `AGENTS.md#standing-rules`: "Agent Markdown: read all of [Compact English policy](Policies/agent-markdown.md) before writing." |
| 5 | Before selecting scientific work, read applicable research and publication rules. | kept | Pursue goal: "before choosing scientific work, research and publication policies too." |
| 6 | For status, read exact goal with `scripts/goal_state.py` or `goal_cycle.inspect`. | kept | Command: "Status: `scripts/goal_state.py` or `goal_cycle.inspect` on exact goal." |
| 7 | Report current criterion, cycle, evidence, pending operation, next action and blocker. | kept | Command: "Report criterion, cycle, evidence, pending operation, next action and blocker." |
| 8 | Opening Codex, status and unrelated input leave goal dispatch dormant. | kept | What you judge: "Opening Codex, status or unrelated input starts nothing." |
| 9 | For start, resume or control, read [cycle contract](references/cycle-contract.md) and [goal state](references/goal-contract.md). | kept | Command: "Start, resume, control: [cycle contract](references/cycle-contract.md) and [goal state](references/goal-contract.md)." |
| 10 | Saved Codex goal can supply research brief. | kept | What you judge: "Saved Codex goal can serve as research brief" |
| 11 | Follow cycle contract to match active native selection and bind actual user start. | moved | `.agents/skills/pursue-goal/references/cycle-contract.md#start-from-an-active-codex-goal`: "The adapter matches the current root chat, its latest native goal notification and the active readback." |
| 12 | Use unchanged brief selected in goal editor directly. | kept | What you judge: "Saved Codex goal can serve as research brief: use it unchanged." |
| 13 | Director formulates and runs subsequent prompts. | moved | `.agents/skills/pursue-goal/references/cycle-contract.md#start-from-an-active-codex-goal`: "the Director formulates the project scope from the selected text and records its generated instructions in the project goal or study handoff. && Continue the next eligible cycle without another user prompt." |
| 14 | Use role owner to select `goal-manager` in host mode and read both exact files. | kept | What you judge: "Project Director stays host in `goal-manager` role, selected with [roles skill](../manage-subagent-roles/SKILL.md#select-the-goal-host)" |
| 15 | Project Director remains host. | kept | What you judge: "Project Director stays host" |
| 16 | Use actual native tools for each separate assignment. | kept | What you judge: "each assignment gets its own native agent." |
| 17 | Work through existing owners and reopen their exact results. | moved | `Policies/goal-pursuit.md#research-cycle`: "Accept results through their current owners with attributable evidence." |
| 18 | Continue same active session while justified next study fits mandate. | kept | What you judge: "Continue in same session while justified study fits mandate" |
| 19 | On Codex goal-triggered turn, reopen active goal and take its saved next action. | kept | What you judge: "on goal-triggered turn, take saved next action." |
| 20 | Host checks original user selection and intervening native turns. | moved | `.agents/skills/pursue-goal/references/cycle-contract.md#continue-a-goal-triggered-turn`: "The host joins the original human selection to the desktop's consecutive goal-triggered turns in the same chat, app process and boot. && intervening human turn" |
| 21 | Pause new dispatch when user stops goal or material gate is held. | kept | What you judge: "User stops goal, or material gate is held: no new dispatch" |
| 22 | Reconcile admitted effects before retry or transfer. | kept | What you judge: "settle effects already admitted before retry or transfer." |
| 23 | Use explicit resume after application closure, reboot or loss of session continuity. | kept | What you judge: "After closed app, reboot or lost session only user's explicit resume counts." |
| 24 | User's `Resume` reuses matching saved Codex goal and mandate. | kept | What you judge: "`Resume` reuses matching saved goal and mandate" |
| 25 | When user links saved pause checkpoint after `Resume from`, verify its exact revision in same project and chat. | kept | What you judge: "`Resume from` names checkpoint whose revision, project and chat you verify." |
| 26 | Follow [delivery contract](references/selected-delivery.md) for Git work. | kept | Command: "Git: [delivery contract](references/selected-delivery.md)." |
| 27 | Use [project commit](../project-commit/SKILL.md) for local commit only when unfinished Task needs it. | kept | Command: "[Project commit](../project-commit/SKILL.md) when unfinished Task needs local commit" |
| 28 | After Task manager records completion, use [project commit and push](../project-commit-push/SKILL.md) for authorized destination. | kept | Command: "after its manager records completion, [project commit and push](../project-commit-push/SKILL.md) to authorized destination." |
| 29 | Reuse completed reviews and reopen remote ref. | moved | `.agents/skills/pursue-goal/references/selected-delivery.md#select-the-git-workflow`: "Reuse eligible reviews and keep normal Git hooks && Reopen the selected remote ref and retain its receipt for plan closeout." |
| 30 | Retain any separate editor instruction with its own receipt and keep scientific scope. | moved | `.agents/skills/pursue-goal/references/cycle-contract.md#continue-a-goal-triggered-turn`: "It retains the original scientific grant and records the delivery instruction with its own provenance." |
| 31 | Evaluate every original criterion with current evidence and independent assessment. | kept | What you judge: "Each original criterion has current evidence and independent assessment." |
| 32 | Keep scientific acceptance, local publication, Git delivery and Task or plan completion with their own owners. | kept | What you judge: "Scientific acceptance, local publication, Git delivery, Task and plan completion keep their owners." |
