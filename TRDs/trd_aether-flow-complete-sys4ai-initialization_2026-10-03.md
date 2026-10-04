---
schema_version: 2
trd_id: "TRD-20261003-1FD50018"
title: "Aether Flow complete Sys4AI initialization"
slug: "aether-flow-complete-sys4ai-initialization"
created_at: "2026-10-03T15:51:38-06:00"
updated_at: "2026-10-03T15:51:38-06:00"
status: "draft"
revision: 1
last_action_id: "TO-TRD-001"
status_reason: "Created as a draft from an explicit user request."
---

# Task Requirement Document: Aether Flow complete Sys4AI initialization

## Destination

Bring Sys4AI-The-AEther-Flow to complete operational initialization on its supported local host. Close the six findings in the October 3, 2026 feature audit, populate the missing project knowledge products, qualify the supported optional memory and ontology capabilities, and provide a reproducible project-local runtime.

Completion means that each selected capability has current installation, enablement, content, runtime and ownership evidence appropriate to its function. This document defines that future outcome; its creation or approval does not execute initialization.

## Captured user intent

- U01: The user requested the to-trd workflow to extract missing features, incomplete setup and readiness gaps from the detailed audit and create requirements for proper project initialization.
- U02: After reviewing the alternatives and requesting a recommendation, the user accepted complete initialization: all six audit findings, all supported optional memory and ontology capabilities, and a reproducible project-local runtime. The accepted recommendation retains minimal focused verification, reuse of valid evidence, preservation of manuscripts and completed work, and exclusion of the retired workbench, unattended background operation, Git publication and deployment.
- U03: The current instruction is to continue creating the requirements document. It is not approval of an unseen TRD revision or activation of implementation.

## Context and sources

The audit establishes a working core installation and a completed earlier minimal plan. Optional features were deliberately unselected under that scope. U02 selects a broader future baseline without retrospectively declaring those exclusions to have been failed implementation.

| Source | Exact locator and relevance |
| --- | --- |
| A01 | [Detailed feature audit](../Verification/sys4ai-feature-audit-2026-10-03/REPORT.md), October 3, 2026; SHA-256 `d0ae392a94196aafa70c2ee9d8b74200dd4b1f12566b63e08151848ec8366c1f`. F-01 through F-06, advanced capabilities, browser behavior, runtime limits, all 18 feature areas and proposed remediation boundaries. |
| A02 | [Execution findings](../Verification/sys4ai-feature-audit-2026-10-03/execution/findings.md), especially collaboration's two integrity mismatches, canonical Task/plan state, preserved native evidence and stale operational guides. |
| G01 | [Project instructions](../AGENTS.md), [SOUL](../SOUL.md) and [Director role](../ROLE.md): project ownership, explicit Task activation, native identity, sole writer and publication boundaries. |
| G02 | [Specifications](../SPECS.md), [README](../README.md), [research policy](../Policies/physics-research.md) and [publication policy](../Policies/physics-publication.md): scientific scope, existing delivery constraints, Python 3.12, essential verification and all-page review for changed PDF delivery. |
| B01 | [Existing managed plan](../Implementation_Plans/Plan_aether-flow-initialization-minimal-testing_2026-10-02_D5C7F0CB/plan.json): `PLAN-20261002-D5C7F0CB`, revision 103, `completed`, SHA-256 `969261225552dae1d137186e5a66d4c9c3125cb7a00eb98c9f4c7eeb9b0a37e9`; current bytes inspected during capture. |
| B02 | [Existing TRD](trd_sys4ai-the-aether-flow-initialization-and-physics-research_2026-10-01.md): `TRD-20261001-6F1EB1A4`, schema 2, revision 2, `trd_done`, 54 requirements; current owner validation passed during capture. A01/A02 identify the completed qualification Task `TASK-20261002-B64A749D`, revision 309. |
| C01 | [Memory backend contract](../.agents/skills/memory/references/basic-memory-pilot.md), [pinned backend profile](../reference-assets/MEMORY-depo/profiles/basic-memory-v0.23.0.json), [memory configuration](../memory.yaml) and [completion checkpoint](../.agents/skills/memory/references/automatic-capture.md): canonical ownership, isolated derived products, compatibility qualification, capture and exact result revalidation. |
| C02 | [Advanced ontology profile](../reference-assets/ONTOLOGY-depo/advanced-profile.md), [runtime limits](../reference-assets/ONTOLOGY-depo/advanced-limits.md), [standards API](../.agents/skills/ontology/references/standards.md), [commands](../.agents/skills/ontology/references/commands.md) and [advanced configuration](../ontology-advanced.yaml): separate profiles, actual operations, host certification and exact current inputs. |
| C03 | [Finite reasoning profile](../reference-assets/ONTOLOGY-depo/reasoning-profile.md): approved premises, finite rules, proof provenance, conflicts, completeness and bounded inference. |
| C04 | [Action guards](../.agents/skills/ontology/references/action-guards.md) and [guarded action coverage](../reference-assets/ONTOLOGY-depo/actions/coverage.md): full installed adapter inventory, mandatory actual-backend coverage, exact setup authority, dispatch and repair. |
| C05 | [Ontology-memory integration](../.agents/skills/ontology/references/memory-integration.md), [ontology commands](../.agents/skills/ontology/references/commands.md), [ontology configuration](../ontology.yaml) and [semantic profile](../.agents/skills/ontology/profiles/semantic-v1.json): explicit product builds, associations, retrieval and freshness. |
| C06 | [Curator session contract](../.agents/skills/curate/references/session-maintenance.md), [session configuration](../curator-session.yaml), [standing configuration](../curator.yaml) and [ownership map](../document-ownership.json): bounded session maintenance, existing owners, pending delivery and protected content. |
| C07 | [To-TRD skill](../.agents/skills/to-trd/SKILL.md) and [document contract](../.agents/skills/to-trd/references/trd-contract.md): document-only authority, managed storage, approval and separate downstream activation. |
| C08 | [Manuscript family inventory](../Research/manuscript-family.json) and A01/A02: canonical comprehensive manuscript, eight standalone manuscripts and existing exact-version delivery evidence. |

