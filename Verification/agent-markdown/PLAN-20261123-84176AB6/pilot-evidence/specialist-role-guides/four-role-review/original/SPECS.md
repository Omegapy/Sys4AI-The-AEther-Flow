# Æther-Flow project specifications

[project.json](project.json) records `sys4ai-the-aether-flow`. The project prepares accountable
physics research on the question in the [README](README.md). Initialization aims for operating
capability and establishes no source-to-General-Relativity derivation or scientific result.

## Required project duties

Before assigned work, every reasoning role must read and apply the
[physics research policy](Policies/physics-research.md) and
[publication policy](Policies/physics-publication.md). This includes the Director, Task
manager, general workers, solvers, reviewers, seniors, computational/editorial/build
participants and Curator roles. Apply assignment-appropriate doctoral-level physics duties.
State objects, assumptions, conventions, relevant units and dimensions, and boundary and
approximation conditions. Support deductions, check limits and calibrate claims to evidence.
The doctoral level specifies performance without claiming earned credentials. Deterministic
tools have no academic persona.

The Director, manager and relevant implementation roles also apply systems and software
engineering. Preserve owners and interfaces, track dependencies and versions, verify
compatibility and reproducibility, bound resources, assess change impact, retain recovery
evidence and report untested behavior. Installed [Task](.agents/skills/task/SKILL.md),
[Agent Task](.agents/skills/agent-task/SKILL.md) and [role](.agents/skills/manage-subagent-roles/SKILL.md)
owners retain native identity, sole-writer, category, independence and generation gates.
Reading this specification grants no new authority or standing assignment.

Use [the workflow](docs/physics-workflow.md) to set exact question, source, research-mode,
target and handoff boundaries. Keep the physical source ontology, separately adopted GR
benchmark and Sys4AI ontology software distinct. Operational configuration must never
silently add physical laws.

## Model and reasoning selection

The user's current Codex chat selection governs the model and reasoning level for the
Project Director, Task manager and all role-based agents. Before starting or resuming a Task,
verify the host uses both values and the team matches through direct observation or verified
native inheritance. Saved receipts record the settings used.

If either value changes, stop dependent dispatch, reconcile existing owners and preserve
their checkpoint. Reuse the team if its effective settings match and continuation checks pass.
If the saved team cannot run with the selection, use the Task owner's authorized manager
replacement and handoff procedure to bind the next generation to both values. Retain Task scope,
evidence, required roles and review gates. Report runtime or recovery blockers against the
current selection.

## Delivery and verification boundaries

Read in order before scientific authoring.

1. The complete regular communication parent.
2. The complete [unchanged physics-writing specialization](.agents/skills/communication-physics-writing/SKILL.md)
   at its exact publication-policy pin.
3. The current [role-linked adapter](.agents/skills/communication-physics-writing/references/lean-typst-publication.md).
4. For the scoped human-readable workflow, the complete
   [human-readable physics-writing successor](.agents/skills/communication-physics-writing/references/human-readable-v2.md)
   (SHA-256 `e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c`), then the applicable
   [writing and review packet sections](.agents/skills/communication-physics-writing/references/human-readable-packets-v2.md)
   and the exact assignment, profile, evidence and edit boundary.

Record actual versions and provenance for the full chain. The Task supplies assignment
and owner authority. Operational documentation may use regular communication.

Use the [native manuscript compositions](aether-flow-ontology/publication/) and
[family record](Research/manuscript-family.json) to identify current editable sources and
nine stable canonical PDF destinations. Lean supplies formal evidence with explicit statements,
scope and available proof checks. Typst carries the readable argument and author-year citations
through the authoritative native APA bibliography. Preserve original TeX and bibliography bytes
at historical paths with original and last accepted PDF provenance.

Use the [qualified delivery route](docs/physics-builds-and-recovery.md) for build, all-page
review, promotion and canonical publication. It binds actual dependencies, outputs and the
current owner to exact observed evidence. The family record names each destination's current
edition. For separately requested standalone LaTeX, use the publication policy's editor and compiler.

