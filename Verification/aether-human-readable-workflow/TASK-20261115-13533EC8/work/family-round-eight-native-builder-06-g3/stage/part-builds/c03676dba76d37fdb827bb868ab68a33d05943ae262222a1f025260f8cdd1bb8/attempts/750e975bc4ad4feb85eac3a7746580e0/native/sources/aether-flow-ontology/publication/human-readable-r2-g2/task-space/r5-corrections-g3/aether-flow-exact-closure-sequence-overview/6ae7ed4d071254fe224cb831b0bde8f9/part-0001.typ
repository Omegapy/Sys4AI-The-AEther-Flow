#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/proper-time.typ": proper-time-equation

#import "/aether-flow-ontology/publication/shared/paper.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": Aflow, Sub, PhiSrc, dd
#import "/aether-flow-ontology/publication/shared/source-boundary.typ": arena-definition, unresolved-flow-definition
#import "/aether-flow-ontology/publication/shared/benchmark-scope.typ": adopted-spacetime-conventions
#import "/aether-flow-ontology/publication/shared/dark-energy-specification.typ": dark-energy-specification
#import "/aether-flow-ontology/publication/shared/research-protocol.typ": outcome-definitions, audit-and-construction
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-space/r5-corrections-g3/aether-flow-exact-closure-sequence-overview/6ae7ed4d071254fe224cb831b0bde8f9/family-map.typ": family-map

#let anchor(name) = [#metadata(name) #label(name)]
#let display(body) = block(breakable: false, above: 0.55em, below: 0.65em, body)

#show: paper.with(
  title: "Overview of the Æther-flow Framework",
  subtitle: "Exact-GR benchmark and source proposal",
  short-title: "Sequence overview",
  abstract: [
    #anchor("O-abstract")
    The #Aflow program asks whether a specified development of its source ontology can recover a declared part of general relativity (GR), or whether a scoped obstruction excludes the proposed route. A second question is whether an AI-assisted research system can make independently checkable progress on that problem. The manuscripts adopt GR as a comparison model. The source supplies a smooth four-dimensional arena and an untyped placeholder for order or evolution. This overview identifies the contribution and scope of each article and gives a feasibility sequence for one specified target. A fixed-assumption audit and an open construction carry different premises. The possible outcomes are a verified derivation, a counterexample to entailment, a scoped obstruction, and an unresolved search. Source recovery and system evaluation remain open. The evidence leaves both the existence of a compatible source completion and a universal obstruction undecided.
  ],
)

#set par(spacing: 0.44em, leading: 0.54em)

*Research edition.* This overview records the adopted GR arguments, the scope of the current checked results, and the obligations that remain open. The manuscript's claim correspondence identifies their individual evidence.

#reading-navigation("6ae7ed4d071254fe224cb831b0bde8f9", "aether-flow-exact-closure-sequence-overview", 1, 1, [Overview of the Æther-flow Framework], ("../../../publication/human-readable-r2-g2/task-space", "/r5-corrections-g3/aether-flow-exact-closure-sequenc", "e-overview/6ae7ed4d071254fe224cb831b0bde8f9/guide.md"))

How do the research questions and the distinct papers fit together?

#source-and-benchmark

Readers need the metric, the effective action and basic operational relations from GR. The work introduces the proposed source vocabulary and the four research outcomes. The sequence and evaluation protocol organize a proposed investigation. Each benchmark calculation and claimed partial check retains its own stated scope.

#outline(depth: 1, title: [Contents])

= Two questions, two levels of description <O-source>

The Æther-flow framework asks whether a source structure can account for the spatial and temporal relations accessible to observers within it. The intended source mechanism is intrinsic ordered motion of a four-dimensional substrate. The source proposal presupposes no three-dimensional space for that motion to pass through. Experienced space and S-time are proposed reconstruction targets. An embedding, foliation, or signal-based spatial construction would require its own premises. A clock rule would require calibration of measured duration, with an operational link to source order and a declared monotonicity condition.

#arena-definition

#unresolved-flow-definition

The effective arena $(M,g)$ is a separate Lorentzian spacetime. Its matter laws and operational definitions belong to the adopted model. Identifications of #Sub with $M$ or #PhiSrc with an observer four-velocity would be additional assumptions. Exact closure fixes the effective gravitational law to the corresponding GR law throughout its stated domain, including regimes beyond a single approximation. The source explanation of that law and the selection of a complete matter model are separate problems.

= Common effective statement <O-action>

#adopted-spacetime-conventions
Use $G>0$, $c>0$, and constant $Lambda$. The effective action for the metric and specified ordinary matter fields $psi$ is
#display[$ S_(upright("eff")) lr([g, psi]) = frac(c^3,16 pi G) integral_M dd^4 x sqrt(-g) (R-2 Lambda) + S_(m) lr([g, psi]). $ <eq:SA>]
Here $g$ in the volume factor is the determinant of the metric, $R$ is the scalar curvature, and $S_m$ is the physical matter action. The gravitational coefficient and length-valued measure give the integral units of action.

