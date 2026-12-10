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

## Project configuration and setup rules

The sections below, from Foundation contracts to Shared Project app, hold the
project's rules for configuration, storage, setup and optional components.
[SPECS.md](../SPECS.md) links here.

## Foundation contracts

Following installed foundation specifications describe supported ownership and setup behavior.
Current receipts establish actual installation; configuration, authorization, dependency readiness and runtime behavior require their own evidence.
Authority-bearing `SOUL.md`, `AGENTS.md` and `ROLE.md` and destination memory and ontology bindings remain unchanged by this specialization.
New authority changes require affected owner's supported review and rebinding route.
Initializer edition history, rules tied to numbered editions and past handoff observations, read on demand: [reference](initialization-history.md).

## Python environment

Use project-local Python 3 virtual environment at `.venv/` when Python-based project tools require one.
Dependency installation needs its own authorization.
Bundled governance and project-setup helpers use Python standard library.
Use Python 3.12 for depot's documented checks.

Depot-hosted standard-library setup and static checks use existing depot Python 3.12 environment with target root explicitly selected.
This does not provision project runtime.
Never copy or move another project's installed environment.

After authorized creation of this project's environment, activate it with `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\Activate.ps1` in Windows PowerShell.
Check `python --version`; leave it with `deactivate`.

## Skill and runtime dependencies

| Dependency | Use in this project |
| --- | --- |
| Python standard library | Bundled Task, role-catalog, implementation-plan, To-TRD and project-setup helpers require no third-party Python packages. |
| `PyMuPDF` | PDF inspection, text and image extraction and page rendering through `pymupdf` or `fitz` when that library is selected. `pdf-pymupdf` skill is not one of this project's embedded starter packages; verify actual availability before use. |

Declare selected third-party dependencies in project's tracked dependency manifest before authorized provisioning.
Verify actual selected runtime before using skill.
Template or depot availability does not establish target dependency readiness; this governance work installs no package or environment.

## Governance setup

Depot's `init-new-project` helper reads starter assets only from registered Template.
Its `create` and `prepare-existing` routes specialize identity, adopt complete governance packages, preserve customized content and maintain factual project registration.
Setup records source hashes and checked stages in project-owned `control_records/project-setup.json` receipt.
Equivalent reruns preserve identity and avoid duplicate registration.

