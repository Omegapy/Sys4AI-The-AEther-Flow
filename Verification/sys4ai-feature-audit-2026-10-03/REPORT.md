# Sys4AI feature verification for Æther Flow

Audit date: October 3, 2026, America/Denver. Project: `sys4ai-the-aether-flow`.

**The project has a working core Sys4AI installation, but it does not meet the stronger condition that every available feature is installed, enabled, populated and functioning.** Home is filled and opens through the real launcher. The core Task, role, requirements, plan, memory and ontology readers operate. The completed research workflow and current manuscript deliveries have substantial retained evidence.

There are two current defects that need correction: collaboration fails its installation readiness gate, and the Lessons reader can hide matching saved notes. There are also missing knowledge products and presentation content: no generated ontology wiki, no ontology-to-memory links, no selected Explorer starting entries or process descriptions, and only a small physics vocabulary. Optional memory and advanced ontology services remain deliberately disabled and unprovisioned. Curator detects session changes but has not demonstrated an admitted maintenance execution in the observed session.

The completed initialization plan and this assessment answer different questions. The plan deliberately required a small vocabulary, selected core operations, one integrated native exercise and minimal tests. Completion of that scope is not certification of every optional system feature. This report preserves the completed plan status while identifying current defects, coverage gaps and unverified behavior.

## Basis and assessment method

The feature inventory comes from [the system guide](/Volumes/P-SSD/AngryOwl/Sys4AI/depot/system-guide.md), which groups Sys4AI into 18 areas. The implementation baseline is [PLAN-20261002-D5C7F0CB](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Implementation_Plans/Plan_aether-flow-initialization-minimal-testing_2026-10-02_D5C7F0CB/PLAN.md), with current canonical JSON at revision 103, status `completed`, SHA-256 `969261225552dae1d137186e5a66d4c9c3125cb7a00eb98c9f4c7eeb9b0a37e9`.

The audit used current project files, owner health and validation commands, source/hash comparisons, retained execution and publication records, and an actual browser session. It did not rely on a copied package, an old setup receipt or a green aggregate health field as proof of full operation. No repair, enablement, installation, new canonical Task or scientific investigation was performed.

| Dimension | Meaning in this report |
| --- | --- |
| Installed | The required local instructions, implementation, configuration and applicable assets are present. Runtime dependencies are identified separately. |
| Enabled | Current configuration and compatibility checks permit the selected use. A default instruction alone is insufficient when its health gate rejects the installation. |
| Populated | The feature has usable project-specific content or generated data. An empty starter or shared vocabulary alone does not establish domain coverage. |
| Functioning | A named operation worked in a current check, or exact retained evidence supports a clearly identified earlier operation. |
| Unverified | The capability exists, but the relevant operation was not exercised or could not be observed. This is not automatically a defect. |
| Deliberately inactive | The guide or approved plan leaves the capability off or requires separate selection. This is a gap relative to “everything on,” not necessarily failed initialization. |
| Not applicable locally | The feature belongs to the depot or Template rather than a running child-project service. |

There is no meaningful single “percentage complete”: a licensing policy, a native workflow, a semantic model and a browser reader have different activation and verification conditions. The matrix below gives the actual conditions instead.

## All 18 feature areas

