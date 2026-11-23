#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/proper-time.typ": proper-time-equation

#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": Sub, PhiSrc, dd
#import "/aether-flow-ontology/publication/shared/benchmark-scope.typ": adopted-spacetime-conventions, clock-coordinate-components
#import "/aether-flow-ontology/publication/shared/source-boundary.typ": arena-definition, unresolved-flow-definition
#import "/aether-flow-ontology/publication/shared/research-protocol.typ": audit-and-construction, outcome-definitions
#import "/aether-flow-ontology/publication/shared/dark-energy-specification.typ": dark-energy-specification

#let anchor(name) = [#metadata(name) #label(name)]
#let display(body) = block(breakable: false, above: 1.0em, below: 1.0em, body)
#let equation-ref(name) = [(#ref(label(name), supplement: none))]
#let ddot(body) = math.accent(body, "̈")

// begin:S-aim
// begin:S-abstract
#let flagship-abstract = [
  #anchor("S-abstract")
  The Æther / Æther-flow proposal seeks a physical account of spatial and temporal organization through intrinsic ordered motion in a proposed four-dimensional substrate. Its mathematical starting point is a smooth four-dimensional arena and an untyped placeholder for source order or evolution. General relativity (GR) supplies a separately adopted quantitative benchmark in which observer congruences give flow an effective meaning. This distinction defines two research questions. Can a specified source recover relativistic structure, and can an AI-assisted research system produce independently checkable evidence about that question? The article specifies the comparison model, distinguishes fixed-assumption audits from constructions with additional premises, and proposes an evaluation protocol based on new inspectable results, independent checks and controlled comparisons. Source derivation, universal impossibility, and measured model performance remain open.
]
// end:S-abstract

#show: paper.with(
  title: "Æther-flow as an Interpretation\nof General Relativity",
  subtitle: "Source assumptions, observer geometry, and the explanatory gap",
  short-title: "Synthesis",
  abstract: flagship-abstract,
)

#set par(spacing: 0.65em, leading: 1.05em)

*Research edition.* The effective calculations use adopted GR. Scoped checks and open proof or specification duties are identified individually in the associated correspondence. The AI evaluation is proposed.

#reading-navigation("e340dc1ed9f38e474065c54bfaa518b6", "aether-flow-exact-closure-flagship-article", 1, 1, [Æther-flow as an Interpretation of General Relativity], ("../../../publication/human-readable-r2-g2/task-space/sci", "entific-correction-g3/aether-flow-exact-closure-flagship", "-article/e340dc1ed9f38e474065c54bfaa518b6/guide.md"))

What does the adopted GR model explain, and what evidence would advance the open source question or assess the proposed AI-assisted method?

#source-and-benchmark

Readers need the Lorentzian metric, field equations and observer congruences. The paper introduces exact closure and the evaluation terms used in the protocol. Exact closure fixes the adopted model. The evaluation protocol describes proposed checks and controls.

#outline(depth: 1, title: [Contents])

= The proposal and its central distinction <S-aim>

GR describes spacetime geometry and its relation to matter. The Æther / Æther-flow framework asks whether an independently specified source organization can account for the spatial and temporal relations in that description. Such an explanation needs source objects, laws or constraints, and a demonstration that the stated operational content follows. The present source proposal leaves those steps open. Its quantitative model begins by adopting GR.

The effective equations agree with Einstein's equations by choice. That agreement supplies a comparison target. A missing derivation also leaves the possibility of a compatible completion open. A valid obstruction within an explicitly defined class would be a useful result both for the physical question and for the assessment of the reasoning that produced it.

#anchor("S-family-context")
The action variation, perturbative mode count, operational limits, and congruence calculations belong to inherited GR. The eight standalone expositions have distinct roles and also appear as chapters of the comprehensive manuscript. This synthesis puts the conceptual account and the evaluation protocol alongside that technical work.
// end:S-aim

// begin:S-source

#anchor("S-reading-path")
Read the source section for what the proposal supplies, the effective-model sections for what follows after adopting GR, and the final sections for how to assess a source result. A reader who wants to reproduce a calculation can follow the reading guide to the full arguments in _Dynamics_, _Consistency_, _Geometry_, and _Relativistic Recovery_. The guide identifies each section by title and source label. The coordination and record-keeping system used for the study belongs to the research method. The source ontology in this article is the physical proposal.

= What is assumed about the source <S-source>

