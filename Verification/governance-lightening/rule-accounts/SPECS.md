# Rule account: `SPECS.md`

Previous version: commit `4de36d68b6d659017328bfd6749d0d37c8eac3df`.
158 rules: 20 kept, 137 moved, 0 enforced by a check, 1 retired.


## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | This project is `sys4ai-the-aether-flow`, as recorded in [project.json](project.json). | kept | (opening): "Project `sys4ai-the-aether-flow`, recorded in [project.json](project.json)" |
| 2 | It prepares accountable physics research into question stated in [README](README.md). | kept | (opening): "prepares accountable physics research into question stated in [README](README.md)." |
| 3 | Initialization is intended to establish operating capability; it does not establish source-to-General-Relativity derivation or scientific result. | kept | (opening): "it establishes no source-to-General-Relativity derivation or scientific result." |

## Required project duties

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 4 | Before assignment that produces, reviews or records scientific content or manuscript, every reasoning role must read and apply [physics research policy](Policies/physics-research.md) and [publication policy](Policies/physics-publication.md). | kept | Required project duties: "Before assignment that produces, reviews or records scientific content or manuscript, every reasoning role reads and applies [physics research policy](Policies/physics-research.md) and [publication policy](Policies/physics-publication.md)." |
| 5 | Reasoning roles include Director, Task manager, general workers, solvers, reviewers, seniors, computational/editorial/build participants and Curator roles. | kept | Required project duties: "Reasoning roles: Director, Task manager, workers, solvers, reviewers, seniors, computational, editorial and build participants, Curator roles." |
| 6 | Apply doctoral-level physics responsibilities appropriate to assignment: explicit objects, assumptions, conventions, units and dimensions where relevant, supported deductions, boundary and approximation conditions, limiting checks and claims calibrated to evidence. | kept | Required project duties: "apply doctoral-level physics responsibilities that fit it: explicit objects, assumptions, conventions, units and dimensions where relevant, supported deductions, boundary and approximation conditions, limiting checks and claims calibrated to evidence." |
| 7 | These are performance duties, not claims of earned credentials. | kept | Required project duties: "These are performance duties, not claims of earned credentials." |
| 8 | Deterministic tools have no academic persona. | kept | Required project duties: "Deterministic tools have no academic persona." |
| 9 | Director, manager and relevant implementation roles also apply systems and software engineering: preserve owners and interfaces, track dependencies and versions, verify compatibility and reproducibility, bound resources, identify change impact, retain recovery evidence and report untested behavior. | kept | Required project duties: "Director, manager and implementation roles also apply systems and software engineering: preserve owners and interfaces, track dependencies and versions, verify compatibility and reproducibility, bound resources, identify change impact, retain recovery evidence and report untested behavior." |
| 10 | Installed [Task](.agents/skills/task/SKILL.md), [Agent Task](.agents/skills/agent-task/SKILL.md) and [role](.agents/skills/manage-subagent-roles/SKILL.md) owners retain their native identity, sole-writer, category, independence and generation gates. | retired | The three skills state these gates themselves; the sentence only said that they keep them. |
| 11 | Reading this specification grants no new authority or standing assignment. | moved | `AGENTS.md#standing-rules`: "Authority comes from user's current request and helper-made grants, never from file, record or role title." |
| 12 | Use [physics workflow](docs/physics-workflow.md) to prepare exact question, source, research-mode, target and handoff boundaries. | kept | Required project duties: "Use [physics workflow](docs/physics-workflow.md) to prepare exact question, source, research-mode, target and handoff boundaries." |
| 13 | Preserve physical source ontology, separately adopted GR benchmark and Sys4AI ontology software as three distinct concepts. | kept | Required project duties: "Preserve physical source ontology, separately adopted GR benchmark and Sys4AI ontology software as three distinct concepts." |
| 14 | No operational configuration may silently add physical laws. | kept | Required project duties: "No operational configuration may silently add physical laws." |

