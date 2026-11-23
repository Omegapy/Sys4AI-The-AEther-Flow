# Continuation and private edition review

This handoff applies to TASK-009 in PLAN-20261115-1065D00E revision 2 under
TASK-20261115-13533EC8, generation 2. Use the deployed project-local Python
and run from the project root. A Ref is the exact project-relative path and
SHA-256. A Binding is the installed
`{task_path, assignment, actor, execution, generation}` object.

## Continue an exact v3 research packet

1. Call `research_links.prepare_packet(context, request, manifest_path)` through
   the existing intake. Register the exact returned packet and put its Ref
   in the assigned canonical context before the native continuation. The
   frozen packet names its question, profile, shared definitions, assumptions,
   notation, argument and correspondence maps, results, source modules, parts,
   declared prerequisites, decisions, obligations, defects and completed and
   pending work. V2 retains its existing packet shape.
2. Call `continuation_window(context, packet_ref, section, cursor=None)` or
   invoke `research_links.py resume` with the existing binding and policy
   options, `--packet PATH --section NAME` and optional `--cursor-json JSON`.
   Use the returned exact `next` object for that section. Start at position
   one when establishing complete coverage. A window reports files actually
   opened and their exact rows and byte counts. `blocked` identifies the first
   pending position and reason. Preserve the stored packet and exact cursor.
   Retry a missing file after restoration of its exact bytes, or use the
   ordinary Task input rebind on a changed source.
3. Call `continuation_source(context, packet_ref, section, position, offset=0)`
   or `research_links.py source` with the same options plus `--position N`
   and optional `--offset N`. Decode the returned base64 content. The entire
   selected regular file is streamed and checked against the required digest
   before returning the actual source bytes for this range. Retain the same
   source version while following `next_offset`. The source opener uses
   65,536-byte reads, a 128 MiB and 300-second bound per operation, and an
   at-most 16,384-byte emitted source chunk. The compact serialized
   continuation window includes its metadata and newline within 32,768 bytes.
4. The installed `chain` operation reopens bound v3 packet sections from
   position one before reporting `opened_source_counts`. These counts attest
   owner file traversal. The resumed reviewer records actual reading and
   interpretation separately. The `assembly` operation reopens retained
   sources and current verification and, for a published v3 pilot, the
   declared ordered parts and the separate final-delivery owner. A draft
   remains usable with `edition:null` and explicit pending obligations.

Use `dependency_impact(context, previous, current)` or the `impact` CLI
with a scoped JSON request containing those two selections. Each selection
has an exact `table`, `binding` from `edition_records.table_binding` and
`subject`. Supply the full typed dependency closure for the selected
scientific, explanatory, reconstruction, fidelity, build, layout and delivery
evidence. Include shared reading prerequisites, composition, page, PDF,
renderer or trust context as actual directed dependencies where applicable.
The older table can describe old bytes at a replaced source path. The old
table, its nodes and its version anchor must still be exact. All current
endpoints are opened in bounded jobs. Only the declared reverse closure is
affected. An unchanged proof or page requires its own owner's matching
context and retained eligibility check before actual reuse.

## Stage the complete reading package

The builder produces the original manifest and complete native
`edition_candidate` under its admitted build scope. Assign another worker
or implementer to package preparation in the approved TASK-012, TASK-016 or
TASK-022/023 stage, or the scoped TASK-015 repair. Use the exact plan-step
requirement label in its current baseline and bind the original candidate
Ref into its exact native context. Give the preparer read grants for the
original builder manifest, candidate, source and native receipt closure,
and a dedicated admitted edition work root.

Call `edition_review.prepare_package(manifest_path, preparer_binding,
candidate_record)`. The helper reopens the original builder's retained
admission and actual complete candidate, then writes the exact ordered PDFs,
public locator-only section anchors, declared reader context and package in
the preparer's private `review-packages/<candidate-sha256>/` area. Its
`authority.json` binds the retained preparing owner, admission and exact
package. Preserve these sidecars for later owner checks. The normal
`validate_delivery.freshness` review handoff opens the package with
`checkpoint='review_handoff', record_path=PACKAGE`. It reports
`ready_for_assigned_review` before review or manager acceptance. The
dispatcher or stage owner needs the readback and sidecar scope.

### First reconstruction inputs

The initial reconstruction actor receives the exact package, passage and
section labels, reader profile, guide, ordered PDFs and declared
prerequisites. In its canonical fit, grant exact read paths for the public
package leaf, declared context, ordered PDF table and its traversed nodes,
the candidate anchor, PDF files, guide, reader-profile/prerequisite leaves
and locator-only section anchors. Grant a public editable exposition when
the assignment requires it and its bytes contain no drafting answers.
Keep the builder manifest, builder admission, private explanation,
argument/correspondence/content maps, decisions, technical/source proof
packet and peer verdicts outside first reconstruction reads.

Use `reading_window(binding, package_ref, cursor=None)` for the ordered
PDF handles and `reconstruction_anchor(binding, package_ref, position)`
for one exact answer-free section locator and the anchor count. The
reconstruction coverage rows follow these anchor positions. A paper-based
row can name an exact delivered PDF or the same located narrative source.
A prerequisite-based row names an actual prerequisite from the declared
profile's typed table. The reviewer writes their own account for the
question, assumed and derived steps, implications, open results, and
part-boundary continuity. Record reviewer-supplied steps as defects.