#arena-definition
The source arena #Sub and the effective spacetime $M$ enter at different levels of the proposal. Dimension and smooth structure are assumptions. A smooth four-dimensional arena witness does not establish source topology, dynamics or recovery. The current arena candidate retains an independent strict closure duty.

#unresolved-flow-definition
The placeholder therefore leaves open even the choice among a one-parameter flow, a vector field, a stochastic process or a generator. No source parameter has been identified with physical time. A future specification needs a state or process, its order carrier and admissible transformations, and the rules connecting it to observations.

#anchor("S-source-experience")
Intrinsic ordered motion is the proposed physical mechanism. It would generate the metric used for spatial and temporal measurements by observers who belong to the same underlying reality. Experienced three-dimensional space and S-time express two intended outcomes. The spatial construction still needs an actual slice, embedding, foliation or operational reconstruction. The account of S-time still needs an order domain and calibrated, monotone clock rule. Ordered change, measured duration and subjective temporal experience pose distinct questions. _Foundations_ separates these commitments from the missing source-to-metric, observer and measurement maps.
// end:S-source

= A definite effective gravitational model

// begin:S-model
== Fields and equations <S-model>

#adopted-spacetime-conventions
Take $c>0$, $G>0$, a constant $Lambda$, and specified ordinary matter fields $psi$. With the physical matter action $S_(m) lr([g, psi])$, the adopted action is
#display[$ S_(upright("eff")) [g, psi] = frac(c^3, 16 pi G)
  integral_M dd^4 x sqrt(-g) (R - 2 Lambda) + S_(m) lr([g, psi]). $ <eq:SeffLambda>]
In the volume factor, $g$ denotes the metric determinant. $R$ and $Lambda$ have units of inverse length squared. With the length-valued measure and the factor $c^3/(16 pi G)$, the integral has units of action. Setting $Lambda=0$ gives
#display[$ S_(upright("eff")) lr(|)_(Lambda=0) = frac(c^3, 16 pi G)
  integral_M dd^4 x sqrt(-g) R + S_(m) lr([g, psi]). $ <eq:Seff>]

#anchor("S-variation")
Vary the inverse metric on the matter shell. The stress convention and bulk metric equation are
#display[$ T_(mu nu) = -frac(2 c, sqrt(-g)) frac(delta S_m, delta g^(mu nu)),
  quad G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^4) T_(mu nu). $ <eq:Einstein>]
For arbitrary compactly supported metric variations the integrated divergence gives no boundary contribution. The curvature and volume variations contribute $c^3 (G_(mu nu)+Lambda g_(mu nu))/(16 pi G)$ to the coefficient of $sqrt(-g) delta g^(mu nu)$. The matter term contributes $-T_(mu nu)/(2 c)$. Localized stationarity sets the combined coefficient to zero, yielding the bulk equation under these assumptions. A finite-boundary variational problem needs its own compatible action, allowed variations and boundary data. The admitted component checks leave separate duties for the action domain and density, the stress functional derivative, the geometric variation identity, the local inference from stationarity, and the finite-boundary cancellation.

#anchor("S-coefficient-reasoning")
The determinant variation supplies the term proportional to the metric. Metric compatibility puts the contracted connection variation in divergence form. Compact support in the interior lets that divergence integrate to zero. To obtain a pointwise classical statement, the coefficient must be continuous and each independent symmetric component must admit localized test variations. A nonzero component then has fixed sign near some point. A nonnegative test supported there would make the first variation nonzero. With the pointwise coefficient set to zero, dividing by $c^3/(16 pi G)$ gives the coupling as the ratio $[1/(2 c)]/[c^3/(16 pi G)]=8 pi G/c^4$. The same nonzero prefactor establishes the converse at the coefficient level. The retained Lean calculation uses independent real component slots and nonzero $c$, $G$, and a real $pi$ argument. _Dynamics_ gives the determinant, curvature, and stationarity steps and separates the weak statement from the classical one. The geometric and finite-boundary obligations retain their own formal status.

// end:S-model

// begin:S-modes
#anchor("S-modes")
Equation #equation-ref("eq:SeffLambda") contains the metric and the specified matter fields. It introduces no independent #PhiSrc variation, coupling parameter or extra source-flow gravitational mode. The regular local Arnowitt–Deser–Misner (ADM) count assumes four independent first-class constraints and a regular gauge quotient. They remove eight of the twelve gravitational phase dimensions, leaving four phase dimensions or two configuration degrees of freedom per point @ADM1962. The local count still needs the constraints and regularity in the actual quotient.

