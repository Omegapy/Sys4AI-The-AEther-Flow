---
schema_version: 2
trd_id: "TRD-20261124-C84B8946"
title: "Independent scientific review of the Æther-Flow ontology"
slug: "independent-scientific-review-of-the-ther-flow-ontology"
created_at: "2026-11-24T23:33:21-07:00"
updated_at: "2026-11-24T23:35:31-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The user explicitly approved the presented revision 1 as the requirements baseline."
---

# Task Requirement Document: Independent scientific review of the Æther-Flow ontology

## Destination

Give the project owner an independent assessment of what follows from the present Æther-Flow assumptions, what relies on the adopted general relativity (GR) benchmark, and which single question is worth investigating next.

## Captured user intent

The user invoked `$to-trd` with the 24 November 2026 ontology review and asked to distinguish instructions in the attachment from the chat request. This document captures the review that the handoff proposes. Its scientific judgments are hypotheses for a future reviewer to test. The current request authorizes local requirements capture. Research execution and manuscript changes each need separate authorization.

## Context and sources

- **H. External handoff.** `~/Downloads/AEther_Flow_Ontology_Review_and_Local_AI_Handoff_2026-11-24.md`, dated 24 November 2026, SHA-256 `291cfc2ecff911cdc2c3789eaa9fe0000ed4702def71a7efdaaefc8ea8efb179`. Section references below identify its proposals. Its reference commit is `5fbe9597e20f4e6170757ab7049e5f607354e9cb`. The author reports inspecting manuscript and Lean sources and selected rendered pages. Replaying the proofs and independently recomputing the controls were outside that review.
- **F. Local edition.** At capture, the working tree had local changes at the same commit. The family manifest identifies one comprehensive work and eight standalone papers. The comprehensive edition has four PDF parts. The legacy `aether_flow_ontology.pdf` opens Part 1. The manifest links the editable sources, prior editions, formal coverage and retained originals. [Family manifest](../Research/manuscript-family.json) · [Family reading guide](../aether-flow-ontology/editions/47923dbfdbdf7665f8a992ac848be102-reading-guide.md)
- **P. Project research rules.** The project distinguishes the physical source hypothesis, the adopted GR benchmark and the Sys4AI ontology software. Its research policy defines fixed-assumption audits, open construction and the evidence needed for positive, negative and unresolved results. [Project overview](../README.md) · [Specifications](../SPECS.md) · [Research policy](../Policies/physics-research.md) · [Physics workflow](../docs/physics-workflow.md)
- **L. Formal sources.** At capture, the local pins match the handoff’s Lean 4.34.0 and mathlib revision `5ed2965256430c3649e86755f9576b54eca72435`. The future review must identify the versions it actually checks. [Toolchain](../aether-flow-ontology/lean/lean-toolchain) · [Dependency manifest](../aether-flow-ontology/lean/lake-manifest.json)

## In scope

The review covers all four comprehensive parts, the eight standalone papers, their relevant shared material, prior sources and selected formal evidence. Seven outputs support the research decision described in H §10.

| Review output | Requirements |
| --- | --- |
| Accessible scientific assessment | REQ-012 |
| Claim and evidence matrix | REQ-001–003, supported by REQ-004–006 and REQ-008 |
| Ledger of material changes in meaning | REQ-007 |
| Record of formal checks | REQ-006 |
| Prioritized findings | REQ-009 |
| One bounded research proposal | REQ-011 |
| Disagreements and evidence that would change the findings | REQ-010 |

## Out of scope

- During capture, performing the scientific review, starting a Task, commissioning reviewers, building manuscripts or executing the proposed investigation.
- As review deliverables, rewriting the manuscripts, changing Lean sources, editing navigation or altering prior evidence. Suggested corrections belong in the findings. Publication, deployment, dependency installation and external distribution require separate authority.
- Exhaustive reconstruction of every historical version, a new all-page layout certification, formalization of all of GR, or a verdict on every possible completion of the ontology.

