# Coordinated review for the nine manuscript editions

TASK-009 round 3 preserves the [round 2 continuation and promotion
handoff](../round2/operator-handoff.md). The two changes here cover the
coordinated TASK-022/023 review and the caller for the read-only public
review handoff. Use the exact current canonical Task and round throughout.

## Freeze the family reading roster

Prepare each complete reading package with a separately admitted preparer.
The installed order in `records_v2.FAMILY_OUTPUTS` matches the nine
document identities in the family. Use that order for every roster and
review set. Each package identifies one work and one exact edition candidate.

In the manager scope, write a closed v1 object with exactly
`schema_version, kind, rows`. Set the kind to
`edition_family_package_roster`. Each of the nine rows has exactly
`work_id, package`, where `package` is the original package Ref.
Register the source as a manager-owned Task artifact with an ID beginning
`edition-family-review-roster-`. Use the exact registered copy's Ref in
both the canonical subtask baseline inputs and each participating actor's
assigned context. Include all nine original package Refs in that context
in roster order. Supply the actual read grants for those packages.

The first reconstruction actors have the answer-free reader scopes from
the round 2 handoff. The shared roster supplies edition identity and order.
Each independent solver produces nine exact separate reconstruction records.
The manager preserves each original registration, then registers one
solver-owned review-set index as the primary Task candidate artifact.
Use a closed v1 object with exactly
`schema_version, kind, roster, reviewer, function, rows`. Set the kind to
`edition_family_review_set`, the roster to the assigned registered roster
Ref, the reviewer to the solver's actual Binding and the function to
`reconstruction`. Each row has exactly `work_id, package, review`.
Use the original review Ref and register each individual record before
registering the complete index.

An assigned Task reviewer receives only its paired solver's current
candidate as the canonical candidate input. Bind the same exact roster
and packages and each original paired reconstruction Ref. Each technical
assessment uses its work's original reconstruction Ref as `prior_review`.
Register the reviewer's nine separate fidelity records, then register one
index with function `fidelity` as the exact findings of that Task review.
The current Task candidate and assigned review gates establish the paired
roles and current versions. Keep their native dispatch and exact role/read
acknowledgment evidence, including each work's dispatch binding.

Promotion resolves the registered index to its scoped original. The owner
reopens all nine package, candidate, manifest and original review records
and checks the complete ordered role and version joins. A family index
containing an incomplete or rejected member stays pending for every work.
On each selected work, the existing substantive review, independence,
layout and manager decision gates still apply to its specific original
review records. Pass those specific Refs to the existing edition promotion
packet. Use the index for current Task membership. The publisher continues
to reopen each accepted edition through `inspect_accepted` with its own
admitted binding.

For a single work, the original exact review is the primary artifact or
findings and no family roster is needed. In a canonical solver/reviewer
pair the solver contributes reconstruction and the assigned reviewer
contributes fidelity of that exact reconstruction. Generic/implementation
review results continue through their own current verified result route.
Keep layout as its separate assigned observation.

## Reopen the prepared package for the public handoff

Keep the builder, preparer and promoter grants distinct. Include the
preparer's exact intended review-package area in the builder's read grant
when selecting the build if it will call the public checkpoint. The package
and separate preparer admission are retained under the prepared scope.
After the separate preparation succeeds, the installed public call is
`validate_delivery.freshness(original_manifest, builder_binding,
checkpoint='review_handoff', record_path=package_path)`.
Use the original manifest owner binding. The companion authenticates the
separate preparer and the complete candidate and reports
`ready_for_assigned_review`. This read can run with the builder's retained
current producer admission. The actual preparation and promotion APIs
continue to require their distinct current scoped assignments.

Run `verify.py staged focused` and `verify.py staged compatibility`
with the project interpreter from the project root. When the exact
reviewed installation is current, run the same checks with `live` in
place of `staged`. The positive public checkpoint uses the normal
installed Python entry point and the exact companion in an isolated
authority fixture. The family fixtures cover both Task category functions,
ordered passing membership and held cases. The qualified two-part
readback records the separate actual native output and range evidence.
These checks leave real manuscript assessments and release to the assigned
review and publication owners.
