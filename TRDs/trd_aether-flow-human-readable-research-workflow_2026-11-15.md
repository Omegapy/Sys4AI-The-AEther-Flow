---
schema_version: 2
trd_id: "TRD-20261115-65C103A9"
title: "Aether Flow human-readable research workflow"
slug: "aether-flow-human-readable-research-workflow"
created_at: "2026-11-15T10:14:26-07:00"
updated_at: "2026-11-15T10:20:13-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The user explicitly approved the presented unchanged revision 1 in this chat and requested trd_done."
---

# Task Requirement Document: Aether Flow human-readable research workflow

## Destination

Establish a fully AI-agent-operated Æther-Flow research and paper-production workflow whose Lean-backed, native Typst publications give professional physics readers the complete scientific explanation and evidence needed to assess the research. Preserve that explanation as the work grows through coherent source modules, ordered PDF parts, exact review bindings, and recoverable delivery.

## Captured user intent

U01: On 15 November 2026, the user supplied S01 and explicitly invoked the project-local to-trd skill. The requested action is local requirements capture. Instructions addressed to an implementing AI inside S01 are source material, not authorization to execute them.

This baseline captures S01's proposed outcome for review: research, formalization, scientific checking, writing, technical and editorial review, revision, PDF generation, all-page inspection, internal acceptance, and delivery are performed by AI agents and their tools. The intended human audience is professional physics researchers, mathematical-physics researchers, journal referees, editors, and other research-publication readers. Human production, test reading, and internal sign-off are not workflow gates.

The work must retain Lean 4 for formal mathematics and native Typst for editable scientific exposition; supply complete meaningful reasoning, definitions, examples, qualifications, and reproducibility evidence; preserve scientific scope; and synchronize shared arguments across the comprehensive work and eight standalone papers. Tool and context limits must lead to supported modular continuation rather than omitted science. A representative pilot and focused failure cases must demonstrate the integrated outcome.

This document captures requirements and acceptance conditions. Its approval concerns this baseline only and does not activate a Task, implementation plan, agent team, migration, build, publication, or external action.

## Context and sources

- U01: The current user request and supplied project instructions in this chat.
- S01: [Æther-Flow: human-readable research papers](/Users/alex.omegapy/Downloads/AEther_Human_Readable_Research_Workflow_Recommendations.md), prepared and revised 15 November 2026; 79,385 bytes; SHA-256 `f9d38e44ef95fa9f2d03c9c2389b62c6d8b5b21a924d5de87cb7f5b20e66c232`. Section numbers and original REQ-01 through REQ-26 identify the source passages below. Its reported audited repository baseline is `95ac42b1ab9a0379d3f4a2d7e4a139e09a0e0450`; that is provenance for the brief, not an assertion that the live checkout still matches it.
- C01: [README.md](../README.md), especially the scientific question, distinct source ontology and adopted GR benchmark, four research outcomes, and manuscript reading guide; [project.json](../project.json) identifies `sys4ai-the-aether-flow`.
- C02: [SPECS.md](../SPECS.md), [physics research policy](../Policies/physics-research.md), and [physics publication policy](../Policies/physics-publication.md), inspected during capture. They establish current role duties, scientific status boundaries, Lean/Typst sources, exact writing dependencies, publication ownership, and visual review obligations.
- C03: [Regular communication skill](../.agents/skills/communication/SKILL.md) and the active specialization pin in C02 and the [Lean/Typst adapter](../.agents/skills/communication-physics-writing/references/lean-typst-publication.md). The on-disk physics-writing specialization has SHA-256 `867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87`, matching the existing pin. This capture inspected the pin and file digest; it did not adopt a successor edition.
- C04: [Manuscript family](../Research/manuscript-family.json), version `native-family-final-g6-2`, SHA-256 `f889af8143febfb4508de9225152c2b9541dba11ca8e6ac45539ecba771eb4c1`; and `FAMILY_OUTPUTS` / `validate_family` in [records_v2.py](../tools/physics/records_v2.py). Inspection confirms nine logical identities and a fixed single canonical PDF destination per identity. The family selects `aether_flow_foundations_final.typ` for Foundations, illustrating why live compositions must govern source selection.
- C05: The reference boundaries in [physics research records](../docs/physics-research-records.md), the publication and recovery boundaries in [physics builds and recovery](../docs/physics-builds-and-recovery.md), and relevant limits in [source_records.py](../tools/physics/source_records.py), [records_v2.py](../tools/physics/records_v2.py), and [native_pdf.py](../tools/physics/native_pdf.py). Inspected boundaries include a 250,000-byte direct Task evidence limit, a default 250,000-byte JSON read limit, 200-reference record bounds, and a qualified 2,048-page bound per inspected PDF. These have different scopes and are not a scientific-content budget.
- C06: [EinsteinEquation.lean](../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/EinsteinEquation.lean), particularly `pointwise_field_equation`. Inspection confirms real scalar arguments, explicit nonzero hypotheses, and an upstream fundamental-lemma boundary. No Lean check was executed during this capture.
- C07: The project-local [to-trd skill](../.agents/skills/to-trd/SKILL.md) and [storage contract](../.agents/skills/to-trd/references/trd-contract.md), governing this document's identity, state, save, and approval.
- S01's external videos and Lean documentation are retained as the brief's reported rationale and references. They were not independently re-audited for this requirements capture. Its historical observations about manuscript passages, projector evidence, and publication transactions are inputs for future live-baseline reconciliation, not newly verified scientific or runtime results.