| # | Feature | Installed | Enabled or selected | Current functioning and content | Finding |
| --- | --- | --- | --- | --- | --- |
| 1 | Governance and Project Director | Yes | Applied through required reads | Local identity, instructions, specifications and physics policies exist and were used. No persistent Director service is expected. | Working instruction layer; some operational summaries are stale. |
| 2 | Role catalog | Yes, 11 pairs | Available on demand | Validator passes; no invalid roles; index current. | Working. Definitions do not imply running agents. |
| 3 | Task ledger | Yes | Available for explicit Task work | One completed local Task, revision 309; validation and all 121 registered artifact hashes pass. | Working. No unfinished target Task. |
| 4 | Native sub-agent orchestration | Yes | On authorized execution | Retained execution has one manager and ten distinct children, including the required two-solver/two-reviewer/senior/implementer team. | Historical end-to-end use supported; no new governed scientific pilot. |
| 5 | Shared agent collaboration | Yes, complete file inventory | **Readiness gate currently rejects it** | Health exits 1: `COLLAB_PACKAGE_VERSION`, `enabled: false`, `ready: false`. Historical discussion and receipts exist. | **Current integration defect, F-01.** |
| 6 | Managed requirements | Yes | Explicit To-TRD workflow | Approved TRD revision 2 with 54 requirements validates; index current. | Working read/validation path. |
| 7 | Managed implementation plans | Yes | Explicit plan workflow | Selected plan completed revision 103; five phases, twelve completed tasks, 55 requirements; projections/index current. | Working; old closeout prose needs correction. |
| 8 | Project memory | Yes | Core lexical retrieval and capture on; optional backend off | Three records: two active/current, one superseded. Exact read and lexical query pass. | Core works; app discoverability defect; semantic backend inactive. |
| 9 | Learning review | Yes | Shared memory checkpoint enabled | Compatible module and real retained publication/supersession evidence. | Integrated and historically exercised. |
| 10 | Core ontology | Yes | Core and compiled graph available | Valid locked imports; current compile; source-backed term/query/traversal work. Physics graph has four concepts and one relationship. | Core works; coverage and generated-product gaps, F-03/F-04. |
| 11 | Advanced ontology | Helper/profile assets yes; optional environments no | Standards, inference, semantic and guards off | No current optional runtime operation verified. Old browser workbench is retired. | Deliberately inactive; not fully operational. |
| 12 | Project Curator | Yes | Session observation on; standing controller/scheduler off | Status/validation/session detection work. Pending owner/runtime state; no completed maintenance cycle demonstrated. | Partially operational, F-05. |
| 13 | Project app | Yes | Launch on demand works | Filled Home, Work, source access, health/help and targeted memory reading observed. All 22 selected document previews return ready. | Core reader works; F-02 affects Lessons search. |
| 14 | Knowledge Explorer | Yes | Core reader opens | Terms, exact entries, relationship list and Map mode initialize with real data. Starting entries and Processes are unselected. | Working core, incomplete presentation content. |
| 15 | Project initializer | Yes | Command workflow; no standing service | Completed v14 preparation and collaboration adoption recorded; current app assessment passes. | Static setup/provenance supported; not a runtime certification. |
| 16 | Reusable collections and Template pipeline | Depot/Template ownership exists; child receives local copies | No automatic child refresh | Existing local adaptations remain separate from reusable sources. | Correct ownership model; no child watcher required. |
| 17 | Workspace registry | Yes | Factual registration active | Project ID/path and existing Git remote match local identity. Pages recorded as not configured. | Working local inventory; remote availability/deployment untested. |
| 18 | Licensing | Yes, all three files | Existing licensing retained | LICENSE, LICENSE-CODE and LICENSE-DOCS preserved with matching recorded hashes. | Preservation verified; no relicensing performed. |

The supporting inspections are in the [execution report](execution/findings.md), [knowledge report](knowledge/findings.md), [installation report](installation/findings.md), and [browser observation record](evidence/browser-observations.json).

## F-01 Collaboration is installed but currently fails enablement

This is the clearest operational defect. The installed collaboration health command exits 1 and reports:

- `installed: true`, with no missing required file;
- `enabled: false`, `ready: false`, `status: unavailable`;
- `COLLAB_PACKAGE_VERSION` at `.agents/skills/collaborate/scripts/collaboration_task.py`.

The Task-capacity work legitimately changed the collaboration adapter, but the installation records were not coherently renewed. There are two distinct mismatches:

| Layer | Recorded or trusted digest | Current digest |
| --- | --- | --- |
| Adapter in the collaboration module inventory | `8911de192b33b40f552d632d569e08c37a56f9c1ffc79325b0b306c479c9384f` | `2a14b962cea174d5fd869a72536556efcc2da193ebd5a27ab3f7a875ac6ac9e5` |
| Trusted `OWNER_PROFILES` declaration | `77240fce4ad473cfa76d97c8e8d6959b5b820dfaf0961d5e87e01b7f32877d64` | `840937e52e31954d41ac790b1743a8ec1a0077bba7489417a7681f5795ea89b1` |