The variation acts on the inverse metric. On the matter shell its stress contribution to the coefficient of $sqrt(-g) delta g^(mu nu)$ is $-T_(mu nu)/(2 c)$. For compactly supported metric variations the integrated divergence gives no boundary term. The gravitational bulk coefficient is $frac(c^3,16 pi G) (G_(mu nu)+Lambda g_(mu nu))$. Stationarity against arbitrary supported variations in the GR argument gives
#display[$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G,c^4) T_(mu nu),
  quad T_(mu nu) = -frac(2 c,sqrt(-g)) frac(delta S_m,delta g^(mu nu)). $ <eq:einstein>]
The isolated flat-background calculations specialize to $Lambda=0$. The action in @eq:SA depends on the metric and matter, with the source-order placeholder absent from the variation. Current component candidates retain the normalization and conditional bulk algebra. The actual functional domain and stress variation, the metric variation identity, and the local step from stationarity to the field equation remain separate formal obligations.

#anchor("O-action-route")
The factor linking the two terms is the ratio of $1/(2 c)$ to the nonzero gravitational prefactor. The ratio acts on an already pointwise bulk equation. The _Dynamics_ section “Action and bulk field equation” derives the terms and identifies the separate local-test and finite-boundary conditions. Its formal status does not transfer from the real-scalar calculation to the upstream geometric steps.


== Light, clocks, and matched observables <O-measurement>

For standard vacuum light in geometric optics, the leading optical phase gradient is null and its metric dual $k$ is the ray tangent. The symmetry of the phase Hessian and metric compatibility give geodesic transport once the null condition holds.
#display[$ g_(mu nu) k^mu k^nu = 0. $ <eq:null>]
For an ideal clock on a future timelike path, elapsed proper time is the integral of the positive root of
#display[#proper-time-equation("eq:propertime")]
These are adopted GR relations @Carroll1997. The geometric-optics derivation still needs the vacuum Maxwell limit at the specified phase. The proper-time candidate checks a positive-derivative change of parameter under stated continuity and integrability conditions. Its strict closure and the general piecewise and inverse-clock steps remain open.

In the same-model comparison by adoption, common model ingredients, matter laws, constants, admissible solutions, initial and boundary data, and measurement rules suffice for equality of corresponding observations. In the checked transport theorem, a state equivalence defines a second presentation by pulling admissibility and evaluation back through its inverse. Both presentations have the same range of observations at common data and probe. The general range argument needs maps in both directions that preserve admissibility and observations. Those maps can establish equal ranges for different admissible state sets at the same data and probe. The Model and ParameterBundle declarations have statement-only checks. Proof status for both is unverified. A comparison of concrete physical models still requires an explicit correspondence of states, data and operational probes. An additional source restriction changes the class of solutions and must enter the comparison.

#anchor("O-measurement-route")
_Relativistic Recovery_ gives the argument from the null phase condition to ray transport, the clock calculations, and the two inclusions of attainable observations under the supplied correspondence. These are three different checks. A source that supplies a cone alone still needs a signal law, and a source order still needs a rule assigning measured duration.


== Constant vacuum stress and specified dark energy <O-lambda>

Moving the constant $Lambda$ term to the matter side of @eq:einstein gives $T^( (Lambda) )_(mu nu) = -frac(Lambda c^4,8 pi G) g_(mu nu)$. Count it once on the chosen side. Its mass-equivalent density is $rho_Lambda=frac(Lambda c^2,8 pi G)$ and its pressure is $p_Lambda=-rho_Lambda c^2$.

#dark-energy-specification

In the adopted Friedmann–Lemaître–Robertson–Walker (FLRW) model, let $a>0$ be the scale factor. The mass-equivalent density $rho$ and pressure $p$ of the comoving perfect fluid exclude the separately counted vacuum term. Acceleration occurs when $Lambda c^2 > 4 pi G (rho+3 p/c^2)$. The formal correspondence to the actual FLRW curvature and evolution remains open.

#pagebreak(weak: true)

#family-map

#anchor("O-complete-arguments")
Use the reading guide to go directly to the full calculations. _Foundations_ gives the source assumptions and the argument that separates one counterexample from a class-wide obstruction. _Dynamics_ develops the variation and its coefficient. _Consistency_ shows the two polarization amplitudes and states the regular constraint hypotheses for the phase-space count. _Geometry_ develops the projector and the expansion, twist and tidal examples. _Relativistic Recovery_ gives the clock, light, weak-field and cosmology calculations with their regimes. The guide points to the exact editable chapters and distinguishes retained PDFs from the planned edition destinations.


= Results and shared limits <O-modes>

The local Arnowitt–Deser–Misner (ADM) count assumes four independent first-class constraints and a regular gauge quotient. Each removes one phase dimension by restriction and another along its gauge orbit. This gives four gravitational phase dimensions, or two configuration degrees of freedom per point @ADM1962. In the linearized Minkowski vacuum, a nonzero plane wave along the third axis has transverse-traceless amplitudes with opposite transverse diagonal entries and one free off-diagonal entry. These are the two radiative polarizations. The constraint analysis and the flat plane-wave calculation have separate premises and distinct formal obligations. The action introduces no independent source-flow scalar or vector. Matter modes, global existence, and stability on other backgrounds are separate questions.