The read-only Task startup check found no nonterminal Tasks. Local source inspection establishes requirements context, not proof acceptance, current PDF quality, multipart capability, or completed implementation. Existing completed Task records, prior TRDs, historical receipts, and scientific evidence retain their own meanings.

## In scope

- A successor physics-writing contract and compatible active adapter, policy, specification, workflow, template/profile, and affected role references.
- Explanatory companions, argument maps, source-faithful scientific prose, material research decisions, and accessible technical evidence through existing owners.
- AI-agent reconstruction review, separate technical fidelity review, exact-version invalidation, revision, all-page visual observation, and evidence-based internal acceptance.
- The comprehensive manuscript and all eight standalone scientific identities, including shared explanations, reading wrappers, dependencies, notation, and bibliography.
- Coherent Lean and Typst module boundaries where needed, ordered multipart PDF editions, usable local context and navigation, complete content reconciliation, supported large-asset processing, continuation, and recovery.
- Narrow extensions to existing research, Task/reader, schema, build, review, and publication owners where their actual constraints prevent the required outcome.
- The observer rest-space projector as the primary exposition pilot, the Dynamics coefficient passage as a scope and correspondence stress case, and focused regression cases described in REQ-025.

## Out of scope

- Executing the captured work in this document-capture operation; creating or resuming Tasks, launching agents, generating an implementation plan, installing dependencies, altering runtime settings, or performing Git activity.
- Journal submission, external distribution, messages, deployment, or release without separate authorization for the content and destination.
- Changing the physical ontology, importing new physical laws, strengthening hypotheses, claiming source-to-GR recovery, or treating a workflow improvement as a new scientific result.
- Blanket repair of unrelated proofs or formal exports, toolchain upgrades merely for exposition changes, or rechecking unchanged proofs without a changed dependency or trust condition.
- A replacement publishing platform, second canonical claim database, competing execution ledger, new background service, or changes to sibling projects.
- A required human drafter, proof checker, editor, test reader, or internal approver; invented human comprehension, credentials, endorsement, journal acceptance, or general AI capability claims.
- Arbitrary total-content budgets, summary-only substitution for substantive derivations, forced permanent splitting of a small pilot, mandatory combined PDFs, fixed paragraph structures, fixed recap intervals, or a fixed example count.
- A broad new test campaign, redundant successful checks, tests that merely mirror implementation, or thousands of artificial pages generated solely to claim scale coverage.

## Task requirements

### REQ-001 - Define the professional physics readership
- Requirement: Each authoring and review packet shall identify the professional physics-research/publication audience, relevant subfield, assumed mathematical preparation, and specialist context needed to assess the work.
- Source: S01 §1, REQ-01, §§6.3–6.5 and 9.1; C01–C02.
- Acceptance: The packet names researcher/referee/editor readership, records a venue audience when known, and explicitly identifies project-specific concepts and prerequisites; no venue is invented or required merely to finish this baseline.
- Acceptance: Reading paths explain unfamiliar project notation and methods without assuming Lean knowledge or repository history; necessary reasoning is retained at a professional level without imposing a beginner-course requirement.
- Depends on: None.