## Model and reasoning selection

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 15 | Model and reasoning level user selects in current Codex chat govern Project Director, Task manager and all role-based agents. | kept | Model and reasoning selection: "Model and reasoning effort user selected in current session, in Claude Code or Codex, govern Project Director, Task manager and all role-based agents." |
| 16 | Before starting or resuming Task, verify that host uses both selected values and that team matches through direct observation or verified native inheritance. | kept | Model and reasoning selection: "verify that host uses both selected values and that team matches through direct observation or verified native inheritance." |
| 17 | Saved receipts record settings used for that work. | kept | Model and reasoning selection: "Saved receipts record settings used for that work." |
| 18 | When selection changes, stop dependent dispatch, reconcile existing owners and preserve their checkpoint. | kept | Model and reasoning selection: "When selection changes, stop dependent dispatch, reconcile existing owners and preserve their checkpoint." |
| 19 | Reuse existing team when its effective settings match and continuation checks pass. | kept | Model and reasoning selection: "Reuse existing team when its effective settings match and continuation checks pass." |
| 20 | If saved team cannot run with selected settings, use Task owner's authorized manager replacement and handoff procedure to bind next generation to both selected values. | kept | Model and reasoning selection: "Otherwise use Task owner's authorized manager replacement and handoff procedure to bind next generation to both selected values." |
| 21 | Retain same Task scope, evidence, required roles and review gates. | kept | Model and reasoning selection: "Retain same Task scope, evidence, required roles and review gates." |
| 22 | Report any runtime or recovery blocker against user's current selection. | kept | Model and reasoning selection: "Report runtime or recovery blocker against user's current selection." |

## Delivery and verification boundaries

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 23 | Scientific authoring starts with complete regular communication parent, complete [unchanged physics-writing specialization](.agents/skills/communication-physics-writing/SKILL.md) at its exact publication-policy pin, and current [role-linked adapter](.agents/skills/communication-physics-writing/references/lean-typst-publication.md). | moved | `Policies/physics-publication.md#exact-writing-dependency-and-edit-boundary`: "Read complete installed [communication parent](../.agents/skills/communication/SKILL.md). && Read complete role-linked project Lean/Typst adapter." |
| 24 | For scoped human-readable workflow, read complete [human-readable physics-writing successor](.agents/skills/communication-physics-writing/references/human-readable-v2.md), SHA-256 `e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c`, followed by applicable [writing and review packet sections](.agents/skills/communication-physics-writing/references/human-readable-packets-v2.md) and exact assignment, profile, evidence and edit boundary. | moved | `Policies/physics-publication.md#exact-writing-dependency-and-edit-boundary`: "at SHA-256 `e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c` && Finish with exact assignment, admitted profile, evidence packet and edit boundary." |
| 25 | Record actual versions and provenance for full chain. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "Record the actual versions and provenance of the full writing chain." |
| 26 | Task provides assignment and owner authority. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "Task provides the assignment and the owner authority." |
| 27 | Operational documentation may use regular communication. | moved | `Policies/physics-publication.md#exact-writing-dependency-and-edit-boundary`: "Use regular communication for operational documentation." |
| 28 | Use [native manuscript compositions](aether-flow-ontology/publication/) and [family record](Research/manuscript-family.json) to identify current editable sources and nine stable canonical PDF destinations. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "to identify the current editable sources and the nine stable canonical PDF destinations." |
| 29 | Lean supplies formal evidence with explicit statements, scope and available proof checks. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "Lean supplies formal evidence with explicit statements, scope and available proof checks." |
| 30 | Typst supplies readable argument and its author-year citations through authoritative native APA bibliography. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "Typst supplies the readable argument and its author-year citations through the authoritative native APA bibliography." |
| 31 | Preserve original TeX and bibliography bytes at their historical paths, with original and last accepted PDF provenance. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "Preserve the original TeX and bibliography bytes at their historical paths, with the provenance of the original and the last accepted PDF." |
| 32 | Use [qualified delivery route](docs/physics-builds-and-recovery.md) for build, all-page review, promotion and canonical publication. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "The qualified delivery route in this guide covers build, all-page review, promotion and canonical publication." |
| 33 | It binds actual dependencies, outputs and current owner to exact observed evidence. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "It binds actual dependencies, outputs and the current owner to exact observed evidence." |
| 34 | Family record states which edition is current at each destination. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "The family record states which edition is current at each destination." |
| 35 | For separately requested standalone LaTeX work, use editor and compiler specified by publication policy. | moved | `Policies/physics-publication.md#compatible-build-and-current-output`: "separately requested standalone LaTeX creation/editing in Codex uses its built-in source editor and compiler by default." |
| 36 | [PLAN-20261002-D5C7F0CB](Implementation_Plans/Plan_aether-flow-initialization-minimal-testing_2026-10-02_D5C7F0CB/PLAN.md) requires only essential checks and reuse of unchanged evidence. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "requires only essential checks and reuse of unchanged evidence." |
| 37 | It retains thorough all-page PDF review, one small integrated native source-boundary audit and one app session. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "It retains thorough all-page PDF review, one small integrated native source-boundary audit and one app session." |
| 38 | It excludes old 52-scenario campaign, redundant pilots, speculative fixtures and broad suites. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "It excludes the old 52-scenario campaign, redundant pilots, speculative fixtures and broad suites." |
| 39 | Report actual coverage and gaps without claiming superseded TRD testing obligations passed. | moved | `docs/physics-builds-and-recovery.md#manuscript-sources-and-verification-scope`: "Report actual coverage and gaps without claiming that superseded TRD testing obligations passed." |