#anchor("O-geometry")
Observer kinematics use the metric and a chosen normalized timelike congruence. Its projected velocity derivative separates into an expansion (fractional volume rate), shear (anisotropic deformation), and vorticity (local rotation). The four-acceleration measures departure from geodesic motion @EllisVanElst1999. These are observer-dependent diagnostics within the adopted spacetime. They supply neither a physical source-flow rule nor a unique classification of gravity. The formal projection and trace bridge remains open at the required geometric scope.

In a stationary axisymmetric slicing, a zero-angular-momentum observer can be hypersurface normal even where the frame-dragging angular velocity is nonzero. Its velocity one-form is proportional to the time gradient, so its twist vanishes. Rotating timelike observers can also have nonzero vorticity in flat spacetime. The electric Weyl tensor measures the curvature contribution of the Weyl tensor in the chosen frame. In a Ricci-flat region it gives the vacuum tidal curvature. A static supported observer can have zero shear and experience tides. For a weak vacuum transverse-traceless wave, the strain is the dimensionless metric perturbation. For observers freely falling at fixed spatial coordinates to first order, its first time derivative gives the leading shear up to the factor one half. At small separation its second time derivative gives the leading tidal acceleration per separation in local geodesic deviation. The corresponding field, tensor and remainder checks remain individual obligations.

#anchor("O-gaps")
The assumed source arena and unresolved evolution structure leave Lorentzian signature, the source-to-metric map, metric dynamics, ordinary matter and measured constants to be accounted for. S-time also lacks a calibrated duration rule. A source-action proposal needs a configuration, integrable density or top-degree form, domain, variations and boundary data. The intrinsic motion and physical substrate express a proposed explanation. The current mathematical gaps leave open whether any specified source completion succeeds.

= Relation to other approaches <O-related>

The benchmark action @eq:SA is the standard GR action with the chosen matter content. Einstein-aether theory includes a dynamical timelike vector @JacobsonMattingly2001. Hořava gravity changes the short-distance spacetime scaling structure @Horava2009. Each introduces premises beyond the adopted benchmark.

Thermodynamic reasoning @Jacobson1995, induced gravity @Visser2002, and consistency-based self-coupling @Deser2004 also address explanatory questions about gravity. The Deser citation identifies the 1970 article. Its arXiv reprint was first posted in 2004. The different premises of these approaches determine what each argument can establish. The synthesis article provides the detailed comparison. A source construction here still needs its own premises and reconstruction argument.

= Use of the benchmark <O-sequence>

GR stays available as a comparison model when a source extension fails. A negative result can identify the specific assumption or reconstruction restriction that requires revision. A successful causal construction, a clock rule, a metric, and the recovery of gravitational dynamics or matter coupling each establish a different target. Importing any target as an assumption changes the question.

== A bounded feasibility sequence <O-feasibility>

Sys4AI is the proposed coordination framework for the two-track study. The physics task investigates a source proposal. The evaluation task assesses the reliability of the process used to investigate it. A completed system evaluation requires an implemented protocol, actual runs, and independent checks.

#anchor("O-observed-pilot")
A completed internal workflow pilot is available independently of that study. AI agents authored and built the two projector parts. Two independent first readers and their matched technical reviewers checked the argument, and a separate AI observer checked all six pages. The local delivery exercise finished after two controlled interruptions. The pilot guide gives the actual two PDFs and the proof scope. Assessment of source-recovery performance, human comprehension and external refereeing requires separate evidence.


Begin with a versioned source model and one reconstruction target, such as local causal geometry or a clock relation. Freeze the assumptions, permissible constructions, validity regime, and stopping condition. Supply an admissible example or existence argument. If existence remains open, record the resulting conditional scope explicitly.

#outcome-definitions

A verified geometric result can justify a subsequent dynamics or matter-coupling question. A negative result should identify the affected premise or allowed construction and delimit the alternatives. An unfinished argument should state the missing step. The recorded claim, assumptions, argument or witness, supporting calculations and independent checking record should allow a reader to assess the result at its actual scope.

#audit-and-construction

Each material addition defines a versioned, strengthened problem. Further work depends on what the preceding result establishes.

The synthesis gives the proposed comparison protocol. It calls for controls with known answers, comparable tasks, information, tools and budgets, and records of resources and human interventions. Tests of the base model and of the complete research arrangement answer different questions. A single case study limits the reach of any performance inference.

= Conclusion <O-status>

The benchmark makes the gravitational equations, measurement conventions and observer choices explicit. The remaining physical question is whether an independently specified source recovers a declared subset of that structure from its own premises. The next test is one admissible source model and one checkable target. A valid obstruction can resolve a bounded physics question and supply evidence of correct reasoning. An unfinished search retains its open status. Performance conclusions depend on recorded evaluation runs and independent assessment.

#references()