All five file pins inside the current owner profile match the current owner files. The evidence therefore points to incomplete integration of reviewed local maintenance, rather than a missing collaboration implementation. Correcting only the first checksum would leave the second inconsistency.

Historical use is real: the inspected local evidence contains 43 immutable message records, 69 receipt records and 31 snapshot records. Receipt files distinguish uncertain delivery, observed notification and acknowledged reading. These are historical file-record counts, not current unread counts or proof that a fresh Task can pass today's preflight.

The practical consequence is that the next governed Task cannot truthfully treat collaboration as an enabled, healthy default until its owner-compatible installation state is repaired. Review the exact adapter and both maintenance receipts, renew the complete supported installation binding, and rerun health. Do not suppress the gate or restore old owner bytes blindly.

Evidence: [current failure](execution/collaboration-health.json), [hash and maintenance inspection](execution/source-inspection.json), [setup receipt](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/control_records/project-setup.json), and the installed [collaboration adapter](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/.agents/skills/collaborate/scripts/collaboration_task.py).

## F-02 Saved lessons can disappear from the app's results

Memory itself is present and functioning. The defect is in the Lessons view's selection of results.

The live browser query `source` displayed `partial`, `memory_coverage_limited`, and no saved findings. A direct memory query returned 19 results; the two active notes were at ranks 17 and 18. The app’s [owner adapter](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/.agents/skills/ontology/scripts/project_app_work.py:104) requests only fifteen mixed results. The exact isolated owner call returns fifteen document hits. The [Lessons reader](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/.agents/skills/ontology/scripts/project_app_knowledge.py:44) applies the same fifteen-item bound and then discards document matches. Both matching notes are outside the upstream result page, and the Lessons view offers no continuation for them.

A more precise query, `Canonical temporary paths`, returned the active lesson. Opening it displayed its full body, applicability, lifecycle, supporting evidence and `verified_current: true`. Thus the correct conclusion is a discoverability failure for some queries, not lost or empty memory.

The partial status has another, separate cause. The isolated app owner reports literal TeX extraction limits and unavailable PDF extraction for the retained audit PDF. The app translates any such limitation into `memory_coverage_limited`. Direct non-isolated depot retrieval can use its installed extraction dependency, so these are different runtime contexts. This does not mean a saved note failed validation, but app-based PDF-body recall is not verified as working.

A focused repair needs a saved-finding selection or bounded continuation in the owner query, followed by a Lessons-specific display bound. Merely moving the client-side slice after the filter would not recover notes already excluded by the upstream limit. A regression should reproduce a matching note beyond fifteen document hits and prove that it remains discoverable. Preserve corpus permissions and distinguish extraction caveats from missing results.

Evidence: [broad app query](evidence/app-memory.json), [targeted app query](evidence/app-memory-targeted.json), [broader owner results](knowledge/memory-search-source.json), [exact app-owner query](evidence/app-memory-owner-query.json), and [browser observations](evidence/browser-observations.json).

## Memory and learning have real data and retained operation evidence

The memory owner reports `ready`, three valid records, two verified-current records and no failed required component.

| Record | Current state | Purpose |
| --- | --- | --- |
| `MEM-20261003-9B2F8E41` | Active, current | The accepted macOS temporary-path correction that restored isolated Work reading. |
| `MEM-20261003-4E82C0A6` | Active, current | Separating retained snapshot validation from live Task-capacity authority. |
| `MEM-20261003-CC74019A` | Superseded | Preserves the earlier Task-capacity failure as history. |

These are operational lessons. There is no separate active physics-result lesson. The scientific source-boundary result remains in its own retained research record; lack of an additional memory note is not loss of that result.

Automatic capture is on. The learning resolver reports a compatible module, the shared completion route, and no missing or incompatible resource. Three durable memory transaction journals are complete: two publications and one supersession. The existing completion checkpoint records accepted findings and duplicate dispositions. Current authority hashes match the local governance files, but operation-specific publication grants remain a separate check.