### REQ-002 - Supply complete explanatory companions
- Requirement: Each central result shall have a substantive native Typst explanatory companion containing the complete meaningful argument needed for professional assessment, with the corresponding PDF material available at the applicable research and delivery checkpoints.
- Source: S01 REQ-02, §5 explanatory companion, §§6.3–6.5; C02.
- Acceptance: The delivered material identifies the question, exact formal and ordinary mathematical statements, objects, domains, assumptions, guiding idea, meaningful derivation, nontrivial dependencies, useful supported example or limit, interpretation, limitations, evidence status, and exact source locations.
- Acceptance: An argument map establishes the premises, immediate goals, justifications, intermediate results, use, and support before polished drafting. Review reconstructs the central argument from the package and declared prerequisites; an outline, summary, theorem list, or drafting conversation is not the only retained explanation.
- Acceptance: Standard imported mathematics may be referenced precisely with its applicability and hypotheses explained; the package need not reprove all background mathematics. Information coverage does not prescribe identical headings for every result.
- Depends on: REQ-001

### REQ-003 - Keep the original research question and contribution explicit
- Requirement: The exposition shall state the original question, its significance, the supported outcome, and how each principal result contributes to that question.
- Source: S01 REQ-03, §§3 and 10.1; C01–C02.
- Acceptance: A reader can locate the question, contribution, and remaining gap without internal logs and can distinguish an answer, necessary supporting step, counterexample, scoped obstruction, related result, and unresolved target.
- Acceptance: The project retains verified derivation, counterexample to entailment, scoped obstruction, and unresolved search as distinct scoped outcomes. Related lemmas, larger output, agent activity, and successful builds do not imply that the target was solved.
- Depends on: None.

### REQ-004 - Preserve scientific categories and evidence status
- Requirement: Scientific prose shall distinguish definitions, assumptions, imported results, derived results, numerical evidence, physical interpretation, and unresolved obligations at the actual strength supported by current evidence.
- Source: S01 REQ-04, §§6.2, 10.1–10.2; C01–C02.
- Acceptance: Statements, titles, abstracts, examples, captions, and local status notes preserve conditions, locality, approximation, and uncertainty, with separate scientific, formal, correspondence, editorial, build, visual, Task, and external-distribution statuses.
- Acceptance: Where admissible model existence matters, the work supplies its actual witness or declares the existence obligation unresolved. Search failure, inconsistent assumptions, and conditional or unaccepted proof candidates do not earn stronger scientific status.
- Depends on: None.

### REQ-005 - Translate the exact Lean statement and trust boundary
- Requirement: Exposition of a Lean result shall follow the actual declaration and relevant definitions, preserving every material parameter, domain, hypothesis, quantifier, dependency assumption, and formal checking boundary.
- Source: S01 REQ-05, §§6.2 and 8; C02 and C06.
- Acceptance: Technical review inspects explicit and implicit parameters, typeclass assumptions, definitions, imported lemmas, exact versus approximate scope, and available checking evidence; it finds no omitted premise or strengthened conclusion.
- Acceptance: Ordinary hypotheses, standard logical axioms, custom physical assumptions, native-evaluation trust, and unfinished proof dependencies retain their distinct meanings. A theorem name or axiom inventory alone does not replace statement and definition inspection.
- Acceptance: Lean 4 and the selected project toolchain/library versions remain the formal basis; this exposition change does not introduce an incidental toolchain upgrade.
- Depends on: REQ-004

### REQ-006 - Explain decisive mathematical transitions
- Requirement: Important equations and proof steps shall explain their purpose, justified transition, and consequence in ordinary mathematical notation and connected prose.
- Source: S01 REQ-06, §§6.3–6.5 and 8; C06.
- Acceptance: Cancellation identifies the nonzero premise, disappearance of a boundary term identifies the support or boundary condition, limits identify applicable assumptions, and imported steps name their result and support; tactic names or unexplained conclusions do not replace decisive reasoning.
- Acceptance: The Dynamics stress case explains the coefficient ratio and nonzero-prefactor cancellation in both directions, identifies scalar slots and the interpretation of the parameter pi, and preserves the upstream integral-to-pointwise, geometric-variation, and source-recovery boundaries.
- Depends on: REQ-005

