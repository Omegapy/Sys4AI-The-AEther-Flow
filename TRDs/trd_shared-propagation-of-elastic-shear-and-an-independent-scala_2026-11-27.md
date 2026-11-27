---
schema_version: 2
trd_id: "TRD-20261127-FCA59028"
title: "Shared propagation of elastic shear and an independent scalar"
slug: "shared-propagation-of-elastic-shear-and-an-independent-scala"
created_at: "2026-11-27T11:10:19-07:00"
updated_at: "2026-11-27T11:12:11-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The user explicitly approved revision 1 as the requirements baseline."
---

# Task Requirement Document: Shared propagation of elastic shear and an independent scalar

## Destination

Give Æther-Flow researchers a local study that classifies when an independently dynamical scalar shares the additive neo-Hookean shear cone. The finding must show what survives changes of state and what a source principle would have to enforce under permitted changes of the law.

## Captured user intent

The user supplied the two-field recommendation for this TRD. Use the additive neo-Hookean model as the elastic control and include the longitudinal elastic mode. Test the proposed coefficient classification on an open set of states of the combined system, with both elastic and scalar variations. Identify protected agreement, tuning, a stable splitting example, or the precise unresolved gap. Carry forward the known conformal-flatness limit. Nonzero-Weyl construction and physical metric-scale calibration are later milestones.

## Context and sources

