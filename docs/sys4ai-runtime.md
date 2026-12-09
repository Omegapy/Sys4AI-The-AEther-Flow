# Local Sys4AI runtime

The selected host is macOS arm64 with Python 3.12 available at
`/opt/homebrew/bin/python3.12`. The checked input inventory is
[`tools/runtime/runtime-inputs.json`](../tools/runtime/runtime-inputs.json).
The project owns four separate environments. Create them locally; installed
environments from another project are not portable setup inputs.

| Environment | Exact setup input | Purpose |
| --- | --- | --- |
| `.venv` | [`requirements-core.txt`](../tools/runtime/requirements-core.txt) | Standard-library core helpers and PyMuPDF 1.28.2 for authorized PDF normalization |
| `.venv-memory-pilot` | [memory lock](../.agents/skills/memory/requirements-backend-pilot.txt) and [Basic Memory profile](../reference-assets/MEMORY-depo/profiles/basic-memory-v0.23.0.json) | Separate Basic Memory 0.23.0 compatibility pilot, index build and local queries |
| `.venv-ontology-standards` | [standards lock](../.agents/skills/ontology/requirements-standards.txt) and [profile](../.agents/skills/ontology/profiles/standards-v1.json) | Local RDF, SHACL and finite inference |
| `.venv-ontology-semantic` | [semantic lock](../.agents/skills/ontology/requirements-semantic.txt) and [profile](../.agents/skills/ontology/profiles/semantic-v1.json) | Independent local ontology embedding runtime |

## Qualified local operations

Core Python 3.12.13 and PyMuPDF 1.28.2 are installed in `.venv`. The
[bounded repeat setup](../Verification/aether-complete-initialization/manager/g2/core-repeat-setup.json)
preserved all 51 selected canonical/configuration files. The separate Basic
Memory 0.23.0 environment and eight exact model files were provisioned locally.
All 14 mandatory [isolated compatibility checks](../Verification/aether-complete-initialization/manager/g2/memory-isolated-assessment.json)
passed, including an actual interrupted vendor process and exact recovery.
The [root pilot](../Verification/aether-complete-initialization/manager/g2/memory-root-pilot.json)
then exercised repeat reindex, text/vector/hybrid retrieval, owner rejection,
disabled fallback and read preservation. The [enablement receipt](../Verification/aether-complete-initialization/manager/g2/memory-enablement.json)
records enabled local retrieval with hybrid as the default and a successful
configuration-bound reindex.

Standards, finite inference, ontology semantic retrieval and action guards are
selected in `ontology-advanced.yaml`. The standards worker passed all ten host
certification checks; [recertification after the interchange repair](../Verification/aether-complete-initialization/manager/g2/standards-recertified-after-interchange.json)
binds the affected installed code. An actual [ontology semantic build](../Verification/aether-complete-initialization/manager/g2/ontology-semantic-index-compact.json)
indexed 193 records using the pinned local model. That build is historical
operation evidence: later helper, configuration or source changes require a new
index before current retrieval can pass.

All 48 selected-backend public action-family cases and the context-change and
recovery checks [passed](../Verification/aether-complete-initialization/manager/g2/guard-qualification-final-summary.json).
Those tests use synthetic native identities. The separate [guard enablement](../Verification/aether-complete-initialization/manager/g2/guard-enablement-reopened.json)
used the actual current manager and reopened the committed files. Health checks
exercise guard validation; they do not establish a guarded production write.
Curator also completed an actual selected wiki maintenance operation and
[consumed only its exact obligation](../Verification/aether-complete-initialization/manager/g2/curator-wiki-consumption.json).
Other catch-up items remain pending where metadata alone cannot establish source
validation. Session maintenance was later removed; the Curator runs only as a commit-workflow stage.

These receipts establish their named operations and exact input versions.
Use the checks below for current readiness, and the [complete-initialization
result](../Verification/aether-complete-initialization/RESULT.md) for final
guarded publication, product freshness, browser acceptance and Task completion.
Installation, enablement, observed use and scientific acceptance remain separate.

## Core setup and launch

From this project root, run the explicit setup only within authorized dependency
scope. It verifies host/interpreter boundaries, creates a missing environment and
installs only the hash-pinned extraction wheel. A repeat leaves canonical project
content and configuration alone.

```sh
/bin/zsh tools/runtime/setup-core.sh
.venv/bin/python -B .agents/skills/memory/scripts/memory.py --project-root "$PWD" validate
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" validate
```

`memory.py validate` checks retained historical records and may report origin
diagnostics after a manager generation changes; evidence for active records and
the selected operational health checks below are separate current readiness gates.

Open `Launch Project.command`, or explicitly run:

```sh
.venv/bin/python -I -S -B .agents/skills/ontology/scripts/project_app.py --project-root "$PWD" --open
```

