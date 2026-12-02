# Sys4AI and the Æther-Flow Ontology

<p align="center">
  <img src="https://github.com/user-attachments/assets/aac9e81a-321f-4952-9e84-10a8c41555dc" alt="The Æther-Flow research program" width="100%" />
</p>

Last revised: 1 December 2026.

Sys4AI is an agentic scientific research system: AI agents use assigned roles, tools, and review procedures to investigate a question and preserve the evidence behind their results. This repository develops and uses that system to study the **Æther-Flow ontology**, a proposal about the physical origin of spacetime.

The project has two related objectives:

1. **Physics research:** investigate whether a defined Æther-Flow source model can give rise to the spacetime geometry, light propagation, clock behavior, and gravitational dynamics described by general relativity (GR).
2. **AI research:** develop and assess a research workflow that produces reproducible, traceable, and independently checkable scientific work.

The repository now contains internally reviewed studies, reproducible calculations, selected Lean 4 proofs, and research papers with editable Typst sources. A derivation of GR from the original Æther-Flow assumptions remains open. The controlled comparative evaluation of Sys4AI is also still proposed.

## The source idea and its present status

Could an underlying physical process give rise to spacetime? Æther-Flow proposes a four-dimensional physical reality, called the **Æther**, with an intrinsic order of change. **Æther-Flow** names that ordered change. Observers are part of the proposed reality and register its local effects. Experienced three-dimensional space and **S-time**, the proposed connection between ordered change and temporal experience, are among the things the research seeks to explain.

The flow is not intended as a wind through an already existing space. The question is whether a physical source can produce a **metric**, the mathematical structure that assigns spacetime intervals, together with the laws governing signals, matter, and clocks.

The original source assumptions specify a smooth four-dimensional manifold, a setting described locally by four coordinates, and leave the source-order structure unresolved. They do not determine a physical evolution law or a unique spacetime metric. Later studies introduce explicit elastic and affine candidate laws and test what follows from them. Those additions are recorded assumptions; their consequences do not establish that the original ontology already contained them.

The foundational manuscripts use a separately adopted GR model as a quantitative reference. **Exact closure** names that choice in the papers. Calculations within the reference model identify targets a source theory would need to reproduce. Adding a gravitational law as a premise, or constructing a model from an Einstein–matter action, does not count as deriving that law from the original ontology. See [Foundations](aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_foundations.pdf) and the [research policy](Policies/physics-research.md) for these boundaries.

## Current research

The studies now address more specific questions than the initial proposal: which assumptions make different signals share a causal cone, whether a flow determines geometry, and whether a common gravitational history fixes what light and clocks do. A **causal cone** describes the local directions in spacetime along which signals can propagate.

### Signal propagation

The [two-signal study](Research/Problems/two-signal-propagation/README.md) found different cones for compression and shear in its elastic model. The [prestrain study](Research/Problems/shear-prestrain/README.md) then showed that a small deformation can split two shear speeds that agree at rest. These results make agreement in an undeformed material an insufficient test of a common causal geometry.

A [compressible neo-Hookean model](Research/Problems/shared-shear-cone/README.md) preserves a shared cone for its two transverse polarizations. That construction still has a conformally flat geometry and does not supply general GR curvature or calibrated physical clocks. The subsequent [elastic–scalar study](Research/Problems/elastic-scalar-propagation/README.md) adds an independent scalar field. Its wavefront shares the two shear wavefronts only under specific restrictions on the scalar kinetic coefficients. A symmetry-preserving change of the law can separate the cones, and the longitudinal mode remains distinct.

### Geometry and observer selection

[Can a regular flow determine a spacetime light cone?](Research/Problems/flow-symmetry-conformal-geometry/README.md) establishes a scoped obstruction: a regular flow alone cannot select a Lorentzian light-cone geometry while respecting every local symmetry required by the study. A metric can be constructed after adding a clock covector, a spatial ruler, and a positive conversion speed. Those are extra inputs whose physical origin still needs explanation.

The reverse question is examined in [Does general relativity select an observer flow?](Research/Problems/gr-observer-flow/README.md). Flat vacuum rules out a universal choice from the metric alone. In a nondegenerate perfect fluid, the matter can select the unique observer who measures zero energy flux. This identifies conditions for observer selection within GR; it does not establish an equivalence between GR and the Æther-Flow proposal.

### Affine dynamics, light, and clocks

The newer studies use explicit **affine models**, in which a connection describing parallel transport is an initial variable and a metric is reconstructed on a declared branch. Their actions, fields, and couplings are additional assumptions.

