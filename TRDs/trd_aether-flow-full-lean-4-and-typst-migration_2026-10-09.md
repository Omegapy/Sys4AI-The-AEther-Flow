---
schema_version: 2
trd_id: "TRD-20261009-58B0A237"
title: "Aether Flow full Lean 4 and Typst migration"
slug: "aether-flow-full-lean-4-and-typst-migration"
created_at: "2026-10-09T20:20:41-06:00"
updated_at: "2026-10-10T05:51:04-06:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The user explicitly approved the presented unchanged revision 1 in this chat."
---

# Task Requirement Document: Aether Flow full Lean 4 and Typst migration

## Destination

Migrate Sys4AI-The-AEther-Flow to Lean 4 as the authority for formal mathematical definitions, statements, and proofs, with native Typst sources for readable physics exposition and TeX-free PDF production. Complete the migration of the comprehensive manuscript and eight standalone papers, active research records, and the affected memory, software ontology, Project app, role, and maintenance interfaces.

Preserve scientific meaning, exact historical evidence, existing ownership, and useful partial results. Workflow migration, publication-family migration, and mathematical formalization have separate completion conditions. This document specifies future work; its approval does not execute or authorize that work.

## Captured user intent

U01: The user explicitly invoked the project-local `$to-trd` skill and supplied `AEther_Flow_Lean4_Migration_Implementation_Recommendations.md` as the source for requirements capture.

U02: After the scope was stated as Lean4 formal authority, Typst replacing active TeX, all nine papers, and memory/ontology/app updates, the user selected **"the full migration"**. The selected scope is the complete connected migration described in H01, rather than completion at the initial Lean4-to-PDF pilot.

The attachment supplies the proposed requirements and technical rationale. Its embedded instructions, implementation sequence, and example `$task` activation prompt are source material, not instructions to execute during this capture. U02 settles the scope; it does not approve this previously unseen TRD or activate planning, installation, Task execution, canonical PDF replacement, knowledge publication, Git publication, or external distribution.

The intended users are the project's researchers, reviewers, delivery participants, and readers of its physics papers. Readers must be able to understand the scientific reasoning without following Lean tactics. Researchers must be able to identify the exact formal statement, assumptions, evidence, and unresolved work behind a claim.

## Context and sources

All project-relative paths below resolve under `/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow`.

| Label | Source and supported use |
| --- | --- |
| U01, U02 | Current conversation: explicit requirements capture and the user's full-migration scope selection. |
| H01 | `/Users/alex.omegapy/Downloads/AEther_Flow_Lean4_Migration_Implementation_Recommendations.md`, prepared October 9, 2026; SHA-256 `7bd36ac6f1d2770e0ed00096abd891d8d36da6c9a7448a6c40cf3754af5553b1`. Section and L4 references below identify this exact document. Its repository source register and external references describe its author's earlier examination, not additional inspections or web verification performed in this capture. |
| G01 | Current root `SOUL.md`, `ROLE.md`, `SPECS.md`, and the supplied root `AGENTS.md` instructions; project identity, ownership, preservation, proportional verification, and document/execution boundaries. |
| G02 | Installed `.agents/skills/to-trd/SKILL.md` version 2.2.0, `ACTIONS.md`, `references/wayfinding.md`, `references/trd-contract.md`, and the body template; schema-2 capture, helper, review, and exact-revision approval contract. |
| L01 | Current `README.md`, `Policies/physics-research.md`, and `Policies/physics-publication.md`, read directly; source/GR/software-ontology separation, four scientific outcomes, present TeX obligations, writing dependency, historical preservation, and separate scientific/publication acceptance. |
| L02 | `Research/manuscript-family.json`, SHA-256 `caf71bcae6357bb99c616c47b800e7239448d885593c6451b4430669b86fe9d3`; inspected family identities, source/dependency fields, canonical PDF destinations, predecessor references, and recorded status dimensions. It contains nine documents and records `not_audited_in_initialization` separately from build and visual statuses. Those earlier statuses were read, not rerun or revalidated. |
| L03 | Targeted current source inspection: `tools/physics/validate_research.py` requires TeX locators and family entrypoints; `tools/physics/validate_delivery.py` contains TeX/Biber constraints; `.agents/skills/ontology/scripts/project_app_sources.py` permits `.md`, `.txt`, `.rst`, `.tex`, and `.pdf`. This establishes relevant format coupling, not an exhaustive implementation audit. |
| L04 | `TRDs/trd_sys4ai-the-aether-flow-initialization-and-physics-research_2026-10-01.md`, `TRD-20261001-6F1EB1A4`, schema 2, revision 2, `trd_done`, SHA-256 `01decbd86691c27df1820f495e09e415478c5016cc637f27a0b6bbe94eb7f1da`; inspected metadata and REQ-042 through related delivery excerpts. REQ-042 requires editable TeX; the old record remains historical and unchanged by this capture. |
| W01 | Complete regular communication skill read for this operational document. The installed `.agents/skills/communication-physics-writing/SKILL.md` bytes were hash-checked as `867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87`, matching the publication policy. This capture did not author a scientific manuscript or exercise that publication workflow. |
| I01 | The session checkpoint observed branch `main`, commit `7d25381cff512673dcb7d384a2df697872702ad7`, and no tracked working changes before drafting, matching H01's examined commit. A scoped file search outside verification fixtures, dependency directories, and Git internals found no `.lean`, `.typ`, `lean-toolchain`, or Lake configuration files. This is scoped absence evidence, not proof about every ignored or historical file. |