The launcher chooses the child `.venv/bin/python` before host fallback candidates
and requires Python 3.12. Launch and reader requests never install packages,
download models, build frontend assets or maintain knowledge products. Closing a
browser tab does not stop the service; use the existing app stop operation.

## Optional owner setup

These operations need their own current configuration and scoped authority.
Installed packages are separate from qualification and persistent enablement.
The ontology owner supplies exact provisioning and certification operations:

```sh
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" profile-setup standards --provision
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" profile-setup semantic --provision
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" prepare-model
```

The Basic Memory environment is created locally with the selected Python 3.12
interpreter. Resolve its build dependencies from the exact URLs and SHA-256
values in the profile's `build_dependencies`; install those verified artifacts
first. The actual provisioning used the [derived build requirements](../Verification/aether-complete-initialization/manager/g2/memory-build-requirements.txt)
and these commands after creating `.venv-memory-pilot`:

```sh
.venv-memory-pilot/bin/python -I -m pip install --disable-pip-version-check --require-hashes --no-deps -r Verification/aether-complete-initialization/manager/g2/memory-build-requirements.txt
.venv-memory-pilot/bin/python -I -m pip install --disable-pip-version-check --no-build-isolation --require-hashes -r .agents/skills/memory/requirements-backend-pilot.txt
.venv-memory-pilot/bin/python -I -m pip check
```

Compare the build requirements with the current exact profile before reuse.
Do not replace a failed pinned artifact with a newer package. Preserve a failed
environment and report the exact unresolved input before rebuilding.

Memory model setup reads the profile's `model.files` list: fetch only those exact
URLs into staging, verify every `sha256` and `bytes` value, then place the verified
files beneath `.sys4ai/memory/model-cache/<model.revision>/`. Preserve unknown or
changed existing files for owner review. The ontology `prepare-model` operation
uses its own profile and cache. Both profiles pin revision
`52398278842ec682c6f32300af41344b1c0b0bb2`; that common model version does not merge
their environments, certificates, indexes or ownership.

Follow the [memory pilot contract](../.agents/skills/memory/references/basic-memory-pilot.md)
for mandatory qualification, exact-grant reindex and recovery. Obtain the concrete
request using `memory.py --project-root "$PWD" reindex-payload`; bind its exact
digest and state paths in the current owner's maintenance grant, then use
`reindex --grant-file GRANT --actor CURRENT_OWNER --expected-payload-sha256 DIGEST`.
Configuration or producer changes require the owner to refresh affected products.
Recovery uses the original operation and current grant, never a normal read.

For ontology enablement, `profile-configure REQUEST.json` accepts the exact
`profile`, `enabled`, `expected_config_sha256` and `authority` fields. The
[owner contract](../.agents/skills/ontology/references/commands.md) defines the
current Director or confirmed Task-manager binding, including exact Task bytes,
execution, generation, native observation and write scope. A saved request does
not renew that authority. Replay or partial receipt completion uses the same
request and fresh current authority. Enabled guards require a current guard
adapter and standards backend. Changed helper, source, package, model or
configuration versions require affected owner refresh before current-readiness
claims; retain durable journals and previous accepted products for recovery.

Read current selected runtime state without provisioning. Require every selected
product/profile explicitly so that an absent or disabled component cannot be
mistaken for a passing neutral starter:

```sh
.venv/bin/python -B .agents/skills/memory/scripts/memory.py --project-root "$PWD" health --scope selected --level operational
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" health --scope selected --require compile --require build-wiki --require link-memory
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" advanced-health --scope selected --level operational --require standards --require inference --require semantic --require guards
```

Operational memory health starts a bounded local query worker; it starts no
service and performs no model download or index build. A disabled profile or
missing/stale product remains an explicit limitation. Use the memory owner's
`backend-recover` with the original operation ID and current exact maintenance
grant for interrupted reindex work. Never delete unresolved journals or treat
the entire `.sys4ai` tree as disposable.

## Product refresh and bounded knowledge operations

After authorized source, guide, note, helper or configuration changes, first
settle canonical publication and memory applicability. Recertify the standards
worker when its certified inputs change. Use the memory owner's exact-grant
reindex, then explicitly rebuild the selected ontology products:

```sh
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" compile
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" build-wiki
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" build-semantic-index
```

`build-semantic-index --document PATH` includes only explicitly selected allowed
documentation. `link-memory --record MEMORY/SELECTED.md --concept EXACT_ID`
needs the reviewed record/concept selection; preserve that selection when
refreshing. These are explicit owner writes, not reader-side repairs. Rerun the
required health checks after the last affected edit. A committed publication
receipt does not itself make derived products current. A stale, incomplete or
unavailable result remains visible until its owner resolves the exact cause.