Current configuration inspection confirms that the Basic Memory backend and memory semantics are disabled, and standards, inference, ontology semantics and guards are disabled. The host inspected during capture is Darwin arm64, matching the supported platform of the installed optional runtime contracts. Read-only Task startup status reports no nonterminal project Task. Session observation remains pending for an owner and performed no canonical maintenance. These observations do not constitute a new full feature audit or runtime qualification.

The requirements trace the reported gaps as follows:

| Audit item or accepted scope | Requirements |
| --- | --- |
| F-01 collaboration integrity and enablement | REQ-004, REQ-005 |
| F-02 Lessons discovery and extraction limitations | REQ-006, REQ-007 |
| F-03 missing wiki and memory associations | REQ-012, REQ-013 |
| F-04 domain knowledge and Explorer presentation | REQ-008 through REQ-011 |
| F-05 pending Curator maintenance | REQ-025, REQ-026 |
| F-06 stale operational status | REQ-027, REQ-028 |
| Supported optional memory capabilities | REQ-016 through REQ-018 |
| Supported optional ontology capabilities | REQ-019 through REQ-024 |
| Reproducible project-local runtime | REQ-014, REQ-015 |
| Preservation, integrated use and truthful completion | REQ-001 through REQ-003, REQ-028 through REQ-033 |

## In scope

- The existing child project at `/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow`, with its project-owned adaptations and existing Sys4AI owners.
- Repair of both collaboration integrity bindings; Lessons discovery and usable selected-source extraction; populated manuscript/domain/process knowledge; Explorer entry points; ontology compilation, wiki and memory associations.
- Local Basic Memory text, vector and hybrid retrieval; ontology RDF/SPARQL/SHACL standards, finite inference, semantic retrieval and supported action guards; trusted owner operations compatible with those profiles.
- Reproducible project-local Python and separate supported optional environments on the current macOS arm64 host, with declared host prerequisites and exact dependency/model provenance.
- A real bounded session Curator maintenance outcome, accurate mutable status guidance, final source freshness and an integrated reader check.
- Existing contractual runtime certification and compatibility evidence, plus only the focused checks needed to establish these outcomes.

## Out of scope

- Performing these requirements, creating an implementation plan, activating a Task, launching agents, installing dependencies or models, or provisioning a service during this To-TRD operation.
- Reviving the retired browser authoring workbench; an unattended Curator or agent scheduler, persistent background AI, runtime hooks or external notifications.
- Git commits or pushes, deployment, Pages setup, journal submission, external distribution or automatic child-project updating from the depot/Template.
- A new physical theory, source-to-GR derivation, new scientific evaluation campaign, broad manuscript rewrite, or changing scientific claims to obtain operational readiness.
- Reopening the completed initialization Task/plan, rewriting immutable history, copying another project's environment or knowledge, or replacing reviewed local adaptations wholesale.
- Universal platform support, Windows/Linux qualification, or eliminating declared operating-system and external tool prerequisites. Portability here means reproducible child-project operation independent of the depot's installed environment on the supported host.
- A new health-dashboard product, unrelated feature development, speculative tests or reinstatement of the superseded broad testing campaign.