## Foundation contracts

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 40 | Following installed foundation specifications describe supported ownership and setup behavior. | moved | `docs/sys4ai-runtime.md#foundation-contracts`: "Following installed foundation specifications describe supported ownership and setup behavior." |
| 41 | Current receipts establish actual installation; configuration, authorization, dependency readiness and runtime behavior require their own evidence. | moved | `docs/sys4ai-runtime.md#foundation-contracts`: "Current receipts establish actual installation; configuration, authorization, dependency readiness and runtime behavior require their own evidence." |
| 42 | Authority-bearing `SOUL.md`, `AGENTS.md` and `ROLE.md` and destination memory and ontology bindings remain unchanged by this specialization. | moved | `docs/sys4ai-runtime.md#foundation-contracts`: "Authority-bearing `SOUL.md`, `AGENTS.md` and `ROLE.md` and destination memory and ontology bindings remain unchanged by this specialization." |
| 43 | New authority changes require affected owner's supported review and rebinding route. | moved | `docs/sys4ai-runtime.md#foundation-contracts`: "New authority changes require affected owner's supported review and rebinding route." |
| 44 | Initializer edition history, rules tied to numbered editions and past handoff observations, read on demand: [reference](docs/initialization-history.md). | moved | `docs/sys4ai-runtime.md#foundation-contracts`: "Initializer edition history, rules tied to numbered editions and past handoff observations, read on demand: [reference](initialization-history.md)." |

## Python environment

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 45 | Use project-local Python 3 virtual environment at `.venv/` when Python-based project tools require one. | moved | `docs/sys4ai-runtime.md#python-environment`: "Use project-local Python 3 virtual environment at `.venv/` when Python-based project tools require one." |
| 46 | Dependency installation needs its own authorization. | moved | `docs/sys4ai-runtime.md#python-environment`: "Dependency installation needs its own authorization." |
| 47 | Bundled governance and project-setup helpers use Python standard library. | moved | `docs/sys4ai-runtime.md#python-environment`: "Bundled governance and project-setup helpers use Python standard library." |
| 48 | Use Python 3.12 for depot's documented checks. | moved | `docs/sys4ai-runtime.md#python-environment`: "Use Python 3.12 for depot's documented checks." |
| 49 | Depot-hosted standard-library setup and static checks use existing depot Python 3.12 environment with target root explicitly selected. | moved | `docs/sys4ai-runtime.md#python-environment`: "Depot-hosted standard-library setup and static checks use existing depot Python 3.12 environment with target root explicitly selected." |
| 50 | This does not provision project runtime. | moved | `docs/sys4ai-runtime.md#python-environment`: "This does not provision project runtime." |
| 51 | Never copy or move another project's installed environment. | moved | `docs/sys4ai-runtime.md#python-environment`: "Never copy or move another project's installed environment." |
| 52 | After authorized creation of this project's environment, activate it with `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\Activate.ps1` in Windows PowerShell. | moved | `docs/sys4ai-runtime.md#python-environment`: "After authorized creation of this project's environment, activate it with `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\Activate.ps1` in Windows PowerShell." |
| 53 | Check `python --version`; leave it with `deactivate`. | moved | `docs/sys4ai-runtime.md#python-environment`: "Check `python --version`; leave it with `deactivate`." |

