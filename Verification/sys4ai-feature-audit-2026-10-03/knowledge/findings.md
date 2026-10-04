# Memory, learning, ontology and Curator audit

Observed on October 3, 2026. This bounded audit covers feature areas 8–12 of `depot/system-guide.md` and the knowledge-related requirements of `PLAN-20261002-D5C7F0CB`. It also diagnoses one memory-reader defect identified by the Director. The project root throughout is `/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow`.

The project has working, populated core memory and ontology. It does not have every optional knowledge capability enabled or every generated product populated. The main current gaps are the missing ontology wiki and memory links, limited physics vocabulary, disabled optional backends/profiles, and Curator maintenance that retains pending work without a ready execution owner. A reproducible app search defect can hide existing saved lessons.

## Audit boundary and interpretation

All component operations performed here were documented read-only health, validation, status, capture-status or query commands. No canonical memory, ontology, configuration, role, Task, plan, TRD or app content was changed. No build, publication, repair, installation, network request, new Task or additional agent was performed by this worker. Evidence files were written only in this directory. The Director's recorded `../evidence/session-start.json`, `../evidence/app-memory.json` and `../evidence/app-memory-owner-query.json` were read with explicit permission; this worker did not rerun session-start or the Director's isolated owner query.

Commands used the existing depot interpreter `/Volumes/P-SSD/AngryOwl/Sys4AI/.venv/bin/python` (Python 3.12.13), always with the selected target root. The target has no `.venv`, `.venv-memory-pilot`, `.venv-ontology-standards` or `.venv-ontology-semantic`. This does not prevent its standard-library core commands from functioning through the documented depot interpreter. It does mean that this audit did not establish an independently provisioned project runtime. See `environment.json` and project `SPECS.md`, “Python environment.”

“Installed” means relevant files and interfaces exist. “Enabled” means the corresponding current selection permits use. “Functioning” is limited to the actual operation observed. A read-only health assessment is not a publication test, a runtime launch, a complete research workflow or evidence that optional disabled components work.

## Feature matrix

| Feature | Installed | Enabled/selected | Data and actual behavior | Assessment |
| --- | --- | --- | --- | --- |
| Core project memory | Yes; all 41 current source-package filenames present, with two local corpus adaptations | Lexical retrieval selected | Three canonical records: two active/current and one superseded. Validation, exact lesson read and representative lexical queries pass | Functioning for tested core reads |
| Automatic memory capture | Yes; shared checkpoint and current governance hash binding present | `automatic_capture: true` | Retained complete publication and supersession journals; capture-status confirms on | Enabled and historically exercised; no new publication performed in this audit |
| Optional Basic Memory/semantic backend | Adapter and dependency declarations installed | Both `backend.enabled` and `semantic_enabled` false | Backend environment, selected projection and index absent/unselected | Deliberately disabled; no semantic operation verified |
| Learning review | Complete skill/module; resolver reports no missing or incompatible resources | Shared checkpoint compatible; completion route present in `AGENTS.md`; memory capture preference on | Existing lessons include evidence, applicability, limitations and contextual-recall disposition | Installed and integrated; existing learning output is retained |
| Core ontology | Config, locked imports, core/project/Curator graphs, bindings and helper installed | Destination identity specialized; core readable; publication configuration enabled | Validation and source checks pass. Exact term, traversal, search and capability lookup execute | Functioning for tested current reads |
| Compiled ontology graph/index | Installed generated output and manifest | Previously built, therefore selected by health | `compile: current`; retained owner publication/compile receipt | Current |
| Ontology generated wiki | Generator installed | No previous build selected | `ONTOLOGY/WIKI` and build-wiki manifest absent | Missing product; functionality of a new build unexercised |
| Ontology-to-memory associations | Adapter installed | No link-memory product selected | Link sidecar/manifest absent | Missing product; associations unavailable |
| Advanced standards/RDF/SPARQL/SHACL | Helpers, profiles and requirements installed | Disabled | Standards runtime not present; `installed: false`, `validated: false` | Not operational |
| Finite inference | Helpers/profile installed | Disabled | Required runtime not present; no inference probe performed | Not operational |
| Advanced semantic retrieval | Helpers, model profile and requirements installed | Disabled | Separate environment/model/index not provisioned here | Not operational |
| Guarded helper dispatch | Helpers/contracts installed | Disabled | `observed_dispatch: not_exercised` | Not operational; ordinary owner checks remain separate |
| Legacy ontology browser workbench | Compatibility declaration exists | Disabled and retired | Health explicitly reports `retired` | Retired feature, not an enablement target |
| Curator status/validation and source ownership | Full package and ownership map present | Read-only inspection available | Status and schema validation execute successfully | Functioning for inspection |
| Bounded Curator session maintenance | Session policy installed | `enabled: true`, one iteration; 30 seconds, two model calls, 1 MB candidate ceiling | Session observation queues pending work; current evidence says `pending_owner`, `runtime_unavailable`, six pending events | Detection is functioning; owner execution is not ready in the observed session |
| Standing/unattended Curator operation | Capability installed | Scheduler, service, hook, notifications and autonomous writes off; runtime/controller unselected | Policy is valid but `allowed: false`, `selection_required`, `runtime_observed: false` | Installed inactive by design |

