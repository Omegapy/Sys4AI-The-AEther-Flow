---
schema_version: 2
trd_id: "TRD-20261125-6B4C68D1"
title: "Robustness of shear propagation under homogeneous uniaxial prestrain"
slug: "robustness-of-shear-propagation-under-homogeneous-uniaxial-p"
created_at: "2026-11-25T16:37:36-07:00"
updated_at: "2026-11-25T16:39:45-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The user explicitly approved revision 1 as the requirements baseline and requested trd_done."
---

# Task Requirement Document: Robustness of shear propagation under homogeneous uniaxial prestrain

## Destination

Determine whether the two shear polarizations that share a wavefront cone at unstrained rest still do so when the same elastic material is stretched or compressed along one axis. Give the answer for every wavefront normal in a justified neighborhood of rest, explain any surviving equality, and state what the result implies for a shared effective geometry.

## Captured user intent

The reviewed rest-state investigation compared compression with shear while varying the bulk modulus. This successor compares the two branches that continuously approach the resting shear modes. Only the background deformation varies. An oblique mode can acquire a volume response and still be shear-connected in this sense.

The supplied brief predicts equality in every direction at rest and only on the stretch axis at nearby nonzero strain. It also predicts opposite speed orderings under stretch and compression. These predictions and the proposed factorization must be tested independently. A contrary result supported by the frozen equations belongs in the finding. Any unresolved claim must be named with its missing evidence.

## Context and sources