## Task requirements

### REQ-001 - Keep requirements approval separate from execution authority
- Requirement: Preserve the managed TRD, plan, Task, native execution, installation and external-action authority boundaries throughout this initialization follow-up.
- Source: U01, U03; G01; C07.
- Acceptance: This capture creates only the new managed TRD and its generated index, apart from required bounded session observations; its approval records document completion only.
- Acceptance: Any later execution uses separately activated owners and exact operation-specific grants; the earlier approved TRD and completed plan/Task retain their identities and states.
- Depends on: None.

### REQ-002 - Define readiness for every applicable feature area
- Requirement: Maintain a project-specific disposition for all 18 audit areas that separates installation, enablement, populated content, runtime operation and canonical publication.
- Source: U02; A01, Basis and assessment method and All 18 feature areas.
- Acceptance: Every audit area has a stated target, current evidence or limitation, applicable requirement links and an owning component; depot-only responsibilities and excluded services are explicitly distinguished.
- Acceptance: All six findings and every selected optional profile are required for the new target; default aggregate health cannot omit them or equate static setup with runtime success.
- Depends on: None.

### REQ-003 - Preserve the existing project and scientific meaning
- Requirement: Preserve existing scientific sources, canonical work records, knowledge history, licensing, project identity and reviewed local adaptations except for exact authorized changes needed by this scope.
- Source: U02; A01, Installation, provenance, registry and licensing; G01; G02.
- Acceptance: Changes are attributable to these requirements and preserve unrelated pre-existing modifications and untracked work, the three license files, locked core ontology meanings and project identity.
- Acceptance: Knowledge content continues to distinguish the physical source ontology, the adopted GR benchmark and Sys4AI ontology software; no operational feature or inference result is presented as a physical derivation.
- Depends on: None.

### REQ-004 - Restore coherent collaboration installation bindings
- Requirement: Repair the collaboration module inventory and trusted owner-profile declaration as one reviewed compatible installation while retaining the Task-capacity and historical-reader corrections.
- Source: U02; A01 F-01; A02, Collaboration failure and historical use.
- Acceptance: The installed adapter, complete owner profile, all owner-file pins and both integrity layers agree with reviewed current bytes and have attributable maintenance/adoption provenance.
- Acceptance: The installed collaboration health check exits successfully with enabled and ready true; neither suppression of the gate nor blind restoration of old owner files qualifies.
- Acceptance: Current Task/artifact validation and the reviewed capacity behavior remain valid after the repair.
- Depends on: REQ-002, REQ-003

### REQ-005 - Establish current governed collaboration use
- Requirement: Demonstrate that the repaired collaboration capability supports the authorized initialization work under current manager, assignment, policy and namespace bindings.
- Source: U02; A01 F-01; G01; G02, Roles, native execution and collaboration.
- Acceptance: Current work retains the required start/resume, shared-interface, candidate-revision and final-handoff checkpoints when applicable; message posting, notification observation, reading and owner disposition have distinct evidence.
- Acceptance: An actual permitted exchange and current selected snapshot are inspectable without impersonating historical agents, creating an unnecessary scientific pilot or replacing native receipts with file-record counts.
- Acceptance: Required logical teams, independent candidate/review boundaries, exact inherited settings and the sole canonical writer remain intact.
- Depends on: REQ-004

### REQ-006 - Make matching saved lessons discoverable
- Requirement: Ensure that Lessons can discover matching eligible saved notes even when corpus-document matches fill an earlier bounded result page.
- Source: U02; A01 F-02.
- Acceptance: A focused regression with a matching active note beyond fifteen document hits makes that note reachable in Lessons through supported selection or bounded continuation.
- Acceptance: The existing precise-query path still opens the exact current note with its body, lifecycle, applicability and evidence; corpus permissions and result bounds remain enforced.
- Acceptance: The repair reaches the owner-query selection boundary and does not rely solely on filtering or slicing an already truncated client result.
- Depends on: None.