Core exact and lexical retrieval work using the documented depot interpreter. Basic Memory and semantic retrieval are disabled; no target-local backend environment, selected projection or semantic index is present. A green core health result does not mean those optional components operate.

Evidence: [memory health](knowledge/memory-health.json), [validation](knowledge/memory-validate.json), [capture status](knowledge/memory-capture-status.json), [learning compatibility](knowledge/learning-contract.json), and [authority bindings](knowledge/authority-hash-check.json).

## F-03 The ontology wiki and memory links are missing

The core ontology validates and its compiled graph is current. Its default health command returns `ready` because canonical data and compilation are selected requirements. The same response explicitly reports:

| Product | Current state | Required by default health? |
| --- | --- | --- |
| Canonical ontology | Ready | Yes |
| Compiled graph/index | Current | Yes |
| Generated ontology wiki | Missing | No |
| Ontology-to-memory link product | Missing | No |

Running health with `--require build-wiki --require link-memory` returns `degraded`, exit 1, with exactly those two failed components. The generators/adapters are installed, but there is no populated wiki or generated memory-association product to use. No build was run during this audit.

The existing publication receipt is complete and binds the actual manager, exact proposal/grant, physics graph changes and compile output. That establishes the operation it records. It does not establish a wiki build or a memory-link build.

If both products are wanted as standard project features, the follow-up needs explicit owner builds against current inputs, followed by required-product health, source freshness checks, and inspection of a representative generated page/link. The wiki is separate from the live Explorer: the Explorer can read canonical data while the wiki remains absent.

Evidence: [selected-scope health](knowledge/ontology-health.json), [required-product check](knowledge/ontology-required-products.json), and [ontology publication receipt](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/control_records/ontology/receipts/ONTOP-AETHER-SOURCE-BOUNDARY-20261002.json).

## F-04 Domain knowledge and Explorer presentation are only partly populated

The ontology contains substantial system vocabulary. That should not be mistaken for substantial physics coverage.

| Graph content | Raw node count | Meaning |
| --- | ---: | --- |
| Locked Sys4AI core | 65 | Shared concepts, predicates and relationships. |
| Project Curator graph | 192 | Operational instances, predicates and relationships. |
| Physics graph | 5 | Four concepts and one relationship. |
| Curator source-binding graph | 29 | Operational source bindings, separate from the counts above. |
| Physics source-binding graph | 4 | Four locators in one manuscript. |

The physics concepts are **Source structure**, **Effective GR benchmark**, **Source-to-target reconstruction**, and **Bounded research outcome**. The relationship identifies an open source-to-target reconstruction question. Every physics graph entry/binding is grounded in `aether_flow_exact_closure_note.tex` with current source hashes. The graph correctly avoids claiming a derivation or equivalence.

There are no physics graph records representing the complete nine-document manuscript family, its dependencies, or the broader body of assumptions and results. Permitting all manuscripts as source files is separate from modeling their meanings and relationships. The live Terms view returns 261 approved/asserted records with explicit pagination; that count largely reflects shared system and Curator content.

The optional `ontology-explorer.yaml` is absent. This is a supported configuration, so it does not prevent launch. Its practical effect is that the Overview says no starting entries have been selected, and Processes says no process descriptions have been selected. Those destinations are installed but not usefully curated for this project.

A source-structure query works, and its relationship list shows two terms and one qualified relationship to the GR benchmark, with exact manuscript line locators. Map mode exposes the graph and zoom/fit controls; full canvas pixels were not separately inspected. This supports a useful small graph, not a complete domain model or comprehensive graphical qualification.

The next content pass should identify the manuscript family, important assumptions and outcomes, research and delivery workflows, and their supported links; then publish a reviewed ontology increment and select useful Explorer starting/process entries. Shared Curator terms should retain their meanings rather than being repurposed as physics content.

Evidence: [ontology inventory](knowledge/ontology-inventory.json), [current term](knowledge/ontology-term-source.json), [traversal](knowledge/ontology-neighbors-source.json), [browser observations](evidence/browser-observations.json), and [project graph](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/ONTOLOGY/modules/project/project.jsonld).