## Skill and runtime dependencies

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 54 | \| Python standard library \| Bundled Task, role-catalog, implementation-plan, To-TRD and project-setup helpers require no third-party Python packages. \| | moved | `docs/sys4ai-runtime.md#skill-and-runtime-dependencies`: "\| Python standard library \| Bundled Task, role-catalog, implementation-plan, To-TRD and project-setup helpers require no third-party Python packages. \|" |
| 55 | \| `PyMuPDF` \| PDF inspection, text and image extraction and page rendering through `pymupdf` or `fitz` when that library is selected. `pdf-pymupdf` skill is not one of this project's embedded starter packages; verify actual availability before use. \| | moved | `docs/sys4ai-runtime.md#skill-and-runtime-dependencies`: "\| `PyMuPDF` \| PDF inspection, text and image extraction and page rendering through `pymupdf` or `fitz` when that library is selected. `pdf-pymupdf` skill is not one of this project's embedded starter packages; verify actual availability before use. \|" |
| 56 | Declare selected third-party dependencies in project's tracked dependency manifest before authorized provisioning. | moved | `docs/sys4ai-runtime.md#skill-and-runtime-dependencies`: "Declare selected third-party dependencies in project's tracked dependency manifest before authorized provisioning." |
| 57 | Verify actual selected runtime before using skill. | moved | `docs/sys4ai-runtime.md#skill-and-runtime-dependencies`: "Verify actual selected runtime before using skill." |
| 58 | Template or depot availability does not establish target dependency readiness; this governance work installs no package or environment. | moved | `docs/sys4ai-runtime.md#skill-and-runtime-dependencies`: "Template or depot availability does not establish target dependency readiness; this governance work installs no package or environment." |

