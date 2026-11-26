---
schema_version: 2
trd_id: "TRD-20261126-25907405"
title: "Git commit workflow for project memory and the ontology wiki"
slug: "git-commit-workflow-for-project-memory-and-the-ontology-wiki"
created_at: "2026-11-26T08:22:56-07:00"
updated_at: "2026-11-26T08:29:12-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The user explicitly approved revision 1 as the requirements baseline."
---

# Task Requirement Document: Git commit workflow for project memory and the ontology wiki

## Destination

Give Æther-Flow contributors and local agents one action to commit selected work, capture what future work can reuse, and keep the ontology wiki current. The push variant also delivers the reviewed commits to the intended remote branch in that same invocation.

## Captured user intent

The user wants Git to remain the project’s distributed version control system and to make committing work the ordinary occasion for a knowledge review. They requested two skills, delegated their names, and asked for a local agent to judge which findings deserve an ontology entry. Memory may retain a useful lesson even when the wiki has nothing new to say. The user submitted the recommendation below as the basis for this TRD.

## Context and sources

- **Brief.** The user’s project workflow request and the resubmitted recommendation, `Pasted text.txt`, received November 26, 2026. The attachment’s SHA-256 is `0a826052d28ae441c30c747383cc6bf708fda0ea38e04c8ff756d93000dd11ea`. Its sections on requirements, agent decisions, one invocation, and rollout specify the proposed behavior.
- **Memory and session policy.** The installed rules call for a completion review, accept four evidence labels, and give session startup separate maintenance duties. [Memory checkpoint](../.agents/skills/memory/references/automatic-capture.md) · [Session maintenance](../.agents/skills/curate/references/session-maintenance.md) · [Project guidance](../AGENTS.md) · [Capture preference and Director binding](../memory.yaml)
- **Reviewer and publication owners.** The knowledge-curator can propose records. Memory and ontology have separate publication authority, and ontology sources must be individually admitted. [Reviewer role](../Roles/knowledge-curator/ROLE.md) · [Memory operations](../.agents/skills/memory/references/operations.md) · [Ontology publication](../reference-assets/ONTOLOGY-depo/publication-and-recovery.md) · [Source rules](../reference-assets/ONTOLOGY-depo/profile.md) · [Selected sources](../ontology.yaml)
- **Generated outputs.** Ontology publication compiles the graph. Wiki pages, memory links, and the memory index have their own inputs and owners. [Ontology publisher](../.agents/skills/ontology/scripts/ontology_publication.py) · [Generated operations](../.agents/skills/ontology/references/commands.md) · [Memory links](../.agents/skills/ontology/references/memory-integration.md)
- **Shared shear cone case.** Source commit `1f444460099ccaa234c45f739df6d6a2e3748886`, parent `b6a7433f82b299d156215772c44ac99c6bde0208`. Its 617 changed paths span research, operations, and evidence from different workstreams. The manager’s receipt identifies an existing verified memory note. [Scientific finding](../Research/Problems/shared-shear-cone/scientific-finding.md) · [Evidence limits](../Research/Problems/shared-shear-cone/review.md) · [Memory note](../MEMORY/MEM-20261126-983700C7.md) · [Capture receipt](../Verification/shared-shear-cone/TASK-20261125-983700C7/manager/memory-checkpoint.json) · [Scoped obstruction concept](../ONTOLOGY/modules/project/project.jsonld)

## In scope

The two project-local skill entry points, Git staging and delivery, commit review, selective memory and ontology publication, affected generated outputs, recovery, and qualification in this project. Adoption includes aligning the existing completion and session instructions with the new trigger.

## Out of scope

Depot or Template rollout, installation in sibling projects, automatic review of the entire Git history, an unattended AI service, replacement of the knowledge stores, and changes to unrelated Curator duties. This document captures requirements. Implementation, live publication, and Git delivery each retain their own authorization.

## Task requirements

### REQ-001 — Two skill entry points

- Requirement: Expose `$project-commit` and `$project-commit-push` to people and local agents through one shared workflow. Only the push form requests remote Git delivery.
- Source: Brief, opening skill table and invocation examples.
- Acceptance: “Commit this” selects local delivery. “Commit and push this” selects the same local operations followed by remote delivery.
- Acceptance: Either form completes its selected sequence in one invocation when the inputs and owner permissions are available.
- Depends on: None.

### REQ-002 — Commit exactly the selected work

- Requirement: Create the local source commit from the intended files and hunks and capture its branch, commit ID, and parent revision or revisions.
- Source: Brief, “How one invocation should work,” step 1.
- Acceptance: With an unrelated staged file and a partly staged selected file, the source commit contains exactly the selected hunks. The unrelated file keeps its staged state and the remaining edits keep their working-tree content.
- Acceptance: An empty selection creates zero source commits. Pending catch-up or an already-authorized push can still proceed.
- Depends on: REQ-001

### REQ-003 — Make the commit the routine review trigger