Licensing starters: `LICENSE`, `LICENSE-CODE` and `LICENSE-DOCS`.
They define Apache 2.0 code / CC BY 4.0 document split and default attribution.
Earlier setup editions retain their own source requirements; rerun does not adopt later licensing edition.
Follow initializer skill for recognized markers and explicit adoption boundaries.
Numbered-edition rules: [initializer skill](../.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](initialization-history.md#from-specsmd-section-governance-setup).

Setup does not define product runtime or configure repository.
Product implementation, dependency installation, Git setup and publication are separate project work.
Existing independent project state remains project-owned.

## Git exclusions

Preserve existing project-owned [.gitignore](../.gitignore) and independent repository state.
Initialization does not authorize Git mutations or replacement with depot exclusions.
Any later necessary exclusion change needs its exact project-local scope and review.

## Task and role storage

Task helper preserves schema-1 history and adds versioned orchestration extension for enabled records.
Task state, role definitions, native execution and managed document lifecycles stay separate.
Role definition files, location, index and pair eligibility: [role skill](../.agents/skills/manage-subagent-roles/SKILL.md).
Role mutation helper uses Python standard-library POSIX advisory locking; unsupported hosts must report missing capability rather than bypass it.
Orchestration requires no database, queue service, memory/ontology backend or new production package.

Use installed Task and role contracts for current commands, exact writer and version checks, index repair, selected legacy transition and recovery.
Initializer starter data excludes native handles, live execution and role transition runtime receipts.
Existing customized projects require their own reviewed adoption; registration and read-only inspection do not migrate them.

## Project memory runtime

Memory core, Task integration and lexical source lookup use Python 3.12's standard library.
`memory.yaml` and record frontmatter accept documented JSON object subset of YAML; governance helpers import no general YAML parser.
Canonical notes live only in `MEMORY/`, with adopted contracts under `reference-assets/MEMORY-depo/`.
Configuration and canonical records remain trackable; Template starts empty with neutral identity and backend disabled.

Optional PDF extraction is declared in memory skill's `requirements-extraction.txt`.
Pinned Basic Memory local pilot has separate `requirements-backend-pilot.txt`, immutable model profile and runtime.
Initialization and lookup install neither.
Backend's ordinary CLI/MCP writers are not canonical publication tools; guarded adapter uses derived products and exact result revalidation.
Failed compatibility gate retains lexical use.

Memory [state-path contract](../.agents/skills/memory/references/state-paths.md) distinguishes rebuildable projection, normalization, index and model products from durable backend configuration and pending maintenance journals.
Never classify whole `.sys4ai` directory as disposable.
Numbered-edition rules: [initializer skill](../.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](initialization-history.md#from-specsmd-section-project-memory-runtime).

## Learning capability

Complete `what-did-you-learn` skill and `reference-assets/LEARNING-depo/` resources supply learning review and improvement disposition through existing memory completion reference; record schema, publication, retrieval and recovery remain owned by memory.
Canonical learned records remain project-local in `MEMORY/`.
Numbered-edition rules: [initializer skill](../.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](initialization-history.md#from-specsmd-section-learning-capability).

Selected prior-edition adoption uses `prepare-existing --adopt-module what-did-you-learn`.
Optional `--refresh-dependency memory` requires complete unchanged receipt-owned dependency package.
Existing setup receipt gains validated `module_adoptions`, preserving its original base fields and content-hashed history.
Existing configuration, capture off, bound governance, customizations and notes remain intact.
First memory binding may add its missing stable completion link before local authority hashes are computed.

Standard-library read-only assessment separates interface capability, capture preference, current binding, required operation grants and optional backend status.
Unknown customized inspectors are preserved without execution.
No setup or lookup installs backend, starts service, records transcripts, adds runtime hooks or provisions model.
Inspect installed learning and initializer contracts for supported commands and exact recovery boundaries.

## Ontology starter

[Ontology contract](../reference-assets/ONTOLOGY-depo/profile.md) defines strict JSON-LD subset with pinned local contexts and versioned core imports.
Canonical project graphs and bindings live under `ONTOLOGY/`; `ontology.yaml` configures local project.
Python 3.12 standard-library helpers provide core validation, lookup and explicit generated outputs without ontology service.
Generated `.sys4ai/ontology/` and `ONTOLOGY/WIKI/` paths are separate from durable `control_records/ontology/` publication and recovery records.

Setup specializes saved project identity, namespace and local Director binding.
Initializer statically verifies declaration/import integrity and current binding without executing customized project code.
Installed ontology `health` command inspects semantic/source readiness; setup grants no operation-specific publication authority.
Existing receipts retain their original edition.
Explicit ontology adoption and receipt-owned refresh use [initializer contract](../.agents/skills/init-new-project/SKILL.md), preserving existing memory, learning, governance, Tasks, roles, licensing and project data.

## Project Knowledge Explorer

Setup includes read-only Project Knowledge Explorer and its static capability inventory.
Earlier receipts keep their original edition and ownership.
Setup copies static capability without starting reader, building frontend assets or provisioning product environment.

Reader uses Python 3.12 and packaged local frontend.
Explicit `explore --open` starts one loopback service for selected project root; Overview, Terms, Processes and Map read canonical knowledge and permitted sources.
No browser route grants authoring or execution authority; core reads require no optional advanced profile.
Old browser workbench is retired.

`ontology.yaml` owns destination's identity and permitted knowledge.
Optional `ontology-explorer.yaml` controls presentation and must match that identity.
Template's `project_id: null` is intentionally neutral and reports `configuration_needed` if launched directly.
Destination uses documented absent-file defaults or explicitly specializes its presentation configuration.
Existing product packages require scoped adoption; Template synchronization does not update them.

Active reading session has no automatic time limit.
Close reading session revokes selected session; service stop or package replacement also invalidates it.
Closing browser tab alone does not revoke server session.
One-use bootstrap retains its 60-second lifetime; pagination cursors remain bounded.
Loopback, Host/Origin, session/CSRF, source confinement and per-request budgets remain enforced.
Reload can resume against same live service.

Use [Explorer operations](../.agents/skills/ontology/references/explorer-operations.md) for launch and package adoption, [reader contract](../.agents/skills/ontology/references/explorer-contract.md) for API/resource rules and [BUILD.md](../.agents/skills/ontology/explorer/BUILD.md) for explicit production builds.
Static installation and package checks do not establish live browser, accessibility, performance or participant validation.

## Default Task collaboration

Complete collaborate package and Task/Agent Task collaboration instructions are neutral starter assets.
Current initializer create and prepare routes enable collaboration automatically after complete package and exact owner compatibility checks.
Selected earlier completed setup receipts gain capability through additive module transaction; their base edition and history remain preserved.
Custom, incomplete or unsupported package/guidance/owner combinations block readiness without execution or overwrite.
No populated board, Task assignment, policy, grant, learned record, backend or service belongs to this starter.

Installed collaboration health check verifies recorded package inventory, one complete reviewed owner profile and default instruction markers.
Static readiness enables habit; actual Task execution still binds manager-produced policy, current native assignments, scoped grants and independence checkpoints.
Posts, notification, reported reading and canonical decisions remain distinct.

## Shared Project app

Project app uses same reviewed local build as Knowledge Explorer, with independent Home and project context.
Primary identity comes from child's `project.json`; depot alone may use its exact registry self entry.
Optional knowledge and memory readers retain their own compatible owner, identity and source limits.
Static availability does not establish running services or agents.

`project-app.json` holds bounded, reviewed Home prose and source hashes.
Reader requests never revise those records.
Work, lexical search, source previews, capability notices and help use fixed bounded read integrations.
Browser actions provide no project-authoring, Task execution, maintenance or publication authority.

Setup adds neutral app content, static setup guidance and `Launch Project.command` with recorded executable mode 0755.
Earlier receipt editions retain their meanings.
Explicit `prepare-existing --adopt-module project-app` adds app through existing module transaction.
Complete unchanged receipt-owned reader packages can be refreshed, while custom prose, configuration and conflicting packages are preserved.
This route retains beneath-Projects boundary.
Depot adoption is separate exact manifest operation.

Installation starts no app, backend or model and installs no dependencies.
[Operations](../.agents/skills/ontology/references/project-app-operations.md) and [content/read contract](../.agents/skills/ontology/references/project-app-contract.md) define supported behavior and limits.