## Numbered findings

### K-01 — Core memory is populated and source-current

`memory-health.json` reports `ready`, three records, no diagnostics and no failed required components. `memory-validate.json` reports `valid: true` and two `verified_current_records`. The two active notes are:

- `MEMORY/MEM-20261003-9B2F8E41.md`: “Canonical temporary paths repaired the isolated Work reader.” Its supported scope is the accepted macOS path-alias repair and reader session.
- `MEMORY/MEM-20261003-4E82C0A6.md`: “Separate retained snapshot validation from live Task capacity authority.” Its supported scope is the selected Task capacity/historical-reader repair.

`MEMORY/MEM-20261003-CC74019A.md` preserves the earlier intent-capacity failure as `superseded` by the second active note. Its historical text must not be read as current Task status. The current active notes' evidence receipts and retained/current helper artifacts pass the memory owner's current-applicability checks. This is an operational lesson store; it contains no separate active physics-result lesson. That absence does not make the two real lessons invalid or imply that memory is empty.

`memory-read-lesson.json` demonstrates exact canonical reading. `memory-search-lesson.json` returns the mirror-path lesson first, marked current. `memory-search-source.json` returns 19 hits including the scientific corpus, research audit and both active notes. Results retain path, source identity, hash, locator, status and interpretation limits. The configured scientific corpus uses local source adaptations in `memory_core.py` and `memory_paths.py` to allow `Research/` and `aether-flow-ontology/`; they do not import another project's learned history.

The search reports expected extraction limitations: TeX is read literally without expanding macros/includes, and PDF extraction cannot establish equation/layout correctness. These are accuracy qualifications, not a failed lexical backend. The search used the depot interpreter, so successful PDF text extraction does not prove a target-local dependency environment exists.

### K-02 — Capture and learning are integrated, with real retained publication evidence

`memory-capture-status.json` confirms automatic capture is on with the four supported triggers. `learning-contract.json` reports manual review and shared automatic checkpoint capability true, a compatible version 1.0.0 module, present governance routing and no missing/incompatible resources. It correctly leaves authorized publication and optional backend readiness unassessed.

The three journals under `.sys4ai/memory/maintenance/transactions/` are `complete`: two publish operations and one supersession. The last receipt matches the present successor and superseded record hashes; the mirror publication matches its present note. `Verification/aether-initialization/qualification-manager/closeout/learning-checkpoint-final.json` explicitly records the actual shared completion checkpoint, its capture result, accepted lesson, supersession and duplicate dispositions. These are stronger evidence than an enabled flag alone, but remain historical operation evidence rather than a fresh publication test.

All nine configured authority references across `memory.yaml`, `ontology.yaml` and `ontology-advanced.yaml` match the current `SOUL.md`, `AGENTS.md` and `ROLE.md` bytes (`authority-hash-check.json`). This verifies the stored governance hash binding, not a fresh actor receipt or an operation-specific grant. A new publication still requires its normal owner checks. Missing `control_records/memory/` is not, by itself, a publication failure: the actual durable journals are in the configured `.sys4ai/memory/maintenance/transactions/` path.

### K-03 — The app's mixed-result owner cap can hide matching saved lessons