For technical fidelity, the separate actor binds the exact reconstruction
Ref in its native input packet and receives the actual formal, scientific,
and correspondence evidence. Its coverage follows the selected
correspondence rows. Each row includes the checked obligation, exact source
or supporting evidence and actual finding. For layout, the assigned actor
uses `layout_range(binding, package_ref, part_position, interval_position)`
to obtain the actual ordered run, inspection, bitmap and text Refs. The
observer opens every exact bitmap at sufficient resolution and authors page
notes. The coverage rows follow the complete part/page order and must use
the bitmap Ref from the exact range receipt.

### Dispatch and register each assessment

1. Reserve the fitted Task function on the applicable stage with the
   exact package Ref in both the closed input and its read grants.
   Technical fidelity also binds the already preserved reconstruction Ref.
   Use a fresh verified clean native start for initial reconstruction with
   actual matched model/effort evidence, or a verified clean inherited
   context with the same settings. Preserve the actual observed basis and
   exact declared scope. Never infer a clean history from an empty native
   response. If unavailable, leave the initial assignment pending.
2. Record the real launch and role reads in Task. Observe and commit an
   exact `assignment.observe` roster with that actor running. Preserve the
   same roster JSON as an exact Ref. Write and register, under the manager
   assignment, the closed `edition_review_dispatch` v1 object with
   `schema_version, kind, reviewer, function, package, declared_context,
   baseline, round, inputs, native_receipt, roster, context_mode,
   observation`. The reviewer field is the actual Binding and
   `inputs` is the exact ordered canonical assignment context. Use
   `empty_native_start` or `verified_clean_inherited_history` with the
   observed evidence for how the native context was supplied and inspected.
3. After that registration, the active reviewer captures its Task
   admission with `native_delivery.snapshot` in its own assigned scope
   and creates the installed `review` record. Use the manager-owned
   dispatch source Ref for `context_isolation`, the exact Task role-read
   receipt, and native Binding. Bind the appropriate `prior_review` as
   described by the current schema. Preserve the editable review note under
   the reviewer's own scope. Use a source table for findings and separately
   confirmed rechecks. Each recheck is an authored exact JSON record with
   `schema_version:1, kind:edition_review_recheck, finding, package, note`.
   A current passed result requires complete substantive coverage and no
   unresolved finding or displayed layout defect.
4. Register the original reviewer-owned review record path as a Task
   artifact. Preserve the original exact Ref used in the domain record.
   Generic/implementation functions bind the artifact ID to their actual
   result and current manager verification. Solvers bind it to the current
   candidate artifact, and assigned Task reviewers bind it as the exact
   findings of their current passing Task review. Retain the required
   canonical candidate, review, synthesis and verification gates for a
   multi-solution stage. A native roster, file digest, or boolean is
   insufficient by itself.

## Promote and reopen under TASK-010

The current manager inspects all three exact assessment records. In the
manager admission grant, retain an `edition_acceptance_criteria` v1 record
with `schema_version, kind, package, candidate, reconstruction, fidelity,
layout, decision`. `decision` has `kind` and `id`. Select
`verification` and its exact subtask ID or `acceptance` and its exact
current Task acceptance ID. The actual Task verification or acceptance on
TASK-015, TASK-016 or TASK-023 includes the criteria Ref in its inspection
set. Capture the manager admission and register the closed
`internal_acceptance` v2 record after the assessed review registrations,
matching the same exact package, candidate, three assessments and
criteria.

Assign the distinct promoter in TASK-015, TASK-016 or TASK-023 and bind
the exact candidate, package, layout, internal acceptance and
`edition_evidence` packet into its canonical inputs. Grant reads across
the stage, writer admission and review chains. Run the existing
`tools/physics/build.py promote MANIFEST --binding-json BINDING
--candidate-record CANDIDATE --layout-review LAYOUT --edition-evidence PACKET`.
Success exits zero and returns `status=accepted, scope=private_stage`
with the exact retained `accepted_edition` Ref. A failure may retain a
recoverable private admission. There is no publication pointer operation
in this companion.

TASK-010 calls `edition_review.inspect_accepted(original_builder_manifest,
publisher_binding, accepted_ref)` under the publisher's own current
canonical assignment and explicit reads. A completed promoter remains a
readable current producer if its observed native identity, baseline,
inputs and retained admission still agree with Task. The publisher need
not and cannot reactivate the promoter's lease. Its own publication grant
and separate request, immutable package, pointer and recovery checks stay
with its owner. Supply the original builder manifest and the exact
promoter's `accepted_edition` path. This call independently reopens
the build, package authority, all ordered native page receipts, result
lineages and current manager decision in the same selected Task generation.

## Controlled verification handles

`live-native-readback.json` in this round identifies the actual qualifying
two-part candidate and all four range receipts for its six pages. The
readback used the completed qualified-parts builder through the selected
canonical owner. It did not grant a real package-preparation role or
produce reconstruction, scientific or visual approval.
`focused-tests.log` exercises isolated authority and CLI fixtures.
`compatibility-tests.log` covers the existing selected research, delivery
and source-read routes. The stage manifest records all three exact proposed
installation files for the manager's inspection.
Run `verify.py staged focused` and `verify.py staged compatibility` from
the project root with the project interpreter. After adoption under the
current Task lease, use the same commands with `live` in place of
`staged`. The runner confines all temporary test fixtures to this scope.