### REQ-007 - Provide usable source extraction in the reader's actual runtime
- Requirement: Make supported selected TeX and PDF corpus extraction usable from the isolated memory reader context, with accurate coverage diagnostics.
- Source: U02; A01 F-02 and Home and browser functionality; G02, Skill and runtime dependencies.
- Acceptance: A permitted representative TeX source and the retained research-audit PDF yield attributable text matches through the actual app owner runtime using declared available extraction dependencies.
- Acceptance: Literal TeX extraction limits, unsupported content, truncation and inaccessible sources remain explicit; successful saved-note discovery is not described as failed solely because another corpus source has a limitation.
- Acceptance: Extraction preserves source bytes and allowlists and makes no claim of mathematical understanding, visual PDF review or app-wide PDF-body indexing.
- Depends on: REQ-014

### REQ-008 - Represent the complete manuscript family
- Requirement: Populate reviewed ontology records for the comprehensive manuscript and all eight standalone manuscripts, with their supported family and dependency relationships.
- Source: U02; A01 F-04; C08.
- Acceptance: All nine manuscript identities, scientific roles, current source locations and TeX/PDF companions are discoverable; supported shared dependencies and overlap links agree with the family inventory.
- Acceptance: Each project assertion has exact permitted source provenance and appropriate status; making a file readable does not count as modeling its meaning.
- Depends on: REQ-003

### REQ-009 - Populate the central physics concepts, assumptions and outcomes
- Requirement: Extend the small physics vocabulary into a source-backed account of the project's central assumptions, research targets, claim limits and outcome categories.
- Source: U02; A01 F-04; G02.
- Acceptance: Coverage includes the stated source manifold and unresolved source-order notion, missing source dynamics/metric/clock rules, the separately adopted GR benchmark, reconstruction targets, fixed-assumption versus open-construction modes, and the four documented outcome categories.
- Acceptance: Relevant manuscript statements and the retained source-boundary result have exact locators, assumption/dependency links and truthful status; unresolved work and scoped negative outcomes retain their limits.
- Acceptance: A representative traversal links a manuscript, an assumption or target, and its supported outcome or gap without repurposing shared Curator/system terms or inventing scientific claims.
- Depends on: REQ-008

### REQ-010 - Describe the project's operating processes
- Requirement: Provide source-backed process descriptions for research intake and review, manuscript delivery, and knowledge/maintenance ownership.
- Source: U02; A01 F-04 and F-05; G01; G02; C06.
- Acceptance: Research descriptions identify question/source/mode boundaries, current Task ownership, review gates and outcome handoff; delivery descriptions identify build, all-page review and promotion boundaries.
- Acceptance: Knowledge and session-maintenance descriptions identify the existing memory, ontology and Curator owners, exact review/publication boundaries and pending-work treatment without enabling a new workflow.
- Depends on: REQ-008, REQ-009

### REQ-011 - Populate Explorer starting points and Processes
- Requirement: Configure the supported Explorer presentation with useful project-specific starting entries and process selections.
- Source: U02; A01 F-04 and Home and browser functionality.
- Acceptance: Overview offers working starting entries for project purpose, manuscript family, source/GR distinction and research use; Processes displays the selected descriptions from REQ-010.
- Acceptance: Terms, entry details, supported relationships and Map navigation reach the selected current records and source locators; configuration matches the child project identity.
- Depends on: REQ-008, REQ-009, REQ-010

### REQ-012 - Deliver a current compiled ontology and generated wiki
- Requirement: Build the compiled ontology and generated wiki through their existing owners from the reviewed current project knowledge.
- Source: U02; A01 F-03 and F-04; C05.
- Acceptance: Health explicitly requiring compile and build-wiki passes against the final selected sources; the generated wiki exists with current input and generation bindings.
- Acceptance: A representative manuscript/concept page and its relationships lead to their current supporting sources; the separate live Explorer is not used as evidence that the wiki exists.
- Depends on: REQ-008, REQ-009, REQ-010

### REQ-013 - Deliver current ontology-to-memory associations
- Requirement: Build the selected memory-association product with exact current note, configuration, reader and ontology provenance.
- Source: U02; A01 F-03; C05.
- Acceptance: Health explicitly requiring link-memory passes, and at least one applicable existing active operational lesson can be followed from a supported ontology association to its current canonical note and evidence.
- Acceptance: Ambiguous and unmatched associations remain labeled; no arbitrary relation, fabricated physics lesson or change to memory-record schema is used to populate the product.
- Acceptance: Changed, added, excluded, stale or superseded records invalidate affected association readiness and are handled through an explicit owner rebuild.
- Depends on: REQ-012, REQ-018