## Advanced capabilities are installed as code, but inactive

| Capability | Helper/configuration assets | Current enablement/runtime | Operational conclusion |
| --- | --- | --- | --- |
| Basic Memory / semantic memory | Installed | Backend and semantics false; no selected local environment/index | Not operational. Core lexical memory remains usable. |
| RDF/SPARQL/SHACL standards | Installed | Disabled; runtime absent/unvalidated | Not operational. |
| Finite inference | Installed | Disabled; runtime absent/unvalidated | Not operational. |
| Ontology semantic retrieval | Installed | Disabled; separate model/runtime/index not provisioned | Not operational. |
| Ontology helper guards | Installed | Disabled; dispatch not exercised | No claim of active ontology guard interception. Existing owner checks still apply. |
| Legacy browser authoring workbench | Retained compatibility code | Disabled and retired | Not an enablement target. Use supported readers and trusted owner routes. |

Default advanced health returns `ready` for the selected neutral profile set. Explicitly requiring standards, inference, semantic and guards returns `degraded`, with all four failing readiness. This is expected for the actual configuration, and explains why a default green result cannot answer the user's “all features” question.

These exclusions match the guide's initialization defaults and the approved plan. Enabling supported optional features would be new selected setup work involving exact dependencies, models, configuration and qualification. This audit did not imply authorization to install or activate them.

Evidence: [advanced health](knowledge/ontology-advanced-health.json), [required-profile check](knowledge/ontology-required-advanced.json), [environment inspection](knowledge/environment.json), [memory configuration](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/memory.yaml), and [advanced configuration](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/ontology-advanced.yaml).

## F-05 Curator session detection works; maintenance execution is pending

The package, charter, role definitions, owner adapters, ownership map and session policy are installed. Read-only status and validation pass. `curator-session.yaml` enables bounded session-start/return work. It does not enable an unattended AI service.

The current session observation reports `pending_owner`, `runtime_unavailable`, zero model calls and zero canonical writes. It retains six pending catch-up events. The changed-path observation is bounded metadata and explicitly leaves source validation pending; it is not an audit of every reported changed file.

The standing Curator policy reports `allowed: false`, `selection_required`, and no runtime observed. The scheduler, service, hook, external notifications and standing autonomous writes are off. This is compatible with session observation being on: observation can queue work without proving an admitted owner has performed maintenance.

Scientific manuscript and research paths have explicit ownership protection. No maintenance operation was attempted to force a success result. Under the original minimal plan, one normal session entry and owner-protection inspection were the specified checks; those are narrower than a completed maintenance cycle. Under the current request, the status is therefore partial: detection works, actual current maintenance remains unverified/pending.

A selected follow-up should have the live authorized owner triage eligible pending work, perform at most a genuinely needed bounded operation through its existing owner, and retain the completion receipt. It should not fabricate a Task, reopen finished work or turn on background execution solely to clear the queue.

Evidence: [session observation](evidence/session-start.json), [Curator status](knowledge/curator-status.json), [policy validation](knowledge/curator-validate.json), and [ownership map](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/document-ownership.json).

## Home and browser functionality

**Home is populated, reviewed and working.** The actual `Launch Project.command`, mode `0755`, started the project reader and opened the correct child identity in Chrome. No target-local `.venv` was necessary for this successful host launch. The launch installed no dependency.

All five Home prose sections are populated: purpose, scope, audience, scientific status, and reading/delivery. Their review hashes and supporting source hashes are current. Start here opens the project guide. The twenty-two selected documents comprise four operational/policy documents and nine TeX/PDF pairs. The Home's empty “current work” list is appropriate because the sole local Task is completed; the Work view correctly retains its history.