- **Brief.** User-supplied two-field review, “Pasted text.txt,” attachment ID 555b7b88-595a-4c55-bc73-ef2f412eab5a, SHA-256 e9704642ce1c921bf654521c7bc8aec3dcf518b2c183843ffe63139cccb713c9. Its repository references identify commit ed13194a7e4c27ce970cffa88feef815a5a907c5.
- **Elastic controls.** The first study distinguished compression and shear at rest. The second split the two shear branches off-axis under small nonzero uniaxial strain in the original law. The additive neo-Hookean study found two distinct shear preparations with one wavefront cone, a separate longitudinal branch, and a flat representative of the shear cone. Each result applies on its own admitted domain. [Rest](../Research/Problems/two-signal-propagation/scientific-finding.md) · [Prestrain](../Research/Problems/shear-prestrain/scientific-finding.md) · [Additive law and geometry](../Research/Problems/shared-shear-cone/note.typ)
- **Source and standards.** The original proposal supplies a smooth four-dimensional arena and leaves the order of change unresolved. The elastic extension adds material time, Euclidean reference geometry, a placement field, and constitutive data. General relativity (GR) is a separately adopted benchmark. [Project description](../README.md) · [Elastic source specification](../Research/Problems/two-signal-propagation/source-spec.md) · [Research policy](../Policies/physics-research.md) · [Publication policy](../Policies/physics-publication.md)
- **Method references cited by the Brief.** Normal-mode analysis distinguishes sharing a characteristic cone from stronger conditions on the kinetic and lower-order terms. The analogue-gravity reference distinguishes effective propagation geometry from Einstein dynamics. [Refringence, field theory, and normal modes, §IV](https://arxiv.org/html/gr-qc/0111059v1) · [Analogue models of and for gravity, §6](https://arxiv.org/html/gr-qc/0111111v1)

## In scope

One classical, local open construction for infinitesimal wavefronts in a three-dimensional elastic body coupled to one scalar. It covers admissible combined backgrounds, complete coupled characteristics, mode preparation and readout, analysis of the restricted law, and matched controls. Deliver an independently reviewed finding for the project's next source-model decision.

## Out of scope

- Additional fields, other strain invariants in the scalar coupling, other derivative interactions, changes to elastic inertia, and quantum stability.
- A construction with nonzero Weyl curvature, physical clock or four-volume calibration, an explanation of every accessible signal by one cone, and a derivation of GR or Einstein dynamics.

## Task requirements

### REQ-001 — Specify the elastic control and scalar law

- Requirement: Use the existing additive compressible neo-Hookean elastic Lagrangian and add an independently dynamical scalar $\phi$ with the stated volume-dependent kinetic class.
- Source: Brief §§1, 3 and 5. Elastic controls and Source and standards.
- Acceptance: Give the shared material event $(t,X)$, units, field and sign conventions, elastic energy and inertia, and $J=\det D_X\chi>0$ for the placement $\chi$. State the added density per reference volume as $\tfrac12 a(J)\dot\phi^2-\tfrac12 b(J)|\nabla_X\phi|^2-V(J,\phi)$, with smooth positive $a,b$ on the admitted domain and a declared potential $V$ with no scalar derivatives.
- Acceptance: Identify the material time, Euclidean reference geometry, elastic law, scalar law and any proposed symmetry as added premises. Identify which source assumptions are inherited and keep GR benchmark structures out of the source premises.
- Depends on: None.

### REQ-002 — Establish jointly admissible backgrounds

- Requirement: Establish a nonempty open neighborhood of stable, compatible states of the combined elastic–scalar equations near undeformed rest.
- Source: Brief §2 and §3, “Make a precise classification the first target.” Elastic control loading and admission.
- Acceptance: State the domain and show how actual local solutions realize small stretches and shears with independently variable small scalar spatial gradients and time derivatives. Include admissible constant-scalar backgrounds as a limiting comparison. Identify any part of the claimed neighborhood whose realization remains open.
- Acceptance: Verify coupled balance with the scalar's backreaction, including any potential contribution to stress. Verify compatibility, positive $J$ and the applicable support forces or tractions. State the region and time over which support or boundary effects enter the comparison.
- Depends on: REQ-001

### REQ-003 — Justify stability and local evolution

- Requirement: Establish the stability and well-posedness needed for the claimed backgrounds and disturbances.
- Source: Brief §§2–3 and §5. Research policy.
- Acceptance: State the regularity, compatible initial data, positivity and stability conditions for the coupled law, including the controls and any counterexample used. Check that the local evolution preserves the constraints and the admitted regime for the stated interval. Check any restricted state family under the perturbations used to probe it.
- Acceptance: Give the argument or theorem and verify its hypotheses. Distinguish acoustic positivity and the existence of real roots from well-posed evolution with independent physical modes.
- Depends on: REQ-002

### REQ-004 — Derive the coupled principal symbol and inventory the modes

- Requirement: Derive the full principal symbol for three elastic displacements and the scalar from the coupled equations.
- Source: Brief §2 and §3, “Derive the coupled propagation equations before assigning cones.” Method references.
- Acceptance: Give the principal matrix at common events and covectors, the characteristic polynomial and any factors, their multiplicities and the associated eigenspaces. Retain the mixing from nonzero scalar derivatives and account for how $V$ contributes to the elastic tangent and the lower-order equations.
- Acceptance: Identify both shear polarizations and follow the scalar-connected and longitudinal-connected branches from the decoupled limit, recording mixing, degeneracies or limits of branch labels. A shared-cone claim requires the expected independent modes on both frequency sheets for every nonzero material spatial direction in the stated domain.
- Depends on: REQ-001, REQ-002

### REQ-005 — Demonstrate independent preparation and readout

- Requirement: Establish how the scalar and the elastic modes are independently identifiable as physical signals.
- Source: Brief §§1–2 and §5. Elastic control readouts.
- Acceptance: Exhibit separately specifiable scalar and elastic initial data within the compatible coupled Cauchy problem. Give a distinct scalar preparation and readout, and distinguish the two shear polarizations and longitudinal response on the same events. Explain how the preparations and readouts identify the claimed physical eigenmodes when scalar and longitudinal disturbances mix.
- Depends on: REQ-003, REQ-004

### REQ-006 — Classify scalar agreement with the shear cone

- Requirement: Establish, correct or delimit the proposed classification using the coupled physical modes and the admitted state domain.
- Source: Brief §3, “Make a precise classification the first target,” and §5.
- Acceptance: Compare at the same material covectors with $-\omega^2+c_0^2|\xi|^2=0$, where $c_0^2=\mu/\rho_0$. Determine the matching condition on admissible constant-scalar backgrounds and check the proposed relation $b(J)=c_0^2a(J)$ there.
- Acceptance: With both scalar derivatives independently variable and the longitudinal branch separated as required by the argument, test whether an additional scalar-like mode on the unchanged shear cone throughout the neighborhood requires $a'(J)=b'(J)=0$ and $b=c_0^2a$. Specify which hypotheses are needed, the realized $J$ range, and the extent of any necessity and sufficiency claims. Identify any narrower state family or remaining step.
- Depends on: REQ-003, REQ-004, REQ-005

### REQ-007 — Check matched and splitting controls

- Requirement: Test the coupled method against a deliberately matched positive control and a small rest-matched change of the law.
- Source: Brief §3, “Include controls that distinguish enforced agreement from constructed agreement,” and §5.
- Acceptance: For the positive control use constant $a,b>0$ with $b/a=c_0^2$ and a compatible declared $V$. Check the shared branches and account for the longitudinal branch. The admissible law class retains derivative-free scalar interactions through $V(J,\phi)$.
- Acceptance: For the negative control use $a=A>0$ and $b=A c_0^2[1+\varepsilon(J-1)]$ with small nonzero dimensionless $\varepsilon$. Compare its quadratic propagation law to the positive control at undeformed rest with a constant scalar. Verify or correct the predicted split $c_\phi^2-c_T^2=\varepsilon c_0^2(J-1)$ in material coordinates on a nearby stable constant-scalar deformation with $J\ne1$. Include a small nonzero admissible scalar spatial gradient and follow the mixed physical eigenmodes.
- Depends on: REQ-003, REQ-004, REQ-005

### REQ-008 — Test whether a source principle protects agreement

- Requirement: Determine the extent to which an identified physical principle, if available, enforces the matching conditions.
- Source: Brief §3, “Test protection within a declared set of permitted changes,” and §5.
- Acceptance: State the candidate principle and theory class, which coefficient and interaction changes the principle permits, and what the fixed law does across the admitted states. Claim protection only with a derivation that covers those states and establishes invariance under the permitted law changes.
- Acceptance: Check whether the splitting control preserves ordinary rotational symmetry and scalar shift symmetry $\phi\mapsto\phi+\mathrm{constant}$, with a compatible $V$. State what that check establishes about those symmetries. Account for each surviving coefficient relation as enforced, prescribed, or open under the stated principle.
- Depends on: REQ-006, REQ-007

### REQ-009 — Bound the physical and geometric conclusion

- Requirement: State the scope of any shared propagation result using the full mode inventory and the existing shear geometry.
- Source: Brief §§2, 4 and 5. Elastic controls and Method references.
- Acceptance: Name which modes share the cone and where. Account for the longitudinal-connected mode in the conclusion, reporting its separation or mixing where found. Treat universal signal propagation, equivalence-principle claims and Einstein dynamics as distinct targets. Scope any negative finding to the tested propagation law and domain.
- Acceptance: Carry forward the flat material representative $h_T=-c_0^2dt^2+dX^{\mathsf T}dX$ and the vanishing Weyl curvature of its conformal class under the existing assumptions. A benchmark patch with nonzero Weyl curvature remains beyond that class. State the supplied clock and reference geometry and the open physical scale-calibration obligation.
- Depends on: REQ-004, REQ-006

### REQ-010 — Obtain independent scientific review

- Requirement: Make the coupled argument and its controls reproducible and obtain independent review on the exact finding.
- Source: Brief §3, “Make a precise classification the first target,” and §5. Research policy.
- Acceptance: Retain the source versions and enough derivation, inputs and results to replay the decisive calculations and controls. Distinguish analytic all-direction evidence from selected computational checks.
- Acceptance: The review checks the decisive coupled derivation, background and stability conditions, mode count, controls and scope of the classification or unresolved gap. Record the exact version reviewed, what the reviewer independently checked and how material findings were resolved or delimited.
- Depends on: REQ-006, REQ-007, REQ-008, REQ-009

### REQ-011 — Deliver the supported research outcome

- Requirement: Deliver a human-readable, reproducible local finding with one supported disposition of the investigation.
- Source: Brief §5 and Source and standards.
- Acceptance: Provide the editable Typst note and matching reviewed local PDF through the applicable research delivery route. Include assumptions, coupled derivation and any limits, admissible domain, controls, full mode inventory and exact review evidence. State the propagation finding, clock and geometry assumptions, and open GR questions.
- Acceptance: For protected agreement, provide the derivation with domain, stability and mode count. For tuning or restricted agreement, give the coefficient relations or state restrictions and identify what lacks protection. For a failure of the proposed principle, give an explicit admissible background and disturbance that split the cones, with stability, preparation and readout checked.
- Acceptance: For an unresolved investigation, document the bounded search and checks performed, retain supported partial results and identify the exact missing argument or calculation. Any unverified criterion remains visible in the outcome. Keep impossibility claims within the extent of an established obstruction.
- Depends on: REQ-008, REQ-009, REQ-010

## Decisions

- The Brief's additive elastic control and $J$-dependent scalar derivative terms define the study class. A proposed source principle stays within that class and its declared permitted changes. The proposed constant-coefficient relation is a conjecture for independent testing.
- The exact support realization, sufficient neighborhood bounds, proof route and verification tools remain with the study. They must substantiate paired comparisons on admissible solutions and the stated coverage. The local delivery route determines applicable formal and build evidence.
- The Brief permits an unresolved scientific finding with a precise gap. This TRD captures the requirements for the study. Planning, execution and distribution have separate authorization routes.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