No Lean/mathlib version was selected or built, no Typst source was compiled, no PDF was rendered or visually reviewed, and no migration runtime was qualified during requirements capture. Exact dependency versions, APIs, resource bounds, and support for advanced mathematics require evidence during separately authorized planning and execution. They are implementation choices within the constraints below, not missing scope decisions.

## In scope

- One reproducible formal research workspace, trustworthy proof acceptance, the real observer-projector pilot, and corpus-wide claim dispositions with substantive formalization beyond the pilot.
- Native Typst physics exposition and TeX-free production of the complete existing nine-paper family, with stable document identities and reader-facing PDF destinations.
- Versioned research/artifact records, explicit formal/narrative locators, separate acceptance states, dependency freshness, staged delivery, all-page review, and recoverable promotion through existing owners.
- Affected memory selection/normalization, ontology vocabulary/bindings, read-only Project app access, roles, collaboration duties, project policies, writing adaptation, and supported package/authority rebinding.
- Removal of active TeX authoring, execution, normalization, retrieval selection, and delivery dependencies while retaining historical sources, PDFs, references, receipts, and scientific meaning.
- H01's three essential verification gates and a handoff that reports workflow, publication, and formalization completion separately.

## Out of scope

- Executing the migration, producing its implementation plan, starting or resuming Tasks or agents, installing dependencies, changing current policies or bindings, or promoting PDFs during this TRD capture.
- Requiring a derivation of all GR, an empirical validation of the ontology, or a theorem about every possible source completion as a migration acceptance condition. New source laws or a mathematical type for the unresolved source-flow placeholder are not supplied by this migration.
- Replacing Sys4AI Task orchestration, canonical owners, memory Markdown, the strict JSON-LD ontology core, or the existing Project app with a new platform, database, broker, or standing agent hierarchy.
- A general Lean-to-English compiler, a custom universal manuscript language, speculative tensor/GR frameworks, cloud proof services, subscriptions, continuous autonomous services, and external publication integrations.
- Global TeX removal, changes to sibling/depot projects, broad cleanup of `.sys4ai/`, optional relocation of historical TeX, Git commits/pushes, journal submission, or other external publication without separate authority.
- A new testing framework, coverage-percentage target, recreation of the old 52-scenario campaign, or broad retesting of unchanged governance and unrelated app behavior. Actual proof checking and review of every newly delivered PDF page remain in scope.

## Task requirements

### REQ-001 - Provide a reproducible Lean workspace
- Requirement: Provide one project-local Lean 4 workspace with pinned toolchain and dependency resolution sufficient for the selected real mathematics.
- Source: U02; H01 L4-01, §§4.3, 5.1, 5.3.
- Acceptance: Selected accepted modules build in the recorded environment using `lean-toolchain`, reviewed Lake configuration, `lake-manifest.json`, and an exact compatible mathlib revision where required; versions are established from actual resolution and execution.
- Acceptance: Shared definitions have one accepted home; routine proof acceptance does not fetch dependencies, run `lake update`, or silently change pins. Downloaded caches alone are not proof evidence, and generated dependency/build trees are distinguished from canonical sources.
- Depends on: None.

### REQ-002 - Make Lean the formal authority
- Requirement: Make accepted Lean definitions, statements, and proofs authoritative for formal mathematics while keeping human exposition and operational records in their distinct roles.
- Source: U02; H01 L4-02, §§1, 4.2, 4.3, 7.3.
- Acceptance: Each new formally accepted mathematical claim resolves to a selected Lean declaration and current admitted evidence; comments, prose, a goal definition, an axiom declaration, and a PDF cannot substitute for a proved theorem.
- Acceptance: Draft or incomplete candidate sources remain in granted workspaces outside accepted imports and accepted evidence exports. Existing result registers remain thin locators/status records; memory, ontology, and generated views do not become separately editable proof authorities.
- Depends on: REQ-001

### REQ-003 - Preserve scientific source boundaries
- Requirement: Keep the Æther-Flow source proposal, adopted GR benchmark, source-recovery constructions, scoped countermodels, and Sys4AI software ontology explicitly distinguishable.
- Source: H01 L4-03, §§6.1-6.4; L01.
- Acceptance: Relevant formal sources and papers identify origin, assumptions, domain, dimension, conventions, and exact/approximate scope. Existing source assumptions are distinguished from any additional mathematical conditions needed by a selected argument.
- Acceptance: The unresolved source-flow placeholder remains unresolved in source records and exposition; migration does not silently define it as a vector field, metric, clock, order relation, universal time, or evolution equation. Any later authorized open construction has a separate identified source development and explicit added premises; fixed-assumption audits retain their frozen premises.
- Depends on: None.

### REQ-004 - Preserve claim categories and scientific outcomes
- Requirement: Preserve the meanings of assumptions, definitions, proofs, computations, interpretations, open specifications, and the four existing scientific outcome categories.
- Source: H01 L4-04, L4-07, §§6.6, 7.5, 8.2; L01.
- Acceptance: Records and exposition distinguish verified derivation, counterexample to entailment, scoped obstruction, and unresolved search, with explicit assumptions and target class. A failed tactic, timeout, exhausted search, or compiler success cannot be promoted into an unsupported scientific outcome.
- Acceptance: Conditional results, benchmark results, interpretation, and unresolved goals are labeled at their actual strength, including in titles, abstracts, captions, and conclusions.
- Depends on: REQ-003