| Study | Supported result | Scope |
| --- | --- | --- |
| [Scalar waves through a change of Ricci rank](Research/Problems/affine-scalar-rank-crossing/README.md) | A physical scalar mode retains a positive, finite kinetic weight through the specified change in the rank of the Ricci curvature tensor. | An added affine Einstein–scalar law on its stated expanding Lorentzian branch. |
| [Polarized light fronts](Research/Problems/affine-polarization-arrivals/README.md) | Two laws produce the same expanding magnetized spacetime but predict different arrival events for polarized light fronts. | A local comparison of infinitesimal fronts, with specified emission and scalar-field normalization. |
| [Two material clocks at one light arrival](Research/Problems/affine-clock-display-detuning/README.md) | Two laws share the specified gravitational and optical histories but give different material-clock counts at the same reception event. | Idealized mechanical clocks within explicit preparation, detuning, and timing-error bounds. |

In the clock study, the minimally coupled displays both count **128** crossings. The scalar-dependent law gives **125 and 131** under the stated bounds. These are modeled predictions, not experimental measurements. The result shows why reproducing a gravitational history is insufficient to establish how material clocks measure time.

Together, the studies constrain particular constructions and identify additional laws that a physical account must justify. They neither derive GR from the original source assumptions nor exclude every possible extension of Æther-Flow.

## How Sys4AI conducts the work

The current implementation uses the Codex agent environment. Its [research workflow](docs/physics-workflow.md) assigns bounded responsibilities for investigation, independent review, synthesis, implementation, and delivery. Separate agents can work in parallel, while the responsible manager records decisions and checks the accepted result.

The implemented capabilities include:

- **Autonomous goal pursuit.** An explicitly authorized goal can guide successive studies, with recommendations, review, retained findings, and reassessment against the original criteria. The [goal policy](Policies/goal-pursuit.md) defines the scope and stopping conditions. This runs within an active agent session; it is not an unattended service that continues after the host stops.
- **Project memory.** Source-backed records preserve findings, decisions, and lessons. Local lexical, vector, and hybrid retrieval help recover relevant material. Retrieved information retains its provenance and must be checked against current sources.
- **A software ontology.** A separate knowledge system records sourced concepts and relationships, with validation, bounded inference, and a generated wiki. This is distinct from the Æther-Flow physical ontology. A valid knowledge graph does not prove the physics it describes.
- **Curator maintenance.** Session maintenance is enabled to identify eligible documentation and knowledge work and route it through the responsible owner. Pending work and active research remain subject to their existing ownership and review requirements.
- **Human-readable research.** Typst sources provide editable scientific exposition and produce PDF papers. A local browser-based Project app gives access to manuscripts, recorded work, knowledge, lessons, and source evidence.

The [runtime guide](docs/sys4ai-runtime.md) documents the recorded operational checks, setup, and recovery procedures. The qualified full runtime is macOS on Apple Silicon. Portability to another host or agent environment requires its own integration and verification. The Project app is a reader; opening it does not start research or approve a result.

## Verification and reproducibility

The research records distinguish analytic arguments, computational checks, formal proofs, scientific review, manuscript readability, and PDF delivery. Each supports a different claim.

**Lean 4 checks selected mathematical statements.** It does not certify the complete ontology, every equation in every paper, or the physical interpretation of a model. For example, the clock study's formal theorem checks algebraic identities; its light-arrival calculation and finite clock counts depend on separate analytic and computational evidence. Study guides and claim maps identify the exact scope.

The papers retain editable **Typst** sources, bibliographies, calculation programs, and links to their evidence. The newer study packages include reproduction instructions and file hashes. Many arithmetic checks use only Python's standard library. Formal replays require the prepared, pinned Lean and mathlib environment; deeper historical audits can also require archived evidence beyond a detached paper folder.

Start with a study's README before running its checks. The [verification and capability guide](docs/physics-status-and-capabilities.md) describes formal coverage and manuscript delivery, and the [runtime guide](docs/sys4ai-runtime.md) explains environment requirements. Internal agent review and proof checking remain distinct from independent external scientific assessment or experimental validation.

## What would count as a result?

Each research task must specify its assumptions, permitted reconstructions, target, and domain. Recovering a local causal structure is different from recovering a clock rule, gravitational dynamics, or a full specified GR model. A selected solution, an approximation, and an exact result must be labeled accordingly.

| Outcome | Meaning |
| --- | --- |
| Verified derivation | The declared target follows from the stated assumptions, with the relevant checks completed. |
| Counterexample to entailment | An admissible example violates the required conclusion. The assumptions do not force that conclusion; a compatible completion may still exist. |
| Scoped obstruction | A proof excludes recovery within the defined model or reconstruction class and stated conditions. It does not automatically exclude every future version of the ontology. |
| Unresolved search | Neither a verified derivation nor a valid negative argument has been obtained. Failure to find a proof is not proof of impossibility. |