| Route | Observation | Limit or issue |
| --- | --- | --- |
| Home | Ready; content and sources present; initial viewport visually inspected | Prose freshness is a hash/review check, not an independent proof of every scientific statement. |
| Work | Ready; Task rev309, TRD rev2, plan rev103 visible | Recorded state is distinct from currently running agents. |
| Knowledge | Overview, Terms, exact source-backed entry and relationships read successfully | Starting/process selections and domain coverage gaps above. |
| Lessons | Precise query and exact note read work | Broad-query defect F-02; extraction caveats produce partial status. |
| Unified search | Real document and ontology hits; work owners ready | Bounded memory/knowledge coverage; PDF body text is not indexed by the app document reader. |
| Text/source access | All 22 selected initial preview calls return ready, including TeX and PDF routes | Large text previews remain bounded. |
| PDF delivery | All nine complete PDFs retrieved through the documented reader chunk route; every result matches its canonical file hash | 2,140,870 bytes in 134 chunks. This verifies delivery bytes, not a fresh visual review. |
| PDF browser route | Prepare PDF finishes; exact-byte confirmation and Open/Download links appear; Open creates the expected manuscript-title tab | Browser security policy blocks inspection of `blob:` tabs, so browser page rendering and that tab's closure are unverified. |
| Health and setup | Ready static cards; pending Curator notice visible | The UI explicitly does not claim runtime assessment. It is not a complete health dashboard for all 18 areas. |
| Tools and help | Ready; all 13 skills and 11 valid roles listed | Instructions and role definitions do not execute work. |
| Session/service lifecycle | Close reading session visibly revokes access; authenticated CLI stop succeeds; listener and private receipt disappear | Only the audit-owned main reader service/session were stopped. |

A direct standalone `ProjectReader` search used for supplemental evidence has no transport-owned knowledge snapshot and labels that portion unavailable. The actual live app search returned knowledge hits. That direct-call limitation is not counted as a live integration failure.

Evidence: [app assessment](evidence/project-app-assessment.json), [Explorer health](evidence/explorer-health.json), [Home response](evidence/app-home.json), [document previews](evidence/app-all-document-previews.json), [complete PDF byte checks](evidence/app-pdf-byte-delivery.json), [browser observations](evidence/browser-observations.json), and [cleanup](evidence/app-cleanup.json).

## Native execution, roles and research delivery

The role catalog has six foundation roles and five physics roles. Its index is current and all pairs validate. The required physics-writing specialization has SHA-256 `867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87`, matching the supplied requirement.

The completed qualification Task is `TASK-20261002-B64A749D`, revision 309, schema 2, orchestration version 1. Its execution is finished. It records twenty completion criteria, five subtasks, eleven distinct native identities, 299 orchestration events and 121 registered artifacts. All registered artifact hashes and all assignment role references remain current.

The source-boundary audit used two solver candidates, their distinct assigned reviewers, a separate senior and a dedicated implementer. Both required reviews pass. The retained evidence records the inheritance mechanism and sealed initial work. No current process is inferred from an old native ID or the manager's stored assignment state. This audit's inspection workers do not substitute for a new governed Task pilot.

Retained limitations remain visible: an early delivery handoff lacked a distinct shared-interface checkpoint; later checkpoints did not retroactively supply it. An auxiliary roster summary was overwritten and its original bytes are unavailable. Current canonical evidence validates, but complete auxiliary-history integrity is not claimed.

The source-linked research manifest validates against the completed Task and its retained three-page PDF. The scientific outcome remains scoped: no source-to-GR derivation is claimed, and no formal/computational proof was selected. A functioning research workflow is separate from resolution of the physical research question.

The manuscript-family validator reports nine current deliveries. Their exact source, dependencies, tool profile, build, PDF and prior rendered-page/review bindings remain current:

| Manuscript | Pages |
| --- | ---: |
| Comprehensive ontology | 58 |
| Consistency | 6 |
| Dynamics | 7 |
| Exact-closure flagship article | 9 |
| Exact-closure note | 5 |
| Exact-closure sequence overview | 5 |
| Foundations | 7 |
| Geometry | 9 |
| Relativistic recovery | 7 |
| **Total** | **113** |

The separate retained audit has three pages. This audit reused current exact-version review evidence; it did not rebuild, render or visually reinspect all 116 pages. It therefore makes no fresh all-page visual-review claim.