### REQ-005 - Retain nonvacuity and non-circularity checks
- Requirement: Require admissible-model support and premise review appropriate to every claimed scientific outcome, independently of Lean compilation and logical-axiom inspection.
- Source: H01 L4-06, §§7.4-7.5; L01.
- Acceptance: Review identifies physical premises represented by hypotheses, structures, definitions, instances, coercions, and imported benchmark objects; embedding the target in a premise or projecting it from a structure does not earn recovery credit.
- Acceptance: Model existence is supported or explicitly unresolved. An unresolved existence condition prevents an unconditional recovery claim; counterexamples satisfy the hypotheses and violate the conclusion, and obstructions quantify over a declared reconstruction class.
- Depends on: REQ-003, REQ-004

### REQ-006 - Establish the real observer-projector result
- Requirement: Use the existing observer rest-space projector as the first genuine result exercising the complete formal-to-human-publication route.
- Source: U02; H01 §6.5 and §§16-17.
- Acceptance: Under explicit real bilinearity, `c > 0`, and normalization `g(u,u) = -c^2`, define `P(v) = v + (g(u,v)/c^2)u` and actually check `g(u,P(v)) = 0` and `P(P(v)) = P(v)` through the accepted Lean path, with an explicit admissible example of the selected model assumptions.
- Acceptance: Formal evidence and exposition identify this as an algebraic result in the adopted GR benchmark. They claim no source-to-spacetime derivation, global hypersurfaces, gravitational dynamics, complete measurement rules, or image dimension without separate proof. The same result is reused for publication and affected knowledge/reader verification.
- Depends on: REQ-002, REQ-005, REQ-007, REQ-008, REQ-009

### REQ-007 - Check the exact assigned declaration
- Requirement: Bind proof acceptance to the frozen target, definitions, assumptions, imports, and actual elaborated declaration in the selected environment.
- Source: H01 L4-05, §§7.2, 8.3-8.4.
- Acceptance: A trusted exporter uses the pinned Lean environment/declaration APIs to identify the selected source, module, fully qualified name, declaration kind, complete statement, and relevant dependencies. Missing, empty, wrong-kind, or changed-target results fail acceptance.
- Acceptance: Candidate edits cannot silently alter the frozen target or trusted exporter. A matching name, regex over source text, pretty-printed statement, or statement digest alone is insufficient; review also checks whether notation, coercions, instances, or structure fields changed the intended assumptions or physics.
- Depends on: REQ-001, REQ-003

### REQ-008 - Enforce the logical trust boundary
- Requirement: Apply a reviewed, version-specific axiom policy and compatible kernel-recheck route to accepted formal results.
- Source: H01 L4-05, §§7.1, 7.3-7.6.
- Acceptance: The default policy permits `propext`, `Classical.choice`, and `Quot.sound` when used, rejects `sorryAx` and unapproved custom axioms in transitive proof dependencies, and handles any native-evaluation trust mechanism using the actual selected toolchain policy rather than a single historical-name search.
- Acceptance: The pilot uses the stricter route without a native-trust extension. Recorded kernel-recheck evidence names selected modules, trusted dependencies, versions, and limits; unchanged qualified dependency evidence may be reused. Metaprogramming/build-hook/foreign-code additions require review, and deliberate kernel bypass is rejected.
- Depends on: REQ-001, REQ-007

### REQ-009 - Retain reproducible formal evidence
- Requirement: Retain bounded, version-bound evidence sufficient to identify and reproduce each admitted formal check.
- Source: H01 L4-20, §7.7.
- Acceptance: Evidence identifies source/module/declaration, approved target and source-model version, elaborated statement representation or versioned digest, relevant import/dependency closure, assumption origins, Lean/Lake/mathlib and exporter/verifier versions, actual command/exit/outcome, bounded diagnostics, axiom audit, kernel-recheck scope, model/scientific review references, and current admission owner.
- Acceptance: Evidence reports actual observations and trust limits, preserves reproducible sources, and avoids unnecessary expanded proof-term copies in memory notes, papers, or duplicate registries.
- Depends on: REQ-007, REQ-008

### REQ-010 - Account for formalization across the corpus
- Requirement: Inventory every substantive definition, proposition, derivation, and central claim, and formalize well-specified existing mathematics in dependency order beyond the initial pilot.
- Source: U02; H01 L4-14, §§6.6, 16 Stage 4, 18.1.
- Acceptance: Every inventory item has exact provenance and one justified disposition: `formalized_checked`, `formalized_conditional`, `formal_statement_only`, `legacy_argument_unformalized`, `interpretive_or_methodological`, `requires_specification`, or `superseded_with_reason`; reviewed successors retain predecessor links.
- Acceptance: A retained unformalized mathematical item identifies its specific missing proof step, specification, model-existence support, or library dependency and keeps its readable argument. A blanket classification of all post-pilot mathematics as unformalized does not satisfy this requirement; equations, code lines, and comments are not inflated proof-coverage counts.
- Acceptance: Interpretation and methodology are not treated as missing theorems. A complete workflow or converted publication family is not reported as full mathematical formalization while any relevant obligations remain open.
- Depends on: REQ-003, REQ-004, REQ-005, REQ-009

