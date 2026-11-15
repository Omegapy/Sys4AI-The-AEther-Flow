<!-- Generated from task.json revision 16. Do not edit directly. -->

# Task: Verify retained formal and PDF records against original runner

## Identity

| Field | Value |
| --- | --- |
| Task ID | TASK-20261115-6BB3C85A |
| Status | completed |
| Created | 2026-11-15T06:48:05-07:00 |
| Updated | 2026-11-15T07:16:26-07:00 |
| Parent | None |
| Revision | 16 |

## Description

Restore verification in the installed formal and delivery readers for predecessor records by resolving their exact original runner hashes and archived evidence. Keep the currently qualified 60-second runner and PDF adapter byte-identical and require current qualification for new execution.

## Definition of done

- The live formal reader reopens the selected older proof and declaration records and checks their original runner hashes and archived evidence.
- The live delivery verification path independently validates the selected older PDF publication records, original runner and adapter provenance, and archived PDFs and review evidence.
- Missing, altered, or unselected evidence fails validation and historical records cannot qualify or authorize new production.
- The current 60-second runner and PDF adapter remain byte-identical and the current Lean, Typst and PDF qualification still reopens.

## Current summary

Restored verification for the selected older formal and PDF records with their original runner provenance and archived evidence. The current qualified 60-second deadline remains in force.

## Blockers

None

## Open questions

None

## Next step

None

## Latest Task Response

[RESP-0015](responses/Task-Response-0015-2026-11-15T07-16-26-07-00.md)

## Orchestration

Execution: EXEC-20261115-RETAINED-VERIFY; generation: 1; stage: finished.
Writer: /root/retained_verification_manager; manager assignment: retained-verification-manager.
Subtasks: 1; artifacts: 4; accepted solutions: 0.
- retained-verification-manager: manager, active, native /root/retained_verification_manager.
- retained-verification-worker: worker, completed, native /root/retained_verification_manager/repair_live_readers.