### REQ-007 - Supply definitions and restore context where needed
- Requirement: Every intended reading path shall introduce necessary terms, symbols, assumptions, and dependencies before use and restore relevant context when a later argument or part boundary needs it.
- Source: S01 REQ-07, §§6.4–6.5 and 7.4; C03.
- Acceptance: Review finds the needed definitions at the point of use or through a precise usable reference, and a returning reader can follow a later dependency without guessing omitted context.
- Acceptance: Purposeful reminders retain stable terminology and scientific meaning; neither fixed recap intervals nor a blanket ban on repetition removes necessary context.
- Depends on: REQ-001

### REQ-008 - Ground examples and physical interpretation
- Requirement: Examples, limiting cases, and physical interpretations shall be supplied where they materially aid understanding and shall stay within their stated assumptions and evidentiary scope.
- Source: S01 REQ-08, §§5, 6.4 and 10.2; C02.
- Acceptance: Each included example is checked against its hypotheses and every physical interpretation has an identified basis; no example implies a stronger theorem or a source derivation absent from the evidence.
- Acceptance: An unavailable example, unresolved limiting check, or missing physical interpretation is reported accurately; no unsupported example or fixed example quota is invented.
- Depends on: REQ-004, REQ-005

### REQ-009 - Explain consequential method choices
- Requirement: The scientific account shall explain why a method, construction, representation, or identity was selected when that choice is needed to understand the research.
- Source: S01 REQ-09, §§3 and 6.1–6.4.
- Acceptance: The reader can identify the obstacle addressed, the selected method's role, the evidence or assumptions supporting its choice, and its consequence for the argument.
- Acceptance: The explanation derives from actual sources and retained decisions rather than a retrospective story about an AI's hidden internal reasoning.
- Depends on: REQ-003

### REQ-010 - Retain material decisions and unsuccessful routes
- Requirement: Existing research-note and evidence routes shall preserve material scientific decisions, alternatives, failed routes, objections, and unresolved obligations with their actual reasons and status.
- Source: S01 REQ-10, §§1 and 6.1; C02.
- Acceptance: Records connect each consequential choice or failed route to its question, assumptions, support, rejection or deferral reason, and scientific effect; previously unresolved objections remain inspectable.
- Acceptance: Scientific notes remain readable and source-linked; routine editor actions and syntactic tactic experiments may remain in reproducibility records. No second execution ledger, hidden-reasoning transcript, or invented chronology is introduced.
- Depends on: REQ-003, REQ-004

### REQ-011 - Keep formal validity and physical recovery distinct
- Requirement: The workflow shall maintain the distinction between formal checking, scientific correspondence, physical validity, and recovery of the GR target from the Æther-Flow source ontology.
- Source: S01 REQ-11, §§8 and 10.2–10.4; C01–C02 and C06.
- Acceptance: The physical source ontology, adopted GR benchmark, and Sys4AI ontology software remain distinct; a checked benchmark calculation, ontology validation, or renamed target premise is not presented as source-to-GR recovery.
- Acceptance: PDF splitting, prose improvement, or moving Lean declarations does not imply that a failed formal export or transitive proof check has been repaired. Any necessary separate exporter engineering retains complete dependency coverage, exact statement identity, valid serialization, and existing trust checks; absent evidence retains its actual unresolved status.
- Depends on: REQ-004, REQ-005

### REQ-012 - Maintain correspondence in both directions
- Requirement: Existing source-linked research records shall support bidirectional coverage between central claims, formal or scientific evidence, and every substantive explanatory assertion.
- Source: S01 REQ-12, §§2.2, 5, 6.3 and 9.2–9.3; C02.
- Acceptance: Every central claim maps to exact narrative and evidence locations, and newly added explanation is supported or explicitly classified; unsupported interpretations and orphan substantive assertions are identified.
- Acceptance: Review retains premises, quantifiers, domains, precision, locality, dimensions, solution class, and repeated-claim checks. Stable existing IDs and labels are reused; step-level locators are added only where useful, without a duplicate canonical claim database.
- Depends on: REQ-004, REQ-005