## Task requirements

### REQ-001 — Identify the exact material under review

- Requirement: Anchor the review to the actual local sources and account for differences from the handoff’s reference commit while preserving the working tree.
- Source: H §§2, 9.1, 12. F identifies the current reading route.
- Acceptance: The review identifies its local commit, relevant uncommitted changes, family and edition versions, all four comprehensive parts and all eight standalone papers. It records which retained TeX, current Typst and shared includes, rendered PDFs and selected Lean material it examined. Missing evidence has an explicit locator and coverage limit.
- Acceptance: For differences affecting a cited finding, the baseline record identifies the affected claims and the local evidence needed to retain or revise them. Historical review and build records carry their original scope.
- Depends on: None.

### REQ-002 — Inventory the source under fixed assumptions

- Requirement: Describe the proposed physical objects and the mathematics actually supplied for them before considering any added source structure.
- Source: H §§1, 3.1–3.5, 9.2. P defines the fixed-assumption boundary.
- Acceptance: The inventory gives the specified type, law or explicit gap for the smooth four-dimensional arena, source flow `Phi_src`, order, admissible histories, observers, S-time and source-to-target map. The handoff describes `Phi_src` as untyped. An assigned type needs an exact source. A proposed new type belongs in the added-assumption ledger. The inventory records where the metric, matter, light and clock rules enter.
- Acceptance: For each recovery claim, the review traces source premises through admissible states, reconstruction, effective geometry and matter, measurement rule and observation. Each step identifies its definition, assumed input, deduction, approximation or outstanding obligation. Conditional GR results retain their premises.
- Depends on: REQ-001

### REQ-003 — Reconcile the family’s main scientific claims

- Requirement: Produce one claim and evidence matrix that reconciles repeated or conflicting statements across the comprehensive work, standalone papers, shared text and formal records.
- Source: H §§3, 6.3–6.4, 7, 9.2, 10(2). F supplies the work identifiers.
- Acceptance: Each main claim has an existing ID where available or a stable local ID, a plain-language statement, version and exact location, category, premises by origin, domain, quantifiers and approximation. Each entry cites its support, formal coverage, an admissible example or witness obligation, consequence and remedy or test.
- Acceptance: Each claim has a reasoned status of supported within scope, unsupported, contradicted, under-specified or unresolved. A repeated claim points to its family entry and any version-specific differences. Each work receives the treatment specified in H §7, including the Dynamics field-equation chain, Recovery’s clock and light targets and Part 4’s consolidated qualifications.
- Acceptance: The matrix distinguishes event order from elapsed time, pointwise rest space from local integrability and global foliation, and observer choice from a physically preferred flow. Equivalence entries identify the states, probes, matter, initial and boundary data and measurement rules that the asserted agreement covers.
- Depends on: REQ-001, REQ-002

### REQ-004 — Challenge the four proposed mathematical diagnostics

- Requirement: Independently evaluate each diagnostic in its stated reconstruction class and record whether its argument survives.
- Source: H §§5, 9.3–9.4, 11. P defines the scope of negative results.
- Acceptance: The record tests the dilation argument for a diffeomorphism-natural metric on a bare manifold and the stabilizer argument for a pointwise, change-of-basis-equivariant metric from one nonzero vector. It identifies the inputs and transformations each test allows.
- Acceptance: It also tests positive conformal rescaling for clock scale and the reunited-clock example for a universal endpoint-only duration. For each of the four it gives a reproducible argument or counterexample, exact conclusion, limits and any premise a candidate would need to change. An inconclusive check names the missing step.
- Depends on: REQ-002

### REQ-005 — Recompute the four GR calculation controls

