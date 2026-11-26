<!-- Generated from task.json revision 68. Do not edit directly. -->

# Task: Git commit workflow for project memory and the ontology wiki

## Identity

| Field | Value |
| --- | --- |
| Task ID | TASK-20261126-FAB07B98 |
| Status | completed |
| Created | 2026-11-26T09:01:13-07:00 |
| Updated | 2026-11-26T11:22:36-07:00 |
| Parent | None |
| Revision | 68 |

## Description

Execute the user's selected PLAN-20261126-44C2913C revision 1 (Implementation_Plans/Plan_git-commit-memory-ontology-wiki_2026-11-26_44C2913C/plan.json), implementing and verifying its 14 tasks against TRD-20261126-25907405 revision 2. Perform the read-only native pilot, implement the local commit and commit-and-push workflow with separate project knowledge owner operations, qualify in a disposable checkout and local remote, and adopt the qualified project-local defaults with current authority. Live Git push and separately governed live scientific publication require their own authority.

## Definition of done

- REQ-001.1: “Commit this” selects local delivery. “Commit and push this” selects the same local operations followed by remote delivery.
- REQ-001.2: Either form completes its selected sequence in one invocation when the inputs and owner permissions are available.
- REQ-002.1: With an unrelated staged file and a partly staged selected file, the source commit contains exactly the selected hunks. The unrelated file keeps its staged state and the remaining edits keep their working-tree content.
- REQ-002.2: An empty selection creates zero source commits. Pending catch-up or an already-authorized push can still proceed.
- REQ-003.1: Closing a Task or plan, starting or resuming a session, and pushing an already-reviewed source commit produce no second routine knowledge review.
- REQ-003.2: A Task that explicitly requires memory still obtains its manager’s receipt before closure. The commit review reuses the receipt. Other Curator duties retain their current entry points.
- REQ-004.1: A terminal or IDE commit receives review on the next skill invocation, including one with no new source selection. Repeating the invocation skips the completed review.
- REQ-004.2: Ordinary catch-up respects the declared baseline. The selected historical shear study can be replayed deliberately.
- REQ-005.1: The review binds the commit, inventories changed paths, and cites supporting diffs or permitted primary passages. It compares existing notes and graph entries and records a reason for each subject’s disposition.
- REQ-005.2: The two decisions can yield neither update, memory only, ontology only, or both. Missing evidence is identified. An unavailable reviewer leaves the review pending.
- REQ-006.1: A duplicate yields the existing note ID and zero new notes. A material correction identifies the predecessor. A routine editorial change with no lesson produces zero notes.
- REQ-006.2: Automatic capture honors the project opt-out. Explicit manual capture is available without a Git change. The existing labels `work-completed`, `task-completed`, `decision-recorded`, and `failure-observed` retain their evidence meanings.
- REQ-007.1: A proposal identifies the existing entry or justifies a new entry, states which lookup or reader question changes, and cites an exact primary passage. A correction or deletion in the source revision triggers review of affected claims.
- REQ-007.2: A formatting-only change yields no semantic proposal. An already-captured memory finding may still warrant an ontology proposal grounded in its primary source.
- REQ-008.1: The reviewer supplies a proposal. A memory grant authorizes only its memory scope. The ontology owner binds its reviewed proposal to current target bytes and an admitted file, source hash, and locator, then verifies the receipt and canonical result.
- REQ-008.2: An unlisted source yields its exact path and a pending admission until the authorized owner admits it. A memory note, wildcard directory, or directly edited wiki page cannot substitute for the primary source. An existing grant covering the operation is sufficient.
- REQ-009.1: Successful ontology publication supplies the graph compilation. The workflow builds the required wiki once, checks links, queries the concept, and checks that the rendered page exposes the supported claim, limits, and source.
- REQ-009.2: With a current wiki, a memory-only change can refresh affected memory products with zero wiki builds. A stale generator input can require a wiki refresh with zero scientific additions. The generator reports a conflict on hand-edited output.
- REQ-010.1: A completed knowledge change produces at most one linked follow-up. With no trackable result there is no follow-up commit. An unrelated local wiki delta stays outside the follow-up.
- REQ-010.2: A confirmed workflow-generated follow-up does not trigger a recursive review. Independent source edits still receive review.
- REQ-011.1: If publication succeeds and the wiki build fails, the source commit and publication receipt survive. Retry completes the outstanding build and verification without a second note, graph publication, or source commit.
- REQ-011.2: Changed inputs or intervening human edits leave affected work pending for revalidation. A repeated or overlapping invocation cannot create duplicate knowledge updates or follow-up commits.
- REQ-012.1: A successful push reports the destination ref and the commit ID observed there. The local-only skill performs no push. An unresolved required review, publication, or build holds the outgoing range.
- REQ-012.2: A rejected push preserves the local commits and reports the rejection. A later push invocation rechecks the outgoing range and destination and retries delivery without repeating completed local work or forcing an update.
- REQ-013.1: A contributor can identify which note was saved or reused, which graph change was published or deferred, whether the wiki was rebuilt or already current, and which commit reached the remote when applicable.
- REQ-013.2: A partial result identifies the completed operation and the specific pending step. A no-change review reports its reason.
- REQ-014.1: The review reuses `MEM-20261126-983700C7`, distinguishes operational changes in the same commit, and proposes one scientific entry linked to **Scoped obstruction**. It identifies the exact primary source needing admission.
- REQ-014.2: After authorized admission and publication, a fresh checkout exposes the result by ontology lookup and wiki page. The page identifies two transverse polarizations of one elastic field, the supplied clock, Euclidean reference, constant material parameters, and compatible placement. Its conformal class is Weyl-flat even if scaling produces Ricci curvature. The obstruction applies to a benchmark patch with nonzero Weyl curvature.
- REQ-015.1: The pilot covers the shear study, an editorial change, and a generator-only change. It records source selection, review outcomes, model calls, elapsed time, and unnecessary rebuilds.
- REQ-015.2: The disposable run exercises partial staging, an existing note, exact source admission, a stale generator, interrupted build recovery, terminal-commit catch-up, and a rejected push followed by retry. A fresh checkout reproduces the expected commit contents and wiki answer.
- REQ-015.3: At adoption the updated instructions and current memory and ontology bindings agree on who may write. Existing notes, receipts, the capture preference, and unrelated Curator duties remain usable.

## Current summary

Qualified project commit and explicit-push skills are installed, with current owner bindings and preserved live Git and scientific source state.

## Blockers

None

## Open questions

None

## Next step

None

## Latest Task Response

[RESP-0067](responses/Task-Response-0067-2026-11-26T11-22-36-07-00.md)

## Orchestration

Execution: project-commit-FAB07B98-g1; generation: 1; stage: finished.
Writer: /root/project_commit_manager; manager assignment: project-commit-manager-g1.
Subtasks: 5; artifacts: 22; accepted solutions: 0.
- commit-coordinator-worker: worker, completed, native /root/project_commit_manager/commit_coordinator.
- native-editorial-knowledge-curator: worker, completed, native /root/project_commit_manager/knowledge_c0847b8384fb4927bf43375f95612817.
- native-shear-knowledge-curator: worker, completed, native /root/project_commit_manager/knowledge_1fabbb6b9ccb46e9883cf9ec3db5bdab.
- pilot-knowledge-curator: worker, completed, native /root/project_commit_manager/pilot_knowledge_curator.
- project-commit-manager-g1: manager, active, native /root/project_commit_manager.
- trigger-guidance-worker: worker, completed, native /root/project_commit_manager/trigger_guidance.
