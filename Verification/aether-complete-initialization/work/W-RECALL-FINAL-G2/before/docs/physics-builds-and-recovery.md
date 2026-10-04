# Physics builds and recovery

The three delivery adapters are local ports of the exact Mathematics source
snapshots recorded in
`Verification/aether-initialization/qualification-bootstrap/source-provenance.json`.
They retain that driver's staged builds, version checks, all-page review and
Darwin process supervision. Actual local Task admission comes exclusively from
`tools/physics/source_records.py`; no source-project grant or qualification is
imported. The source and artifact schemas remain those described in
[physics research records](physics-research-records.md).

The current profile is `control_records/physics/tool-profile.json`. Its
`boundary_qualified` status means the selected Darwin supervisor passed the
harmless denied-read, denied-write, denied-network and timeout/terminal-reap
check. It does not establish Biber execution, corpus compatibility, page review
or publication. `dependencies_ready` is a separate production gate. After the approved package installation, Biber 2.22 launches successfully with
the declared cache. The profile reports dependency readiness. The subsequent
qualified corpus batch
completed bibliography processing and delivered all nine canonical PDFs with
113 reviewed pages. The [completed initialization report](../Verification/aether-initialization/RESULT.md)
and [manuscript family](../Research/manuscript-family.json) retain the exact
accepted records. The boundary check alone is still a narrower observation.

## Prepare the exact runtime

Use the project `.venv/bin/python` (Python 3.12) for these standard-library
helpers; see [local runtime setup](sys4ai-runtime.md). Existing delivery receipts
retain the interpreter that actually produced them. Pass the actual current owner
binding as JSON with exactly `task_path`,
`assignment`, `actor`, `execution` and `generation`. The manager must grant the
exact work namespace, inputs and operation-specific outputs before execution.

`run_confined.py profile --binding-json BINDING` inspects the selected existing
TeX Live 2026, native bundled Poppler and Python executables and records hashes,
selected configuration/packages, missing inputs and requested limits. It installs
nothing. `qualify` performs the one small host-boundary check, and `check` reports
whether that boundary and the dependency gate currently permit production.
A profile refresh preserves successful boundary evidence only when the runner
and its selected Python/sandbox pins, runtime read roots and limits are unchanged.
New bibliography packages alone do not require repeating that successful check.

The canonical source names pdfLaTeX, so the port selects its existing pdftex
binary with the pinned `pdflatex` format. The existing native Poppler binaries
supply `pdfinfo`, `pdftotext` and every-page PNG rendering. Wrapper shell scripts
are not launched inside confinement. The Python boundary probe selects the
actual Mach-O Python application binary, avoiding the launcher's extra spawn.
The isolated recorder bootstrap verifies the exact adjacent `source_records.py`
hash and module origin before adding only that trusted helper directory to its
import path. It retains `-I -S -B`; neither the working directory nor `PYTHONPATH`
is used. The affected actual engine-version startup passed after the first
corpus attempt exposed the isolated import failure.

The installed universal Biber launcher invokes `xcode-select` and forks `lipo`.
The initial confined probe denied that path and wrote no cache files. Preparation
instead preserved its exact intact arm64 slice under the granted project cache,
with source binary hash, slice offset/length and derived hash recorded. It admitted
only the exact extracted Perl interpreter when the next probe identified that
required executable. No fork or network permission was added. This is exact-byte
provenance; it does not claim vendor signature verification.

The prepared cache contains 4,040 regular files (173,414,829 bytes), with no
symlinks or hard links. Six immutable inventories are each below 103 KB. The
profile pins the universal binary, derived slice, extracted interpreter and
complete inventories. Production verifies every cache file and rejects unlisted
files before and after Biber; only the exact inventoried cache subtree is readable.
The environment uses `PAR_GLOBAL_TEMP` and `PAR_TEMP` with `LANG=C`. The successful
`--version` launch needed no cache-write permission. Preparation receipts and
both diagnosed denials remain in the delivery assignment's evidence namespace.

The current combined qualification retains the old general denial/timeout runs
against their original runner. A one-purpose machine comparison establishes that
all non-Biber Session initialization, launch, policy and monitor statements,
limits, RSS sensor, tool-pin checks and recorder helper are unchanged, with the
same relevant runtime context. Separate actual Biber launch evidence binds the
new runner. This inspection does not claim that old executions used new code.