- **Brief.** The user-supplied prestrain study recommendation of 25 November 2026, §§1–8 and “Recommended assignment for the local agent.” Attachment SHA-256 **537cfe2bef0d11d6aad852cff09ad96b53fd8721580874f54bb773965ba89f63**. Its project snapshot is commit **4552cc7ed52157570b014acec51d7f8aebb364bb**.
- **Model and rest result.** The model specifies material time, Euclidean reference and placement spaces, one displacement field, inertia and stored energy. At unstrained rest the two shear modes have squared speed $\mu/\rho$ and compression has squared speed $(K+4\mu/3)/\rho$. These are internally reviewed local results. The smooth four-dimensional arena alone supplies none of these propagation laws. [Source specification](../Research/Problems/two-signal-propagation/source-spec.md) · [Rest-state finding](../Research/Problems/two-signal-propagation/scientific-finding.md) · [Earlier ontology assessment](../Verification/independent-scientific-review/TASK-20261125-B4465D05/manager/assessment.md)
- **Predecessor evidence.** The note gives the near-rest local evolution argument. The verification and review records identify its assumptions, exact computations, assessment limits and formal status. The completed predecessor is TASK-20261125-B6175EB3. [Editable note](../Research/Problems/two-signal-propagation/note.typ) · [Verification](../Research/Problems/two-signal-propagation/verification.md) · [Scientific review](../Research/Problems/two-signal-propagation/review.md) · [Task index](../Tasks/INDEX.md)
- **Method references from the brief.** Destrade and Ogden give the general incremental elasticity framework. The two analogue-gravity papers provide context for characteristic factorization and for the distinction between wave propagation and gravitational dynamics. [Destrade and Ogden](https://arxiv.org/abs/1302.4556) · [Barceló, Liberati and Visser](https://arxiv.org/abs/gr-qc/0111059) · [Visser, Barceló and Liberati](https://arxiv.org/abs/gr-qc/0111111)

## In scope

One local study of the fixed source at $F_0=\operatorname{diag}(\lambda,1,1)$ for positive $\lambda$ near 1. Its record covers the admitted backgrounds, all three physical modes of the incremental equation, the equality and ordering of the shear-connected pair, and the shape and physical meaning of their characteristic surfaces.

## Out of scope

Changes to the constitutive law or its constants to restore agreement, a survey of other laws, and a large-strain phase diagram. Constructing a new protection mechanism, independent matter sectors, interval calibration, physical clocks, observers and gravitational dynamics are later research. A manuscript-family rebuild, external publication and reopening unrelated historical GR or proper-time proofs are outside this study.

## Task requirements

### REQ-001 — Fix the source and the two probes

- Requirement: Specify one law and one measurement setup for the whole family of backgrounds.
- Source: Brief §§1–2 and closing assignment. Model and rest result.
- Acceptance: The source-state specification fixes $E=(F^{\mathsf T}F-I)/2$, the existing stored energy $W=\tfrac12K(\operatorname{tr}E)^2+\mu\|\operatorname{dev}E\|^2$, kinetic term $\tfrac12\rho|v|^2$, and arbitrary fixed $K,\mu,\rho>0$. It identifies $\rho$ as the reference density and specifies material time, reference structures, shared event $(t,X)$, polarization preparations and readouts.
- Acceptance: The specification identifies $\lambda$ as the only varied input, the state and disturbance regime to be justified, and the stopping conditions. The compression-connected mode remains in the field equation.
- Depends on: None.

### REQ-002 — Admit the constrained uniaxial background

- Requirement: Establish that the strained material patch is a compatible stationary solution with a physical loading interpretation.
- Source: Brief §4A. Model and rest result.
- Acceptance: Exhibit the affine placement, zero velocity, positive Jacobian, initial compatibility, second Piola–Kirchhoff stress $S_0$ and nominal stress $P_0=F_0S_0$. Check the full balance $\operatorname{Div}P_0=0$ and identify the lateral stresses that holding two dimensions fixed can generate.
- Acceptance: Justify either an interior patch with compatible data before boundary influence, or finite boundaries that maintain the prescribed deformation and stress. A free-sided uniaxial stress calculation applies only if its boundary assumptions are met.
- Depends on: REQ-001

### REQ-003 — Derive the full incremental acoustic tensor

- Requirement: Derive the three-component principal symbol from the frozen equations at the strained state.
- Source: Brief §§3 and 4C. Model and rest result.
- Acceptance: Starting from $y(t,X)=F_0X+\varepsilon w(t,X)$, linearize in disturbance amplitude $\varepsilon$ at fixed $\lambda$. Show both terms in $\delta P=(\delta F)S_0+F_0\,\delta S$. Identify the dropped amplitude orders and distinguish any later expansion in $\lambda-1$.
- Acceptance: Give the full acoustic tensor $Q(n)$ for any unit material normal $n$, its eigenproblem $Q(n)p=\rho c^2p$, and its reduction by axial symmetry to one out-of-plane polarization and a coupled in-plane block.
- Acceptance: With $d=\lambda^2-1$, $\alpha=K-2\mu/3$ and $\beta=K+\mu/3$, the brief proposes $Q(n)=\tfrac{d}{2}(\alpha+2\mu n_x^2)I+\mu F_0F_0^{\mathsf T}+\beta(F_0n)(F_0n)^{\mathsf T}$. Check it against the derived tensor and explain any difference.
- Depends on: REQ-001, REQ-002

### REQ-004 — Justify one strain range for the wave experiment

- Requirement: Establish a nonzero, two-sided strain interval around rest where all directions support stable wave propagation and the branch labels used in the comparison are valid.
- Source: Brief §§4B, 6 and 7. Predecessor evidence, “Why the local evolution exists.”
- Acceptance: Give a material-dependent interval and prove $Q(n)\succeq mI$ with $m>0$ uniformly in $n$ and in that interval. Control the separation from the compression-connected branch. Every reported pulse example must lie in its stated regime.
- Acceptance: Check the compatible-data, regularity and near-rest hypotheses of a local well-posed evolution argument. Restrict the interval or the data if needed. Distinguish this argument from the strong ellipticity bound.
- Depends on: REQ-002, REQ-003

### REQ-005 — Identify all modes and what each probe measures

- Requirement: Determine each branch's eigenvalue, polarization or eigenspace, first-order volume response and limiting mode at rest.
- Source: Brief §§2, 3 and 4D. Model and rest result.
- Acceptance: Recover the two shear eigenvalues $\mu$ and the compression eigenvalue $K+4\mu/3$ at $\lambda=1$. Track the branches by continuity and describe the common polarization subspace at a degeneracy.
- Acceptance: For a rank-one increment $p\otimes n$, evaluate $\delta J=J\,p\cdot F_0^{-\mathsf T}n$ on the polarizations. Identify which modes are dilation-free, whether the oblique in-plane response mixes shape and volume change, and when a zero-dilation preparation isolates an eigenmode.
- Depends on: REQ-003, REQ-004

### REQ-006 — Classify shear agreement for every direction

- Requirement: Give an analytic classification of equality and strict speed ordering on the admitted interval, with the symmetry reason for any degeneracy.
- Source: Brief §§2, 3, 5 and 6.
- Acceptance: A table covers rest, stretch and compression for parallel, antiparallel and every nonaxial material normal. For each case it identifies equal speeds or which polarization is faster. Identify which rotations preserve both the strained background and the chosen normal, and why those rotations do or do not enforce polarization equality.
- Acceptance: With $\theta$ measured from the stretch axis and $H$ the out-of-plane eigenvalue, test $\det(Q_{\mathrm{plane}}-H I_2)=\mu(K+\mu/3)(\lambda^2-1)\sin^2\theta$. Test the predicted faster in-plane shear branch under extension and slower branch under compression off axis. For waves normal to $y$, recover or correct $c_x^2-c_z^2=(\mu/\rho)(\lambda^2-1)$, where $x,z$ label displacement polarizations.
- Acceptance: Show why the classification exhausts the sphere of normals. Distinguish intersection along selected normals from equality of entire characteristic surfaces. A counterexample suffices to disprove global equality, while the table requires the all-direction argument.
- Depends on: REQ-004, REQ-005

### REQ-007 — Compare the same events and wavefronts

- Requirement: Use common coordinates, time orientation and event identification for both probes and distinguish wavefront normals from pulse trajectories.
- Source: Brief §4E and §6, “Representation consistency.” Model and rest result.
- Acceptance: State the material-coordinate convention for phase speed. Show one worked consistency check under change to spatial coordinates, transforming both probes and their readouts, $\xi_{\mathrm{sp}}=F_0^{-\mathsf T}\xi_{\mathrm{ref}}$, $\rho_{\mathrm{cur}}=\rho/\lambda$, and the elastic coefficients together. The same-event characteristic comparison must agree in both descriptions.
- Acceptance: Report ordering for wavefront normals. Any additional statement about rays, group velocity or energy transport has its own derivation. A separate rescaling for each polarization cannot establish equality.
- Depends on: REQ-001, REQ-003

### REQ-008 — Determine which sheets admit a metric description

- Requirement: Establish the factorization of the physical characteristic determinant needed to interpret each branch and any claimed common cone.
- Source: Brief §§4F, 5 and 6. Method references on normal modes.
- Acceptance: Test the proposed out-of-plane factor $-\rho\omega^2+(\mu+\alpha d/2)|\xi|^2+\mu d\,\xi_x^2$. Determine whether the sheets of the remaining quartic are null sets of Lorentzian quadratics in the full wavefront covector $(\omega,\xi)$. State the applicable parameter and strain conditions, including degeneracies or exceptions. A metric claim requires the quadratic form, its signature and the portion of the characteristic set it describes.
- Acceptance: Distinguish a general characteristic sheet, distinct quadratic factors and a repeated common factor. Justify any nonquadratic conclusion algebraically across directions. A square root in the speed formula or angular variation by itself does not settle factorization.
- Depends on: REQ-003, REQ-004, REQ-005, REQ-007

### REQ-009 — Reproduce the decisive identities by a second route

- Requirement: Supply a reproducible exact calculation that derives the acoustic response independently from the stored energy.
- Source: Brief §§3 and 6, “Use genuinely different verification routes.”
- Acceptance: Compare nominal-stress differentiation with an independent differentiation of $W$, for example the second variation along $F_0+s\,p\otimes n$ giving $p^{\mathsf T}Q(n)p$. Include the executable calculation, exact inputs, run command and expected output. Re-evaluating a supplied speed formula alone cannot check the derivation.
- Acceptance: The checks cover rest, the axial eigenspace, perpendicular splitting with both strain signs, and eigenvectors and the determinant identity at an exact oblique normal such as $(3/5,4/5,0)$. They also check the uniform stability bound, reference/spatial consistency and claimed factorization. Any numerical plots illustrate the analytic result.
- Depends on: REQ-001

### REQ-010 — Preserve independent mathematical and physical assessments

- Requirement: Obtain separate first derivations from the same frozen source and research question, then review the exact study candidate against both.
- Source: Brief §6, “Preserve independent first assessments.” Predecessor evidence, scientific review.
- Acceptance: Preserve each first assessment before its author compares it with the candidate or the other assessment. The mathematical assessment covers differentiation, spectra, degeneracies, inequalities and factorization. The physical assessment covers loading, admissibility, preparation, conventions, approximations and interpretation.
- Acceptance: The synthesis identifies the reviewed version, records disagreements and their disposition against equations or evidence, and discloses shared models, project context or prior exposure that limits independence. An unresolved material objection limits the finding.
- Depends on: REQ-001

### REQ-011 — State the consequence for Æther-Flow

- Requirement: Explain what the verified comparison permits this elastic source to say about shared propagation across states, and state the requirement it leaves for a future model.
- Source: Brief §§5, 7 and 8. Model and rest result.
- Acceptance: State whether the two shear-connected branches share an entire characteristic surface at each admitted state arbitrarily close to rest. Give the domain and limits of the conclusion. The shear pair consists of two polarizations of one displacement field. The earlier compression/shear separation still matters. Different acoustic sheets are compatible with an underlying spacetime geometry. The construction assumes material time and Euclidean spatial structures.
- Acceptance: State the future target of an independently motivated symmetry, constitutive identity or constraint yielding a common Lorentzian factor at each state on an open set of admitted backgrounds. A repeated factor must carry the intended independent modes in a well-posed evolution. The metric may vary with state. Imposing identical probe operators assumes the equality to be explained. Any restriction on backgrounds needs dynamical preservation and compatibility with the probes.
- Depends on: REQ-006, REQ-008, REQ-009, REQ-010

### REQ-012 — Deliver a readable, reproducible local study

- Requirement: Deliver one new or clearly versioned successor research record that a reader can follow from the frozen source to the reviewed finding.
- Source: Brief §§1, 6 and 7 and closing assignment. [Research policy](../Policies/physics-research.md) · [Publication policy](../Policies/physics-publication.md)
- Acceptance: The packet contains the source-state specification, a short editable Typst note and its checked PDF, the classification table, the exact calculation and its reproduction instructions, and both assessments with their synthesis. Inspect all rendered pages of the delivered PDF for readable equations, tables, citations and any figures.
- Acceptance: A narrow finding update cites the exact reviewed version, states what was established and what remains open, and closes at the future source-model requirement. Preserve the reviewed rest-state record and identify the evidentiary status of every successor claim.
- Depends on: REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011

## Decisions

- The brief requires a sufficient interval, leaving its proof and exact width to the study. With $d=\lambda^2-1$, $\beta=K+\mu/3$ and $\gamma=K+4\mu/3$, it proposes $|d|\le\min\{\mu/(\gamma+2\mu),\beta/(2\gamma)\}$ as a candidate acoustic bound. Its example $K=100\mu$, $\lambda=0.99$ is a diagnostic for loss of positivity. A fixed percentage alone cannot establish the disturbance regime.
- The interior patch and a correctly loaded finite body are alternative ways to admit the same deformation. The record layout and choice of exact algebra tools are open within the deliverables above. The governing test is reproducibility from the frozen law.
- Angle plots and a focused Lean check are optional. Any Lean claim must identify exactly what was checked. After acceptance, a separately versioned Foundations summary is possible under its own authority. The local Typst note and its inspected PDF satisfy the manuscript deliverable. [Existing working Foundations successor](../aether-flow-ontology/publication/research-successors/two-signal-propagation/v1/part-0001.typ)
- This capture concerns the requirements document. Planning, research execution and publication have separate authorization.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
