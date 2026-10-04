# Physics research records

The project-local adapters prepare exact source-linked packets and read the
installed Task owner's gates. They do not create Tasks, grant native leases,
publish knowledge or certify physics. Scientific statements stay in canonical
TeX; records contain exact file, line-span and label references.

`research-manifest-v1.json` describes versioned problem records under
`Research/Problems/<problem-id>/research-manifest.json`, their `results.json`
locator register and frozen question. It separates the original question from
its interpretation, fixed-assumption audit from open construction, source
assumptions from imported benchmarks, and the GR target from its regime and
recovery extent. Additions retain identities, purposes and dependencies. Outcomes
keep derivation, counterexample to entailment, scoped obstruction and unresolved
search distinct. Scientific, computation, formal, editorial, build, visual, Task
and distribution statuses retain separate evidence.

Use `research_links.py intake` to prepare a packet for an already admitted
assignment, `chain` to read current owner eligibility and `assembly` to reference
an accepted source without copying it. Bind packets through the normal owner
workflow before native use. No current target-local research Task is instantiated
by this installation. Read-only `question` and `status` requests remain read-only.

Run `tools/physics/validate_research.py --family Research/manuscript-family.json`
with an available Python 3.12 interpreter for the existing manuscript inventory.
Its nine original PDFs remain historical and unqualified. `original_pdf` points
to an exact recovery copy under the evidence namespace's `original-pdfs/` folder;
`pdf_path` identifies the separate canonical corpus path that a future authorized
delivery may replace. Source references remain in `entrypoint`; a later delivery uses
`current_delivery` links to an actual owner manifest, record and reviewed PDF.
Original recovery refs must be preserved when those links are added. Validation
checks recovery-copy hashes independently of the bytes at `pdf_path`. The bibliography
coverage evidence is reused from the accepted restoration record.

## Interface for delivery work

`source_records.py` supplies `ROOT`, `safe_relative`, `local_path`, `sha`,
`reference`, `RecordError`, `require`, `admitted_scope` and `retained_scope`.
`reference` accepts only `{path, sha256}`. Paths are project-relative, contain no
traversal, and resolve to local regular files without symlinks or hard-link
aliases. These checks are cooperative validation, not host confinement.

An owner binding has exactly `task_path`, `assignment`, `actor`, `execution` and
`generation`. `admitted_scope(binding)` loads the exact reviewed installed Task
provider, checks its current native producer, role reads, baseline, input packet
and active lease. It requires one exact granted work namespace:

- `Tasks/<selected-task>/artifacts/orchestration/work/<assignment>`; or
- `Verification/aether-initialization/<target-task-id>/work/<assignment>`.

A broad parent grant does not imply either namespace. The Task must belong to
this child project; a depot Task, copied snapshot or invented actor cannot supply
its lease. `retained_scope(binding, admission_ref)` checks a preserved exact
admission snapshot inside that work namespace against the local Task identity.
Historical provenance cannot authorize current writes.

The research code imports no build driver or confinement runtime. Its lazy
`freshness(manifest_path, binding, checkpoint='final_delivery')` delegates only to
the future `tools/physics/validate_delivery.py`. Missing delivery capability fails
closed. The return must include `status: current` and exact `record.path` and
`record.sha256`. The owner record must contain `owner` and `documents`, each with
`id`, exact `sources` and exact PDF `outputs`. Research validation also checks
that every declared source/fragment and PDF matches that record. The family map
additionally binds shared dependencies.

The artifact schema preserves source/dependency/output roles while specializing
bibliography to `backend: biber`, `style: apa`, full `.bib` logical filenames and
an explicit `generated` list for embedded bibliography spans. Numeric limits are
requested bounds, not qualification: the selected tool profile must set and
enforce actual ceilings. `bibliography_passes` is explicit. No Mathematics tool
profile, copied maximum, build result or confinement claim is inherited.

Minimum verification for this port uses the actual nine-document inventory and
one changed-source rejection in the production adapter, plus changed-file static
checks. Native owner admission, research packet handoff, build freshness and
all-page PDF delivery remain for the separately assigned target-local execution.