[PLAN-20261002-D5C7F0CB](Implementation_Plans/Plan_aether-flow-initialization-minimal-testing_2026-10-02_D5C7F0CB/PLAN.md)
requires essential checks only and reuse of unchanged evidence. Keep thorough all-page PDF
review, one small integrated native source-boundary audit and one app session. Exclude the
old 52-scenario campaign, redundant pilots, speculative fixtures and broad suites. Report
actual coverage and gaps. Claim no pass for superseded TRD testing obligations.

## Foundation contracts

Installed foundation specifications describe supported ownership and setup. Current receipts
establish installation. Configuration, authorization, dependency readiness and runtime behavior
need separate evidence. This specialization preserves authority-bearing `SOUL.md`, `AGENTS.md`
and `ROLE.md` and destination memory and ontology bindings. Authority changes require the
affected owner's supported review and rebinding route.

## Python environment

When Python-based project tools need it, use a project-local Python 3 virtual environment
at `.venv/`. Dependency installation needs separate authorization. Bundled governance and
project-setup helpers use the standard library. Use Python 3.12 for documented depot checks.

At this governance handoff, no target-local `.venv` was present. Depot-hosted standard-library
setup and static checks use the existing depot Python 3.12 environment with an explicit target root.
This provisions no project runtime. Never copy or move another project's installed environment.

After authorized creation of the project environment, activate on macOS/Linux with
`source .venv/bin/activate` or in Windows PowerShell with `.venv\Scripts\Activate.ps1`.
Check `python --version` and leave with `deactivate`.

## Skill and runtime dependencies

| Dependency | Use in this project |
| --- | --- |
| Python standard library | Bundled Task, role-catalog, implementation-plan, To-TRD and project-setup helpers need no third-party Python packages. |
| `PyMuPDF` | If selected, inspect PDFs, extract text and images, and render pages through `pymupdf` or `fitz`. Embedded starter packages omit the `pdf-pymupdf` skill. Verify availability before use. |

Declare selected third-party dependencies in the tracked project dependency manifest before
authorized provisioning. Verify the actual selected runtime before skill use. Target dependency
readiness needs evidence beyond Template or depot availability. This governance work installs
no package or environment.

## Governance setup

The depot's `init-new-project` reads starter assets only from the registered Template.
Its `create` and `prepare-existing` routes specialize identity, adopt complete governance
packages, preserve customized content and maintain factual registration. The project-owned
`control_records/project-setup.json` receipt records source hashes and checked stages.
Equivalent reruns preserve identity and avoid duplicate registration.

The `LICENSE`, `LICENSE-CODE`, and `LICENSE-DOCS` starters define the Apache 2.0 code /
CC BY 4.0 document split and default attribution. `governance-starter-v4` and
`governance-starter-v5` adopt all three when the root has no license markers. Setup preserves
existing licensing as a whole, records original and observed marker hashes separately and
skips missing companions. Earlier editions keep their source requirements. Reruns retain
the licensing edition. Follow the initializer skill for recognized markers and explicit
adoption boundaries.

Product runtime definition, repository configuration, product implementation, dependency
installation, Git setup and publication are separate project work. Existing independent
project state stays project-owned.

## Git exclusions

Preserve the project-owned [.gitignore](./.gitignore) and independent repository state.
Initialization authorizes neither Git mutations nor depot-exclusion replacement. Later
necessary exclusion changes require exact project-local scope and review.

## Task and role storage

The Task helper preserves schema-1 history and adds a versioned orchestration extension
for enabled records. Keep Task state, role definitions, native execution and managed
document lifecycles separate. Current roles use `Roles/` pairs and destination-generated
`Roles/INDEX.md`. The role mutation helper uses Python standard-library POSIX advisory locking.
Unsupported hosts must report the missing capability without bypassing locking.
Orchestration requires no database, queue service, memory/ontology backend or new production package.

Use installed Task and role contracts for current commands, exact writer/version checks,
index repair, selected legacy transition and recovery. Initializer starter data excludes
native handles, live execution and role transition runtime receipts. Existing customized
projects need their own reviewed adoption. Registration and read-only inspection cause no migration.

## Project memory runtime

Memory core, Task integration and lexical source lookup use Python 3.12's standard library.
`memory.yaml` and record frontmatter accept the documented JSON object subset of YAML.
Governance helpers import no general YAML parser. Canonical notes live only in `MEMORY/`.
Adopted contracts live under `reference-assets/MEMORY-depo/`. Configuration and canonical records
stay trackable. The Template starts empty with neutral identity and backend disabled.

