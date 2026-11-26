---
schema_version: 2
trd_id: "TRD-20261125-BEB83C40"
title: "Constitutive protection, robustness, and geometric limits of a shared shear cone"
slug: "constitutive-protection-robustness-and-geometric-limits-of-a"
created_at: "2026-11-25T20:38:26-07:00"
updated_at: "2026-11-25T20:40:24-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The user explicitly approved the presented revision 1 of this TRD."
---

# Task Requirement Document: Constitutive protection, robustness, and geometric limits of a shared shear cone

## Destination

Give Æther-Flow researchers one reproducible, three-dimensional comparison that explains what protects a common shear wavefront and how much spacetime geometry that wavefront can determine.

## Captured user intent

Two materials can agree on every linear measurement at rest and disagree once deformed. Hold the resting data and the prescribed deformation fixed. Compare the previously studied elastic law with a conservative additive neo-Hookean law, identify the mechanism that keeps two independently excitable shear polarizations on one cone, and test which changes preserve or break that agreement. The geometric question is whether a distorted wavefront reveals intrinsic curvature or records how a material with flat reference geometry was placed. The supplied calculations are hypotheses for independent checking.

## Context and sources

- **Brief.** The user supplied “Constitutive protection, robustness, and geometric limits of a shared shear cone,” §§1–10, with this `$to-trd` request. Attachment `10412794-3cac-4211-915a-49a34c9e5d34`, SHA-256 `7c36ee3b322f4ed19de12fe2defaba7b6fbdfd6a8ec45e2a15895377339e16b4`. Its repository references identify commit `b6a7433f82b299d156215772c44ac99c6bde0208`.
- **Control.** The first study found distinct compression and shear cones at rest. The second held the elastic law fixed and found shear splitting under sufficiently small nonzero uniaxial prestrain away from the loading axis. These results set the resting and deformed controls. [Resting result](../Research/Problems/two-signal-propagation/scientific-finding.md) · [Fixed energy and conventions](../Research/Problems/shear-prestrain/source-spec.md) · [Prestrain finding](../Research/Problems/shear-prestrain/scientific-finding.md) · [Direction table](../Research/Problems/shear-prestrain/direction-table.md)
- **Verification.** The predecessor compared nominal-stress and energy derivatives, documented the polynomial degrees that made finite sampling exact, and disclosed what its assessors knew in common. [Exact checks](../Research/Problems/shear-prestrain/verification.md) · [Review record](../Research/Problems/shear-prestrain/review.md)
- **Reconstruction.** The original source supplies a smooth four-dimensional arena. The earlier proposal calls for two independent signal laws on the same events and a physically calibrated four-volume density if an interval scale is sought. [Source assessment](../Verification/independent-scientific-review/TASK-20261125-B4465D05/manager/claim-matrix.md) · [Reconstruction proposal](../Verification/independent-scientific-review/TASK-20261125-B4465D05/manager/proposal.md)
- **Literature.** De Castro Motta, Rajagopal and Saccomandi distinguish the additive elastic energy in Eq. (2.1) from the volume-normalized invariant in Eq. (2.2) within a viscoelastic model. Chen, Chang and Qin provide a two-dimensional simple-shear precedent. Barceló, Liberati and Visser discuss when multiple field modes can admit one effective metric. [Constitutive laws](https://link.springer.com/article/10.1007/s11012-025-01947-x) · [Simple-shear study](https://arxiv.org/pdf/1704.03841) · [Normal modes and effective metrics](https://arxiv.org/abs/gr-qc/0111059)
- **Project standards.** Research outcomes, evidence, scientific review and local delivery follow the existing project routes. [Physics research](../Policies/physics-research.md) · [Physics publication](../Policies/physics-publication.md)

## In scope

One local study of infinitesimal waves on supported elastic backgrounds. It covers rest calibration, the three propagation modes, changes of state and constitutive law, the geometry of the shear cone, and a reviewed successor note that identifies the next source question.

## Out of scope

- Constructing a second matter field, deriving a source principle, calibrating a physical clock or four-volume, or deriving Einstein dynamics. These are later research questions.
- A classification of all material laws, a global large-strain stability diagram, full finite-body evolution or experimental measurement.
- The previous Task is complete at revision 64. Its separate plan reads `ready` at revision 2. Brief §1 refers reconciliation to the plan owner using the completion evidence. The successor uses the accepted control independently of that administrative action. [Canonical Task](../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/task.json) · [Plan record](../Implementation_Plans/Plan_aether-flow-shear-prestrain_2026-11-25_1F3F4EBE/plan.json) · [Completion audit](../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/final-verification.json)

## Task requirements

### REQ-001 — Fix the physical comparison before collecting derivations

- Requirement: Freeze the common research question, source versions, two energy laws, shared event map and measurement conventions before collecting separate derivations.
- Source: Brief §§1–3, 8 and 10. Control source specification, Reconstruction and Project standards.
- Acceptance: A dated or versioned assumption ledger identifies the inherited four-dimensional arena and each added structure. It covers one displacement field, the common event $(t,X)$, material time and future, Euclidean reference and placement spaces, rulers, density, energies and readouts. It identifies GR as the separately adopted benchmark.
- Acceptance: The frozen question identifies what varies, what is held fixed and the all-direction claim to decide. Preserve the proposed equations as hypotheses separately from the source assumptions. Each assessment discloses prior exposure to those equations.
- Depends on: None.

### REQ-002 — Match the entire resting response

- Requirement: Compare the existing Green-strain energy with the additive compressible neo-Hookean energy in the conservative elastic limit, using the same stress-free $F=I$, reference density $\rho_0>0$, shear modulus $\mu>0$ and bulk modulus $K>0$.
- Source: Brief §§2–3. Control source specification and Literature, constitutive Eqs. (2.1)–(2.2).
- Acceptance: State the energies per unit reference volume. With $E=(F^{\mathsf T}F-I)/2$ and $J=\det F>0$, use $W_{\rm old}=K(\operatorname{tr}E)^2/2+\mu\|\operatorname{dev}E\|^2$ and $W_{\rm NH}=\mu[\operatorname{tr}(F^{\mathsf T}F)-3]/2+g(J)$. Use the three-dimensional deviator and Frobenius norm. Identify the distinction from the $J^{-2/3}$ invariant and omit viscosity.
- Acceptance: Give an explicit calibrated $g$. Check $g(1)=0$ as the energy-zero convention, $g'(1)=-\mu$ from zero stress, and $g''(1)=K+\mu/3$ from the full second variation. For an arbitrary gradient increment, compare both quadratic energies and their common kinetic density. Selected resting wave speeds alone leave this check incomplete.
- Depends on: REQ-001

### REQ-003 — Hold deformation fixed and calculate the support

- Requirement: Compare the two materials at the same prescribed homogeneous $F$ and calculate each law’s stress and supporting traction.
- Source: Brief §3, “Compare the same deformation, with separately calculated support forces.” Control source specification.
- Acceptance: Give a compatible affine placement with positive $J$. For each law verify constant nominal stress $P$, bulk balance, and the corresponding traction $PN$ for a reference boundary normal $N$. Specify the physical support and the region and time over which the wave readout is valid, including any exclusion of boundary reflections.
- Depends on: REQ-002

### REQ-004 — Justify an open domain and local evolution

- Requirement: Establish a common, nonempty neighborhood of $I$ in the space of three-dimensional positive-determinant deformation gradients on which the comparison has physical meaning.
- Source: Brief §§3, 5–6. Control finding and its adverse stability check in Verification.
- Acceptance: Give analytic bounds or inequalities tied to the actual parameters and energies. Cover arbitrary directions and gradients in the neighborhood, including simple shear and unequal stretches. Bound all three acoustic stiffnesses away from zero and separate the compression-connected branch wherever that identification is used. Locate each robustness control within a common admitted domain.
- Acceptance: Justify local evolution for sufficiently small compatible disturbances by an argument or a theorem with its regularity, initial-data and support hypotheses checked. State how compatibility and positive $J$ persist for the claimed time. Distinguish that result from acoustic positivity. For the additive law, assess the sufficient condition $g''(J)>0$ on the selected neighborhood.
- Depends on: REQ-002, REQ-003

### REQ-005 — Derive the three-mode characteristic equation in both frames

- Requirement: Determine the full three-component acoustic symbol for arbitrary wavefront direction and admitted homogeneous $F$. Identify the three branches and give the additive model’s all-direction eigenspaces and exact characteristic factors.
- Source: Brief §§4–5, 7–9. Control finding and Direction table.
- Acceptance: Starting from the energies, retain prestress terms and identify the control branches on their claimed domain. For the additive law, set $u=F^{-\mathsf T}\xi$ for any nonzero material covector $\xi$. Test the identity $Q_R(\xi)=\mu|\xi|^2 I+J^2g''(J)uu^{\mathsf T}$ and the resulting factorization into a repeated shear quadratic and a longitudinal quadratic. Give the scope of any correction.
- Acceptance: For a unit current normal $n$, transform the covector, stiffness and mass density together, with $B=FF^{\mathsf T}$ and $\rho_{\rm cur}=\rho_0/J$. Test $Q_E(n)=\mu(n^{\mathsf T}Bn)I/J+Jg''(J)nn^{\mathsf T}$. Compare the derived wavefront-normal phase speeds with $c_T^2=\mu n^{\mathsf T}Bn/\rho_0$ and $c_L^2=c_T^2+J^2g''(J)/\rho_0$. Keep their interpretation distinct from pulse group velocity.
- Acceptance: Recover and interpret the resting gap $c_L^2-c_T^2=(K+\mu/3)/\rho_0>0$. Explain what the compression branch implies for treating the whole displacement field as a probe of a universal cone.
- Depends on: REQ-002, REQ-004

### REQ-006 — Identify two independently excitable shear polarizations

- Requirement: Determine whether the repeated shear factor carries a two-dimensional invariant plane of physical disturbances at the same event.
- Source: Brief §4, “Establish the two physical polarizations,” and §§7–9. Control source specification.
- Acceptance: Exhibit two compatible, linearly independent preparations with positive inertia and distinguishable displacement readouts. Derive their first-order volume signal $\delta J=Jp\cdot F^{-\mathsf T}\xi$ and test its vanishing for both. Identify the longitudinal polarization and how its readout differs.
- Acceptance: In the current frame test the full matrix identity $Q_E(n)P_T=q_T(n)P_T$ with $P_T=I-nn^{\mathsf T}$, $\operatorname{rank}P_T=2$ and $q_T(n)=\rho_{\rm cur}c_T^2(n)$. Any numerical comparison checks the plane independent of its chosen basis. Explain which part of the constitutive law gives the degeneracy and what the two preparations can distinguish.
- Depends on: REQ-005

### REQ-007 — Test an arbitrarily small change that can split the cone

- Requirement: Use the specific rest-matched mixture $W_\eta=(1-\eta)W_{\rm NH}+\eta W_{\rm old}$ for $0\leq\eta\leq1$ as the breaking test.
- Source: Brief §6, “Breaking test.” Control direction table.
- Acceptance: At $F=\operatorname{diag}(\lambda,1,1)$ and material normal $\xi=e_2$, use the full acoustic tensors to establish whether $e_1,e_3$ form common eigenvectors. Derive the squared phase-speed difference and test the prediction $c_{e_1,\eta}^2-c_{e_3,\eta}^2=\eta\mu(\lambda^2-1)/\rho_0$. Justify any interpolation of eigenvalues from that eigenbasis.
- Acceptance: Verify the resting calibration throughout the mixture. Check $\eta=0$, the earlier $\eta=1$ control, and nonzero strains on both sides of rest in the shared stable domain. State whether arbitrarily small $\eta>0$ splits the polarizations in the specified direction.
- Depends on: REQ-004, REQ-005, REQ-006

### REQ-008 — Test a constitutive change that preserves the cone

- Requirement: Change the volume-only energy within the additive family while retaining rest calibration and admissibility, and determine the effect on each mode at fixed $F$.
- Source: Brief §6, “Preservation test,” and §9.
- Acceptance: Supply a nontrivial calibrated variation. Check the transverse plane and eigenvalue across the admitted directions and exhibit an admitted deformation where the longitudinal response changes. Explain separately what survives a background change, a change within the additive family, and the mixture in REQ-007. Limit claims of sufficiency or failure to the classes actually tested.
- Depends on: REQ-005, REQ-006, REQ-007

### REQ-009 — Test whether the shear metric is intrinsically flat

- Requirement: Determine whether the shared shear cone has a flat representative when the material parameters are constant, reference geometry is Euclidean, time is the supplied material clock, and the placement is smooth and compatible.
- Source: Brief §7, “Why a deformed-looking metric can remain flat.” Reconstruction proposal.
- Acceptance: Derive the material shear characteristic and test the candidate $-\omega^2+c_0^2|\xi|^2=0$, where $c_0^2=\mu/\rho_0$. Relate it to the covariant representative $h_T=-c_0^2dt^2+dX^{\mathsf T}dX$.
- Acceptance: For a local placement $x=\chi(t,X)$ with $F=D_X\chi$, $J>0$ and $v=\partial_t\chi$, use $dX=F^{-1}(dx-v\,dt)$ to transform both metric and cone. Test $h_T=-c_0^2dt^2+(dx-v\,dt)^{\mathsf T}B^{-1}(dx-v\,dt)$ and the characteristic $-(\omega-v\cdot k)^2+c_0^2 k^{\mathsf T}Bk=0$ for current covector $k$.
- Acceptance: Give an invariant curvature argument, such as identifying the metric as the pullback of the material representative by the inverse placement. Explain how direction-dependent phase speeds measured with laboratory rulers can coexist with zero Riemann curvature. State separately the kinematic conditions for the coordinate identity and the dynamical conditions for a physically admitted background.
- Depends on: REQ-005, REQ-006

### REQ-010 — Determine what independent scale can recover

- Requirement: Assess the class of four-dimensional metrics obtainable from the shear cone and one positive scalar normalization, and compare it with GR targets having nonzero Weyl curvature.
- Source: Brief §7, “What an independent scale could change.” Reconstruction proposal and source assessment.
- Acceptance: Identify what the cone fixes up to a smooth positive factor. Explain how an independently calibrated four-volume density could fix that factor and which physical measurement would still need independent justification.
- Acceptance: If REQ-009 establishes a flat representative, test whether a varying conformal factor can introduce nonzero Riemann curvature while the Weyl tensor still vanishes. State the resulting obstruction or a supported correction with the exact assumptions and target class. Separate this reconstruction limit from a claim about GR or other source laws.
- Depends on: REQ-009

### REQ-011 — Make the calculations and reviews independently inspectable

- Requirement: Support the scientific conclusions with separate derivations from the frozen laws, reproducible checks and attributable mathematical, physical and geometric assessments.
- Source: Brief §§4, 8–9. Verification and Project standards.
- Acceptance: Compare the full tensor obtained from differentiating the first Piola stress with that obtained by the rank-one second variation of the energy. On the energy route, check the affine determinant identity $\det(F+s\,p\otimes\xi)=J(1+s\,p\cdot F^{-\mathsf T}\xi)$. Preserve initial derivations before comparison, disclose common inputs and prior exposure, and resolve or delimit disagreements on the same version.
- Acceptance: Supply rerunnable checks with inputs, expected controls and observed outputs for indexing, density conversion, eigenspaces and limiting cases. Justify any claim of exact arithmetic. For a logarithmic $g$, differentiate analytically before exact rational evaluation or label a numerical derivative as approximate. The old cubic-stress and quartic-energy sampling argument applies only where its polynomial-degree premise holds.
- Acceptance: Mathematical review addresses factorization and the domain, physical review addresses loading, preparations and readouts, and geometry review addresses curvature and normalization. Record what each actually checked and the disposition of material objections. Any optional formal check identifies the precise identity and its coverage.
- Depends on: REQ-001

### REQ-012 — State what a deeper source model must explain

- Requirement: End the finding with a source-level question that follows from the supported constitutive and geometric results.
- Source: Brief §§9–10. Reconstruction proposal and Control finding.
- Acceptance: If the proposed identity survives, name the physical assumption that would have to force $Q_E(n)=a(F,n)I+b(F)nn^{\mathsf T}$. Frame the test for a genuinely separate field on the same events with its own state, preparation, readout and derived propagation equation. A prescribed metric in that field’s kinetic term would leave the origin of common coupling open.
- Acceptance: If the conformal-flatness restriction holds, specify what sort of additional source structure a later investigation would need to justify, including its dynamics and admissibility. If the study corrects or leaves open a premise, state the next discriminating question supported by that outcome.
- Depends on: REQ-006, REQ-007, REQ-008, REQ-010

### REQ-013 — Deliver one readable, reproducible successor finding

- Requirement: Deliver a single editable Typst research note and its reviewed local PDF, accompanied by the evidence needed to reproduce and interpret the comparison.
- Source: Brief §§8–9. Project standards and Verification.
- Acceptance: A reader can identify what was supplied, held fixed and varied, the three modes, the mechanism and its limits, the two robustness controls and the geometric conclusion. The note connects those claims to derivations, executable checks and version-specific reviews. The existing publication route records the source, successful build, and review of every page of the matching PDF.
- Acceptance: Report a verified mechanism and limits, a supported correction, or a precisely located unresolved scientific obligation. For an unresolved result, show the attempted check, its evidence, the surviving conclusions and what would decide the outstanding point. Label that note as an unresolved research finding. Identify the effect on the next research decision. Distinguish analytic, computational, formal and experimental support according to what was actually obtained.
- Depends on: REQ-007, REQ-008, REQ-009, REQ-010, REQ-011, REQ-012

## Decisions

- The additive three-dimensional conservative family and the mixed-energy breaking test are fixed by Brief §§2 and 6. The local comparison establishes what this choice explains. The cited simple-shear literature supplies precedent for the material behavior.
- Brief §§3 and 6 give examples with $g(J)=-\mu\log J+(K-2\mu/3)(J-1)^2/2$ and $g_\zeta(J)=g(J)+\zeta\mu(J-1)^4$, $\zeta\geq0$. An explicit alternative must satisfy the same calibration and test the same mechanism. For the logarithmic example $g''(J)=\mu/J^2+K-2\mu/3$ can lose positivity away from rest when $K<2\mu/3$.
- Brief §§3, 5, 8 and 9 leave the support realization, sufficient neighborhood, applicable local-evolution theorem, check implementation and optional narrow formal proof to the study. Their physical assumptions and actual coverage must be inspectable. The all-direction identity requires analytic evidence. Selected directions serve as controls.
- Brief §9 makes a well-documented correction or unresolved scientific obligation a valid outcome. The displayed predictions define what to test. This document records the requirements for a future study. Planning, execution and external distribution each require separate authority.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