The Director's `../evidence/app-memory.json` shows query `source` returning `status: partial`, `items: []` and `memory_coverage_limited`. The direct non-isolated memory query with `--limit 200` finds 19 results, with both active notes at ranks 17 and 18. That larger result set is not what the app receives. The app's owner adapter in `.agents/skills/ontology/scripts/project_app_work.py:104` explicitly invokes memory search with `--limit 15` across mixed document and memory results. The Director's exact isolated owner call, retained in `../evidence/app-memory-owner-query.json`, confirms that the app receives exactly 15 document/source hits and no memory notes for this query. The Lessons reader then takes `results[:15]` at `.agents/skills/ontology/scripts/project_app_knowledge.py:44` and excludes documents at lines 47–48, leaving an empty display. Matching notes have already been excluded by the upstream owner limit; they are not available farther down that app response.

The `partial` status has a separate cause: `project_app_knowledge.py:58–61` turns any returned source-extraction limitation into the generic coverage issue. The exact isolated app owner reports that PDF extraction is unavailable for `Research/Problems/source-boundary-audit/source-boundary-audit.pdf`, as well as the expected literal-TeX extraction caveats. In contrast, the non-isolated depot-interpreter query can extract that PDF and reports its visual-interpretation caveat. These execution contexts have different PDF coverage. Successful direct CLI extraction therefore cannot be used to claim that the app's isolated PDF text extraction is working. A targeted query, `Canonical temporary paths`, still puts the active lesson first and succeeds; the Director reproduced both broad and targeted behavior in the live browser.

The empty Lessons result is a user-visible discoverability defect, not missing memory installation, lost notes or a semantic-backend outage. The isolated PDF extraction limit is a separate real integration limitation. A focused future repair must provide bounded saved-kind selection or pagination through the owner contract before applying the Lessons display limit; merely moving the client-side filter ahead of `[:15]` cannot recover notes already omitted by the owner query. Preserve source confinement and distinguish unavailable PDF extraction from informational TeX interpretation limits. No repair or new test was made during this correction.

### K-04 — Core ontology is valid, current and operational, but domain coverage is small

`ontology-health.json` reports canonical readiness, locked module integrity and 65 current source references with no stale source finding. `ontology-validate.json` passes structural and declared competency validation. `ontology-term-source.json` resolves the exact project “Source structure” term with no truncation. `ontology-neighbors-source.json` returns its one current source-to-target relationship. `ontology-search-manuscript.json` returns three concepts, all connected to the same note. Capability discovery executes, although its memory query reports bounded truncation: four returned results from six available. Such a bounded answer is not exhaustive inventory.

`ontology-inventory.json` separates the raw graph volume:

| Selected canonical graph | Raw nodes | Content |
| --- | ---: | --- |
| Locked shared core | 65 | 39 concepts, 17 predicates, 9 relations |
| Curator project graph | 192 | 62 instances, 7 predicates, 123 relations |
| Curator source bindings | 29 | Operational bindings |
| Physics project graph | 5 | Four concepts and one relation |
| Physics source bindings | 4 | Four manuscript locators |

The four physics concepts are Source structure, Effective GR benchmark, Source-to-target reconstruction and Bounded research outcome. The relation says that the source/target reconstruction remains open; it claims neither equivalence nor derivation. Every physics concept, relation and binding cites `aether-flow-ontology/aether_flow_manuscript-sets/TeX/aether_flow_exact_closure_note.tex`, at exact declared line ranges and current SHA-256 `0ba0822738719b25c3354f8c8d3dce4fe2c6fcd0dd4db4f2e9405b93ea9794d1`.

The ontology is not empty, but the large shared-core/Curator population must not be presented as a comprehensive physics knowledge graph. There are no physics graph records representing the complete nine-document manuscript family, its document dependencies, or the full body of assumptions and research results. Allowlisting all nine manuscripts for source access is separate from creating meanings and relationships for them. `ontology-explorer.yaml` is absent; this is allowed by the reader's defaults, but it supplies no project-specific starting entries or process selections. The Director independently observed empty starting/process selections in the browser and a working two-term, one-relation domain map.

The minimal plan criterion for REQ-034 expressly requested a small useful vocabulary and one representative query. Current evidence supports that limited acceptance. REQ-034's broader outcome mentions operations, manuscript family, physics terms, assumptions and research outcomes; the existing five-node physics graph does not deliver that entire breadth. Report the distinction as a coverage limitation under the user's current all-features expectation, rather than claiming the original minimal query test failed.