- Requirement: Independently reproduce the four starting controls and preserve the intermediate work needed to check them.
- Source: H §§7–8, 9.4, 10. P governs conventions and approximation claims.
- Acceptance: The controls cover inverse-metric variation of the adopted action, FLRW (Friedmann–Lemaître–Robertson–Walker) curvature from the metric, curvature and support acceleration for a static lapse including the flat linear-lapse case, and one linear weak-wave tidal calculation relating strain, shear and geodesic deviation.
- Acceptance: Each calculation states its inputs, sign and curvature conventions, units, factors of the speed of light, and relevant boundary, matter or approximation assumptions. It compares intermediate steps and the result with the manuscript. Additional controls address a concrete discrepancy or a claim essential to the conclusion. Any blocked control has a precise reason and an open result.
- Depends on: REQ-001, REQ-003

### REQ-006 — Match the selected Lean checks to the manuscript statements

- Requirement: Produce a formal-check record for the strongest claims using the project’s selected-module workflow and the pinned dependencies for the reviewed edition.
- Source: H §§6, 9.4, 10(4). F and L locate claim coverage and local pins.
- Acceptance: For each selected check, record the module and declaration, fully elaborated statement, imports, toolchain and dependency versions, actual build or kernel-check outcome, and transitive axiom dependencies, including any `sorryAx`. Link the portion of the manuscript claim the statement covers. Replay credit requires observed results for the selected modules, including when the default package target builds successfully.
- Acceptance: The record separates proved theorems, definitions, unproved proposition fields and assumed physical inputs. It checks for a concrete instance of `LorentzGeometry` and other material interfaces, nonempty domains for entailment or obstruction, and the shared forward and backward state maps across probes for comparison claims. It preserves the distinction between failure of universal entailment and absence of any compatible state.
- Acceptance: Mathematical validity, statement fidelity, formal proof, export availability and prior publication acceptance each carry their own evidence or specific blocker. Ordinary logical axioms are identified separately from physical postulates.
- Depends on: REQ-001, REQ-003

### REQ-007 — Trace material changes in scientific meaning

- Requirement: Produce a migration ledger that compares historical fidelity with current scientific validity wherever meaning may have changed.
- Source: H §§2.1–2.2, 7, 9.5, 10(3). F supplies retained originals and edition routes.
- Acceptance: Each material comparison locates the old and new statements, premises, quantifiers, domain, strength and status. It classifies exposition or notation, clarified assumption, correction, new argument or example, new postulate, omission, or strengthened or weakened claim. Equivalent passages can be grouped by claim.
- Acceptance: The ledger compares retained TeX with current Typst and rendered wording, and checks the corresponding Lean statement where applicable. The ledger gives separate judgments on fidelity and validity, including where a faithfully preserved claim has weak support. Each material change cites its recorded scientific rationale or identifies missing history. Attribution to the conversion requires evidence that the earlier text differed on that point.
- Depends on: REQ-001, REQ-003

### REQ-008 — Test literature comparisons against specific claims

- Requirement: Use relevant primary sources to establish what an outside result contributes to a particular reconstruction, dynamics or formal claim.
- Source: H §§3.5, 9.6, 12.
- Acceptance: The review compares inputs, conclusions and limits wherever it invokes light propagation and free fall (Ehlers–Pirani–Schild), a dynamical preferred frame (Jacobson–Mattingly), a thermodynamic derivation of Einstein’s equation (Jacobson), or Lean’s account of axiom dependencies. Each comparison identifies any extra premise the Æther-Flow source would need.
- Acceptance: A novelty claim is checked against the theorem and premises in the primary literature. An asserted observable departure cites relevant constraints current at the time of that review. Historical numerical bounds retain their date.
- Depends on: REQ-003

### REQ-009 — Prioritize findings by scientific consequence

- Requirement: Return findings that distinguish confirmed errors, unsupported interpretations, known limitations, formalization gaps and editorial or navigation issues.
- Source: H §§2–4, 7, 9.2, 10(5) and its priority order.
- Acceptance: Each major finding identifies its source, reasoning, confidence, impact, and smallest justified remedy or test. Each identifies what the review independently added, such as a recomputation, exposed premise, counterexample or sharper bound. Previously acknowledged gaps and replayed examples retain that attribution.
- Acceptance: The list gives precedence to source premises, recovery and clock scope, and formal statement coverage. It next addresses migration, calculation results and the research decision. Title wording and reading-route corrections are recommendations with their own evidence.
- Depends on: REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008