Evidence: [Task validation](execution/task-validate.json), [role validation](execution/roles-validate.json), [current artifact/native inventory](execution/source-inspection.json), [family freshness](execution/family-validate.json), and [research validation](execution/research-validate-canonical-case.json).

## Installation, provenance, registry and licensing

The setup receipt records completed `prepare-existing`, `governance-starter-v14`, `ready: true`, `static_ready: true`, and a completed collaboration module adoption. These fields establish the recorded setup transaction. Later local maintenance means the old receipt alone cannot certify every current package; collaboration demonstrates why fresh component checks matter.

All twelve system skill entrypoints are installed, plus the physics-writing specialization. All 61 declared starter files and the four principal reference-contract packages are present. All 556 recorded Template source hashes still match; all five current frontend manifest assets match their declared hashes and sizes. Static parsing also passed for the 260 Python files in the twelve system packages. Target-local code includes reviewed corpus-access, Task-capacity and reader corrections. Inequality with the Template is not automatically a defect, and copying current shared files over these adaptations could remove required behavior. The current packaged reader validates and launches despite its intentional source/build differences.

The child has no `.venv` or optional memory/ontology environments. Core standard-library checks use the documented depot Python 3.12.13, and the actual launcher succeeds with an existing host Python. This is a functioning host-dependent setup, not proof of a self-contained portable environment or optional runtime readiness.

The depot registry contains the exact child ID/path and its existing repository remote, `git@github-omegapy:Omegapy/Sys4AI-The-AEther-Flow.git`. The project is on `main` at observed commit `f5ad1c72a7dae3c989e51081ac8c93397be3dbb8`, with substantial pre-existing uncommitted/untracked initialization work. This audit did not commit, push, contact the remote or verify a deployment. Pages is recorded `not_configured`.

The reusable collections and their automatic pipeline belong to the depot and its registered Template. Child projects receive owned copies and selected adoptions. The absence of an automatic child updater or child-installed Template watcher is consistent with that boundary. This inspection did not qualify future-project creation, a new watcher installation or bulk adoption.

The existing LICENSE, LICENSE-CODE and LICENSE-DOCS are present and match recorded preservation hashes. No missing companion or relicensing action was found. This is a file/provenance assessment, not a legal review.

Evidence: [setup summary](evidence/setup-summary.json), [installation inventory](evidence/installation-inventory.json), [baseline](evidence/baseline.json), and [detailed installation inspection](installation/findings.md).

## F-06 Operational summaries lag behind canonical state

`Verification/aether-initialization/RESULT.md` still says managed-plan completion approval is pending. The canonical plan is now completed at revision 103. Several operational guides also retain first-batch or future-assignment language after the documented batch and native exercise finished.

This does not invalidate the canonical Task/plan or current PDF records. It creates a misleading entry point for a reader. Update mutable status guidance to the final canonical state, or explicitly label retained historical statements with their original checkpoint. Preserve immutable evidence and source bindings; changes to documents used by Home, ontology or memory require the corresponding review/freshness treatment.

Evidence: [current plan validation](execution/plan-validate.json), [initialization summary](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-initialization/RESULT.md), and the discussion of affected guides in [execution findings](execution/findings.md).

## What the completed plan does and does not establish

| Requirement or boundary | Current evidence | Interpretation |
| --- | --- | --- |
| REQ-032 core memory retrieval | Exact note and lexical corpus retrieval work | Supports usable core retrieval. Does not qualify optional semantic services. |
| REQ-033 capture and learning | Capture on; current lessons and completed journals | More than a flag: real retained capture/supersession evidence exists. |
| REQ-034 ontology | Reviewed small vocabulary, current compile and source/target query | Supports the exact minimal acceptance criterion. The broader stated manuscript-family/assumption/result coverage remains limited. |
| REQ-035 knowledge owner operations | Reviewed publication and compile receipts | Does not imply a wiki or memory-link build. Advanced profiles were explicitly to remain off. |
| REQ-036 Curator | Valid ownership protections and session observation | Does not demonstrate an admitted completed maintenance cycle. |
| REQ-037 Home | Filled, reviewed and source-current; live Home observed | Supported. Home is not an empty starter. |
| REQ-038 reader integrations | Work, source-backed knowledge, targeted memory and manuscript byte access work | Supported within tested routes; current broad Lessons query defect remains. |
| REQ-039 launcher/lifecycle | Actual launcher, session revocation and service stop observed anew | Supported on this host. Browser PDF rendering remains unverified. |
| REQ-049 PDF review | Current nine-document delivery and 113-page prior review evidence | Prior evidence remains applicable; no fresh full visual review here. |
| REQ-014 / REQ-051 / REQ-055 | Dedicated trial not required; old campaign superseded by minimal integrated verification | No claim that excluded broad tests passed. |
| Optional services and external actions | Explicitly excluded unless separately selected | Their inactivity does not contradict the accepted minimal scope. |