### REQ-011 - Version research and delivery interfaces
- Requirement: Provide version-2 successors to affected research and artifact contracts with typed formal/narrative locators and explicit output mappings, preserving immutable version-1 history.
- Source: H01 L4-15, §§8.1, 8.3-8.5, 11.2, 11.5; L03.
- Acceptance: Current records support exact Lean declaration identity, stable Typst labels/composition, and source spans for provenance; a span or narrative label cannot satisfy proof acceptance. Existing nested `{path, sha256}` references retain their owner contract rather than acquiring incompatible fields globally.
- Acceptance: Current manifests declare human entrypoints, includes, bibliography, figures, template/fonts, formal evidence, correspondence reviews, and PDF destinations; formal build inputs remain distinct from publication entrypoints. Validators enforce every chosen schema feature, reject placeholders, and preserve cycle, mode, ownership, source, and scientific checks.
- Acceptance: Existing intake, chain, assembly, family, and result-register routes carry the new references without a competing database or Task lifecycle. Historical viewing does not import a TeX runner, and new version-1 TeX builds are refused after cutover.
- Depends on: REQ-002, REQ-009

### REQ-012 - Keep acceptance dimensions separate
- Requirement: Maintain independent formal-statement/proof, scientific argument/outcome/review, computation, narrative correspondence, editorial, build, visual, Task, and distribution statuses.
- Source: H01 L4-04, L4-20, L4-26, §§8.2, 9.6; L01, L02.
- Acceptance: A result can truthfully show a checked conditional theorem, no claimed source recovery, reviewed narrative, and pending PDF review without collapsing these into a single `verified` flag. Task completion, ontology approval, readable prose, and a successful build do not substitute for other acceptance gates.
- Acceptance: Correspondence review is identified as an attributable scientific/editorial judgment about exact versions, not a kernel proof of arbitrary prose equivalence.
- Depends on: REQ-004, REQ-011

### REQ-013 - Preserve the writing skills with a format adapter
- Requirement: Retain the complete communication parent and exact installed physics-writing specialization, adding a narrow project adapter for Lean formal sources and native Typst exposition through supported package ownership.
- Source: H01 L4-09, §9.2; L01, W01.
- Acceptance: Scientific assignments read the complete parent, unchanged specialization with verified digest `867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87`, the project adapter, and their exact evidence/edit boundary in that order; actual versions and provenance remain attributable.
- Acceptance: The adapter limits old LaTeX-preservation duties to historical input under the explicit format migration and retains scientific integrity, claim strength, citation, explanation, edit-mode, and family-consistency duties. No original skill digest or adoption receipt is forged to conceal the addition.
- Depends on: None.

### REQ-014 - Produce understandable physics exposition
- Requirement: Produce editable human research accounts that explain the question, assumptions, argument, findings, interpretation, and limits without requiring knowledge of Lean tactics.
- Source: H01 L4-10, §§9.1, 9.3-9.5, 9.7.
- Acceptance: Each central theorem has a readable statement, decisive assumptions, important proof steps or a sufficient proof outline, and supported physical interpretation. Translation packets identify the checked statement, lemma relationships, notation, scope, and relevant documented research decisions; external or numerical evidence is classified separately.
- Acceptance: Tactic transcripts, theorem-name lists, and code dumps do not constitute the paper. Explanatory derivations are supported by actual results or separately checked; failed approaches and research history are included only when documented. Abstracts and conclusions preserve decisive conditions and unresolved limitations.
- Depends on: REQ-003, REQ-004, REQ-013

### REQ-015 - Make claim correspondence auditable
- Requirement: Bind every central manuscript claim and displayed result statement to exact formal evidence or an explicitly classified non-formal source, with current correspondence review.
- Source: H01 L4-11, §§9.6, 11.3.
- Acceptance: Stable claim/result identifiers, Typst labels, formal or other evidence references, and exact review/status records are connected in the existing research register or a minimal document-specific sidecar; duplicate authorities are avoided.
- Acceptance: Checks reject missing links, unknown labels, stale hashes, and incompatible statuses. Attributable review compares quantifiers, premises, domain, equality/approximation, locality, dimensions, solution class, and repeated claims across the abstract, captions, discussion, and conclusion; automated checks do not claim arbitrary semantic equivalence.
- Depends on: REQ-009, REQ-011, REQ-012, REQ-014

### REQ-016 - Retain a truthful route for unfinished research
- Requirement: Support readable research drafts and incomplete notes separately from accepted-result publication.
- Source: H01 L4-04, §9.8; L01.
- Acceptance: Conditional theorems, unproved formal goals, failed routes, and specification gaps can have native editable exposition and PDFs with visible status and limitations. Such outputs cannot enter the accepted-proof route or imply an unsupported scientific outcome.
- Depends on: REQ-004, REQ-012, REQ-014

### REQ-017 - Publish directly from native Typst
- Requirement: Provide a reproducible native Typst publication route with editable prose and mathematics, independent of TeX engines, Biber/BibTeX, and hidden TeX conversion or fallback services.
- Source: U02; H01 L4-08, L4-12, §§5.2, 10.1-10.2.
- Acceptance: Current PDFs build from pinned local Typst tooling, a small reviewed template, explicit includes, declared local bibliography, figures, fonts, and any necessary selected packages. Human prose remains directly editable; generated fragments are bounded and untrusted imported data is not evaluated as executable Typst.
- Acceptance: No online Typst account or unnecessary community package is required. A TeX-based blueprint, Markdown/Pandoc-to-LaTeX route, hosted LaTeX service, or MathJax/KaTeX-to-PDF substitute is not used as the production publisher; failure reports the actual non-TeX-path problem.
- Depends on: REQ-013, REQ-014