### REQ-014 - Run the child project independently of the depot environment
- Requirement: Provide project-local Python 3.12 runtime environments for the core helpers/readers and the selected optional capabilities on the supported macOS arm64 host.
- Source: U02; A01, Installation, provenance, registry and licensing; G02; C01; C02.
- Acceptance: Core required helpers and the real project launcher run using the child project's selected environment without loading the depot's virtual environment or importing another project's installed packages.
- Acceptance: The separate memory, ontology-standards and ontology-semantic environments satisfy their installed contracts; existing host Python/OS and external document-tool prerequisites are explicitly identified.
- Acceptance: Missing or incompatible runtime prerequisites produce a specific non-ready result; no environment is copied or moved from another project.
- Depends on: REQ-002, REQ-003

### REQ-015 - Make runtime setup reproducible and bounded
- Requirement: Retain a reproducible project-owned setup description for the required environments, dependencies, models and launch paths.
- Source: U02; G02, Python environment and Skill and runtime dependencies; C01; C02.
- Acceptance: Declared dependency locks, interpreter/platform requirements, model revisions/hashes and environment boundaries reproduce the selected runtime from a clean environment on the supported host.
- Acceptance: A bounded repeat setup preserves canonical data and configuration, and records the actual installed versions and necessary external prerequisites; existing suitable tools are reused within their contracts.
- Acceptance: Normal reads install no dependency, download no model and start no unrequested service; authorized setup and recovery remain distinct from ordinary use.
- Depends on: REQ-014

### REQ-016 - Qualify and enable the supported local memory backend
- Requirement: Provision and enable the pinned Basic Memory backend and its local semantic model only after the installed mandatory compatibility requirements pass for this project.
- Source: U02; A01, Advanced capabilities are installed as code, but inactive; C01.
- Acceptance: Exact dependency/model bytes, current project configuration, projection, immutable read-only index and compatibility/certification records agree; persistent backend and semantic settings are enabled.
- Acceptance: All mandatory actual pilot gates pass in the selected root/runtime; enabling flags, deterministic fixtures or a certificate for another root do not substitute for that qualification.
- Acceptance: Canonical notes remain in MEMORY; vendor write/config/cloud interfaces are unavailable through the integration, and query network/filesystem restrictions are reported at their actual enforcement level.
- Depends on: REQ-014, REQ-015

### REQ-017 - Demonstrate useful memory text, vector and hybrid retrieval
- Requirement: Make the enabled memory backend's supported text, vector and hybrid modes usable for permitted project sources while retaining exact and lexical retrieval.
- Source: U02; C01; A01, Memory and learning have real data and retained operation evidence.
- Acceptance: Representative enabled-root queries exercise each supported mode and return currently permitted canonical sources with identity, lifecycle, source hashes and limitations; a conceptual query exercises actual local embeddings.
- Acceptance: Operational backend health and the final enabled-root query pass after any configuration/reindex change.
- Acceptance: Unavailable, stale, uncertified or failed semantic state produces an explicit limitation and usable canonical/exact/lexical behavior; frozen Task queries retain their exact packet boundary.
- Depends on: REQ-016, REQ-018

### REQ-018 - Preserve capture and current memory projections
- Requirement: Keep the existing memory/learning capture workflow and canonical history valid while maintaining current derived retrieval products.
- Source: U02; A01, Memory and learning have real data and retained operation evidence; C01.
- Acceptance: The existing automatic-capture preference and compatible completion route remain intact, with no duplicate saver, synthetic lesson or transcript capture introduced for initialization.
- Acceptance: Permitted corpus changes, producer/configuration changes and lifecycle changes are reflected in an explicitly authorized reindex and current projection/index/certificate bindings.
- Acceptance: Canonical publication, derived reindex and recovery retain separate exact receipts and existing owner grants; durable configuration and pending journals are preserved.
- Depends on: REQ-016

### REQ-019 - Qualify the ontology standards runtime
- Requirement: Enable the installed standards profile with its exact dependency lock and a current certification for the supported host.
- Source: U02; C02.
- Acceptance: Actual selected interpreter, worker and package bytes match certification covering required file/network denial, parser behavior, time/memory/cancellation termination, bounded output, malformed IPC and worker failure.
- Acceptance: Operational standards health passes; unsupported confinement or changed certified inputs remain non-ready until the supported qualification or recertification completes.
- Acceptance: The separate runtime retains the installed finite resource ceilings and source confinement; a healthy core ontology does not substitute for standards-runtime readiness.
- Depends on: REQ-014, REQ-015