### K-05 — Compiled graph is current; wiki and memory links are missing

The canonical ontology publication receipt `control_records/ontology/receipts/ONTOP-AETHER-SOURCE-BOUNDARY-20261002.json` is complete, identifies the actual manager and grant, and records the current two physics graph files. Its compile manifest and output hashes correspond to the selected `.sys4ai/ontology/compiled/` products. Current health independently reports `compile: current`.

The same health output reports `build-wiki: missing` and `link-memory: missing`, both unselected. These components therefore do not affect default selected-scope health. Explicitly requiring both products changes the result to `degraded`, exit 1, with exactly `build-wiki` and `link-memory` failed (`ontology-required-products.json`). No ontology wiki or generated memory-association product was built here.

REQ-035's exact minimal acceptance asks for reviewed publication/compile receipts and explicitly leaves advanced profiles off. It does not require exercising a wiki build. Thus the completed plan status cannot establish that a wiki is available, and the missing wiki is not proof that the plan's specific compile receipt is false. The user's broader operational expectation requires this gap to remain visible.

### K-06 — Advanced ontology and memory backend are intentionally inactive

`ontology-advanced.yaml:4–19` sets all five advanced profiles false. The installed `advanced-health` returns aggregate `ready` because disabled profiles are not required by the default selected assessment. Its component records nevertheless say standards, inference, semantic and guards are disabled, and that the old workbench is retired. Standards/inference report no installed or validated runtime. Requiring the four supported optional profiles explicitly produces `degraded`, exit 1, with all four failed (`ontology-required-advanced.json`).

Similarly, memory health reports backend, projection and index as `not_selected`; it does not claim semantic readiness. `memory.yaml` selects deterministic lexical retrieval and disables Basic Memory and semantics. The optional requirements/profile files are installed, but the environments are absent. No models, packages, index or services were provisioned during this audit.

These states match the guide's clean initialization defaults and the plan's deliberate optional-service exclusion. They prevent any claim that all Sys4AI advanced functionality is enabled and functioning. Enabling supported optional profiles would be new selected setup work; reviving the retired browser workbench is not a valid completion step. The read-only Project app/Explorer is the supported browser capability.

### K-07 — Curator observes sessions, but current maintenance remains pending

`curator-status.json` returns `installed_session_enabled`, a valid policy and enabled project-session bounds. It also returns `allowed: false`, `selection_required`, no observed runtime and missing standing selections for repository/branch, runtime, accepted policy, entitlements, controller and unattended bounds. `curator-validate.json` is a schema pass for an installed inactive policy, not a maintenance-execution pass.

The Director's current session receipt has six pending catch-up events, `pending_owner`, `runtime_unavailable`, zero model calls and zero canonical writes. It has `source_validation_pending: true`, with only the selected first 50 changed-path metadata rows retained out of 10,264 at that observation. This count is repository status metadata, not 10,264 audited defects. The historical initialization session receipt also retained pending work with unavailable runtime. Session queueing works; these receipts do not prove that a live Curator completed maintenance.

`curator-session.yaml` enables bounded start/return work and explicitly forbids unattended background AI. `curator.yaml` leaves scheduling, service, hook, notifications and autonomous writes disabled. These two configurations are complementary, not contradictory. An inactive standing controller is the documented default. A live authorized owner must select and finish eligible work before pending signals can be described as consumed.

`document-ownership.json:91–113` classifies the scientific manuscript and Research trees as project governance; it also identifies generated ontology wiki ownership and historical Task response ownership. These declarations and the physics policies protect scientific claims and owner authority. This audit inspected the declarations and read-only helpers; it did not test destructive/mutating maintenance or infer such permission from a declaration.

## Installation comparisons and false positives

`package-comparison.json` records exact current source/target hashes. Memory has the complete 41-file source inventory with two deliberate local corpus adaptations. Learning's seven files and Curator's 59 files match current reusable sources exactly. Ontology has 205 target files versus 227 raw source files. The differences include target-specific reader source/build assets, renamed bundled chunks and source-only Explorer fixture material; raw directory inequality alone does not establish an incomplete runtime bundle. The Director separately verifies the current reader bundle. No automatic refresh is justified by this comparison.