## Governance setup

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 59 | Depot's `init-new-project` helper reads starter assets only from registered Template. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Depot's `init-new-project` helper reads starter assets only from registered Template." |
| 60 | Its `create` and `prepare-existing` routes specialize identity, adopt complete governance packages, preserve customized content and maintain factual project registration. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Its `create` and `prepare-existing` routes specialize identity, adopt complete governance packages, preserve customized content and maintain factual project registration." |
| 61 | Setup records source hashes and checked stages in project-owned `control_records/project-setup.json` receipt. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Setup records source hashes and checked stages in project-owned `control_records/project-setup.json` receipt." |
| 62 | Equivalent reruns preserve identity and avoid duplicate registration. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Equivalent reruns preserve identity and avoid duplicate registration." |
| 63 | Licensing starters: `LICENSE`, `LICENSE-CODE` and `LICENSE-DOCS`. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Licensing starters: `LICENSE`, `LICENSE-CODE` and `LICENSE-DOCS`." |
| 64 | They define Apache 2.0 code / CC BY 4.0 document split and default attribution. | moved | `docs/sys4ai-runtime.md#governance-setup`: "They define Apache 2.0 code / CC BY 4.0 document split and default attribution." |
| 65 | Earlier setup editions retain their own source requirements; rerun does not adopt later licensing edition. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Earlier setup editions retain their own source requirements; rerun does not adopt later licensing edition." |
| 66 | Follow initializer skill for recognized markers and explicit adoption boundaries. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Follow initializer skill for recognized markers and explicit adoption boundaries." |
| 67 | Numbered-edition rules: [initializer skill](./.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](docs/initialization-history.md#from-specsmd-section-governance-setup). | moved | `docs/sys4ai-runtime.md#governance-setup`: "Numbered-edition rules: [initializer skill](../.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](initialization-history.md#from-specsmd-section-governance-setup)." |
| 68 | Setup does not define product runtime or configure repository. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Setup does not define product runtime or configure repository." |
| 69 | Product implementation, dependency installation, Git setup and publication are separate project work. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Product implementation, dependency installation, Git setup and publication are separate project work." |
| 70 | Existing independent project state remains project-owned. | moved | `docs/sys4ai-runtime.md#governance-setup`: "Existing independent project state remains project-owned." |

## Git exclusions

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 71 | Preserve existing project-owned [.gitignore](./.gitignore) and independent repository state. | moved | `docs/sys4ai-runtime.md#git-exclusions`: "Preserve existing project-owned [.gitignore](../.gitignore) and independent repository state." |
| 72 | Initialization does not authorize Git mutations or replacement with depot exclusions. | moved | `docs/sys4ai-runtime.md#git-exclusions`: "Initialization does not authorize Git mutations or replacement with depot exclusions." |
| 73 | Any later necessary exclusion change needs its exact project-local scope and review. | moved | `docs/sys4ai-runtime.md#git-exclusions`: "Any later necessary exclusion change needs its exact project-local scope and review." |

## Task and role storage

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 74 | Task helper preserves schema-1 history and adds versioned orchestration extension for enabled records. | moved | `docs/sys4ai-runtime.md#task-and-role-storage`: "Task helper preserves schema-1 history and adds versioned orchestration extension for enabled records." |
| 75 | Task state, role definitions, native execution and managed document lifecycles stay separate. | moved | `docs/sys4ai-runtime.md#task-and-role-storage`: "Task state, role definitions, native execution and managed document lifecycles stay separate." |
| 76 | Role definition files, location, index and pair eligibility: [role skill](.agents/skills/manage-subagent-roles/SKILL.md). | moved | `docs/sys4ai-runtime.md#task-and-role-storage`: "Role definition files, location, index and pair eligibility: [role skill](../.agents/skills/manage-subagent-roles/SKILL.md)." |
| 77 | Role mutation helper uses Python standard-library POSIX advisory locking; unsupported hosts must report missing capability rather than bypass it. | moved | `docs/sys4ai-runtime.md#task-and-role-storage`: "Role mutation helper uses Python standard-library POSIX advisory locking; unsupported hosts must report missing capability rather than bypass it." |
| 78 | Orchestration requires no database, queue service, memory/ontology backend or new production package. | moved | `docs/sys4ai-runtime.md#task-and-role-storage`: "Orchestration requires no database, queue service, memory/ontology backend or new production package." |
| 79 | Use installed Task and role contracts for current commands, exact writer and version checks, index repair, selected legacy transition and recovery. | moved | `docs/sys4ai-runtime.md#task-and-role-storage`: "Use installed Task and role contracts for current commands, exact writer and version checks, index repair, selected legacy transition and recovery." |
| 80 | Initializer starter data excludes native handles, live execution and role transition runtime receipts. | moved | `docs/sys4ai-runtime.md#task-and-role-storage`: "Initializer starter data excludes native handles, live execution and role transition runtime receipts." |
| 81 | Existing customized projects require their own reviewed adoption; registration and read-only inspection do not migrate them. | moved | `docs/sys4ai-runtime.md#task-and-role-storage`: "Existing customized projects require their own reviewed adoption; registration and read-only inspection do not migrate them." |

## Project memory runtime

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 82 | Memory core, Task integration and lexical source lookup use Python 3.12's standard library. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Memory core, Task integration and lexical source lookup use Python 3.12's standard library." |
| 83 | `memory.yaml` and record frontmatter accept documented JSON object subset of YAML; governance helpers import no general YAML parser. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "`memory.yaml` and record frontmatter accept documented JSON object subset of YAML; governance helpers import no general YAML parser." |
| 84 | Canonical notes live only in `MEMORY/`, with adopted contracts under `reference-assets/MEMORY-depo/`. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Canonical notes live only in `MEMORY/`, with adopted contracts under `reference-assets/MEMORY-depo/`." |
| 85 | Configuration and canonical records remain trackable; Template starts empty with neutral identity and backend disabled. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Configuration and canonical records remain trackable; Template starts empty with neutral identity and backend disabled." |
| 86 | Optional PDF extraction is declared in memory skill's `requirements-extraction.txt`. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Optional PDF extraction is declared in memory skill's `requirements-extraction.txt`." |
| 87 | Pinned Basic Memory local pilot has separate `requirements-backend-pilot.txt`, immutable model profile and runtime. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Pinned Basic Memory local pilot has separate `requirements-backend-pilot.txt`, immutable model profile and runtime." |
| 88 | Initialization and lookup install neither. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Initialization and lookup install neither." |
| 89 | Backend's ordinary CLI/MCP writers are not canonical publication tools; guarded adapter uses derived products and exact result revalidation. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Backend's ordinary CLI/MCP writers are not canonical publication tools; guarded adapter uses derived products and exact result revalidation." |
| 90 | Failed compatibility gate retains lexical use. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Failed compatibility gate retains lexical use." |
| 91 | Memory [state-path contract](./.agents/skills/memory/references/state-paths.md) distinguishes rebuildable projection, normalization, index and model products from durable backend configuration and pending maintenance journals. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Memory [state-path contract](../.agents/skills/memory/references/state-paths.md) distinguishes rebuildable projection, normalization, index and model products from durable backend configuration and pending maintenance journals." |
| 92 | Never classify whole `.sys4ai` directory as disposable. | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Never classify whole `.sys4ai` directory as disposable." |
| 93 | Numbered-edition rules: [initializer skill](./.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](docs/initialization-history.md#from-specsmd-section-project-memory-runtime). | moved | `docs/sys4ai-runtime.md#project-memory-runtime`: "Numbered-edition rules: [initializer skill](../.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](initialization-history.md#from-specsmd-section-project-memory-runtime)." |

## Learning capability

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 94 | Complete `what-did-you-learn` skill and `reference-assets/LEARNING-depo/` resources supply learning review and improvement disposition through existing memory completion reference; record schema, publication, retrieval and recovery remain owned by memory. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Complete `what-did-you-learn` skill and `reference-assets/LEARNING-depo/` resources supply learning review and improvement disposition through existing memory completion reference; record schema, publication, retrieval and recovery remain owned by memory." |
| 95 | Canonical learned records remain project-local in `MEMORY/`. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Canonical learned records remain project-local in `MEMORY/`." |
| 96 | Numbered-edition rules: [initializer skill](./.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](docs/initialization-history.md#from-specsmd-section-learning-capability). | moved | `docs/sys4ai-runtime.md#learning-capability`: "Numbered-edition rules: [initializer skill](../.agents/skills/init-new-project/SKILL.md); moved edition text: [reference](initialization-history.md#from-specsmd-section-learning-capability)." |
| 97 | Selected prior-edition adoption uses `prepare-existing --adopt-module what-did-you-learn`. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Selected prior-edition adoption uses `prepare-existing --adopt-module what-did-you-learn`." |
| 98 | Optional `--refresh-dependency memory` requires complete unchanged receipt-owned dependency package. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Optional `--refresh-dependency memory` requires complete unchanged receipt-owned dependency package." |
| 99 | Existing setup receipt gains validated `module_adoptions`, preserving its original base fields and content-hashed history. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Existing setup receipt gains validated `module_adoptions`, preserving its original base fields and content-hashed history." |
| 100 | Existing configuration, capture off, bound governance, customizations and notes remain intact. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Existing configuration, capture off, bound governance, customizations and notes remain intact." |
| 101 | First memory binding may add its missing stable completion link before local authority hashes are computed. | moved | `docs/sys4ai-runtime.md#learning-capability`: "First memory binding may add its missing stable completion link before local authority hashes are computed." |
| 102 | Standard-library read-only assessment separates interface capability, capture preference, current binding, required operation grants and optional backend status. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Standard-library read-only assessment separates interface capability, capture preference, current binding, required operation grants and optional backend status." |
| 103 | Unknown customized inspectors are preserved without execution. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Unknown customized inspectors are preserved without execution." |
| 104 | No setup or lookup installs backend, starts service, records transcripts, adds runtime hooks or provisions model. | moved | `docs/sys4ai-runtime.md#learning-capability`: "No setup or lookup installs backend, starts service, records transcripts, adds runtime hooks or provisions model." |
| 105 | Inspect installed learning and initializer contracts for supported commands and exact recovery boundaries. | moved | `docs/sys4ai-runtime.md#learning-capability`: "Inspect installed learning and initializer contracts for supported commands and exact recovery boundaries." |

## Ontology starter

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 106 | [Ontology contract](./reference-assets/ONTOLOGY-depo/profile.md) defines strict JSON-LD subset with pinned local contexts and versioned core imports. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "[Ontology contract](../reference-assets/ONTOLOGY-depo/profile.md) defines strict JSON-LD subset with pinned local contexts and versioned core imports." |
| 107 | Canonical project graphs and bindings live under `ONTOLOGY/`; `ontology.yaml` configures local project. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "Canonical project graphs and bindings live under `ONTOLOGY/`; `ontology.yaml` configures local project." |
| 108 | Python 3.12 standard-library helpers provide core validation, lookup and explicit generated outputs without ontology service. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "Python 3.12 standard-library helpers provide core validation, lookup and explicit generated outputs without ontology service." |
| 109 | Generated `.sys4ai/ontology/` and `ONTOLOGY/WIKI/` paths are separate from durable `control_records/ontology/` publication and recovery records. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "Generated `.sys4ai/ontology/` and `ONTOLOGY/WIKI/` paths are separate from durable `control_records/ontology/` publication and recovery records." |
| 110 | Setup specializes saved project identity, namespace and local Director binding. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "Setup specializes saved project identity, namespace and local Director binding." |
| 111 | Initializer statically verifies declaration/import integrity and current binding without executing customized project code. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "Initializer statically verifies declaration/import integrity and current binding without executing customized project code." |
| 112 | Installed ontology `health` command inspects semantic/source readiness; setup grants no operation-specific publication authority. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "Installed ontology `health` command inspects semantic/source readiness; setup grants no operation-specific publication authority." |
| 113 | Existing receipts retain their original edition. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "Existing receipts retain their original edition." |
| 114 | Explicit ontology adoption and receipt-owned refresh use [initializer contract](./.agents/skills/init-new-project/SKILL.md), preserving existing memory, learning, governance, Tasks, roles, licensing and project data. | moved | `docs/sys4ai-runtime.md#ontology-starter`: "Explicit ontology adoption and receipt-owned refresh use [initializer contract](../.agents/skills/init-new-project/SKILL.md), preserving existing memory, learning, governance, Tasks, roles, licensing and project data." |

## Project Knowledge Explorer

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 115 | Setup includes read-only Project Knowledge Explorer and its static capability inventory. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Setup includes read-only Project Knowledge Explorer and its static capability inventory." |
| 116 | Earlier receipts keep their original edition and ownership. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Earlier receipts keep their original edition and ownership." |
| 117 | Setup copies static capability without starting reader, building frontend assets or provisioning product environment. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Setup copies static capability without starting reader, building frontend assets or provisioning product environment." |
| 118 | Reader uses Python 3.12 and packaged local frontend. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Reader uses Python 3.12 and packaged local frontend." |
| 119 | Explicit `explore --open` starts one loopback service for selected project root; Overview, Terms, Processes and Map read canonical knowledge and permitted sources. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Explicit `explore --open` starts one loopback service for selected project root; Overview, Terms, Processes and Map read canonical knowledge and permitted sources." |
| 120 | No browser route grants authoring or execution authority; core reads require no optional advanced profile. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "No browser route grants authoring or execution authority; core reads require no optional advanced profile." |
| 121 | Old browser workbench is retired. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Old browser workbench is retired." |
| 122 | `ontology.yaml` owns destination's identity and permitted knowledge. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "`ontology.yaml` owns destination's identity and permitted knowledge." |
| 123 | Optional `ontology-explorer.yaml` controls presentation and must match that identity. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Optional `ontology-explorer.yaml` controls presentation and must match that identity." |
| 124 | Template's `project_id: null` is intentionally neutral and reports `configuration_needed` if launched directly. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Template's `project_id: null` is intentionally neutral and reports `configuration_needed` if launched directly." |
| 125 | Destination uses documented absent-file defaults or explicitly specializes its presentation configuration. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Destination uses documented absent-file defaults or explicitly specializes its presentation configuration." |
| 126 | Existing product packages require scoped adoption; Template synchronization does not update them. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Existing product packages require scoped adoption; Template synchronization does not update them." |
| 127 | Active reading session has no automatic time limit. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Active reading session has no automatic time limit." |
| 128 | Close reading session revokes selected session; service stop or package replacement also invalidates it. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Close reading session revokes selected session; service stop or package replacement also invalidates it." |
| 129 | Closing browser tab alone does not revoke server session. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Closing browser tab alone does not revoke server session." |
| 130 | One-use bootstrap retains its 60-second lifetime; pagination cursors remain bounded. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "One-use bootstrap retains its 60-second lifetime; pagination cursors remain bounded." |
| 131 | Loopback, Host/Origin, session/CSRF, source confinement and per-request budgets remain enforced. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Loopback, Host/Origin, session/CSRF, source confinement and per-request budgets remain enforced." |
| 132 | Reload can resume against same live service. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Reload can resume against same live service." |
| 133 | Use [Explorer operations](./.agents/skills/ontology/references/explorer-operations.md) for launch and package adoption, [reader contract](./.agents/skills/ontology/references/explorer-contract.md) for API/resource rules and [BUILD.md](./.agents/skills/ontology/explorer/BUILD.md) for explicit production builds. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Use [Explorer operations](../.agents/skills/ontology/references/explorer-operations.md) for launch and package adoption, [reader contract](../.agents/skills/ontology/references/explorer-contract.md) for API/resource rules and [BUILD.md](../.agents/skills/ontology/explorer/BUILD.md) for explicit production builds." |
| 134 | Static installation and package checks do not establish live browser, accessibility, performance or participant validation. | moved | `docs/sys4ai-runtime.md#project-knowledge-explorer`: "Static installation and package checks do not establish live browser, accessibility, performance or participant validation." |

## Default Task collaboration

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 135 | Complete collaborate package and Task/Agent Task collaboration instructions are neutral starter assets. | moved | `docs/sys4ai-runtime.md#default-task-collaboration`: "Complete collaborate package and Task/Agent Task collaboration instructions are neutral starter assets." |
| 136 | Current initializer create and prepare routes enable collaboration automatically after complete package and exact owner compatibility checks. | moved | `docs/sys4ai-runtime.md#default-task-collaboration`: "Current initializer create and prepare routes enable collaboration automatically after complete package and exact owner compatibility checks." |
| 137 | Selected earlier completed setup receipts gain capability through additive module transaction; their base edition and history remain preserved. | moved | `docs/sys4ai-runtime.md#default-task-collaboration`: "Selected earlier completed setup receipts gain capability through additive module transaction; their base edition and history remain preserved." |
| 138 | Custom, incomplete or unsupported package/guidance/owner combinations block readiness without execution or overwrite. | moved | `docs/sys4ai-runtime.md#default-task-collaboration`: "Custom, incomplete or unsupported package/guidance/owner combinations block readiness without execution or overwrite." |
| 139 | No populated board, Task assignment, policy, grant, learned record, backend or service belongs to this starter. | moved | `docs/sys4ai-runtime.md#default-task-collaboration`: "No populated board, Task assignment, policy, grant, learned record, backend or service belongs to this starter." |
| 140 | Installed collaboration health check verifies recorded package inventory, one complete reviewed owner profile and default instruction markers. | moved | `docs/sys4ai-runtime.md#default-task-collaboration`: "Installed collaboration health check verifies recorded package inventory, one complete reviewed owner profile and default instruction markers." |
| 141 | Static readiness enables habit; actual Task execution still binds manager-produced policy, current native assignments, scoped grants and independence checkpoints. | moved | `docs/sys4ai-runtime.md#default-task-collaboration`: "Static readiness enables habit; actual Task execution still binds manager-produced policy, current native assignments, scoped grants and independence checkpoints." |
| 142 | Posts, notification, reported reading and canonical decisions remain distinct. | moved | `docs/sys4ai-runtime.md#default-task-collaboration`: "Posts, notification, reported reading and canonical decisions remain distinct." |

## Shared Project app

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 143 | Project app uses same reviewed local build as Knowledge Explorer, with independent Home and project context. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Project app uses same reviewed local build as Knowledge Explorer, with independent Home and project context." |
| 144 | Primary identity comes from child's `project.json`; depot alone may use its exact registry self entry. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Primary identity comes from child's `project.json`; depot alone may use its exact registry self entry." |
| 145 | Optional knowledge and memory readers retain their own compatible owner, identity and source limits. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Optional knowledge and memory readers retain their own compatible owner, identity and source limits." |
| 146 | Static availability does not establish running services or agents. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Static availability does not establish running services or agents." |
| 147 | `project-app.json` holds bounded, reviewed Home prose and source hashes. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "`project-app.json` holds bounded, reviewed Home prose and source hashes." |
| 148 | Reader requests never revise those records. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Reader requests never revise those records." |
| 149 | Work, lexical search, source previews, capability notices and help use fixed bounded read integrations. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Work, lexical search, source previews, capability notices and help use fixed bounded read integrations." |
| 150 | Browser actions provide no project-authoring, Task execution, maintenance or publication authority. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Browser actions provide no project-authoring, Task execution, maintenance or publication authority." |
| 151 | Setup adds neutral app content, static setup guidance and `Launch Project.command` with recorded executable mode 0755. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Setup adds neutral app content, static setup guidance and `Launch Project.command` with recorded executable mode 0755." |
| 152 | Earlier receipt editions retain their meanings. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Earlier receipt editions retain their meanings." |
| 153 | Explicit `prepare-existing --adopt-module project-app` adds app through existing module transaction. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Explicit `prepare-existing --adopt-module project-app` adds app through existing module transaction." |
| 154 | Complete unchanged receipt-owned reader packages can be refreshed, while custom prose, configuration and conflicting packages are preserved. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Complete unchanged receipt-owned reader packages can be refreshed, while custom prose, configuration and conflicting packages are preserved." |
| 155 | This route retains beneath-Projects boundary. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "This route retains beneath-Projects boundary." |
| 156 | Depot adoption is separate exact manifest operation. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Depot adoption is separate exact manifest operation." |
| 157 | Installation starts no app, backend or model and installs no dependencies. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "Installation starts no app, backend or model and installs no dependencies." |
| 158 | [Operations](./.agents/skills/ontology/references/project-app-operations.md) and [content/read contract](./.agents/skills/ontology/references/project-app-contract.md) define supported behavior and limits. | moved | `docs/sys4ai-runtime.md#shared-project-app`: "[Operations](../.agents/skills/ontology/references/project-app-operations.md) and [content/read contract](../.agents/skills/ontology/references/project-app-contract.md) define supported behavior and limits." |