### REQ-020 - Make standards queries, validation and interchange operational
- Requirement: Support the installed local RDF dataset, SPARQL, SHACL and RDF interchange operations over the reviewed project ontology.
- Source: U02; C02; C05.
- Acceptance: A representative source-backed SPARQL query and complete SHACL validation run through the actual confined backend, with selected graph scope, current input context and truthful completeness.
- Acceptance: A bounded export retains its provenance manifest, and re-import of a permitted supported selection yields attributed draft proposal data without automatic canonical publication or unreported semantic loss.
- Acceptance: Updates, federation, unselected retrieval and executable extensions remain rejected; violations, unsupported forms, resource limits and processing failures remain distinct from success.
- Depends on: REQ-012, REQ-019

### REQ-021 - Make finite inference operational and attributable
- Requirement: Enable the supported finite reasoning profile over approved current premises with inspectable provenance and explicit logical limits.
- Source: U02; C02; C03; G02.
- Acceptance: Operational inference qualification checks the selected closure with truthful completeness and the required supported-positive comparison against the pinned oracle.
- Acceptance: A bounded goal produces an inspectable proof tied to exact premises, rule IDs and sources; full-closure counts/digests are not described as full proof delivery.
- Acceptance: Unproven, contradicted, inconsistent and incomplete results remain distinguishable; unsupported axioms, stale premises and exceeded limits do not produce trusted complete conclusions.
- Acceptance: Inference changes neither canonical assertions nor action authority and supplies no source-to-GR scientific proof.
- Depends on: REQ-020

### REQ-022 - Make ontology semantic retrieval operational
- Requirement: Enable the supported ontology semantic profile with a current project index and pinned local embedding model.
- Source: U02; A01, Advanced capabilities are installed as code, but inactive; C02; C05.
- Acceptance: The selected independent environment, model revision/hashes, index and approved source definitions are current; operational health exercises actual local embedding/retrieval.
- Acceptance: A conceptual query yields source-backed similarity suggestions while stable IDs and exact vocabulary retain priority and scientific/status distinctions.
- Acceptance: Changed source, configuration, model or index inputs produce a stale/unavailable result pending explicit rebuild; similarity does not approve a proposal or override frozen inputs.
- Depends on: REQ-012, REQ-014, REQ-015

### REQ-023 - Enable compatible action guards with actual dispatch evidence
- Requirement: Enable ontology action guards through the existing reviewed setup route while preserving every underlying owner's authorization and transaction checks.
- Source: U02; C04.
- Acceptance: The complete current installed adapter inventory and all mandatory actual-backend family cases satisfy the exact coverage contract, including positive dispatch, rejection, changed-context and supported recovery evidence.
- Acceptance: Enablement has current native destination-local setup authority, immutable bindings and a completion receipt; synthetic fixture receipts remain labeled and do not supply real-root authority.
- Acceptance: A genuine authorized owner operation from this initialization work retains separate semantic conformance, owner permission, actual result and reopened-effect evidence.
- Acceptance: Missing/stale evidence, unknown actions, backend failure, violations and limits fail closed; repair preserves the selected guard and supported exact recovery rather than bypassing it.
- Acceptance: Reported coverage is restricted to supported public helper routes; direct shell/editor/native-host and third-party writes are not claimed to be intercepted.
- Depends on: REQ-004, REQ-019, REQ-020, REQ-021

### REQ-024 - Preserve trusted knowledge publication under enabled profiles
- Requirement: Keep reviewed ontology content changes operational through the existing proposal, preview, decision, publication and exact recovery interfaces after advanced profiles and guards are enabled.
- Source: U02; C02; C04; C05; G01.
- Acceptance: A required project-content update or its applicable current evidence demonstrates exact source/target validation, attributable review, current owner grant, guarded publication and reopened canonical/receipt state.
- Acceptance: Draft/imported/generated suggestions remain separate from approved content; source changes invalidate affected review and publication eligibility.
- Acceptance: No browser authoring route, direct backend writer, blanket grant or rewritten historical receipt substitutes for the trusted owner workflow.
- Depends on: REQ-023

### REQ-025 - Complete a genuinely needed Curator maintenance operation
- Requirement: Demonstrate one bounded session Curator maintenance outcome through the live admitted owner using a real need within the selected initialization work.
- Source: U02; A01 F-05; C06.
- Acceptance: The selected need, eligible operation, existing owner and exact authority are identified, and the operation produces an attributable completed owner receipt with directly inspected effects.
- Acceptance: The operation preserves scientific/canonical ownership and the configured session budget; observation, queued input, dispatch or a simulated receipt alone does not qualify.
- Acceptance: Missing authority/runtime or a need larger than the bounded session budget leaves the obligation pending for its appropriate authorized execution; no fake Task, reopened completed Task or gratuitous edit is used to manufacture success.
- Depends on: REQ-003, REQ-004

