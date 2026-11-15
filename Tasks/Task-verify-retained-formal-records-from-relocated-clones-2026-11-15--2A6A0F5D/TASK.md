<!-- Generated from task.json revision 16. Do not edit directly. -->

# Task: Verify retained formal records from relocated clones

## Identity

| Field | Value |
| --- | --- |
| Task ID | TASK-20261115-2A6A0F5D |
| Status | completed |
| Created | 2026-11-15T09:15:56-07:00 |
| Updated | 2026-11-15T09:51:49-07:00 |
| Parent | None |
| Revision | 16 |

## Description

Fix the installed historical Lean verifier so a fresh GitHub clone at a different absolute path can verify the ten selected older formal records using the pinned native runtime. Preserve every archived hash and evidence file and the qualified 60-second cleanup deadline. Commit and push the scoped changes and test the pushed revision from a fresh clone.

## Definition of done

- The installed public reader verifies four older Lean proof records and six older declaration records, including their 29 declaration export bindings, in a fresh remote clone at a different path with the pinned runtime.
- Original runner and archive digests, retained execution records, and the five Git LFS exports remain exact. Relocated historical checks reject changed or unselected evidence and preserve the current execution checks.
- The installed qualified native runner keeps its 60-second cleanup deadline and the current Lean, Lake, Typst, and PDF qualification still verifies.
- The scoped fix is committed and pushed to origin/main. The tested fresh clone checks out the pushed code and materializes all five original LFS objects.

## Current summary

Fixed the relocated historical reader. The pushed code verified all ten older Lean records and 29 export bindings from an independent checkout with the original evidence and five original Git LFS files. The qualified 60-second cleanup deadline still verifies.

## Blockers

None

## Open questions

None

## Next step

None

## Latest Task Response

[RESP-0015](responses/Task-Response-0015-2026-11-15T09-51-49-07-00.md)

## Orchestration

Execution: EXEC-20261115-RELOCATED-FORMAL; generation: 1; stage: finished.
Writer: /root/relocated_formal_manager; manager assignment: relocated-formal-manager.
Subtasks: 1; artifacts: 4; accepted solutions: 0.
- relocated-formal-manager: manager, active, native /root/relocated_formal_manager.
- relocated-formal-worker: worker, completed, native /root/relocated_formal_manager/repair_formal_paths.