#anchor("S-tt-count")
In the distinct linear Minkowski vacuum calculation a nonzero plane wave along the third spatial axis has transverse-traceless (TT) amplitudes with opposite transverse diagonal entries and one independent transverse off-diagonal entry. These are the two radiative polarizations in that sector. The checked finite constraint candidate does not settle the full amplitude correspondence or remove matter modes. An undefined source theory has no mode count here.
// end:S-modes

// begin:S-measurements
== Operational meaning <S-measurements>

#block(sticky: true)[For standard Maxwell light in vacuum geometric optics, the leading phase covector is null. Its metric dual $k$ is tangent to the ray,]
#display[$ g_(mu nu) k^mu k^nu = 0. $ <eq:null>]
Symmetry of the phase Hessian and metric compatibility then give affine null geodesic transport. The current conditional transport argument leaves the Maxwell leading-order step in its specified domain to be checked.

#anchor("S-null-reasoning")
On the region where the leading phase gradient is null, differentiating its squared norm gives $k^nu nabla_mu k_nu=0$. The torsion-free derivative of a phase gradient is symmetric, so $k^nu nabla_nu k_mu=0$. Raising the index by metric compatibility gives the ray equation. This argument starts where the Maxwell approximation supplies the null relation. It leaves that approximation's field-theoretic justification to the adopted matter model.


#anchor("S-ideal-clock")
An ideal clock on a future timelike worldline measures the positive proper-time increment,
#display[#proper-time-equation("eq:tau")]
Integrating the positive root gives elapsed duration. The current positive-reparametrization candidate assumes the stated derivative, continuity, orientation and integrability conditions. Strict closure and general piecewise and inverse-clock correspondence remain open. Both measurement relations depend on the standard locally Lorentz-invariant matter laws used to model the light and clock @Carroll1997. Metric-only coupling by itself leaves the characteristics and stability of arbitrary matter actions to be checked.
// end:S-measurements

// begin:S-equivalence
#anchor("S-equivalence")
The benchmark agrees with the corresponding GR model when the matter and constants, admissible solutions, initial and boundary data, and measurement procedures coincide. The conditional transport argument compares observables at common data and probes via corresponding admissible states. The checked state-equivalence construction transfers admissibility and evaluation by the inverse map. A physical comparison still needs the actual correspondence of models, data, state restrictions and measurement rules.

#anchor("S-matched-state-reasoning")
Fix the input data and the physical probe. A supplied state equivalence sends an admissible state to a corresponding state. Pulling the second evaluation back through the inverse gives the original observed value. Starting with an admissible state of the second presentation and applying the inverse gives the reverse inclusion of attainable values. Thus the observation ranges coincide for that input and probe. A concrete reconstruction must still provide the state and measurement correspondence and justify the shared admissible domain.


The proposed source explanation would recover the common metric and its coupling to measuring systems without an additional direct flow force. A source constraint that restricted the allowed GR solutions would change the comparison. Metric-only matter coupling also leaves preferred structure possible through changed gravitational laws or admissible solutions. These are checks on a future reconstruction. The present exact agreement follows from the matching effective model.
// end:S-equivalence

// begin:S-lambda
== Cosmology without a new source law <S-lambda>

For constant $Lambda$, moving the term in #equation-ref("eq:Einstein") to the matter side gives the equivalent vacuum stress
#display[$ T^( (Lambda) )_(mu nu) = -frac(Lambda c^4, 8 pi G) g_(mu nu). $ <S-vacuum-stress>]
The same component is counted once, on the selected side. This rearrangement retains the normalization of the physical stress.
#dark-energy-specification
// end:S-lambda

