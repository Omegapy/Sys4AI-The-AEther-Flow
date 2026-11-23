# TASK-008 native adapter interfaces

Use the existing scoped producer binding and edition manifest. The command is
`.venv/bin/python -B tools/physics/build.py build MANIFEST --binding-json BINDING --part-position 2`.
Omit `--part-position` to consume the first pending declaration. An exact current
`checkpoint` or its latest exact part/edition record can be supplied through
`--prior-record` under the same manifest, implementation, runtime and admission.
A selected unchanged successful part can be requested again and reopens its
saved evidence. A part attempt produces `part_record`, a `checkpoint`, and
the typed declaration and completed position coverage. The complete
`edition_candidate` is `record` only when all ordered parts and assembly checks
are complete. An assembly window contains at most 20 parts. Build responses
remain pending review until the independent later gates. A requested, failed
or interrupted attempt keeps its exact position, observed receipts and pending
coverage. Unconfirmed terminal cleanup holds further work in that series.

The adopter publishes the five exact files as one reviewed local source set.
The qualification owner then uses the unchanged `run_confined.create_native_profile`
and `validate_native_qualification` routes with the current runner/source pins,
default 300 seconds, 4 GiB, 128 MiB, 65,536 diagnostic bytes, 4,096 entries and
16 processes. Existing total native qualification requires its original eight
observed cases. Its Task owner captures actual admission in the exact scoped
work directory.

Create the PDF v2 profile through
`native_pdf.prepare_profile(path, binding, schema_version=2, range_adapter=ref)`.
The Ref must name the exact installed `tools/physics/native_pdf_range.py`. The
profile explicitly pins the fixed PDF facade, actual runner, selection, package
and local inventory. Qualify the exact profile with the existing owner object
`{binding, admission, baseline}` and four distinct retained run Refs at
`checks.boundary`, `checks.timeout`, `checks.cancel`, and `checks.inspect_range`.
The `native_pdf_qualification` record has schema version 2 and the existing
closed profile/owner/checks/status fields. The first three cases use the fixed
boundary and sleep probes. Give the timeout probe enough prelaunch margin to
observe the actual sleeping process before expiry. For inspect_range use a
multi-page controlled document and a strict non-initial window such as page 2
of 3. Actual supervisor receipt and terminal cleanup are required in each
case. The qualification owner saves these receipts separately from retained
v1 qualification. The producer verifies that these sources are outside its
own write grants.

Use the existing `native_delivery.prepare_runtime` with the distinct qualified
native profile/run pair and the qualified PDF v2 profile/run pair. The versioned
range request is `{operation:"inspect-range",pdf,pdf_sha256,first_page,page_count}`.
The run returns actual process, deadline, diagnostic, staging and cleanup fields
and an independent `result_status`. The typed result comes from
`native_pdf.inspect_result(stage, run)` and carries the exact PDF Ref, hash and
size, total page count, requested first and returned count, plus one measured
text/render Ref pair per exact page. A range job owns its own stage. A part
candidate's `page_index` is a `coverage_interval` table whose interval receipts
bind `part_id`, `pdf`, exact `run` and exact `result` Refs.

Current candidate freshness uses the existing `validate_delivery.freshness`
entry with the exact complete edition candidate for `saved_checkpoint` or
`candidate_submission`. Review and promotion are routed to the fixed future
`tools/physics/edition_review.py` companion through `freshness(manifest_path,
binding, *, checkpoint, record_path)` and `promote(manifest_path, binding,
candidate_record, layout_review_path, *, edition_evidence)`. The later publisher
owns `tools/physics/edition_publication.py` and its `publish(manifest_path,
binding, request_path)`, `freshness(manifest_path, binding, *, checkpoint,
record_path)` and `family_freshness(family_ref, manifest, outcomes)` calls.
Both distinct callers require an actual current lease and an exact read grant
for the original v3 builder manifest. Their future implementations must check
the exact retained builder admission and all applicable release inputs.
V3 review and publication remain held while those companions are absent.

Focused checks inject native authority and supervisor observations, use the
real typed record readers and render controlled PDF fixtures with PyMuPDF. The
distinct native qualification and scoped two-part producer supply actual live
runtime, cancellation and cleanup evidence after adapter adoption. Attributable
visual and scientific assessment remain separate.