### REQ-013 - Synchronize shared explanations across the manuscript family
- Requirement: Shared results, assumptions, and explanations shall remain consistent across all affected reading paths in the comprehensive work and eight standalone papers while preserving their distinct scientific purposes.
- Source: S01 REQ-13, §§2.4, 7.6 and 13 Stage E; C04.
- Acceptance: A dependency map identifies affected manuscripts, claims, explanatory modules, reviews, and PDFs for a shared change; each affected path is updated or retains an explicit justified edition difference.
- Acceptance: The fuller supported Dynamics explanation is available in the comprehensive reading path, and the Geometry/projector and other central argument paths receive the applicable treatment. Each meaningful content unit is accounted for.
- Acceptance: Truly shared material has a controlled common source or an equivalently effective documented synchronization approach, while audience-specific introductions, transitions, and useful reminders remain. Live family compositions select actual entrypoints.
- Depends on: REQ-002, REQ-006, REQ-007, REQ-012

### REQ-014 - Preserve complete content without an arbitrary total ceiling
- Requirement: No arbitrary total word, page, byte, module, or PDF-part limit shall constrain the necessary scientific content of a logical work.
- Source: S01 REQ-14, §§1 and 7.7.
- Acceptance: Growth leads to supported coherent modules, ordered parts, and bounded continuation while retaining all necessary definitions, derivations, examples, descriptions, qualifications, and evidence.
- Acceptance: Qualified per-file and per-job resource protections remain effective. A replacement aggregate limit, mandatory combined PDF, reduced type size, unsupported record split, or truncated output does not silently impose a total scientific-work ceiling.
- Depends on: None.

### REQ-015 - Split files at meaningful boundaries
- Requirement: Necessary Lean, Typst, and PDF splitting shall preserve mathematical dependency and scientific continuity, distinguishing a logical work from its source modules and physical PDF parts.
- Source: S01 REQ-15, §§7.1–7.3 and 12.
- Acceptance: Splits preserve complete subarguments and retain assumptions with their statements, equations with their explanations, and explicit established results and prerequisites at boundaries. Technical splitting creates no extra claim of novelty or arbitrary scientific fragmentation.
- Acceptance: Lean refactoring follows mathematical dependencies rather than pagination and preserves declaration names, statements, hypotheses, imports, and downstream behavior unless separately authorized otherwise; affected dependency closure is checked.
- Acceptance: The existing nine logical manuscript identities remain stable, and one-part works remain supported without needless multipart authoring overhead.
- Depends on: REQ-014

### REQ-016 - Reconcile every substantive content unit
- Requirement: A split, rewrite, or shared-source restructuring shall preserve every substantive scientific content unit through an explicit before-to-after reconciliation.
- Source: S01 REQ-16, §7.5 and §14.
- Acceptance: The inventory covers claims, assumptions, definitions, derivations, examples, figures, tables, citations, limitations, and scientifically relevant failed routes, with original and destination locations.
- Acceptance: Each disposition is reviewed as retained, expanded, relocated, shared by reference with sufficient local context, or scientifically corrected with explicit reason and retained history. Removing material for space or replacing a lost substantive step with a summary fails acceptance.
- Acceptance: Exact formulas, evidence, protected text, and historical sources keep their stronger preservation rules; semantic preservation does not require all editable prose to remain byte-identical.
- Depends on: None.

### REQ-017 - Make each distributed part usable
- Requirement: Each independently distributed PDF part shall supply sufficient local scientific context and usable navigation within the complete logical work.
- Source: S01 REQ-17, §§7.3–7.4 and 12.
- Acceptance: As applicable, each part identifies the work, edition, part number/title, question and role, prerequisites with concise restatement and exact destinations, notation, claim scope/status, contents, previous/next parts, and full-edition guide.
- Acceptance: Citations resolve through a local bibliography or a bundled common bibliography with clear navigation; stable result, equation, section, and module labels identify what a reference contains.
- Acceptance: Printed identifiers and package-relative destinations permit offline navigation even when cross-PDF links do not work in a viewer; transitions preserve complete supporting arguments across parts.
- Depends on: REQ-007, REQ-015

### REQ-018 - Bind reviews and outputs to exact current versions
- Requirement: Source, explanatory, correspondence, review, build, rendered-page, and publication records shall bind their evidence to exact versions and invalidate affected evidence after a material change.
- Source: S01 REQ-18, §§2.3, 7.6, 9.3, 9.5 and 12; C02 and C05.
- Acceptance: Records identify the actual composition, formal/narrative sources, dependencies, tools/configuration, PDF bytes, and page versions relevant to the check. An old review cannot pass merely because a filename or title is unchanged.
- Acceptance: A shared assumption, explanation, source, bibliography, figure, template, font, renderer, or trust change identifies and rechecks the affected gates; unchanged proof or page evidence is reused only where its exact dependency and context bindings remain valid.
- Acceptance: The projector pilot reconciles S01's reported exposition.typ versus exposition-final.typ difference and binds all reviews to the exact selected edition rather than inheriting acceptance from another file.
- Depends on: REQ-012