// begin:S-acceleration
#anchor("S-acceleration")
In a Friedmann–Lemaître–Robertson–Walker (FLRW) model, let $a(t)>0$ be the scale factor in comoving proper time. The density $rho$ is mass-equivalent and $p$ is pressure for the non-$Lambda$ comoving perfect fluid. With $H=dot(a)/a$ and $theta=3 H$, differentiating the expansion and applying the adopted Ricci contraction in the Raychaudhuri equation yields
#display[$ frac(ddot(a),a) = -frac(4 pi G,3) (rho + frac(3 p,c^2)) + frac(Lambda c^2,3). $ <S-flrw-equation>]
A positive $Lambda$ contributes to acceleration. The sign is positive only when $Lambda c^2 > 4 pi G (rho + 3 p/c^2)$. The companion Friedmann constraint is $H^2=frac(8 pi G,3) rho + frac(Lambda c^2,3) - frac(k c^2,a^2)$, with $k$ the spatial curvature parameter. The rate identities, actual FLRW connection and curvature, and derivation from the temporal and spatial Einstein components retain distinct formal duties. The supernova studies @Riess1998 @Perlmutter1999 and the Planck parameter analysis @Planck2018Parameters motivate the cosmological benchmark. They supply neither a source interpretation of dark energy nor a derivation of $Lambda$.
// end:S-acceleration

// begin:S-congruence
= What an observer-based flow description can explain <S-congruence>

#anchor("S-measuring-congruence")
A smooth timelike congruence fills a spacetime region with nonintersecting observer worldlines. Choose future-directed velocity $u^mu=frac(dd x^mu, dd tau)$ normalized by $g(u,u)=-c^2$.
#clock-coordinate-components
The proper-time parameter and its local inverse require their stated regularity. The measuring congruence is part of the measurement setup. A matter-selected velocity can coincide with it in a particular model. A universal preferred frame would require separate evidence. These kinematic definitions use the metric and chosen observer field independently of the Einstein field equation.

#anchor("S-projector")
The covariant rest-space tensor is
#display[$ h_(mu nu) = g_(mu nu) + frac(u_mu u_nu,c^2). $ <S-rest-tensor>]
In the Lorentzian tangent-space construction, $h^mu_nu = delta^mu_nu + frac(u^mu u_nu,c^2)$ applies to the input vector as $P(v)=v+frac(g(u,v),c^2)u$. The retained generic ordered-map declaration is a checked definition on a real vector space with a real bilinear form. It imposes neither observer normalization nor positivity on its definition. Separately checked identities give $g(u,P(v))=0$ and $P(P(v))=P(v)$ under $c>0$ and $g(u,u)=-c^2$. The covariant and mixed tensor correspondence in the Lorentzian setting, including the component, contraction and composition relations, remains publicly unverified.

#anchor("S-projector-reasoning")
In the ordered pairing $g(u,P(v))$, bilinearity in the second slot gives $g(u,v)+[g(u,v)/c^2]g(u,u)$. The normalization makes the second term $-g(u,v)$ because $c>0$ permits division by $c^2$. Applying $P$ again uses that same pairing, now zero, so there is no second correction. The normalized example $g(x,y)=-x_1 y_1+x_2 y_2$, $c=1$, $u=(1,0)$ on $bb(R)^2$ has the nonzero fixed vector $(0,1)$. It witnesses the algebraic hypotheses. The physical rest-space interpretation additionally supplies a Lorentzian metric and its normalized observer at an event. _Geometry_ gives the separate argument for raising an index and obtaining the three-dimensional positive spatial restriction.


#anchor("S-velocity-split")
Let $a_nu=u^mu nabla_mu u_nu$ and $theta=nabla_mu u^mu$. Project both derivative slots into the rest space to form $B$. Its symmetric trace-free part is $sigma$ and its antisymmetric part is $omega$. Differentiating the fixed norm makes the contraction of $nabla u$ with $u$ in its velocity slot zero. Undoing the projection in the derivative slot yields
#display[$ nabla_mu u_nu = frac(1,3) theta h_(mu nu) + sigma_(mu nu)
  + omega_(mu nu) - frac(u_mu a_nu,c^2). $ <S-congruence-equation>]
Contracting the first slot with $u$ recovers $a_nu$. The projected trace and Levi-Civita correspondence carry separate formal obligations. Expansion $theta$ is the fractional local volume rate, shear $sigma$ is anisotropic deformation, vorticity $omega$ is local twist, and $a$ measures departure from geodesic motion @EllisVanElst1999.
// end:S-congruence

// begin:S-expansion-static
#anchor("S-expansion-static")
The homogeneous and isotropic FLRW comoving congruence has $theta=3 H$ and zero shear, vorticity and four-acceleration. The spatial volume density scales as $a^3$ times a time-independent factor. Its proper-time logarithmic derivative gives $3 H$. The geometric proof of the comoving premises remains distinct from the checked rate calculation.