The [bounded RDF interchange](../Verification/aether-complete-initialization/manager/g2/standards-interchange-summary.json)
exported three selected records as 72 quads with exact source provenance and
staged them as a durable draft. It published no imported assertion. For a new
bounded export, repeat `export-rdf --record-id EXACT_ID` for each approved
record, choose a new authorized output path and retain the generated manifest.
JSON-LD without `--graph` preserves selected source provenance triples;
Turtle/XML requires `--graph asserted`, with provenance in the manifest.
Selection does not silently include endpoint records or extension graphs.
`import-rdf` requires an already allowed source and its exact manifest.
Namespace changes, unsupported or lossy data remain diagnostics for explicit
semantic review. Only the separate proposal validation, review and publication
workflow can adopt a supported candidate.

Operational inference health computes the complete selected closure through
`infer_diagnostic`, returning counts and digests. It does not deliver every proof.
The full inference route retains its proof/provenance output and can report
`output_limit` for an oversized response. Use exact bounded premise/goal
selection for a scoped full proof, following [the standards contract](../.agents/skills/ontology/references/standards.md).
Do not increase limits, remove required premises or infer physical validity from
a successful graph operation. Semantic similarity is a sourced retrieval aid;
exact vocabulary and source review retain priority.

## Recall and source boundaries

Lessons requests `search --mode lexical --selection saved-notes --limit 15`.
Selection occurs before scoring and truncation, and remains attached to the
exact-note reopening query. Mixed source search keeps `--selection all`.
Open a note's full body and evidence before applying it. `verified_current`
describes current evidence applicability, separately from its supported historical
claim. The capacity/historical-reader and mirror-path lessons retain supported history
with changed source applicability after their Task-owner and reader repairs; the
bounded-output lesson MEM-20261004-B012C9E7 also retains supported history, but its
generation-2 execution origin leaves current applicability unverified. Neither historical notes nor earlier completion receipts are rewritten
to describe later code.

The app owner runs with `-I -S`, verified helper bytes, bounded execution, denied
network and denied writes. It imports only selected owner modules. The current
research selection uses Lean declaration and status evidence and bounded Typst
text. These reads do not execute manuscript or proof code. PDF text comes from
explicit maintenance in the extraction environment. Lookup requires current
project, source, producer and extractor pins and an exact product hash in a
completed current-configuration reindex receipt. It checks at most 200 receipts
of up to 2 MB each. Missing or stale products remain unavailable until an
authorized rebuild.

Saved-note coverage is independent of corpus extraction limitations. PDF text
order, equations, figures and layout still need visual confirmation. Text recall
does not establish mathematical understanding, all-page review or global PDF
body indexing.

## Process watchdogs

Curator's Git reads, setup and recall helpers, the ontology standards
worker, and the Project app's accepted requests use a 60-second default
deadline. The Explorer connection can stay open for 62 seconds so the
service can return a result, and its browser client waits up to 75 seconds.
Longer build, indexing, and native compiler deadlines reflect their
workloads. The app's short header and body deadline covers incomplete
connections. Curator's 30-second maintenance budget applies to the separate
owner work allowed per session.

## Qualified Lean and Typst workflow

The [exact selected runtime](../control_records/physics/runtime-selection-four-module-r7.json) pins Lean 4.34.0, mathlib, Typst 0.15.1, font and bibliography assets, and the local PDF route. The [native delivery profile](../control_records/physics/native-delivery-profiles/delivery-cleanup-60s-v1.json) binds native compilation and PDF qualification. The shared supervisor allows up to 60 seconds for cleanup after signaling a subprocess. Its Lean proof path uses a 300-second deadline, 8 GiB observed RSS ceiling and 2,000,000,000-byte structural export limit. The PDF tooling retains its 4 GiB ceiling and 128 MiB staging limit. The ontology action guard has a separate 60-second evaluation deadline.

```sh
.venv/bin/python -B .agents/skills/memory/scripts/memory.py --project-root "$PWD" search --mode hybrid --limit 10 restProjector_orthogonal
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" read urn:sys4ai:ontology:project:sys4ai-the-aether-flow:observer-rest-projector-assumptions
.venv/bin/python -I -S -B .agents/skills/ontology/scripts/project_app.py --project-root "$PWD" --open
```

Use the app's **Close reading session** to revoke the session. The local service stops through **Stop app** or the same launcher with `--stop`. The [active ontology sources](../ONTOLOGY/modules/project/project.jsonld), [formal-status selection](../Research/formal-status.json) and installed memory owner give exact source lineage. The [retired TeX reading guide](../aether-flow-ontology/aether_flow_manuscript-sets/TeX/README.md) retains the source archive. Current commands produce native output under the qualified owner.

## External prerequisites and evidence limits

The standards owner requires Darwin `/usr/bin/sandbox-exec`. The reviewed app
frontend is a separate packaged build; rebuilding it requires the existing
Node/npm lock and build instructions. Manuscript delivery additionally requires
the qualified Typst, native fonts and PDF tools, with all-page rendering and review under
[the publication policy](../Policies/physics-publication.md). Core environment
setup installs none of those host tools. Linux, Windows and another Python or
architecture are not qualified by this host's receipts.