### REQ-010 — Record independent challenges and revision criteria

- Requirement: Test the strongest supported reading of material claims against substantive objections and give a disposition for each material objection.
- Source: H §§5, 9.3, 10(7). The project’s existing roles and review rules govern any later assignments.
- Acceptance: Where the authorized workflow supports separate scientific and formal reviewers, their first assessments use the same frozen sources and precede access to each other’s conclusions. The record identifies the independence actually achieved and the evidence used to resolve disagreements.
- Acceptance: An upheld finding cites its decisive premise, derivation, witness or counterexample. A rejected defect has an explanation. An unresolved disagreement identifies the missing evidence. Every material adverse finding states what specific result would change it.
- Depends on: REQ-003, REQ-009

### REQ-011 — Recommend one bounded next investigation

- Requirement: Use the fixed-assumption audit to propose one source-to-target investigation and explain why it addresses a live gap.
- Source: H §§1, 5, 9.7, 10(6), 11. P governs added premises and possible outcomes.
- Acceptance: The proposal specifies source object types, admissible states and transformations, any needed evolution law, one target, a construction to test and its domain. It lists every added premise and its physical purpose, including any supplied geometric or clock structure. It gives a nonempty example or an explicit witness obligation. A claim of realization requires an actual example.
- Acceptance: A local Lorentzian metric proposal specifies signature (−+++), interval scale and observer interpretation. Its tests cover regularity, covariance, degeneracy and uniqueness up to the stated equivalence. Recovery of only a conformal class leaves clock scale open. A path-dependent clock proposal identifies admissible histories, units, calibration, reparameterization behavior and the same-endpoint test. Any narrower target names the stronger obligations still open.
- Acceptance: The proposal identifies which diagnostic applies, an observation or mathematical result that would reject the candidate, and any remaining dynamics, matter, global or measurement obligations. A limited derivation, counterexample, scoped obstruction or well-supported unresolved outcome can inform the decision.
- Depends on: REQ-002, REQ-004, REQ-009, REQ-010

### REQ-012 — Give the project owner an accessible scientific assessment

- Requirement: Explain what is established, assumed and open, whether the present framing is justified, and why the recommended investigation follows from the evidence.
- Source: H §§1, 3.6, 4, 7, 10(1) and completion criteria. P defines the project’s public scientific question.
- Acceptance: A reader can identify a representative source claim, the assumptions behind a useful GR result, the outstanding step between them, and where to inspect the supporting evidence. The assessment explains what the project means by exact closure and relativistic recovery. It distinguishes evidence about the AI research workflow from evidence for a physical claim and identifies which proposed evaluations have actually run.
- Acceptance: The assessment identifies the independent contribution of the review, its coverage and consequential blockers. The seven outputs in scope can be located, every main claim has a status and each important dependency has an independent check or an explicit open obligation. The scientific conclusion reflects the evidence even when the investigation remains unresolved.
- Depends on: REQ-009, REQ-010, REQ-011

## Decisions

- The handoff defines the proposed work as a review and a recommendation (H §§1 and 10). Suggestions to improve wording or navigation therefore become findings with proposed remedies. Adoption belongs to the relevant owner.
- The handoff prefers local metric reconstruction and identifies a path-dependent source clock as an alternative (H §9.7). The reviewer selects one target on scientific grounds after the fixed-assumption audit.
- The seven outputs may be sections of one review or separate linked records. Their coverage, provenance and acceptance criteria govern delivery. H §10 specifies content and leaves packaging open.
- Any later reviewer assignments, exact declaration selection and methods for the independent calculations follow the applicable project workflow and the frozen claims. The handoff treats separate reviewers as conditional and calls for reproducible evidence regardless of team size (H §§8, 9.3–9.4).

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