### REQ-019 - Support bounded large-work processing and reliable continuation
- Requirement: Existing owners shall support complete large-work processing through qualified bounded operations, current-byte verification, and resumable continuation without losing scientific context or unfinished obligations.
- Source: S01 REQ-19, §§2.7, 7.7–7.8, 12 and 13; C05.
- Acceptance: Actual assets and consuming-owner limits are measured. Where required assets or reference sets exceed an existing direct-evidence, JSON, reference-count, rendering, or execution capability, a supported owner route verifies all required current bytes and traverses the complete versioned set.
- Acceptance: A small hash list or manifest does not substitute for a required live-asset check; pagination or chunking preserves identity, freshness, complete coverage, and confinement without evading aggregate protection.
- Acceptance: Continuation identifies the current question, exact modules, definitions, assumptions, established results, unresolved steps, notation, affected claims, review defects, and next bounded operation; resumed agents retrieve the actual necessary sources.
- Acceptance: Failure preserves full content and durable remaining obligations, reports the exact incomplete operation, and supports safe continuation. A summary alone, truncation, weakened checks, or manuscript shortening cannot satisfy the requirement.
- Depends on: REQ-014, REQ-018

### REQ-020 - Require substantive AI reconstruction and separate fidelity review
- Requirement: Designated AI reviewers shall assess explanatory adequacy through argument reconstruction and then separately check that reconstruction and the paper against the actual formal and scientific evidence.
- Source: S01 REQ-20, §§9.1–9.4; C02.
- Acceptance: The initial reconstruction reviewer receives the professional reader profile and complete delivered reading package without the drafting conversation or supplemental author explanations. Required native identity, context independence, role separation, and review ordering have attributable evidence.
- Acceptance: Exact section references accompany answers about the original question, source and benchmark assumptions, objects, central idea, decisive transitions, physical meaning, established and open results, supporting derivations, and part-boundary continuity.
- Acceptance: Each transition distinguishes what the paper explains, what an explicitly declared prerequisite supplies, and what the reviewer supplied from outside knowledge. Undeclared prerequisites and silent reviewer repairs are recorded as defects; every central argument and the complete reading order are covered.
- Acceptance: Technical review checks omitted premises, altered quantifiers, scalar/tensor confusion, hidden approximations, strengthened physical claims, and unsupported additions. Defects, corrections, rechecked versions, reviewer identity, and limitations are recorded through existing compatible evidence routes.
- Acceptance: Fluent restatement, readability formulas, style scores, a context_sufficient flag alone, or a human reading trial cannot substitute for the required AI-agent evidence. AI editorial assessment does not claim observed human comprehension.
- Depends on: REQ-001, REQ-002, REQ-012, REQ-018

### REQ-021 - Inspect every delivered PDF page
- Requirement: Assigned AI agents shall visually inspect every rendered page of every delivered PDF part at sufficient resolution through the qualified delivery route.
- Source: S01 REQ-21, §9.5; C02 and C05.
- Acceptance: Attributable observations bound to current PDF and page versions cover symbols, equations and breaks, text, tables, figures, captions, labels, citations, glyphs, clipping, overlap, references, and navigation with no unresolved material layout defect.
- Acceptance: Page counts, compiler success, text extraction, sampled pages, or contact sheets alone do not establish all-page visual review. Font shrinking does not solve a processing limit by making mathematics unreadable.
- Acceptance: Corrections trigger rebuild and renewed observation of affected or reflowed pages; valid unchanged observations may be reused. Unavailable AI visual capability leaves the exact operation blocked without inventing observations or introducing a required human inspection stage.
- Depends on: REQ-018