The following conclusions would be false:

- “All features work because default health exits 0.” Disabled/unselected products are outside that assessment.
- “Memory is empty because Lessons returned no items.” Two current notes are present and directly retrievable.
- “Ontology is fully populated because the reader lists hundreds of terms.” Most nodes are shared-core or Curator definitions.
- “Curator is operational because its policy validates.” Current owner/runtime admission and completed maintenance are separate.
- “No target `.venv` means the core is broken.” Tested core reads succeed using the documented depot interpreter.
- “Missing wiki or disabled optional profiles proves the original minimal plan failed.” Its exact acceptance criteria deliberately cover a smaller set of operations.

## Commands and verification level

Each `*-health.json`, query, validation and status evidence file contains the exact argument array, working directory, exit code, stdout, stderr and observation time. For reproduction, let `PY` be the depot interpreter above, `ROOT` the absolute target root, `M` be `$ROOT/.agents/skills/memory/scripts/memory.py`, `O` be `$ROOT/.agents/skills/ontology/scripts/ontology.py`, and `C` be `$ROOT/.agents/skills/curate/scripts/curator.py`.

| Command after the selected interpreter | Evidence file | Result |
| --- | --- | --- |
| `M --project-root ROOT health` | `memory-health.json` | Exit 0, selected core ready |
| `M --project-root ROOT validate` | `memory-validate.json` | Exit 0, 3 valid / 2 verified-current |
| `M --project-root ROOT capture-status` | `memory-capture-status.json` | Exit 0, on |
| `M --project-root ROOT read MEMORY/MEM-20261003-9B2F8E41.md` | `memory-read-lesson.json` | Exit 0, exact note returned |
| `M --project-root ROOT search source --limit 200 --mode lexical` | `memory-search-source.json` | Exit 0, 19 results |
| `M --project-root ROOT search 'Canonical temporary paths' --mode lexical` | `memory-search-lesson.json` | Exit 0, current note first |
| `.agents/skills/what-did-you-learn/scripts/learning_contract.py --project-root ROOT` | `learning-contract.json` | Exit 0, compatible |
| `O --project-root ROOT health` | `ontology-health.json` | Exit 0, canonical/compile current |
| `O --project-root ROOT validate` | `ontology-validate.json` | Exit 0, valid |
| `O --project-root ROOT term 'Source structure'` | `ontology-term-source.json` | Exit 0, exact term |
| `O --project-root ROOT search manuscript` | `ontology-search-manuscript.json` | Exit 0, 3 results |
| `O --project-root ROOT neighbors 'Source structure' --direction both --hops 2` | `ontology-neighbors-source.json` | Exit 0, 1 relationship |
| `O --project-root ROOT capability memory` | `ontology-capability-memory.json` | Exit 0, explicitly truncated |
| `O --project-root ROOT health --require build-wiki --require link-memory` | `ontology-required-products.json` | Exit 1, both missing |
| `O --project-root ROOT advanced-health` | `ontology-advanced-health.json` | Exit 0, neutral selected profile set |
| `O --project-root ROOT advanced-health --require standards --require inference --require semantic --require guards` | `ontology-required-advanced.json` | Exit 1, all four disabled |
| `C status --policy ROOT/curator.yaml` | `curator-status.json` | Exit 0, session enabled, no standing admission |
| `C validate --policy ROOT/curator.yaml` | `curator-validate.json` | Exit 0, valid inactive policy |

Highest new verification level for this work is **runtime/manual behavior observed** for the read-only owner commands. The audit additionally reopens retained successful publication/compile/learning receipts and verifies current source hashes. It does not establish fresh publication, recovery, optional backend operation, inference, guard dispatch, a wiki build, a Curator maintenance cycle or independent product-environment readiness. The Director owns browser observations and project-level integration.

Role reads used `Roles/project-sub-agent/AGENTS.md` SHA-256 `8805e75917354bc6b0c5a034f340bd95d10b446b4d71fb4cfad90b1589c404d1` and `Roles/project-sub-agent/ROLE.md` SHA-256 `6ee3620b8d3f1eba006d11aca44f1f2f672263cf247711031d1c78806d066547`. Exact inherited model/effort was retained. The bounded inspection stopping condition is met; no canonical repair or memory capture was attempted.
