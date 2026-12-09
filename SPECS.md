# Æther-Flow project specifications

This project is `sys4ai-the-aether-flow`, as recorded in [project.json](project.json).
It prepares accountable physics research into question stated in [README](README.md).
Initialization is intended to establish operating capability; it does not establish source-to-General-Relativity derivation or scientific result.

## Required project duties

Every reasoning role must read and apply [physics research policy](Policies/physics-research.md) and [publication policy](Policies/physics-publication.md) before assigned work.
Reasoning roles include Director, Task manager, general workers, solvers, reviewers, seniors, computational/editorial/build participants and Curator roles.
Apply doctoral-level physics responsibilities appropriate to assignment: explicit objects, assumptions, conventions, units and dimensions where relevant, supported deductions, boundary and approximation conditions, limiting checks and claims calibrated to evidence.
These are performance duties, not claims of earned credentials.
Deterministic tools have no academic persona.

Director, manager and relevant implementation roles also apply systems and software engineering: preserve owners and interfaces, track dependencies and versions, verify compatibility and reproducibility, bound resources, identify change impact, retain recovery evidence and report untested behavior.
Installed [Task](.agents/skills/task/SKILL.md), [Agent Task](.agents/skills/agent-task/SKILL.md) and [role](.agents/skills/manage-subagent-roles/SKILL.md) owners retain their native identity, sole-writer, category, independence and generation gates.
Reading this specification grants no new authority or standing assignment.

Use [physics workflow](docs/physics-workflow.md) to prepare exact question, source, research-mode, target and handoff boundaries.
Preserve physical source ontology, separately adopted GR benchmark and Sys4AI ontology software as three distinct concepts.
No operational configuration may silently add physical laws.

## Model and reasoning selection

Model and reasoning level user selects in current Codex chat govern Project Director, Task manager and all role-based agents.
Before starting or resuming Task, verify that host uses both selected values and that team matches through direct observation or verified native inheritance.
Saved receipts record settings used for that work.

When selection changes, stop dependent dispatch, reconcile existing owners and preserve their checkpoint.
Reuse existing team when its effective settings match and continuation checks pass.
If saved team cannot run with selected settings, use Task owner's authorized manager replacement and handoff procedure to bind next generation to both selected values.
Retain same Task scope, evidence, required roles and review gates.
Report any runtime or recovery blocker against user's current selection.

## Delivery and verification boundaries

Scientific authoring starts with complete regular communication parent, complete [unchanged physics-writing specialization](.agents/skills/communication-physics-writing/SKILL.md) at its exact publication-policy pin, and current [role-linked adapter](.agents/skills/communication-physics-writing/references/lean-typst-publication.md).
For scoped human-readable workflow, read complete [human-readable physics-writing successor](.agents/skills/communication-physics-writing/references/human-readable-v2.md), SHA-256 `e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c`, followed by applicable [writing and review packet sections](.agents/skills/communication-physics-writing/references/human-readable-packets-v2.md) and exact assignment, profile, evidence and edit boundary.
Record actual versions and provenance for full chain.
Task provides assignment and owner authority.
Operational documentation may use regular communication.

Use [native manuscript compositions](aether-flow-ontology/publication/) and [family record](Research/manuscript-family.json) to identify current editable sources and nine stable canonical PDF destinations.
Lean supplies formal evidence with explicit statements, scope and available proof checks.
Typst supplies readable argument and its author-year citations through authoritative native APA bibliography.
Preserve original TeX and bibliography bytes at their historical paths, with original and last accepted PDF provenance.

Use [qualified delivery route](docs/physics-builds-and-recovery.md) for build, all-page review, promotion and canonical publication.
It binds actual dependencies, outputs and current owner to exact observed evidence.
Family record states which edition is current at each destination.
For separately requested standalone LaTeX work, use editor and compiler specified by publication policy.

[PLAN-20261002-D5C7F0CB](Implementation_Plans/Plan_aether-flow-initialization-minimal-testing_2026-10-02_D5C7F0CB/PLAN.md) requires only essential checks and reuse of unchanged evidence.
It retains thorough all-page PDF review, one small integrated native source-boundary audit and one app session.
It excludes old 52-scenario campaign, redundant pilots, speculative fixtures and broad suites.
Report actual coverage and gaps without claiming superseded TRD testing obligations passed.

## Foundation contracts

Following installed foundation specifications describe supported ownership and setup behavior.
Current receipts establish actual installation; configuration, authorization, dependency readiness and runtime behavior require their own evidence.
Authority-bearing `SOUL.md`, `AGENTS.md` and `ROLE.md` and destination memory and ontology bindings remain unchanged by this specialization.
New authority changes require affected owner's supported review and rebinding route.
Initializer edition history and past handoff observations, read on demand: [reference](docs/initialization-history.md).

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
Setup contracts `governance-starter-v4` and `governance-starter-v5` adopt complete trio when no existing root license markers are present.
It preserves existing licensing as whole, records original and observed marker hashes separately and skips missing companions.
Earlier setup editions retain their own source requirements; rerun does not adopt later licensing edition.
Follow initializer skill for recognized markers and explicit adoption boundaries.