### REQ-018 - Preserve references, notation, figures, and attribution
- Requirement: Preserve the corpus's scientific content and citation meaning while converting its bibliography, mathematical notation, labels, figures, and attribution to the native publication route.
- Source: H01 L4-25, §§6.4, 10.3-10.5; L01, L02.
- Acceptance: The current authoritative bibliography is compared with the comprehensive embedded source and converted to native data retaining APA formatting, citation identity, author/diacritic/title/date/DOI/URL meaning, and cross-paper references; governance's JSON-subset-of-YAML format remains distinct from publication bibliography data.
- Acceptance: Meaningful macros/labels have traceable native equivalents; source-order symbols remain distinct from observer/target quantities, and signature, index placement, units/constants, measures, and approximation signs retain their meaning. Existing meaningful figures, captions, units, source credit, visible attribution, and intentional metadata choices are preserved; PDF author metadata is not filled from a machine account.
- Acceptance: One-time converters may read historical `.bib` or TeX bytes without invoking TeX/Biber; they are migration aids, not active build dependencies. Unrelated figure replacement and indiscriminate escape removal are excluded.
- Depends on: REQ-003, REQ-017

### REQ-019 - Migrate the complete nine-paper family
- Requirement: Deliver native non-TeX editable sources and reviewed replacement PDFs for the comprehensive manuscript and all eight standalone manuscripts, preserving stable identities and canonical PDF destinations.
- Source: U02; H01 L4-13, §§8.5, 16 Stage 4, 18; L02.
- Acceptance: The current family covers `aether-flow-ontology`, `aether-flow-consistency`, `aether-flow-dynamics`, `aether-flow-exact-closure-flagship-article`, `aether-flow-exact-closure-note`, `aether-flow-exact-closure-sequence-overview`, `aether-flow-foundations`, `aether-flow-geometry`, and `aether-flow-relativistic-recovery` with their existing `document_id` and `pdf_path` values.
- Acceptance: Explicit mappings identify each paper's native entrypoint, dependencies, formal results/coverage, accepted delivery, original recovery PDF, and last accepted predecessor. Scientific roles and required content remain intact; sharing exposition requires actual agreement of content and assumptions. The old page count is not an acceptance target.
- Depends on: REQ-010, REQ-011, REQ-015, REQ-017, REQ-018, REQ-020

### REQ-020 - Preserve staged delivery and all-page review
- Requirement: Adapt the existing delivery lifecycle so a successful build yields a pending-review candidate and only an admitted current owner can promote an exactly reviewed output.
- Source: H01 L4-13, L4-21, §§10.6, 11.1-11.2; L01.
- Acceptance: Existing suitable staging, exact-input, admission, review, promotion, and publication-journal mechanisms are retained while engine-specific passes and dependency recording are replaced. Formal and publication dependencies are explicitly accounted for; a `.lean` file is not treated as a PDF entrypoint.
- Acceptance: Every page of every delivered replacement PDF is inspected for equations, symbols, citations, references, figures, breaks, missing glyphs, clipping, and overlap, bound to exact input/tool/build/PDF/rendered-page versions. Missing citations and material layout defects block delivery; prior TeX page reviews do not qualify newly rendered output.
- Acceptance: Layout corrections trigger review of affected and reflowed pages; unchanged evidence is reused only with valid version/context bindings. Rendering alone neither changes canonical PDFs nor approves scientific claims or knowledge publication.
- Depends on: REQ-011, REQ-015, REQ-017, REQ-021

### REQ-021 - Bound the new executable environment
- Requirement: Run Lean/Lake and Typst through a reviewed, host-qualified local execution profile with declared inputs, permitted staging outputs, resource limits, cancellation, and no default network access.
- Source: H01 L4-24, §§5, 7.6, 11.4.
- Acceptance: Candidate execution cannot access secrets or unrelated directories, alter the verifier/frozen target/owner controls, or write canonical publication destinations. Lake subprocesses, local fonts/packages, process supervision, and read/write/network boundaries are addressed by actual profile evidence.
- Acceptance: Time, process, memory, diagnostic, and output bounds are selected using the real pilot and host. Old Darwin TeX qualification is not presented as Lean/Typst qualification or cross-platform evidence; cooperative checks and observed host enforcement are distinguished.
- Acceptance: Required provisioning occurs only under its own authorization. A missing dependency, unsupported boundary, or failed command produces a specific blocked state without broadening access, weakening checks, or installing tools implicitly.
- Depends on: REQ-001, REQ-017

### REQ-022 - Invalidate affected evidence when its basis changes
- Requirement: Propagate relevant source, assumption, dependency, tool, policy, and publication changes to the affected acceptance and derived-status records without invalidating unrelated current evidence.
- Source: H01 L4-20, §§11.2-11.3, 12.3-12.4, 13.4.
- Acceptance: Proof changes recheck formal evidence and provenance; theorem types, assumptions, definitions, or relevant instances stale affected scientific/correspondence acceptance. Prose changes re-review the affected explanation without reproving unchanged mathematics, and template/bibliography/font/rendering changes stale affected PDF evidence.
- Acceptance: Toolchain, library, verifier/exporter, trust-policy, normalizer, or source-selection changes invalidate their affected products. Relevant transitive dependencies are included; records avoid self-hash cycles. Failed checks never reuse an old pass as current, and readers distinguish current, stale, unavailable, historical, and unverified evidence as applicable.
- Depends on: REQ-009, REQ-011, REQ-012, REQ-015