### REQ-026 - Reconcile Curator pending work without background execution
- Requirement: Give observed pending Curator work truthful dispositions and retain the selected session-only maintenance mode.
- Source: U02; A01 F-05; C06.
- Acceptance: Exact deliveries are consumed only after corresponding completed owner outcomes; ineligible, unrelated, duplicate or unresolved items retain attributable dispositions without claiming the entire queue is complete.
- Acceptance: Standing scheduler, autonomous background writes, service/hook installation and external notifications remain off; session observations and operation completion remain distinguishable.
- Acceptance: Original work and pending obligations survive budget exhaustion or unavailable owners.
- Depends on: REQ-025

### REQ-027 - Reconcile mutable operational status with canonical state
- Requirement: Correct mutable closeout and operating guidance so that readers see the actual completed initialization status and supported delivery capability.
- Source: U02; A01 F-06; A02, TRD, plan and closeout consistency.
- Acceptance: Verification/aether-initialization/RESULT.md agrees with the canonical completed plan/Task, and affected build/recovery and research-record guides no longer present completed batches/native work as pending.
- Acceptance: Historical checkpoint statements retained for provenance are explicitly dated or labeled; immutable evidence, canonical history and known earlier verification limits remain intact.
- Acceptance: New optional-feature readiness claims are made only after their own qualification and cannot be backdated into the earlier completed scope.
- Depends on: REQ-003

### REQ-028 - Refresh dependent sources and products after final edits
- Requirement: Reconcile all affected Home, memory, ontology, runtime and generated-product bindings against the final authorized source/configuration state.
- Source: U02; A01 F-06; C01; C02, Commands maintenance guidance; C05.
- Acceptance: Edited source guidance receives the appropriate Home review, ontology source rebinding and memory evidence/lifecycle treatment; old approvals or historical note evidence are not silently rewritten.
- Acceptance: Required compile/wiki/link products, both semantic indexes/projections, affected runtime certifications and guard bindings are current after the last material change, with exact owner receipts or explicit unresolved failures.
- Acceptance: Previously valid unchanged evidence is reused only when all applicable input/output/context bindings still match.
- Depends on: REQ-012, REQ-013, REQ-017, REQ-022, REQ-023, REQ-024, REQ-027

### REQ-029 - Verify the integrated project reader on the local runtime
- Requirement: Verify a focused user journey through the actual project launcher and reader after the selected repairs and content updates.
- Source: U02; A01, Home and browser functionality; G02.
- Acceptance: One integrated session opens the correct child identity and exercises current Home, Work, curated Knowledge/Processes, repaired Lessons and representative unified search/source access.
- Acceptance: The nine manuscript delivery routes retain valid exact-byte access and current source/PDF companions, using current retained checks where their bindings are unchanged; browser PDF rendering is claimed only when actually observed.
- Acceptance: Closing the reading session revokes that session, and stopping the execution-owned service removes its listener/private receipt without affecting unrelated services.
- Depends on: REQ-005, REQ-006, REQ-007, REQ-011, REQ-014, REQ-028

### REQ-030 - Retain scientific delivery integrity and all-page review rules
- Requirement: Preserve the nine manuscript deliveries and retained source-boundary research result at their actual evidence level throughout operational initialization.
- Source: U02; A01, Native execution, roles and research delivery; G02; C08.
- Acceptance: Current family/research validators and exact dependency/source/output bindings remain valid for unchanged deliveries; reused historical visual observations are labeled as such.
- Acceptance: Any necessary delivered PDF change follows the existing staged build, compatible bibliography/toolchain, exact promotion and visual inspection of every delivered page; sampled inspection does not establish full review.
- Acceptance: Earlier disclosed collaboration-checkpoint and auxiliary-history limitations remain visible and are not retroactively repaired by new evidence.
- Depends on: REQ-003

### REQ-031 - Limit verification to necessary evidence
- Requirement: Use the smallest evidence set that establishes the selected requirements while retaining every mandatory installed safety and compatibility gate.
- Source: U02; G02, Delivery and verification boundaries; C01; C02; C04.
- Acceptance: Verification maps each requirement to focused owner checks, actual required operations or still-current retained evidence; Lessons has its specific result-boundary regression and collaboration checks both integrity layers.
- Acceptance: Mandatory memory pilot, standards host certification and guard coverage are completed or shown current; minimal testing does not waive them.
- Acceptance: No superseded broad campaign, redundant scientific pilot, speculative fixture or unrelated suite is added; affected checks repeat only after relevant changes, failures or unresolved concerns.
- Depends on: None.