Setup does not define product runtime or configure repository.
Product implementation, dependency installation, Git setup and publication are separate project work.
Existing independent project state remains project-owned.

## Git exclusions

Preserve existing project-owned [.gitignore](./.gitignore) and independent repository state.
Initialization does not authorize Git mutations or replacement with depot exclusions.
Any later necessary exclusion change needs its exact project-local scope and review.

## Task and role storage

Task helper preserves schema-1 history and adds versioned orchestration extension for enabled records.
Task state, role definitions, native execution and managed document lifecycles stay separate.
Role definition files, location, index and pair eligibility: [AGENTS.md](AGENTS.md#task-system-workflow).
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

Memory [state-path contract](./.agents/skills/memory/references/state-paths.md) distinguishes rebuildable projection, normalization, index and model products from durable backend configuration and pending maintenance journals.
Never classify whole `.sys4ai` directory as disposable.
Setup edition v6 selects empty capability, defaults automatic capture on and binds destination Director to its local governance.
It records copied, specialized or preserved assets and reports setting with opt-out after completion.
Existing choices and v1-v5 receipt editions retain their original adoption evidence.

## Learning capability

Initializer edition v7 adds complete `what-did-you-learn` skill and `reference-assets/LEARNING-depo/` resources.
Memory remains supported for v5-v8 and automatic capture for v6-v8.
Module supplies learning review and improvement disposition through existing memory completion reference; record schema, publication, retrieval and recovery remain owned by memory.
Canonical learned records remain project-local in `MEMORY/`.

Selected prior-edition adoption uses `prepare-existing --adopt-module what-did-you-learn`.
Optional `--refresh-dependency memory` requires complete unchanged receipt-owned dependency package.
Existing setup receipt gains validated `module_adoptions`, preserving its original base fields and content-hashed history.
Existing configuration, capture off, bound governance, customizations and notes remain intact.
First memory binding may add its missing stable completion link before local authority hashes are computed.

Standard-library read-only assessment separates interface capability, capture preference, current binding, required operation grants and optional backend status.
Unknown customized inspectors are preserved without execution.
No setup or lookup installs backend, starts service, records transcripts, adds runtime hooks or provisions model.
Inspect installed learning and initializer contracts for supported commands and exact recovery boundaries.

## Ontology starter and initialization v8

Ontology starter assets edition: `governance-starter-v8`.
[Ontology contract](./reference-assets/ONTOLOGY-depo/profile.md) defines strict JSON-LD subset with pinned local contexts and versioned core imports.
Canonical project graphs and bindings live under `ONTOLOGY/`; `ontology.yaml` configures local project.
Python 3.12 standard-library helpers provide core validation, lookup and explicit generated outputs without ontology service.
Generated `.sys4ai/ontology/` and `ONTOLOGY/WIKI/` paths are separate from durable `control_records/ontology/` publication and recovery records.

Setup specializes saved project identity, namespace and local Director binding.
Initializer statically verifies declaration/import integrity and current binding without executing customized project code.
Installed ontology `health` command inspects semantic/source readiness; setup grants no operation-specific publication authority.
Existing receipts retain their original edition.
Explicit ontology adoption and receipt-owned refresh use [initializer contract](./.agents/skills/init-new-project/SKILL.md), preserving existing memory, learning, governance, Tasks, roles, licensing and project data.

## Project Knowledge Explorer and initialization v13

Edition `governance-starter-v13` includes read-only Project Knowledge Explorer and its static capability inventory.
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

Use [Explorer operations](./.agents/skills/ontology/references/explorer-operations.md) for launch and package adoption, [reader contract](./.agents/skills/ontology/references/explorer-contract.md) for API/resource rules and [BUILD.md](./.agents/skills/ontology/explorer/BUILD.md) for explicit production builds.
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

## Shared Project app and initialization v14

Project app uses same reviewed local build as Knowledge Explorer, with independent Home and project context.
Primary identity comes from child's `project.json`; depot alone may use its exact registry self entry.
Optional knowledge and memory readers retain their own compatible owner, identity and source limits.
Static availability does not establish running services or agents.

`project-app.json` holds bounded, reviewed Home prose and source hashes.
Reader requests never revise those records.
Work, lexical search, source previews, capability notices and help use fixed bounded read integrations.
Browser actions provide no project-authoring, Task execution, maintenance or publication authority.

Initializer `governance-starter-v14` adds neutral app content, static setup guidance and `Launch Project.command` with recorded executable mode 0755.
Earlier receipt editions retain their meanings.
Explicit `prepare-existing --adopt-module project-app` adds app through existing module transaction.
Complete unchanged receipt-owned reader packages can be refreshed, while custom prose, configuration and conflicting packages are preserved.
This route retains beneath-Projects boundary.
Depot adoption is separate exact manifest operation.

Installation starts no app, backend or model and installs no dependencies.
[Operations](./.agents/skills/ontology/references/project-app-operations.md) and [content/read contract](./.agents/skills/ontology/references/project-app-contract.md) define supported behavior and limits.