Actual bibliography processing requires temporary files. Biber alone receives a
new empty `biber-scratch/` subtree inside its admitted job directory, separate
from immutable configuration/home and the pinned read-only packed cache. Its
16 MiB reservation is deducted from the existing document staging budget. The
supervisor inventories scratch through no-follow directory descriptors, rejects
aliases/nonregular files and more than 128 entries, monitors aggregate bytes,
and stops/reaps on an observed excess. The existing kernel per-file limit also
covers temporary files. Aggregate byte/count monitoring is sampled, not a hard
filesystem quota. Recorded runs and document summaries retain observed scratch
peaks and combined retained/scratch accounting.

After terminal reap the trusted supervisor removes the verified scratch subtree;
unreaped ownership or unsafe cleanup remains an explicit failure. The affected
integration used exact `.bcf` and `.bib` bytes from the retained failed production
attempt. Biber processed its 16 citekeys with APA sorting, wrote `.bbl`, and exited
zero with no stderr. Sampled scratch peaked at 6,147 bytes and three entries and
was removed after reap. No TeX pass or fixture manuscript was run for that check.

The selected ceilings are six engine passes, two Biber passes, 180 seconds per
document, a sampled 2 GiB process-RSS threshold and 256 MiB complete retained
staging per document. These locally chosen ceilings are enforced bounds. The
accepted nine-document
corpus batch completed within them; that observation does not qualify a larger
or changed corpus. RSS is observed by libproc
and terminal wait4, so short overshoot remains possible; it is not a kernel hard
RSS cap. File size uses RLIMIT_FSIZE, stdout/stderr are bounded, and cancellation
kills and reaps the owned process group. A failed reap retains blocked ownership.

## Build and inspect

Place the artifact manifest beneath the current assignment's exact work grant.
Use the installed artifact schema, full `.bib` logical filenames and
`scientific_review_refs`. Declare all canonical TeX/dependencies in
`research_roots`; list individually reviewed exclusions only when necessary.
The nine-document family inventory remains the source for corpus selection.

The comprehensive document declares generated `document.bib` with the exact
source span at lines 6–80 of `aether_flow_ontology.tex`, its complete source hash
and span hash. The driver copies those bytes before the engine and verifies the
source's `filecontents*` boundary. Its existing overwrite command receives only
that exact generated output slot, and the generated bytes are checked again.
Standalone papers declare `shared/references.bib` as a bibliography dependency.
Neither route changes canonical TeX or bibliography bytes.

Run `build.py build MANIFEST --binding-json BINDING`. Every document has its own
bounded staging directory. The engine reads declared source copies and selected
runtime files; output paths are predeclared. Biber consumes the observed `.bcf`
and the declared databases. A changed `.bcf` requests another bounded Biber pass.
Engine convergence includes `.aux`, `.toc`, `.out` and `.bcf`; unresolved citations,
references, glyphs or rerun requests block the candidate. Logs and recorder inputs
retain exact observed dependencies. The complete current Task is snapshotted
within the actual owner's 1,000,000-byte bound, never truncated.

Each completed tool call now fsyncs its bounded stdout/stderr files and exact
run receipt before another call can start. Each complete document then fsyncs a
separate detail record. The aggregate keeps compact source/PDF/page summaries
and exact detail hashes; the existing research interface remains intact. Run,
document, aggregate and failure JSON stay within 250,000 bytes. The complete
Task snapshot retains its separate unchanged 1,000,000-byte owner limit.

A failure record contains only the initial context and completed document/run
references, so it does not retry serialization of an oversized aggregate. Already
written leaves survive a later failure. Their bytes remain immutable during
edition relocation; readers resolve stored job references against the leaf's
current directory and retain original invocation paths as historical facts.
Freshness checks verify the detailed receipts, diagnostics and measured resource
values as well as each compact summary. Retained leaf/diagnostic bytes remain
inside staging accounting.

The first nine-document attempt retained nine PDFs and 113 rendered pages but
lost all per-run measurements when aggregate serialization failed. Final files,
logs and control-flow evidence cannot reconstruct actual elapsed/RSS/pass data.
Those outputs stay unqualified historical evidence. The necessary qualifying
rerun subsequently completed all nine affected documents after this fix and
retained their measured run records. The failed attempt remains history; no old
measurements or review passes were reconstructed. The focused persistence check
uses retained metadata only and performs no document compilation.