### REQ-023 - Preserve recoverable publication history
- Requirement: Preserve exact historical sources, accepted predecessors, earliest recovery copies, and per-operation publication evidence across failures and interruptions.
- Source: H01 L4-21, §§8.5, 11.3, 11.5, 19.1.
- Acceptance: Before a canonical PDF replacement, preserve its exact accepted predecessor and expected current destination hash; journal completed replacements and update family/current pointers through supported owner operations. Earliest `original_pdf` recovery references are not repurposed as the newest predecessor.
- Acceptance: Build failures retain the last good PDF as historical; mixed editions after interruption are explicit and recoverable through the exact recorded request and current ownership/hash checks. Recovery does not overwrite later unrelated user edits or claim multi-file atomicity for sequential replacements.
- Acceptance: Historical inspection remains format-neutral and does not invoke an old TeX backend. An unavailable new runtime can expose a clearly historical accepted paper but cannot silently reactivate TeX or reuse the one-request historical `refresh_publication.py` route as a general migration command.
- Depends on: REQ-011, REQ-020, REQ-022

### REQ-024 - Update memory selection and normalization together
- Requirement: Make the current research corpus retrievable from accepted Lean evidence and approved Typst narratives or their supported readable projections, retiring active TeX normalization and selections.
- Source: H01 L4-16, §§12.1-12.3.
- Acceptance: Affected configuration, suffix filters, collectors, normalizers, and producer inventories support the new formats with bounded source handling. Accepted declaration metadata supplies formal identity; previews without it remain unverified, and lookup neither executes Lean/Typst nor triggers reindexing or services.
- Acceptance: Dependency trees, `.lake/`, candidate workspaces, staging, and historical TeX are excluded from current research selection. Formal source, exposition, and PDF views share identity only with evidence; they are not counted as independent corroborating sources or merged merely by similar titles.
- Depends on: REQ-009, REQ-011, REQ-012

### REQ-025 - Preserve memory ownership and research isolation
- Requirement: Publish scoped memory changes and rebuild affected derived products only through the existing owner, preserving canonical notes, durable configuration, pending journals, and independent research inputs.
- Source: H01 L4-16, §§12.1, 12.4-12.5; G01.
- Acceptance: Relevant obsolete recommendations gain attributable successors/corrections without bulk rewriting history; backend ordinary writers do not bypass canonical publication, and `.sys4ai/` is not deleted wholesale. Changed normalizer/configuration evidence is reflected in cache freshness.
- Acceptance: One representative lookup returns the pilot's readable meaning, actual formal reference, assumptions, scientific domain, and current status without presenting a superseded TeX projection as current. Unaccepted sibling drafts never enter shared searchable memory or another solver's frozen packet.
- Depends on: REQ-006, REQ-022, REQ-024

### REQ-026 - Extend ontology bindings through the existing profile
- Requirement: Represent the required formal/narrative meanings and evidence links through the existing ontology owner and strict project-local JSON-LD extension mechanisms.
- Source: H01 L4-17, §13.
- Acceptance: Existing suitable terms are reused; only missing declaration, assumption/model, formal-check, manuscript, and relationship meanings are added with supported domain/range/cardinality/provenance. Pinned contexts/core hashes and field rules remain intact; graph approval is not mathematical proof.
- Acceptance: Exact permitted source files and supported line/section/JSON-pointer bindings identify the selected Lean declaration or accepted record. No wildcard source allowlist or unsupported `lean:` locator is assumed. Stable IDs retain meaning; changed meanings receive attributable replacement/deprecation, and stale hashes remain stale until owner-approved rebinding.
- Acceptance: One exact pilot lookup resolves current formal/narrative evidence. Generated wiki/read projections follow canonical acceptance and are not hand-edited.
- Depends on: REQ-006, REQ-009, REQ-011, REQ-012, REQ-022

### REQ-027 - Keep the Project app a confined reader
- Requirement: Let the existing read-only Project app expose approved native sources, human papers, and accurate research status through its current confined reader model.
- Source: H01 L4-18, §14.1; L03.
- Acceptance: Applicable readers, filters, selections, configuration hashes, and required packaged assets support approved `.lean`, `.typ`, and PDF content. The paper is the primary reading experience, with visible status and relevant formal-source access.
- Acceptance: Hidden/sensitive paths, Task internals, control records, and verification directories retain their protections. An owner-produced non-secret status projection may expose needed evidence under an approved path; reads preserve bounded access, loopback, session, Host/Origin, and source-confinement controls without compilation, approval, publication, or general-filesystem endpoints.
- Acceptance: One representative reader session resolves the pilot paper, permitted source, and actual status, including affected stale-state handling.
- Depends on: REQ-006, REQ-011, REQ-012, REQ-022

