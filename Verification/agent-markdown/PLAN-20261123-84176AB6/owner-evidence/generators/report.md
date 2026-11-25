# Independent verification of Task, plan, and TRD generators

**Result.** Two renders of the same frozen inputs produced 22 byte-identical Markdown outputs. Nineteen matched their workspace baselines byte for byte. The sampled Task and plan catalog entries matched all four corresponding workspace rows. The last output exercised a synthetic plan evidence row. All tested navigation links resolved from the emitted files, and all outputs were UTF-8, used LF, ended with one newline, and had no unresolved double-brace template slots.

This is bounded verification for `PLAN-20261123-84176AB6` revision 3, `TASK-016`, and `REQ-012`. It covers the installed Task, managed plan, and TRD render functions. Both passes used the same frozen sources and isolated copies of the installed Python owner modules. [Evidence and SHA-256 inventory](observations.json) · [Verification script](verify_generators.py)

## Source and renderer

| Output | Source | Installed renderer |
| --- | --- | --- |
| Task detail and catalog | Each `Tasks/Task-…/task.json` supplies Task identity, revision, status, and the latest response. The catalog also takes an explicit generation timestamp. | `task_state.py` calls `render_task_markdown` and `render_index_markdown`. Both use the installed Agent Task templates. Schema 2 detail also calls `orchestration_state.summary`. |
| Task Response | Task state before and after the event and its response payload, including assigned ID and timestamp. The committed response is an append-only Markdown record. | `task_state.py` calls `render_response_markdown` with `assets/Task-Response.md.template`. |
| Managed plan overview, traceability, phases, and catalog | `Implementation_Plans/Plan_…/plan.json` supplies the plan and its embedded records. | `plan_state.py` calls `expected_plan_projections` for overview, traceability, and phase files, and `render_index` for the catalog. Its projection code builds Markdown directly. The plan assets document each view's fields and section order. |
| TRD document and catalog | Each `TRDs/trd_*.md` is the canonical document with metadata and body. | `trd.py` calls `parse_document`, `render_document`, and `render_index`. The body template guides drafting. The index reads canonical records. |

| Installed renderer | SHA-256 |
| --- | --- |
| `.agents/skills/agent-task/scripts/task_state.py` | `494168b6cfbb54537b9f7e2d6a477522a8850e7423ba85871c4b84ab259614f7` |
| `.agents/skills/agent-task/scripts/orchestration_state.py` | `fee4cb359bd1598888769ac95687128eb010936b9be722168e5cac73bfe100f6` |
| `.agents/skills/to-implementation-plan/scripts/plan_state.py` | `d0ea23250a69f820c3b82afb2f70b7ed2b9cbb4fad746033ed0fb14794336c26` |
| `.agents/skills/to-trd/scripts/trd.py` | `f159f371862161e84f5586651fcb3dca2c1cc2d49f41d5434136ff7c809409ce` |

## Checks and observations

- **Task views.** The owner rendered three schema 2 records, `TASK-20261123-CBC11726` revision 56 and `TASK-20261114-8242A6AF` and `TASK-20261115-2A6A0F5D` revision 16. All three details matched the saved Markdown. Their IDs, revisions, statuses, and latest response IDs matched canonical state. Each latest response link resolved from its generated Task document and sampled catalog row. The sampled catalog used the saved generation timestamp `2026-11-23T10:19:57-07:00`.
- **Task Response.** For `TASK-20261114-8242A6AF`, `RESP-0015` reproduced the saved bytes with SHA-256 `168b9edf2e487421be57c4e07322ebc58aac0efdb415abd2dfd76b77376a1219`. The check supplied the current Task state and reconstructed the renderer fields from the saved response. Its six evidence locators survived verbatim. Five have digests recorded in canonical orchestration state. Each sampled archived response also passed the owner's title, metadata, and section parser.
- **Managed plan.** The owner accepted the frozen canonical shape and deterministically re-encoded its JSON. The overview, traceability, and all six phase files matched the saved Markdown. Checks covered the plan ID, revision, status and digest, all 28 source IDs and recorded locators and digests, 12 baseline evidence locators, 21 requirement IDs, and 19 task IDs through phase and traceability membership. The compact plan's catalog row matched as saved. Its canonical SHA-256 is `3bccbb0e5e526dbcce1122c2d1aa93d3f061eeafdc18562f7e70285ef33739ab`.
- **Plan evidence row.** Revision 3 has zero recorded task or requirement evidence entries. To exercise that rendering branch, a separate in-memory copy added a synthetic `planned_check` for `TASK-016`. The phase view printed its evidence ID, type, classification, owner-computed target digest, and locator. The locator resolved from the generated phase to a synthetic local file. The check did not record evidence against the plan.
- **TRD documents and catalog.** The owner parsed and re-emitted all six canonical documents in the current TRD catalog. All six and the complete catalog matched their saved bytes. Metadata, lifecycle status, revision, requirements, body and its Markdown links survived round-trip parsing. All six index links resolved from the emitted index. The compact TRD `TRD-20261123-1DC73B68` revision 2 retained the same 21 requirement IDs as the plan. Its SHA-256 is `ddb4070f2475b9ffc34bb4df6293eb412fd7354f8138f4db4c0522ef8436d0fd`.

## Reproducibility and scope

From the project root, the exact invocation was

```bash
.venv/bin/python -B /tmp/aether-markdown.yRy9SLOs/independent/generated/verify_generators.py
```

Python 3.12.13 exited 0. The script compared the two emitted bytes for each output and checked resolved navigation target names component by component. It checked the frozen and live input digests before and after rendering. The workspace plan and all sampled package, canonical record, and generated surface bytes matched their frozen copies. The live `Roles/project-sub-agent/AGENTS.md` changed between the initial run and the refinement rerun, from `8805e75917354bc6b0c5a034f340bd95d10b446b4d71fb4cfad90b1589c404d1` to `78e62b15fe5d3179f349bfd8394308796486bb72c03200ca2fec3b9d562d0e72`. The check retained the assignment-start version. The role file is outside these renderer inputs. All writes are in the assigned disposable directory. [First rendered packet](render-1) · [Second rendered packet](render-2)

The Task and plan catalogs were checked by sampled rows. The historical Task Response check reuses fields from the saved response and cannot recover the original invocation. Body and evidence locator checks establish exact preservation, with resolution for navigation links and the synthetic plan evidence path. They supply no current validation of external source contents, historical evidence files, or claims in those files. The exercise used pure render and parser functions. Live lifecycle, publication, owner authorization, and the other generator families are outside its coverage.