### REQ-032 - Retain exact setup provenance and recoverable owner operations
- Requirement: Record the actual compatible installation/adoption changes and preserve supported recovery boundaries for the selected initialization work.
- Source: U02; A01, Installation, provenance, registry and licensing; G01; C01; C02; C04.
- Acceptance: Existing base setup receipt/history and project adaptations remain attributable; selected maintenance, package/profile configuration, runtime provisioning and generated-product changes retain exact current pre/post provenance through their owners.
- Acceptance: Interrupted operations distinguish committed canonical state from pending products/indexes/receipts and use exact supported recovery without replaying unrelated Task or publication operations.
- Acceptance: Unknown or conflicting bytes are preserved and reported; recovery does not silently replace the project with Template files or remove the entire .sys4ai state tree.
- Depends on: REQ-003, REQ-004, REQ-015

### REQ-033 - Deliver an evidence-backed complete-initialization assessment
- Requirement: Deliver a final requirement-by-requirement readiness assessment for the selected scope with exact artifacts, owner results and remaining limits.
- Source: U02; A01, Recommended follow-up and Evidence, verification limits and preservation; C02; C07.
- Acceptance: Every requirement and all 18 audit areas have a disposition, with installation, enablement, content, runtime, publication and historical-evidence dimensions kept separate and linked to current evidence.
- Acceptance: Core health explicitly requires compile, build-wiki and link-memory; operational advanced health explicitly requires standards, inference, semantic and guards; enabled memory operational health and the integrated reader journey pass on final inputs.
- Acceptance: Guard-validator health is not substituted for dispatch, inference diagnostics are not substituted for proof delivery, and static installation or prior native IDs are not substituted for live operation.
- Acceptance: Completion is claimed only when every selected required outcome passes. Any unavailable or incomplete selected feature remains an explicit blocker; excluded/depot-only behavior and unobserved platform/browser behavior remain clearly bounded.
- Acceptance: The handoff supplies reproducible local operating/recovery guidance and exact final evidence without changing the earlier completed records or implying Git publication, deployment or a scientific breakthrough.
- Depends on: REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011, REQ-012, REQ-013, REQ-014, REQ-015, REQ-016, REQ-017, REQ-018, REQ-019, REQ-020, REQ-021, REQ-022, REQ-023, REQ-024, REQ-025, REQ-026, REQ-027, REQ-028, REQ-029, REQ-030, REQ-031, REQ-032

## Decisions

- DEC-001, user-selected scope: U02 adopts complete initialization. The six findings, optional Basic Memory/semantic memory, ontology standards/inference/semantics/guards and an independent project-local runtime are required outcomes of the future work.
- DEC-002, supported local platform: Runtime reproducibility targets the current Darwin arm64 host and the installed Python 3.12/macOS profiles. This follows the inspected host and C01/C02 compatibility limits; it adds no unsupported cross-platform qualification promise.
- DEC-003, preserved exclusions: The retired workbench, unattended background operation, external actions, new scientific research and unrelated broad testing remain excluded under U02 and the governing contracts. The depot/Template ownership model remains intact.
- DEC-004, historical scope: This is a new additive requirements baseline. B01/B02 and the completed qualification Task keep their existing states. Optional enablement is newly selected work; current defects and missing products retain their separate audit provenance.
- DEC-005, bounded implementation choices: The exact owner-supported collaboration renewal, saved-note selection/pagination approach, ontology record IDs and presentation arrangement, packaging details and execution order belong to later planning. They must satisfy the stated acceptance, current locked profiles, source boundaries and ownership contracts. Changing a mandatory profile/platform/authority rule or weakening acceptance would require a requirements revision.
- DEC-006, focused qualification: U02's minimum-testing preference permits reuse of exact current evidence. Mandatory runtime compatibility, confinement and complete guard-coverage checks remain necessary because the installed contracts make them prerequisites for enablement.
- DEC-007, knowledge coverage boundary: The content target is the complete existing manuscript family, the central source/benchmark/assumption/outcome distinctions and the documented research/delivery/maintenance processes. It does not require exhaustive formalization of every equation or invention of a new result.
- DEC-008, document completion: All material intake choices are settled for this TRD. Its managed draft remains subject to approval of the exact saved revision; that approval grants no downstream implementation or provisioning authority.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