#anchor("S-static-support")
In a static region with metric $-N(x)^2 c^2 dd t^2 + gamma_(i j)(x) dd x^i dd x^j$ and positive differentiable lapse $N$, fixed-position observers have $u=N^(-1) partial_t$. Time independence and hypersurface normality give zero expansion, shear and vorticity. Their support acceleration is $a_mu=c^2 D_mu ln N$, where $D_mu$ is the spatially projected derivative. The two time indices of the static connection yield this logarithmic lapse gradient. Its orthonormal spatial components have acceleration units. The exact connection and projection duties remain open, and zero spatial rates leave tidal curvature possible.

#anchor("S-static-diagnostic")
_Geometry_ gives a related diagnostic with flat spatial metric and a positive twice-differentiable lapse $N(x)$ of one coordinate. The acceleration is $a^x=c^2 N'/N$. The divergence is $N^(-1) partial_x (N a^x)$, and the curvature calculation gives the same value $c^2 N''/N$ for $upright("Ric")(u,u)$. The divergence and Ricci terms cancel in Raychaudhuri's equation in this diagnostic geometry. The exact component check and the separate linear-lapse flatness claim remain open formal duties. This comparison supplies no matter solution.
// end:S-expansion-static

// begin:S-rotation
#anchor("S-rotation")
In a circular stationary-axisymmetric slicing, a zero-angular-momentum observer has $u=N^(-1)(partial_t + Omega_Z partial_phi)$ with $Omega_Z=-g_(t phi)/g_(phi phi)$ on the regular region. Its covector is $-N c^2 dd t$, with $u_phi=0$. Hypersurface normality makes the vorticity vanish. The coordinate angular velocity can still reflect frame dragging relative to an appropriate asymptotic inertial reference @Gourgoulhon2010[revised preprint, version 2, 2011]. The coordinate, observer and reference conditions are material to the comparison.

For the flat comparison, set the inertial cylindrical angle $phi_"in"=phi+Omega t$. This coordinate change produces the cross component $g_(t phi)=r^2 Omega$ with zero curvature. Observers at fixed rotating spatial coordinates rotate at rate $Omega$ relative to the inertial family at fixed $r$, $phi_"in"$ and $z$. The rotating family is timelike for $r abs(Omega)<c$. It has nonzero vorticity away from the axis for nonzero $Omega$. The geometric pullback and congruence correspondence remain distinct formal duties.
// end:S-rotation

// begin:S-wave
#anchor("S-wave")
Use the curvature convention $[nabla_mu,nabla_nu] V^rho=R^rho_(sigma mu nu)V^sigma$. Shear measures a first derivative of the observer field. The electric Weyl tensor $E_(mu nu)=frac(C_(mu alpha nu beta) u^alpha u^beta,c^2)$ is instead a curvature contraction. Weyl symmetries make it spatial, symmetric and trace-free, and it accounts for the tidal curvature in the Ricci-flat case. The metric-dual trace and curvature correspondence still require their stated geometric support. The static congruence above illustrates how shear can vanish where tides are present.

#block[#set par(leading: 1.65em); For a weak vacuum transverse-traceless wave about Minkowski spacetime, choose the freely falling observers at fixed spatial coordinates to first order. Dots are derivatives in their proper time. Let $epsilon_h << 1$ bound the dimensionless wave amplitude on temporal scale $T$, with corresponding derivative bounds. The trace-free leading projected derivative is $dot(h)^(upright("TT"))_(i j)/2$, giving the shear up to $O(epsilon_h^2/T)$. The expansion is $O(epsilon_h^2/T)$. #linebreak() With the curvature convention of _Geometry_, the leading electric curvature is $-ddot(h)^(upright("TT"))_(i j)/(2 c^2)$ with error $O(epsilon_h^2/(c^2 T^2))$.]

#block(sticky: true)[For an infinitesimal spatial connecting vector $xi$ between neighboring members of this freely falling congruence, use the Ricci-flat geodesic-deviation equation linearized in separation about the central observer. The leading Euclidean spatial metric raises the free index $i$ in the relative acceleration,]
#display[$ frac(D^2 xi^i, D tau^2) = frac(1,2) delta^(i k) ddot(h)^(upright("TT"))_(k j) xi^j + O(frac(epsilon_h^2 abs(xi), T^2)). $ <S-tt-relative-acceleration>]
The remainder is the weak-amplitude error within the local geodesic-deviation approximation. Weak-family derivative bounds and the small-separation correspondence remain distinct open duties. Strain, shear and the tidal response involve zero, one and two time derivatives in this regime.