The memory skill declares optional PDF extraction in `requirements-extraction.txt`.
The pinned Basic Memory local pilot has separate `requirements-backend-pilot.txt`, immutable
model profile and runtime. Initialization and lookup install neither. Canonical publication
excludes ordinary backend CLI/MCP writers. The guarded adapter uses derived products and
revalidates exact results. A failed compatibility gate retains lexical use.

The memory [state-path contract](./.agents/skills/memory/references/state-paths.md) distinguishes
rebuildable projection, normalization, index and model products from durable backend configuration
and pending maintenance journals. Never classify all of `.sys4ai` as disposable. Setup edition v6
selects the empty capability, defaults automatic capture on and binds the destination Director to
local governance. It records copied, specialized or preserved assets and reports the setting with
an opt-out after completion. Existing choices and v1-v5 receipt editions retain original adoption
evidence.

## Learning capability

Initializer edition v7 adds the complete `what-did-you-learn` skill and
`reference-assets/LEARNING-depo/` resources. Memory remains supported for v5-v8 and automatic
capture for v6-v8. The module supplies learning review and improvement disposition through the
existing memory completion reference. Memory owns record schema, publication, retrieval and
recovery. Canonical learned records stay in project-local `MEMORY/`.

Selected prior-edition adoption uses `prepare-existing --adopt-module
what-did-you-learn`. Optional `--refresh-dependency memory` requires a complete unchanged
receipt-owned dependency package. The setup receipt adds validated `module_adoptions` and
preserves original base fields and content-hashed history. Preserve existing configuration,
capture off, bound governance, customizations and notes. First memory binding may add its
missing stable completion link before local authority hashes are computed.

The standard-library read-only assessment separates interface capability, capture preference,
current binding, required operation grants and optional backend status. Preserve unknown
customized inspectors without execution. Setup and lookup install no backend, start no service,
record no transcripts, add no runtime hooks and provision no model. Inspect installed learning
and initializer contracts for supported commands and exact recovery boundaries.

## Ontology starter and initialization v8

Initializer 10.0.0 introduced the `governance-starter-v8` ontology assets.
The [ontology contract](./reference-assets/ONTOLOGY-depo/profile.md) defines a strict JSON-LD
subset with pinned local contexts and versioned core imports. `ONTOLOGY/` holds canonical
project graphs and bindings. `ontology.yaml` configures the local project. Python 3.12
standard-library helpers provide core validation, lookup and explicit generated outputs without
an ontology service. Keep generated `.sys4ai/ontology/` and `ONTOLOGY/WIKI/` separate from durable
`control_records/ontology/` publication and recovery records.

Setup specializes saved project identity, namespace and local Director binding. It statically
checks declaration/import integrity and current binding without running customized project code.
Inspect semantic/source readiness with installed ontology `health`. Setup grants no
operation-specific publication authority. Existing receipts retain their original edition.
Use the [initializer contract](./.agents/skills/init-new-project/SKILL.md) for explicit ontology
adoption and receipt-owned refresh. Preserve existing memory, learning, governance, Tasks, roles,
licensing and project data.

## Curator capability and initialization v10

`governance-starter-v10` introduced Curator assets. Earlier v1-v9 receipts retain original edition and
recorded ownership. Curator adds its charter, inactive destination configuration, protected
ownership map, complete skill/reference package and four paired roles. Existing role discovery
owns the generated index. Source distribution installs no service, hook, environment, model,
queue, credentials or live entitlement and copies no project knowledge.

Curator status/review are read-only. Current Task intake/continuation may consult existing scoped
Curator notices. Unrelated work proceeds silently. Exact manual and automatic operations share the
Application route and original owner APIs. Fixed direct calls bind actual current Task, manager,
root, revision and exact selected arguments. Existing Broker callbacks keep their supported route
and every owner runs its checks. Separate authority covers integration, canonical knowledge,
governance, dependencies and runtime effects. Activation requires selected native and host proof
beyond installation. Explicit existing-project adoption uses the one setup receipt and preserves
licensing, capture, custom roles, partial recovery and later edits. Completed reruns perform no
implicit refresh.