Success returns `awaiting_all_page_review`. Inspect every PNG at readable detail
and bind the review to the exact candidate-record hash, PDF hash and ordered page
image hashes. The review requires every page number, context sufficiency, no
material clipping, and actual findings. A synthetic test receipt is not evidence
of visual observation. `build.py promote MANIFEST --binding-json BINDING
--candidate-record RECORD --layout-review REVIEW` validates those gates and moves
the complete edition. It retains the original candidate record and writes a
separate accepted record. Source, tool, profile, dependency, output or review
changes invalidate affected current delivery.

A later build can supply `--prior-record` with a successful candidate, accepted
record or failure record from the same assignment namespace. Use a new immutable
manifest version for changed inputs. The driver retains complete prior attempts
and reuses only documents with identical declarations, current source/dependency,
tool/profile and output hashes, plus a valid preserved owner admission. It executes
only missing or changed documents. Reused files and rendered pages stay at their
original paths with exact prior-record links and retained-byte accounting. Changed
runtime/driver/profile evidence blocks reuse rather than concealing a stale pass.

A new combined candidate still requires a review bound to its exact record hash.
Prior all-page observations may support unchanged page hashes and context, but
changed or reflowed pages require actual observation. No output is marked reviewed
merely because a prior build succeeded. This continuation route has focused
eligibility coverage; actual multi-document recovery remains unexercised until a
real failure or source correction warrants it. Do not repeat a successful unchanged
batch merely to test recovery. The helper reuses complete documents only; it
has no partial engine-pass or standalone `.bbl` continuation operation. Retain
such partial output as evidence. If a corrected runtime blocks an incomplete
document, its necessary rebuild is distinct from repeating completed documents.

## Publish the canonical PDFs

Edition promotion does not replace corpus PDFs. A later assignment must have
exact write grants for each existing canonical PDF and
`Research/manuscript-family.json`. Bind an immutable prepublication family
snapshot as its Task input, not the writable live map.

`build.py publish MANIFEST --binding-json BINDING --publication-request REQUEST`
requires a bounded request beneath the current work namespace. Its fields are:

- `schema_version: 1`, exact two-key `manifest` and accepted `record` references;
- exact `family_snapshot`, `family_path` and prepublication `family_sha256`;
- `destinations`, each containing `document_id`, canonical `path`,
  `expected_sha256`, unchanged two-key `original_pdf` recovery reference, and
  reviewed `candidate_sha256`.

All source/review/owner gates must still pass. Every destination must match its
family entry and have an explicit exact grant. Before replacement the operation
retains the previous PDF beneath its transaction directory. Each PDF replacement
is atomic; the set is a sequence with immutable journal checkpoints. The family
map is updated only after the whole PDF set succeeds and retains every original
recovery reference. Its current PDF link refers to the accepted edition; the
publication journal independently binds identical bytes at canonical `pdf_path`.
The current pointer links the immutable final publication journal, allowing
freshness checks to verify the canonical PDFs and family version as well.

A failure returns `partial_or_blocked` with actual completed steps, expected
hashes and recovery backups. It does not claim an atomic multi-file transaction
or roll back silently. Resume only the identical request after reconciling the
actual paths under a current exact grant. A changed target or source requires
manager-directed recovery and rebinding. Never overwrite the last good PDF with
failed or unreviewed staging. No operation grants Git or external distribution.

## Exact schema-reference publication refresh

`refresh_publication.py` handles only the approved
`publication-refresh-closure-v9.json` request. It compares the preserved published
family and current family byte-for-byte, allowing only the named schema digest
replacement, and verifies the exact parent correction. The accepted record is
checked through the existing explicit-record freshness route, which retains all
source, runtime, implementation, PDF, rendered-page and review gates.

`check` is read-only. `apply --binding-json BINDING` requires the original
`AETHER-CORPUS` native owner under a current admitted assignment whose context
contains both the exact closure reference and this helper's current path/hash.
It appends one immutable journal beside the original publication journal and
atomically changes only `current.json`'s publication reference. The new journal
links the preceding journal, family snapshot, pointer and correction provenance.
An identical interrupted request can resume; an already selected identical
journal returns `already_refreshed`. Changed inputs or pointer content block it.
The helper edits no family, PDF, old journal, accepted record or pipeline source,
and this metadata renewal regenerates no measurements or visual observations.