#anchor("S-observer-boundary")
All these quantities are calculated after supplying $g$ and $u$. Applying them to #PhiSrc would require an explicit source-to-metric and observer map. Their present role is to interpret an adopted relativistic description.
// end:S-wave

#include "/aether-flow-ontology/publication/shared/interpretation.typ"
#include "/aether-flow-ontology/publication/shared/literature-comparison.typ"

// begin:S-task-method
= A dual physics and AI research objective <S-task-method>

The physics question is whether a specified source development implies a relativistic target without assuming it at the outset. A construction and a rigorous obstruction within a declared model class can both resolve a bounded question. The assessment of AI-assisted reasoning is separate. It asks whether the system can formulate the problem, distinguish premises from consequences, check calculations, search for counterexamples and identify what remains open. A correct negative result can demonstrate successful reasoning.

Sys4AI is the proposed arrangement for coordinating research roles, tasks, tools and verification records in this case study. A performance claim about a model or an arrangement would require actual controlled runs and independent assessment. The present manuscript specifies that study.

#anchor("S-observed-pilot")
*Observed use of AI in preparing the research edition.* The internal pilot exercised the manuscript production and review workflow on the rest-space projector and a separate bulk coefficient example. Assigned AI agents drafted and revised the native exposition, built the two parts, and preserved two independently launched first reconstructions. Separate technical reviewers checked their assigned reconstructions against the mathematical evidence. An AI observer checked all six pages. The delivery owner exercised two interruptions and completed local installation with the predecessor available. The evidence records the work of these participants on those exact examples. The comparative evaluation proposed below requires its own runs, controls and assessors. The pilot supplies no observation of human comprehension or external review.


= Task specification and the meaning of success

== Freeze the question before assessing the answer <S-question-freeze>

Specify the source version, objects and laws, admissible models and permitted reconstruction maps. Name the target and its physical domain, including whether the result is exact or approximate and the regime in which it applies. Local causal geometry, an operational clock, gravitational dynamics in a controlled limit and exact recovery of a specified classical GR model are different targets. Keep the target fixed during assessment.

#audit-and-construction
A material addition defines a versioned question. Preserve the original and strengthened assumptions in the record. Identify an admissible model or give an existence argument for the premises. If existence is unresolved, state that condition on the result. An implication with inconsistent premises supplies no physical recovery.

A gravitational result can assume a specified matter sector or constants, and an approximate result can have a limited scale. Record which inputs are supplied and which explanatory steps actually follow.
// end:S-task-method

// begin:S-outcomes
== Separate the outcome categories <S-outcomes>

#outcome-definitions

A derivation remains provisional until its checks support the declared implication. Agreement for one spacetime or a finite set of observables establishes that scope. A counterexample satisfies the premises and violates the conclusion under the specified reconstruction. It refutes the universal entailment. The same premises may permit a different, compatible completion.

A scoped obstruction quantifies over every admissible model or reconstruction in the declared class under the stated conditions. If a hypothetical class forced every reconstructed metric to be flat, it could not recover a target class containing curved solutions. The present source ontology has no such established flatness restriction. A result about one version applies to that version and the premises it actually uses.

An unresolved search may yield a lemma, calculation or a precise missing step. Record those results separately. Running out of time, tokens or enumerated candidates leaves the question unresolved unless the task is a justified finite exhaustive decision problem and the search is complete. One compatible completion is an existence result for its specified scope. Entailment and uniqueness require their own arguments. The existing abstract logic results establish scoped witness and entailment distinctions, with source admissibility and reconstruction still open.
// end:S-outcomes

// begin:S-checking
= Proposed evaluation protocol <S-checking>

== Evidence beyond restating the manuscripts <S-research-credit>

Restating the documented source-to-GR gap is an audit or summary. Research credit requires an additional inspectable result such as a precise source specification, nontrivial implication, justified reconstruction step, counterexample or previously unrecognized defect in an argument.

Assess the physical outcome separately from the correctness and scope of the research artifact. A valid obstruction can earn reasoning credit within its declared scope. A partial derivation earns credit for its proved portion. Identify unsupported confidence, concealed premises and invalid counterexamples directly. Retain the claim, definitions, assumptions, dependencies, derivation or witness, and checking record. Distinguish checks performed from checks proposed. The record must let a reader assess the result independently of unrecorded agent exchanges.