### REQ-022 - Deliver coherent complete editions with recoverable publication
- Requirement: The existing publication owner shall deliver each logical manuscript as a complete consistent edition, preserving access to the preceding complete edition through interrupted updates.
- Source: S01 REQ-22, §12 multipart behavior and §14; C04–C05.
- Acceptance: A logical edition identifies its complete expected ordered part set; each part has identity, position, title, source composition, PDF destination, dependencies, and current review evidence. The complete new set is staged and validated before the current-edition switch.
- Acceptance: Parts use immutable edition-specific destinations or an equivalent owner-supported arrangement that keeps every predecessor part usable. Withholding a pointer while overwriting predecessor files does not satisfy preservation.
- Acceptance: Existing canonical entrypoints identify the complete edition and disclose when they open one part of several; a short index is not presented as the complete manuscript. Historical single-PDF editions and practical one-part delivery remain supported.
- Acceptance: Existing ownership, exact bindings, and recovery journals prevent an interrupted or mixed edition from appearing complete. Legacy direct PDF paths resolve coherently or visibly identify incomplete publication while the previous complete edition remains accessible.
- Acceptance: Individual atomic PDF replacements are not described as a whole-family atomic transaction. A combined PDF is optional, and local delivery/internal publication grants no external-distribution authority.
- Depends on: REQ-016, REQ-017, REQ-018, REQ-019, REQ-020, REQ-021

### REQ-023 - Deliver accessible reproducibility companions
- Requirement: Reproducibility evidence shall remain accessible in technical companions while each scientific claim retains a nearby accurate statement of its checked scope, limitations, and unresolved steps.
- Source: S01 REQ-23, §§2.5 and 10.3; C02.
- Acceptance: Required companions include applicable exact dependencies, checking commands, tool versions, agent responsibilities, relevant supplied prompts/objectives/steering, failed build or export attempts, resources, and source hashes without turning the scientific argument into an operations log.
- Acceptance: Evidence needed to assess the research is in the delivered package or an equivalently durable accessible companion; an unavailable chat transcript or fragile external link is insufficient.
- Acceptance: Reports distinguish intended autonomy from observed execution and record actual interventions accurately without making them mandatory. No hidden reasoning, invented autonomy evidence, tool provenance, external peer review, or general AI-competence claim is manufactured.
- Depends on: REQ-004, REQ-010, REQ-018

### REQ-024 - Adopt the successor writing contract coherently
- Requirement: A successor physics-writing edition shall make the captured explanatory, AI-operation, review, continuity, preservation, and delivery duties active across all affected guidance through the existing adoption and role owners.
- Source: S01 REQ-24, §§2.6, 11 and 12; C02–C03.
- Acceptance: The active specialization, adapter, publication policy, workflow, specifications, profiles/templates, and affected role references agree on the successor edition and required reads. Historical skill bytes, adoption evidence, and receipts retain their original meaning.
- Acceptance: The successor includes the professional audience, argument map, central-result companion, full meaningful derivations, context/reminders, supported examples, status boundaries, family consistency, modular continuation, substantive AI reviews, exact versions, and linked technical evidence while retaining useful claim-calibration, citation, protected-text, edit-mode, precision, and factual contribution rules.
- Acceptance: Active human production or internal-sign-off requirements are replaced with the responsible AI functions while preserving evidence and action-authority boundaries. Affected live role/manager bindings undergo supported stop, reconciliation, validation, and rebinding as required.
- Acceptance: Mandatory guidance may be organized into supporting references with explicit task-specific read requirements. Existing parent communication guidance is reused without an unnecessary rewrite; closed schemas are extended only through a compatible or versioned owner route when a consuming operation needs it.
- Depends on: None.

### REQ-025 - Demonstrate the integrated workflow with focused evidence
- Requirement: A representative pilot and the smallest meaningful regression cases shall demonstrate explanatory adequacy, fidelity, preserved content, multipart continuity, current evidence, complete delivery, and recovery together.
- Source: S01 REQ-25, §§13–14.
- Acceptance: The primary pilot uses the observer rest-space projector and exact supported statements; the Dynamics coefficient case checks nonzero cancellation, scalar interpretation, upstream variation, and source-recovery limits. A coherent two-part staging case demonstrates continuity without requiring a permanently split small paper.
- Acceptance: Focused cases expose a removed decisive hypothesis, tactic-only explanation, false source-recovery claim, missing definition at a boundary, omitted content unit, changed shared source with stale reviews, exceeded processing capability, interrupted partial publication, and related lemmas incorrectly reported as solving the target.
- Acceptance: Agents demonstrate the supported build, review, revision, acceptance, promotion, local publication, interruption, and continuation routes with actual current evidence and predecessor availability. Fixture results are distinguished from actual corpus execution; required behavior left unexercised is reported accurately.
- Acceptance: The integrated outcome completes without a required human production or internal approval stage. Checks remain limited to required gates, changed behavior, and unresolved risks; no broad redundant campaign is introduced.
- Depends on: REQ-013, REQ-022, REQ-023, REQ-024, REQ-026