- Requirement: Start one knowledge review immediately after a skill creates a source commit. Coordinate Task, plan, session, and push behavior around that review.
- Source: Brief, “One routine trigger” and the proposed retirement of completion and session triggers. Memory and session policy.
- Acceptance: Closing a Task or plan, starting or resuming a session, and pushing an already-reviewed source commit produce no second routine knowledge review.
- Acceptance: A Task that explicitly requires memory still obtains its manager’s receipt before closure. The commit review reuses the receipt. Other Curator duties retain their current entry points.
- Depends on: REQ-001, REQ-002

### REQ-004 — Catch up commits made outside the skills

- Requirement: At the next invocation of either skill, identify unreviewed reachable source commits since the project’s rollout baseline or last applicable review and send them through the same review.
- Source: Brief, “Move routine knowledge catch-up out of session startup.”
- Acceptance: A terminal or IDE commit receives review on the next skill invocation, including one with no new source selection. Repeating the invocation skips the completed review.
- Acceptance: Ordinary catch-up respects the declared baseline. The selected historical shear study can be replayed deliberately.
- Depends on: REQ-003

### REQ-005 — Obtain a local agent decision for each subject

- Requirement: Have one actual local `knowledge-curator` inspect the committed changes against their parent context, group them by subject, and assess memory and ontology separately.
- Source: Brief, “A real agent makes the judgment” and “How the agent decides what belongs where.” Reviewer role.
- Acceptance: The review binds the commit, inventories changed paths, and cites supporting diffs or permitted primary passages. It compares existing notes and graph entries and records a reason for each subject’s disposition.
- Acceptance: The two decisions can yield neither update, memory only, ontology only, or both. Missing evidence is identified. An unavailable reviewer leaves the review pending.
- Depends on: REQ-003

### REQ-006 — Capture reusable memory under the existing policy

- Requirement: Save a new, supported, reusable result, accepted decision, or observed significant failure through the memory owner. Reuse matching notes and route changed findings through the existing correction or supersession process.
- Source: Brief, memory decision rule and checkpoint retirement. Memory checkpoint and operations.
- Acceptance: A duplicate yields the existing note ID and zero new notes. A material correction identifies the predecessor. A routine editorial change with no lesson produces zero notes.
- Acceptance: Automatic capture honors the project opt-out. Explicit manual capture is available without a Git change. The existing labels `work-completed`, `task-completed`, `decision-recorded`, and `failure-observed` retain their evidence meanings.
- Depends on: REQ-005

### REQ-007 — Select ontology entries by the question they answer

- Requirement: Propose the smallest source-backed addition, correction, or retirement that changes an answer available from the ontology. Identify the affected concept or relationship, the claim, its applicability, and its limits.
- Source: Brief, ontology decision rule. Reviewer role and ontology source rules.
- Acceptance: A proposal identifies the existing entry or justifies a new entry, states which lookup or reader question changes, and cites an exact primary passage. A correction or deletion in the source revision triggers review of affected claims.
- Acceptance: A formatting-only change yields no semantic proposal. An already-captured memory finding may still warrant an ontology proposal grounded in its primary source.
- Depends on: REQ-005

### REQ-008 — Use the authorized owner for each write

- Requirement: Apply accepted changes through the current Director or confirmed Task manager with the appropriate operation grant. Route admission of an unlisted primary source through the configuration owner before ontology publication.
- Source: Brief, “Apply accepted changes through their owners.” Memory operations, ontology publication, and source rules.
- Acceptance: The reviewer supplies a proposal. A memory grant authorizes only its memory scope. The ontology owner binds its reviewed proposal to current target bytes and an admitted file, source hash, and locator, then verifies the receipt and canonical result.
- Acceptance: An unlisted source yields its exact path and a pending admission until the authorized owner admits it. A memory note, wildcard directory, or directly edited wiki page cannot substitute for the primary source. An existing grant covering the operation is sufficient.
- Depends on: REQ-005

### REQ-009 — Refresh only the affected knowledge products

- Requirement: Build the wiki after an accepted graph change or when the wiki’s own build inputs require a refresh. Refresh selected memory indexes and links when their respective inputs change.
- Source: Brief, “The wiki follows accepted knowledge” and invocation step 4. Generated operations and memory links.
- Acceptance: Successful ontology publication supplies the graph compilation. The workflow builds the required wiki once, checks links, queries the concept, and checks that the rendered page exposes the supported claim, limits, and source.
- Acceptance: With a current wiki, a memory-only change can refresh affected memory products with zero wiki builds. A stale generator input can require a wiki refresh with zero scientific additions. The generator reports a conflict on hand-edited output.
- Depends on: REQ-008

### REQ-010 — Link resulting knowledge changes to the source commit

- Requirement: When the review produces trackable changes, create one local follow-up commit that cites the source commit and includes only the accepted notes, graph and source-admission changes, required receipts, and verified generated outputs in scope.
- Source: Brief, invocation steps 1 and 5 and the working-versus-committed wiki example.
- Acceptance: A completed knowledge change produces at most one linked follow-up. With no trackable result there is no follow-up commit. An unrelated local wiki delta stays outside the follow-up.
- Acceptance: A confirmed workflow-generated follow-up does not trigger a recursive review. Independent source edits still receive review.
- Depends on: REQ-002, REQ-005, REQ-008, REQ-009