The new audit does not silently reopen, revise or revoke the completed plan. It identifies present-state facts and the work needed for a broader readiness target.

## Recommended follow-up in priority order

These are proposed remediation boundaries, not implemented changes or a new managed plan.

| Priority | Work | Concrete acceptance evidence |
| --- | --- | --- |
| 1 | Repair collaboration installation integrity without losing the reviewed Task-capacity support | Both integrity layers coherent; installed health reports enabled/ready; existing Task/artifact validation preserved. |
| 2 | Fix Lessons result selection | A matching active lesson beyond fifteen document hits is discoverable; exact note read still verifies current source scope. |
| 3 | Populate intended Explorer starting points and Processes, and expand reviewed domain coverage | Useful starting entries/processes shown; manuscript family and selected assumptions/outcomes have source-backed entries and relationships. |
| 4 | Build the selected ontology wiki and memory associations | Required-product health passes; a generated page and applicable association can be followed to current sources. |
| 5 | Complete a genuinely needed bounded Curator operation through an admitted owner | Actual completed owner receipt, preserved scientific/canonical files, and correctly consumed or explicitly pending queue items. |
| 6 | Reconcile mutable closeout/status documentation | Summary agrees with completed Task/plan and current delivery; dependent Home/knowledge source hashes reviewed as needed. |
| Separate selection | Decide which supported advanced memory/ontology capabilities are wanted | Exact runtime/model/dependency provisioning and representative operation evidence for each selected profile. Do not revive the retired workbench. |
| Portability work, if wanted | Define a reproducible child-project runtime | A selected environment can run required helpers/readers independently of the depot; optional dependency claims remain explicit. |

A full-system follow-up should keep installation, enablement, content population, runtime qualification and publication as separate acceptance dimensions. Each current defect has a focused check; the evidence does not justify restoring the superseded broad testing campaign.

## Evidence, verification limits and preservation

The evidence directory contains exact command results and direct reader responses. Component subreports provide deeper paths, hashes and retained-history details. The [evidence index](evidence-index.json) lists the audit artifacts and their SHA-256 values. The requested audit is complete when all 18 guide areas have a disposition and each material conclusion has supporting evidence; passing every audited feature is not the audit's completion criterion.

The highest new verification reached is end-to-end behavior for selected reading journeys, with runtime observation of owner read commands. Native scientific execution, publication, capture and all-page document review are supported by inspected exact-version historical evidence. No new full system execution, optional backend, inference, guard dispatch, wiki build, maintenance cycle, cross-platform test, performance benchmark, accessibility qualification, Git publication or deployment was performed.

The audit preserves existing project code, configuration, canonical Tasks, TRD, plan, memory, ontology and scientific sources. It adds this report and its evidence. Required session-start checks also add bounded transport observations; they perform no canonical maintenance. The temporary reader session was revoked, its owned service stopped and its main app tab closed. The PDF tab's rendering/closure could not be verified because the browser tool rejects the `blob:` protocol; no workaround was attempted.

See [final preservation check](evidence/final-preservation.json) for the final baseline comparison and [app cleanup](evidence/app-cleanup.json) for service evidence. The two unrelated nonterminal depot Tasks were left unchanged; the target project has none. No automatic project-memory publication was performed for this inspection-only audit.