### REQ-026 - Keep production and internal acceptance AI-operated
- Requirement: Every required research, formalization, scientific-checking, explanation, review, revision, build, visual-inspection, coordination, internal-acceptance, and delivery function shall be performed by assigned AI agents and their tools within the user-authorized scope.
- Source: S01 REQ-26, §§1, 5, 9.4–9.5 and 15; U01 and C02.
- Acceptance: Existing role and Task owners provide attributable function ownership, actual native identities, required independence and team composition, current-version evidence, and manager acceptance. Function names do not impose a new fixed agent count or substitute self-review for a required independent pass.
- Acceptance: No human drafter, checker, editor, test reader, internal approver, or visual inspector is required to complete production. Human researchers, referees, and editors remain downstream readers; unavailable agent capabilities or unresolved scientific objections remain explicit incomplete operations.
- Acceptance: The manager cannot waive missing proof, scientific, correspondence, editorial, visual, or delivery evidence to finish autonomously. Reports state what actually ran, who performed each function, what was checked, and remaining limits.
- Acceptance: User-supplied objectives and authority remain controlling. Approval of this TRD is a document-governance action, distinct from the future workflow's internal acceptance; neither creates permission for external action.
- Depends on: None.

## Decisions

- D01: Capture the entire supplied workflow brief rather than a narrower prose-only change. U01 supplies S01 as the capture input; its 26 requirement groups map one-to-one to REQ-001 through REQ-026. Detailed acceptance conditions incorporate its supporting sections without copying its implementation commands into current authority.
- D02: Retain Lean 4, native Typst, existing scientific identities, canonical owners, evidence standards, and historical sources. S01 and C02 support strengthening the current system rather than creating a replacement platform.
- D03: Treat the professional readership and fully AI-agent-operated internal workflow as proposed baseline requirements from S01. Actual human comprehension, external peer review, and journal acceptance are neither established evidence nor internal completion gates. The user's later document approval remains distinct.
- D04: Preserve outcome requirements while leaving bounded implementation choices to planning: schema version numbers and field names, reference filenames, module layouts, helper interfaces, pagination sizes, qualified per-job budgets, exact part boundaries, and the equivalent mechanism for retaining predecessor editions. S01 §§5, 7, 9.3 and 11–12 allow these choices; none may weaken freshness, complete content, independence, compatibility, or recovery.
- D05: No specific journal is selected. C04 explicitly records no venue; REQ-001 requires the professional audience now and venue-specific adaptation when a venue is actually known. Journal selection is outside this baseline's delivery obligation.
- D06: The existing fixed single-PDF expectations and original skill pin are current constraints to change through their owners during separately authorized implementation. They are not already-satisfied multipart or successor-skill capabilities. Historical records remain unchanged.
- D07: S01 §13 is a recommended implementation sequence, not an implementation plan created here. Its baseline reconciliation, pilot, large-work support, and family-wide outcomes are captured as scope and acceptance without assigning agents, scheduling execution, or making a phase order an additional requirement.
- D08: Future execution must reconcile the live checkout, source compositions, ownership, and measured limits against the brief's historical baseline before applying changes. This is implementation input validation, not unresolved user intent or authority to inspect and modify unrelated work.
- D09: Scientific completeness means accessible premises, transitions, decisions, support, and limitations needed to reproduce and assess the argument. It does not require transcripts of private reasoning, every syntactic tactic attempt, or reproof of all declared standard prerequisites.
- D10: These requirements describe workflow and exposition improvements, not a promise to resolve every open scientific question. A proof-required result remains incomplete without proof; an appropriately scoped research account may accurately deliver an unresolved outcome while satisfying its production obligations.
- D11: TRD completion requires explicit approval of the presented unchanged revision under C07. This capture creates no downstream plan or execution grant; any later operation must retain its own current scope and authority.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
