# Changes for the depot

This list names five changes that would make the agents' guidance lighter still. This work could not make them: each needs a script or template that other parts of the system recognize only by its exact bytes, or a file of another project. Nothing here has been done. The list is for whoever next works in the depot, the Sys4AI source project (`/Volumes/P-SSD/AngryOwl/Sys4AI`) that holds the shared skills, the Template for new projects and the setup program.

## What blocks them

| Pin | Where it is | What happens when a pinned file changes |
| --- | --- | --- |
| Owner profile `current-approved-research-pdf-v1` | `.agents/skills/collaborate/scripts/collaboration_task.py`; it lists 26 files with their SHA-256, among them `task_state.py`, `orchestration_state.py` and `role_catalog.py` | Task collaboration, the shared board of a Task's agents, stops for every Task |
| Project app list | `.agents/skills/ontology/assets/project-app/owner-compatibility.json`; it lists the same helper scripts, the memory scripts and the two role templates | The Project app no longer shows that skill's records, such as Tasks, roles or memory notes |

Changing a pinned file therefore means changing it in the depot, reviewing it, and adding the new SHA-256 to both lists in the same release.

## 1. Ask less of a role file

- **Files.** `.agents/skills/manage-subagent-roles/scripts/role_catalog.py`, lines 41 to 81, and the templates in `.agents/skills/manage-subagent-roles/assets/role-bundle/`.
- **Pin.** `role_catalog.py` is in both lists, the two templates `AGENTS.md.template` and `ROLE.md.template` in the Project app list.
- **Change.** Every `ROLE.md` must have twelve headings with text under each, and every role `AGENTS.md` three headings and seven fixed phrases. Ask for the five that differ from role to role (purpose, when to use it, what it needs, what it returns, what it may not do), and let all roles share one instruction sheet in `Roles/`.
- **What the project could then remove.** Eleven of the twelve role `AGENTS.md` files, and the headings in each `ROLE.md` that have nothing of their own to say. These files hold nearly all the passages that the duplicate report still lists.

## 2. Rename "Required Codex skills"

- **Files.** `role_catalog.py`, line 46, and `ROLE.md.template`.
- **Pin.** Both lists, as in item 1.
- **Change.** Call the heading "Required skills". Claude Code agents read these files too.
- **What the project could then remove.** The heading that is wrong for half its readers, in twelve files.

## 3. Let the four most common refusals say what to do next

Each of these helpers says what is wrong but not what to do. Until it does, one sentence of guidance has to say it.

| Refusal | Message today | Where | What it should add | What the project could then remove |
| --- | --- | --- | --- | --- |
| Stale revision | `REVISION_CONFLICT`: "Expected revision does not match canonical state." | `task_state.py`, lines 2481 and 3333 | "Show the Task again and repeat the change on revision N." The helper already knows N. | That row of the error table in the `agent-task` skill |
| Wrong writer | `ORCH_WRITER`: "Actor is not the sole canonical writer." | `orchestration_state.py`, lines 2758 and 3080 | Who the writer is, and "give your evidence to it". | The same table's row, and the sentence in `task-manager/AGENTS.md` about matching one's own ID |
| Missing or expired grant | `grant_expired`, `publisher_forbidden` | `ontology_authority.py`, lines 119 to 139; `memory_publish.py`, lines 70 to 124 | Which command makes the grant, who may make it, and how long it lasts. | Most of the grant steps in the references of the `ontology` and `memory` skills |
| Invalid role pair | `ORCH_ROLE_PAIR`: "Role must be the exact current Roles pair; lowercase paths are historical provenance only." | `orchestration_state.py`, lines 2501 and 2521 | "List the roles again and use the two paths shown." | The sentence in the `task` skill that asks for a fresh catalog before each assignment |

`task_state.py` and `orchestration_state.py` are in both lists and `memory_publish.py` is in the Project app list. `ontology_authority.py` is in neither; it is on this list because this work changes no helper script.

## 4. Other refusals found while the Task guidance was shortened

Phase 6 removed sentences that only repeated a check of the two Task helpers. Where the helper's message doesn't tell the agent what to do, one sentence of guidance stayed. These are those cases. Both files are in both lists of pins.

In `orchestration_state.py`:

| Refusal and line | What the message should add | What the project could then remove |
| --- | --- | --- |
| `ORCH_DEPENDENCY` (2717), `ORCH_DEPENDENCY_CYCLE` (2712), `ORCH_DEPENDENCY_PENDING` (2852), `ORCH_DEPENDENCY_CHANGED` (2855) | Which subtasks, and "correct the baseline, or verify that subtask first" | Their row in the error table of the `agent-task` skill |
| `ORCH_ROLE_CHANGED` (3149), `ORCH_PRODUCER` (2862), `ORCH_VERSION` (2571) | The next step that the table gives today | Their rows in the same table |
| `ORCH_CATEGORY` (2683), `ORCH_CAPABILITY` (2491), `ORCH_SETTINGS` (2979), `ORCH_PATH` (123) | Which field is wrong, and what it accepts | The sentences of the orchestration contract that list accepted categories, native tools and settings |
| `ORCH_STALE_GENERATION` (3074), `ORCH_DUPLICATE_MANAGER` (3314), `ORCH_WRITE_OVERLAP` (3003) | Who holds it now: the current generation, the manager, or the assignment and path | In the `task` skill: "reject delayed work of its old generation", "never launch second manager blindly" and "Parallel writes do not overlap" |
| `ORCH_ARTIFACT_OWNER` (3204), `ORCH_REVIEW_MAPPING` (3220), `ORCH_FUNCTION` (2868) | Which assignment has to produce it | In the `task` skill: the sentences on whose result counts |
| `ORCH_CONTRADICTION` (3234), `ORCH_STALE_SYNTHESIS` (2909), `ORCH_ARTIFACT_CHANGED` (2802), `ORCH_ARTIFACT_COLLISION` (3187) | Which candidate or file, and "register a new version" | In the `task` skill: the list of changes that make a review or acceptance stale |
| `ORCH_NATIVE_UNCONFIRMED` (3167), `ORCH_DISPATCH_STOPPED` (3082), `ORCH_RECOVERY_OWNER` (3078) | Which agent is still unconfirmed, and the command that comes next | The last paragraph of "Stop or continue" in the `task` skill, and the exception for replacing a manager in the `agent-task` skill |

In `task_state.py`:

| Refusal and line | What the message should add | What the project could then remove |
| --- | --- | --- |
| `SCHEMA_VERSION` (1239), `CLOCK_ROLLBACK` (2414), `REDACTION_TARGET_CHANGED` (2997) | The next step that the table gives today | Their rows in the error table of the `agent-task` skill |
| `STATUS_AFTER` (2381), `PROHIBITED_TRANSITION` (2389), `UPDATE_FIELDS` (2330) | The values that are allowed here | The lifecycle table and the list of changeable fields in the Task system contract |
| `CATALOG_BUSY` (1635), `ORPHAN_RESPONSE` (1442), `ORPHAN_TASK_LOCK` (1682), `TRANSACTION_STATE_UNKNOWN` (1618), `MISSING_REFERENCED_RESPONSE` (1446), `RECONCILE_STATE_MISMATCH` (3179), `LOCK_OWNER_MISMATCH` (3262) | "Don't retry. Run `reconcile`", and what it needs | The section "Validation and recovery" of the Task system contract |

## 5. Start new projects light

- **Files.** In the depot: `SOULS-depo/SOUL.md`, `AGENTS-depo/project-template-AGENTS.md` and the `ROLE.md`, `SPECS.md` and role files of `Projects/Sys4AI-Template-Project`. The Template's own list of starter files is `.template/baseline-assets.json`; `tools/template_update.py` and `tests/test_template_contract.py` check it.
- **Pin.** None by bytes. It is another project, which this work leaves alone.
- **Change.** Give the Template this project's `SOUL.md`, `AGENTS.md`, `ROLE.md`, `SPECS.md` and role files without what is special to Æther-Flow, and add a `Policies/` folder with `agent-markdown.md`, which the Template lacks.
- **What the project could then remove.** Nothing here. A new project would start with about 2,600 tokens of reading: today the Template's four startup files hold 14,842 (`SOUL.md` 5,481, `AGENTS.md` 1,737, `ROLE.md` 3,206, `SPECS.md` 4,418).