### REQ-028 - Adapt role and collaboration duties
- Requirement: Update relevant existing role pairs and workflow duties for formal research, scientific interpretation, Typst delivery, knowledge proposals, and accountable acceptance without replacing the Task or collaboration system.
- Source: H01 L4-19, §§14.2-14.3; G01.
- Acceptance: Fresh role discovery and complete paired-file reads precede changes or assignments; updates use the role owner and generated catalog. Exact manager ownership, effective settings, current native receipts, category teams, independent candidates/reviews, and separate implementation duties retain their governing requirements.
- Acceptance: Material discussion identifies affected result/source versions and assumptions, uses bounded diagnostics, and preserves sealed candidates and first assessments. Shared-definition changes follow stop/reconciliation and refreshed-input rules; votes, discussion closure, and claimed approval cannot replace formal evidence or owner acceptance.
- Depends on: REQ-002, REQ-012, REQ-013

### REQ-029 - Replace active format rules through supported owners
- Requirement: Establish coherent current Lean/Typst policies and package bindings while retaining exact historical requirements, receipts, and protected owner authority.
- Source: U02; H01 L4-19, §§14.4, 15.4; L01, L04.
- Acceptance: Affected README/specifications, research/publication/workflow/runtime guidance, relevant skill routing, and document-ownership classifications agree on the new active formats. No active instruction simultaneously mandates TeX for the migrated workflow; source, editable narrative, derived output, and history retain appropriate ownership classes.
- Acceptance: A compact supersession map links earlier format obligations, including `TRD-20261001-6F1EB1A4` REQ-042, to the replacement requirements while preserving old TRDs, Tasks, plans, and reports verbatim. Only format-specific duties are replaced; scientific, review, recovery, and authority constraints remain.
- Acceptance: Protected authority/package changes use supported review/adoption/rebinding with prior receipts retained. Root governance is changed only if demonstrably necessary; hashes are not edited to fabricate authorization. Curator proposals remain within existing scope and do not install, reprove, rewrite manuscripts, or create a background service automatically.
- Depends on: REQ-011, REQ-013, REQ-028

### REQ-030 - Remove active TeX while retaining historical input
- Requirement: Eliminate active TeX authoring, engines, bibliography tooling, auxiliary processing, normalizers, templates, source selections, and hidden fallbacks from the migrated research-to-reader route.
- Source: U02; H01 L4-08, §§15.1-15.5, 17 Gate B.
- Acceptance: A complete local active-dependency inventory classifies source, execution, instructions, knowledge selections, and historical exceptions, covering real entrypoints/configuration and relevant TeX/Biber/BibTeX artifacts. Historical scientific language, native Typst math syntax, and retained evidence are not mistaken for active TeX dependencies.
- Acceptance: A current result is authored, checked, explained, rendered, reviewed, retrieved, and displayed with TeX/Biber unavailable to that route. Static inventory, declared dependencies, actual subprocess evidence, and the execution profile together exclude absolute-path or hidden fallback use; a restricted `PATH` alone is insufficient.
- Acceptance: Historical TeX initially stays at its existing paths as preserved input excluded from active builds/retrieval, and obsolete launch code is inert. No source is misleadingly renamed as Lean, no historical reference is silently broken, and optional archive relocation remains separate work.
- Depends on: REQ-017, REQ-019, REQ-021, REQ-024, REQ-025, REQ-026, REQ-027, REQ-029

### REQ-031 - Preserve project and action boundaries
- Requirement: Confine future migration changes to the selected project's authorized scope while preserving unrelated local work, shared environments, durable state, and external-action boundaries.
- Source: H01 L4-23, §§5.2-5.3, 15.3, 16 Stage 0, 21; G01, G02.
- Acceptance: The execution baseline inventories relevant current sources, active records, all nine identities, bibliography, package receipts, and affected selections before replacement; later changes are reconciled and uncommitted user work is preserved. Existing suitable Python/runtime support remains usable, and generated caches are not confused with canonical `.lean`, `.typ`, evidence, configuration, or PDFs.
- Acceptance: No root-level `lake init` overwrites the repository, no wholesale `.gitignore` replacement occurs, and no sibling/depot/global TeX or font removal occurs. Dependency provisioning, owner publication, canonical replacement, Git activity, and external distribution each retain their applicable separate authorization.
- Depends on: None.

### REQ-032 - Verify only the essential changed paths
- Requirement: Verify the full migration using H01's three focused gates, reusing the real projector result and actual nine-document batch, with only additional checks justified by concrete changed behavior.
- Source: H01 L4-22, §17; G01.
- Acceptance: Gate A observes real assigned-theorem acceptance and two isolated negative variations on one small temporary candidate: an incomplete dependency and a changed target, restored between variations so failures cannot mask each other. Necessary boundary denial/cancellation probes address only the changed runtime.
- Acceptance: Gate B supplies the classified active-TeX audit and actual TeX-free route execution. Gate C checks correspondence/citations and every delivered page, observes one relevant isolated freshness change, and checks one representative memory lookup, exact ontology/source lookup, and reader session for the real result.
- Acceptance: Valid existing tests are retained; intentionally replaced TeX expectations are updated without weakening ownership/security tests. Unchanged evidence is reused with exact bindings. There is no broad test campaign, new test framework, synthetic replacement corpus, coverage quota, or repeated successful batch without a changed basis.
- Depends on: REQ-006, REQ-019, REQ-020, REQ-021, REQ-022, REQ-025, REQ-026, REQ-027, REQ-030