New ordinary Curator executions use Task schema 2 with orchestration version 1. Read-only
`validate_controller_selection` validates the versioned selection artifact against the prepared
project, selected charter and policy, and current filesystem role catalog. Include its exact
bytes and source references in the normal manager reservation's `source_refs` and context.
Require actual reservation, native launch receipt, required reads and confirmed activation.
The artifact creates no Task or standing runtime permission. Ordinary selection preserves
existing orchestration version 2 records and their original Broker and native protocol requirements.
Static-ready setup stays installed-inactive. Native and callback readiness need separate evidence.

## Project Knowledge Explorer and initialization v13

`governance-starter-v13` includes read-only Project Knowledge Explorer and its static capability
inventory. Earlier receipts retain their original edition and ownership. Setup copies static
capability without starting a reader, building frontend assets or provisioning a product environment.

The reader uses Python 3.12 and a packaged local frontend. Explicit `explore --open` starts one
loopback service for the selected project root. Overview, Terms, Processes, and Map read canonical
knowledge and permitted sources. Browser routes grant no authoring or execution authority.
Core reads need no optional advanced profile. The old browser workbench is retired.

`ontology.yaml` owns destination identity and permitted knowledge. Optional `ontology-explorer.yaml`
controls presentation and must match that identity. The Template uses neutral `project_id: null`
and reports `configuration_needed` on direct launch. Destinations use documented absent-file defaults
or explicitly specialize presentation. Existing product packages need scoped adoption.
Template synchronization leaves them unchanged.

Active reading sessions have no automatic time limit. Close reading session revokes the selected
session. Service stop or package replacement also invalidates it. Closing a browser tab alone
leaves the server session active. The one-use bootstrap keeps its 60-second lifetime and pagination
cursors stay bounded. Loopback, Host/Origin, session/CSRF, source confinement and per-request
budgets remain enforced. Reload can resume on the same live service.

Use [Explorer operations](./.agents/skills/ontology/references/explorer-operations.md) for launch
and package adoption, [the reader contract](./.agents/skills/ontology/references/explorer-contract.md)
for API/resource rules, and [BUILD.md](./.agents/skills/ontology/explorer/BUILD.md) for explicit
production builds. Live browser, accessibility, performance and participant validation need
evidence beyond static installation and package checks.

## Default Task collaboration

The complete collaborate package and Task/Agent Task collaboration instructions are neutral
starter assets. Current initializer create and prepare routes enable collaboration automatically
after complete package and exact owner compatibility checks. Selected earlier completed setup receipts
gain it through an additive module transaction preserving base edition and history. Custom,
incomplete or unsupported package/guidance/owner combinations block readiness without execution
or overwrite. The starter contains no populated board, Task assignment, policy, grant, learned
record, backend or service.

The installed collaboration health check verifies recorded package inventory, one complete
reviewed owner profile and default instruction markers. Static readiness enables the habit.
Actual Task execution binds manager-produced policy, current native assignments, scoped grants
and independence checkpoints. Keep posts, notification, reported reading and canonical decisions distinct.

## Shared Project app and initialization v14

The Project app uses Knowledge Explorer's reviewed local build and has its own Home and project
context. A child's `project.json` supplies primary identity. Only the depot may use its exact
registry self entry. Optional knowledge and memory readers retain their own compatible owner,
identity and source limits. Static availability establishes no running services or agents.

`project-app.json` holds bounded, reviewed Home prose and source hashes. Reader requests never
revise them. Work, lexical search, source previews, capability notices and help use fixed bounded
read integrations. Browser actions grant no project-authoring, Task execution, maintenance or
publication authority.

Initializer `governance-starter-v14` adds neutral app content, static setup guidance and
`Launch Project.command` with recorded executable mode 0755. Earlier receipt editions retain
their meanings. Explicit `prepare-existing --adopt-module
project-app` adds the app through the existing module transaction. Complete unchanged receipt-owned
reader packages can be refreshed. Preserve custom prose, configuration and conflicting packages.
This route retains the beneath-Projects boundary. Depot adoption uses a separate exact manifest operation.

Installation starts no app, backend or model and installs no dependencies.
[Operations](./.agents/skills/ontology/references/project-app-operations.md) and
[the content/read contract](./.agents/skills/ontology/references/project-app-contract.md)
define supported behavior and limits.