### REQ-011 — Resume partial work without duplicating it

- Requirement: Associate reviews and owner operations with their source revisions and reuse their receipts on retry. Resume the first incomplete step while protecting newer source and target edits.
- Source: Brief, “Repeat runs are safe” and invocation step 5. Ontology publication and recovery.
- Acceptance: If publication succeeds and the wiki build fails, the source commit and publication receipt survive. Retry completes the outstanding build and verification without a second note, graph publication, or source commit.
- Acceptance: Changed inputs or intervening human edits leave affected work pending for revalidation. A repeated or overlapping invocation cannot create duplicate knowledge updates or follow-up commits.
- Depends on: REQ-005, REQ-008, REQ-010

### REQ-012 — Verify explicit remote delivery

- Requirement: The push form checks the destination, branch, and outgoing commit range, then delivers the completed reviewed range using the repository’s Git LFS hooks and ordinary fast-forward rules.
- Source: Brief, “Push is explicit and verifiable” and invocation step 5.
- Acceptance: A successful push reports the destination ref and the commit ID observed there. The local-only skill performs no push. An unresolved required review, publication, or build holds the outgoing range.
- Acceptance: A rejected push preserves the local commits and reports the rejection. A later push invocation rechecks the outgoing range and destination and retries delivery without repeating completed local work or forcing an update.
- Depends on: REQ-001, REQ-004, REQ-010, REQ-011

### REQ-013 — Return a concise outcome

- Requirement: Report the source commit, any follow-up commit, memory and ontology dispositions, wiki status, and local or remote delivery outcome.
- Source: Brief, “Record the result and finish the selected Git action.”
- Acceptance: A contributor can identify which note was saved or reused, which graph change was published or deferred, whether the wiki was rebuilt or already current, and which commit reached the remote when applicable.
- Acceptance: A partial result identifies the completed operation and the specific pending step. A no-change review reports its reason.
- Depends on: REQ-005, REQ-009, REQ-010, REQ-012

### REQ-014 — Demonstrate the shared shear cone case

- Requirement: Use the selected historical commit to show that existing memory and a missing scientific wiki entry can receive different dispositions in one invocation.
- Source: Brief, final acceptance example. Shared shear cone finding, existing note, and capture receipt.
- Acceptance: The review reuses `MEM-20261126-983700C7`, distinguishes operational changes in the same commit, and proposes one scientific entry linked to **Scoped obstruction**. It identifies the exact primary source needing admission.
- Acceptance: After authorized admission and publication, a fresh checkout exposes the result by ontology lookup and wiki page. The page identifies two transverse polarizations of one elastic field, the supplied clock, Euclidean reference, constant material parameters, and compatible placement. Its conformal class is Weyl-flat even if scaling produces Ricci curvature. The obstruction applies to a benchmark patch with nonzero Weyl curvature.
- Depends on: REQ-006, REQ-007, REQ-008, REQ-009, REQ-010

### REQ-015 — Qualify behavior before switching project defaults

- Requirement: Use a read-only pilot and a disposable checkout and remote to qualify the workflow and its cost before changing defaults in Æther-Flow. Align the completion and Curator instructions and rebind affected authority through the supported owner process.
- Source: Brief, “Roll it out in this project in three steps.” Project guidance, memory and ontology authority bindings.
- Acceptance: The pilot covers the shear study, an editorial change, and a generator-only change. It records source selection, review outcomes, model calls, elapsed time, and unnecessary rebuilds.
- Acceptance: The disposable run exercises partial staging, an existing note, exact source admission, a stale generator, interrupted build recovery, terminal-commit catch-up, and a rejected push followed by retry. A fresh checkout reproduces the expected commit contents and wiki answer.
- Acceptance: At adoption the updated instructions and current memory and ontology bindings agree on who may write. Existing notes, receipts, the capture preference, and unrelated Curator duties remain usable.
- Depends on: REQ-003, REQ-004, REQ-011, REQ-012, REQ-013, REQ-014

## Decisions

- **Names and timing.** The submitted recommendation supplies `$project-commit` and `$project-commit-push` under the user’s naming delegation. Reviewing just after the local source commit gives the agent immutable evidence and preserves that commit if a later step fails.
- **Git history.** Use one shared workflow and at most one linked knowledge commit per completed source review. A contributor can therefore inspect the work and the knowledge it established separately, while using either skill once.
- **Admission and rollout.** An existing or separately authorized standing policy may cover routine exact-source admissions. This TRD grants no standing permission. The historical shear study is the first deliberate replay. The rollout baseline bounds ordinary catch-up.
- **Implementation choices.** The form of the review checkpoint, Git index isolation, and retry identifiers can be selected during planning within the behavior below. The proposal requests measured cost and avoided work. Skipping replacement of byte-identical wiki files is a possible later optimization if measurement warrants it.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