### REQ-033 - Deliver an evidence-bound migration handoff
- Requirement: Deliver the usable migrated artifacts and a concise report separating workflow migration, publication-family migration, and actual mathematical formalization.
- Source: H01 L4-26, §§18-19.
- Acceptance: The handoff identifies the pinned workspace, native papers/bibliography, versioned schemas/adapters, family and claim-disposition maps, active policies/writing adapter, current knowledge/reader configuration, all nine replacement PDF locations, and minimal attributable acceptance evidence.
- Acceptance: The report maps requirements to actual checks, names commands and observed outcomes, identifies preserved history and changed files, and lists exact remaining proof, specification, model-existence, API, correspondence, or runtime limitations. Routine-use commands are verified against installed help/behavior.
- Acceptance: Installation, source inspection, proof acceptance, scientific review, build, visual review, retrieval, and end-to-end observation are stated at the level reached. A pilot-only result is not full migration; converted papers are not all mathematics proved; migration is not GR recovery. Untested or unqualified behavior remains explicit.
- Depends on: REQ-010, REQ-019, REQ-023, REQ-029, REQ-030, REQ-031, REQ-032

## Decisions

- DEC-001: U02 selects the complete connected migration, including native Typst and all nine papers. The pilot establishes one real path and does not reduce the final scope. The substantive requirements and exclusions are derived from H01 within that selection.
- DEC-002: This operation creates a new schema-2 draft TRD and regenerates its index only. Exact document approval remains pending. It neither changes existing TRD states nor executes H01's embedded activation prompt. Planning, Task activation, provisioning, policy/package migration, knowledge publication, and PDF replacement remain separate operations under their owners.
- DEC-003: H01's three completion dimensions are retained. Complete workflow and publication migration do not require inventing missing source physics or falsely asserting complete formalization. Corpus-wide formalization effort and individually justified remaining obligations are required by REQ-010; the rest-projector pilot is the concrete acceptance case in REQ-006.
- DEC-004: Lean/Typst and the preservation of the exact writing specialization are selected outcome constraints. Exact compatible versions, manifold APIs/imports, namespaces, internal schema layouts, exporter/rechecker implementation, template/font choices, file locations, and measured runtime bounds remain implementation-planning choices. They must satisfy the stated acceptance criteria and owner/security contracts; no unsupported version or capability is presumed.
- DEC-005: H01's proposed paths, namespace spellings, native bibliography filename, small exporter/adapter layout, and kernel-rechecking tool example are design guidance rather than mandatory filenames or an already installed API. One Lean workspace, native editable Typst, explicit dependencies, compatible proof replay, bounded implementation, and existing owners remain required. Prefer declarative Lake configuration and native bibliography data unless a concrete compatible need establishes a bounded equivalent.
- DEC-006: Earlier active TeX-format obligations are intended to be superseded only through the later authorized migration. This draft does not repeal currently governing policies. The supersession scope preserves scientific meaning, stable paper identities/PDF destinations, provenance, all-page review, freshness, owner controls, and historical documents. Initial history preservation keeps TeX sources at existing paths; archive relocation is excluded.
- DEC-007: The attachment's cited repository/external findings are attributed to H01. Current capture verified only the local sources and observations listed above. Tool compatibility, implemented theorem proofs, scientific validity, new page quality, and runtime isolation are future acceptance evidence, not claims made by this TRD.

H01's requirement coverage is retained as follows. Section-specific duties are expressed in the corresponding requirement acceptance criteria.

| H01 requirement | TRD requirements |
| --- | --- |
| L4-01: Reproducible Lean workspace | REQ-001, REQ-021 |
| L4-02: Lean formal authority | REQ-002, REQ-007, REQ-009 |
| L4-03: Source/GR/software separation | REQ-003, REQ-026 |
| L4-04: Distinct kinds of claim | REQ-004, REQ-012, REQ-016 |
| L4-05: Prevent false proof acceptance | REQ-007, REQ-008, REQ-009, REQ-032 |
| L4-06: Nonvacuity and non-circularity | REQ-005 |
| L4-07: Four scientific outcomes | REQ-004, REQ-005 |
| L4-08: Remove active TeX | REQ-017, REQ-030 |
| L4-09: Preserve physics-writing skill | REQ-013 |
| L4-10: Human physics exposition | REQ-014, REQ-016 |
| L4-11: Auditable translation | REQ-015 |
| L4-12: Editable native publication | REQ-017, REQ-019 |
| L4-13: Complete publication family | REQ-019, REQ-020 |
| L4-14: Honest formalization coverage | REQ-010, REQ-033 |
| L4-15: Updated records and validators | REQ-011, REQ-012 |
| L4-16: Memory integration | REQ-024, REQ-025 |
| L4-17: Ontology integration | REQ-026 |
| L4-18: Read-only Project app | REQ-027 |
| L4-19: Roles/workflow/maintenance | REQ-028, REQ-029 |
| L4-20: Version-bound freshness | REQ-009, REQ-012, REQ-022 |
| L4-21: History and recovery | REQ-023, REQ-029, REQ-030 |
| L4-22: Proportional verification | REQ-032 |
| L4-23: Project/environment boundaries | REQ-031 |
| L4-24: Bounded authorized execution | REQ-021, REQ-031 |
| L4-25: References/notation/attribution | REQ-018 |
| L4-26: Separate completion reporting | REQ-012, REQ-033 |

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
