# Phase template fidelity and Project App owner pin

**Pass for the frozen candidate pair.** The revised task-detail comment matches the renderer's field and heading sequence and its evidence sort. The Project App profile pins the exact candidate template.

## Source proof

| Frozen input | SHA-256 |
| --- | --- |
| `release.json` | `71b522c27f42482031c89fbe245b0f6bdf4c3969fdf269171eed4e1a42312671` |
| `read-input.py` | `9b62678aa7650dbbf16207ea64a94e198663b7d6a31242633c7cb9468deedf01` |
| `original/phase-template.md` | `45e5548d9c05509ba023f678afdd0a1970bb7812152242365c036dc3ef67468c` |
| `candidate/phase-template.md` | `bde3dae1c39c215b1c52a9b0efa01cd5c602053a9f86caacaab9de5e7a8c85d8` |
| `original/owner-compatibility.json` | `7c0001dbb2120be6450282606dbc16bda1d37f233cdd926736362f32f53f6e21` |
| `candidate/owner-compatibility.json` | `6368f38f73b36cda81fc99f442b6737d47c3fe6817677f35dad5064f8b626e5b` |
| `renderer-evidence.json` | `e2cfe74c4284710cfaed0874a6bb9adad2d67bf53b2c90e0d04dc7815ba6ff5d` |

The renderer excerpt identifies `.agents/skills/to-implementation-plan/scripts/plan_state.py`, SHA-256 `d0ea23250a69f820c3b82afb2f70b7ed2b9cbb4fad746033ed0fb14794336c26`, lines 5863–5972. The inspected `render_phase` ends at line 5966. Both App profiles pin that renderer digest. The release reader delivered the original template and renderer before the candidate. The complete source delivery trace is in `reads.jsonl`.

## Template and renderer

| Interface | Finding |
| --- | --- |
| Template structure | The 723 bytes before the final comment match exactly. They contain the opening notice that `plan.json` is canonical, the top heading `# {{phase.phase_id}} - {{phase.title}}`, and all 13 double-brace placeholders in their original positions. Both versions lack YAML front matter. The only changed text is inside the last HTML comment. |
| Phase fields and sections | The four phase rows are Plan, Phase status, Depends on, and Canonical revision. The sections are Objective, Scope, Entry conditions, Exit criteria, Risks, and Task summary. These orders match the renderer at lines 5872–5905. The Task summary uses Task, Title, Status, Requirements, Depends on, and Parallel group. The renderer sorts tasks by numeric task ID and emits a six-cell `None` row for an empty phase. |
| Task details | The renderer emits the task ID and title heading, then the action and the Field table. The table orders Status, State reason, Skip authority, Requirements, Design basis, Target artifacts, Dependencies, Parallel group, and Completed at. The original note omitted Skip authority and placed completion time after Planned verification. The candidate restores Skip authority and describes Completed at as the last table row before Risks, Acceptance criteria, Planned verification, and Evidence. The renderer selects the state reason in blocker, pause, skip order. See lines 5914–5949. |
| Evidence | The renderer prints Evidence, Timestamp, Type, Result status, Verification level, Source, Target digest, Description, Result, and Locator or command in that order. The candidate retains its references to Result status and Target digest. The sort uses the parsed timestamp normalized to UTC, then numeric evidence ID. An empty evidence list yields a ten-cell `None` row. See lines 5946–5966. |

## App profile and remaining verification

A byte comparison passed after substituting only the selected `owners.plan.files` value for `.agents/skills/to-implementation-plan/assets/phase-template.md`. The replacement takes the original template digest to the candidate digest above. JSON inspection confirmed both pins and the plan commands `list` and `show`. All other owner scopes, command lists, files, budgets, the schema version, and the review date are identical.

Static checks passed on the frozen pair. Runtime verification remains with the owner. Compare the actual plan renderer's phase output for the same disposable plan before and after the change, with a task that exercises Skip authority and evidence whose UTC order and ID tie-break are observable. Exercise Project App plan `list` and `show` with the paired template and profile, and check stale-pin rejection with a mismatched pair.