A source specification must also have admissible models, or identify existence as an unresolved condition. An inconsistent set of assumptions cannot earn physical recovery credit through a vacuous implication.

## How AI research would be assessed

A **fixed-assumption audit** checks what follows from the proposal as given. **Open construction** permits new definitions or laws, but each addition must be recorded and the resulting claim must name the strengthened assumptions. AI can help develop the missing mathematics; it must not silently change the question.

The physical outcome and the correctness of the reasoning are assessed separately. A valid obstruction can count as successful AI-assisted research when it rules out a candidate source model. Repeating a known gap is an audit finding; research progress requires an inspectable result beyond the supplied material.

The proposed evaluation compares research workflows under controlled conditions, with frozen tasks, comparable tools and resource budgets, independent checking, and records of model settings, computational cost, and human intervention. The [synthesis article](aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_flagship_article.pdf) describes the protocol. The [clock study's internal case record](Research/Problems/affine-clock-display-detuning/evidence/case-study.json) documents actual review and correction work, but it is not a controlled comparison against another workflow.

No completed comparative evaluation, validated benchmark score, model ranking, or demonstrated cost advantage is reported. A result from the multi-agent Sys4AI workflow measures that whole arrangement unless a controlled comparison isolates a component's contribution. One ontology remains a case study, not a validated measure of general scientific competence.

## Reading the manuscripts

For the project's starting point, read the [overview](aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_sequence_overview.pdf), then [Foundations](aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_foundations.pdf). The [synthesis article](aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_flagship_article.pdf) connects the physical proposal to the proposed AI evaluation.

The [family reading guide](aether-flow-ontology/editions/47923dbfdbdf7665f8a992ac848be102-reading-guide.md) covers the comprehensive work in four parts and eight standalone companion papers. The [family record](Research/manuscript-family.json) identifies their current editions and editable sources. The [comprehensive PDF entry](aether-flow-ontology/aether_flow_ontology.pdf) opens **Part 1**, not the entire four-part work. Original TeX sources remain historical records; current editable manuscript compositions use Typst.

For research beyond that foundational family, use the study links under [Current research](#current-research). Each guide connects its question and result to the paper, calculations, formal evidence where available, and reproduction instructions.

## Project overview video

The videos communicate the project's physical intent: a deeper account of spacetime through intrinsic ordered motion, with observers inside the proposed source and GR retained as the target. Statements that the flow generates the metric or supplies a complete physical explanation describe the intended outcome, not an established derivation.

The technical papers also qualify the geometric shorthand. An observer congruence is a family of worldlines defined within an existing spacetime, not yet a reconstruction of that spacetime. The [Geometry paper](aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_geometry.pdf) distinguishes frame dragging from congruence vorticity, tidal curvature from shear, and local inertial coordinates from vanishing curvature. Read the videos as conceptual introductions and the current manuscripts and studies as the evidence for research claims.

<p>
   Overview of The Æther-Flow Ontology Video:<br />
  <a href="https://www.youtube.com/watch?v=psbk97rd9T8">
    <img src="https://i9.ytimg.com/vi_webp/psbk97rd9T8/mqdefault.webp?v=6a414816&sqp=COiwrNUG&rs=AOn4CLBdV0XNTvN2oQmF33VCC7r_RavO7g" alt="The Æther-Flow Ontology">
  </a>
</p>
<p>
   Overview of The Æther-Flow Project Video:<br />
  <a href="https://www.youtube.com/watch?v=qp5vEEbI2kk">
    <img src="https://i9.ytimg.com/vi_webp/qp5vEEbI2kk/mq1.webp?sqp=CLyurNUG-oaymwEmCMACELQB8quKqQMa8AEB-AH-CYAC0AWKAgwIABABGGUgZShlMA8=&rs=AOn4CLD77Jyp5Tb4o9wr5CAJwDMCplqlIA" alt="The Æther-Flow Project">
  </a>
</p>

## Research operations

Read the [project specifications](SPECS.md) and [physics workflow](docs/physics-workflow.md) for research intake, source boundaries, roles, and delivery. The [research policy](Policies/physics-research.md) and [publication policy](Policies/physics-publication.md) define the scientific and engineering duties. Current study records identify the assumptions, evidence, accepted scope, and remaining questions for each investigation.

## License

Code, scripts, executable tests, configuration, and code examples use [Apache License 2.0](LICENSE-CODE). Documentation and non-code prose use [Creative Commons Attribution 4.0 International](LICENSE-DOCS). See the [license notice](LICENSE) for scope, attribution, and separately licensed material.