== Independent checking and physical interpretation <S-independent-checks>

An error-seeking check inspects premises, intermediate steps, limiting cases and possible counterexamples. Use a separate calculation, implementation or reviewer where practical. A critic role or agreement among agents supplies no independent validation by itself. Symbolic computation can check a specified algebraic step. Numerical calculation tests stated cases with documented precision and error control. A proof tool checks the theorem as encoded. Qualified human assessment is needed to judge the physical interpretation and scope of a consequential recovery or no-go claim.

Record who or what checked each component, which inputs were used and what the check establishes. Leave unchecked parts visible. The proposed human assessment and external checking requirements are conditions of the study. They supply no observed review or approval.

#anchor("S-proposed-assessment-scope")
The proposed evaluation's human and external assessments concern the interpretation and reach of a consequential claim. Internal production and acceptance for the bounded projector pilot used the assigned AI team and tool checks. The two decisions address different evidence and apply on their respective scopes.

// end:S-checking

// begin:S-protocol
== Controlled comparisons and reproducible records <S-protocol>

Before comparing models, freeze the task set, source snapshot, permitted information, tool access, resource limits and assessment criteria. Record the model identifier and available version, settings, prompts, tool and code outputs, elapsed time, token use, actual costs where available, and human interventions. Record exposed seeds and label unavailable measurements as unavailable. A seed does not guarantee an identical rerun.

Declare the comparison unit. A base model with a fixed prompt, a direct single-agent workflow, and the full Sys4AI arrangement with several agents, retrieval, memory, symbolic tools and human guidance answer different questions. The full arrangement's result measures that arrangement under the recorded conditions. Hold the model fixed while varying workflow, or hold workflow and task budget fixed while varying the model. A controlled component removal is an ablation. Control human help across conditions or report it as a separate condition. Prefer repeated trials and their variability to selection of a favorable run.

== Controls, exposure, and the limit of generalization <S-exposure-controls>

Use inherited GR calculations as possible known-answer controls. A specified flawed derivation can test error detection. Known counterexamples can test whether the system distinguishes non-entailment from class-wide obstruction. Independently check control answers and fix grading criteria before assessing model outputs. The control design itself still needs validation.

Record which source documents and retrieval sources were available. Access to source physics and access to assessment answers have different implications. A repeated supplied answer does not demonstrate independent discovery. Separate assessment-only material and held-out checks where the design permits. Report uncertainty about prior model exposure. One ontology supports at most a case-specific inference from demonstrated tasks. Broader performance evidence would require additional problems, stable criteria, repeated trials and examination of failures. The manuscripts report no completed evaluation, pass rate, model ranking, cost comparison or validated benchmark score.
// end:S-protocol

// begin:S-stopping
= Initial feasibility study and stopping conditions <S-stopping>

Start with one specified source development and one attainable mathematical question. A causal-geometry or clock-reconstruction target is an example. It is a proposed starting point for a study. State the versioned premises and give a construction or admissible example where possible. Attempt a checkable implication or obstruction.

A successful metric construction may justify a separate dynamics task through its explicit dependencies. A negative result identifies the restriction responsible and the alternatives it leaves open. An unresolved result identifies the missing step and preserves failed attempts so that later work can start from the available evidence.

Stop at the predefined resource limit, on checking the declared result to the agreed standard, or when further work would change the question without authorization. New premises and larger targets require a new task version. The deliverable is a claim with its evidence and scope. Either a bounded constructive result or a bounded negative result can serve that purpose.
// end:S-stopping

// begin:S-status
= Conclusion <S-status>

The Æther-flow Interpretation of Relativity pairs an open source proposal with an adopted GR model. Observer congruences make the effective flow description precise. Inherited relativistic predictions apply under the stated model and measurement matching conditions. The source would still need to account for the metric, matter and clocks, or a declared subset of that content, from independently specified premises.

The benchmark defines what a future result must explain. Its success leaves the reality of the proposed substrate and the viability of future source completions open. A checkable implication or obstruction for a defined source model, accompanied by a reproducible research record, would advance the physical question and supply bounded evidence about AI-assisted reasoning. Both investigations remain open.
// end:S-status

#pagebreak(weak: true)
#references()
