#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/proper-time.typ": proper-time-equation

#import "/aether-flow-ontology/publication/shared/paper.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": TheoryName, Sub, PhiSrc, dd

#let anchor(name) = [#metadata(name) #label(name)]
#let display(body) = block(breakable: false, above: 0.55em, below: 0.65em, body)
#let equation-ref(name) = [(#ref(label(name), supplement: none))]
#let ddot(body) = math.accent(body, "̈")
#show: paper.with(
  title: "The Exact-GR Benchmark",
  subtitle: "A compact statement of adoption, interpretation, and open derivation",
  short-title: "Exact-closure note",
  abstract: [
    The #TheoryName adopts general relativity (GR) as its effective gravitational benchmark. The source assumptions specify a smooth four-dimensional manifold and leave its evolution and the reconstruction of spacetime open. This note states the effective action, its operational assumptions, and the conditions under which two descriptions give the same observables. The source research asks for a derivation of a declared GR target or a scoped argument against recovery. This question also defines a proposed case study for AI-assisted research. A verified deduction and a valid negative result both provide evidence of reasoning. An unsuccessful search leaves the question unresolved. Exact closure identifies the benchmark choice. Source derivation and evaluation remain open.
  ],
)

#set par(spacing: 0.57em)

#anchor("N-draft")
*Research edition.* The formulas describe the adopted GR benchmark. Scoped checks of reused results and their remaining proof or specification obligations are recorded individually. This edition reports no source-to-GR derivation or evaluation result.

#reading-navigation("8c42c67e26e59b6d0b4a1780fa0d5835", "aether-flow-exact-closure-note", 1, 1, [The Exact-GR Benchmark], ("../../../publication/human-readable-r2-g2/task-s", "pace/r5-corrections-g3/aether-flow-exact-closure", "-note/8c42c67e26e59b6d0b4a1780fa0d5835/guide.md"))

What exactly is held fixed in the GR benchmark, and which source derivations remain open?

#source-and-benchmark

Readers need the Einstein equation, proper time and the distinction between an effective law and its possible derivation. Matching the effective laws, matter, admissible solutions and measurement rules is sufficient for observable agreement by adoption of the same benchmark. At common data and a fixed probe, the separate two-map comparison of independently supplied models preserves admissibility and the observation in each direction.

#outline(depth: 1, title: [Contents])

= Purpose and source assumptions <N-source>

#anchor("N-arena")
The effective model uses GR for measurable gravitational physics. The research question is whether a separate source structure can explain why that description applies. The source arena #Sub is assumed to be a smooth four-dimensional manifold. Physical spacetime enters separately in the benchmark. The placeholder #PhiSrc has no selected mathematical type, parameter domain, composition law, generator, stochastic rule, gauge interpretation, or physical clock. These inputs leave source dynamics undefined.

#anchor("N-picture")
The physical hypothesis proposes intrinsic ordered motion in the source and treats observers as part of it. Experienced space and S-time name the spatial and temporal phenomena the proposal aims to explain. The intended construction would generate the metric that defines spatial and temporal measurements. The benchmark observer velocity $u^mu$ and the source placeholder #PhiSrc have distinct roles. The source supplies neither a spatial reconstruction nor a calibration of S-time.

= Definition of the effective benchmark <N-action>

The adopted four-dimensional, time-oriented Lorentzian spacetime $(M,g)$ has signature $(- + + +)$ and its Levi-Civita connection. Use $c>0$, $G>0$, and length-valued coordinates with $x^0=c t$ in the covariant action. Write $S_m [g, psi]$ for the physical matter action.
#display[$ S_(upright("eff")) [g, psi] = frac(c^3,16 pi G) integral_M dd^4 x sqrt(-g)(R-2 Lambda) + S_m [g, psi], quad G>0. $ <eq:SA_lambda_note>]
Here $g$ in the volume factor denotes the metric determinant, $R$ is the scalar curvature, and $Lambda$ is constant with units of inverse length squared. The specified matter fields $psi$ couple to the same metric. The noncosmological specialization is
#display[$ S_(upright("eff")) lr(|)_(Lambda=0) = frac(c^3,16 pi G) integral_M dd^4 x sqrt(-g) R + S_m [g, psi]. $ <eq:SA>]

#anchor("N-variation")
Vary the inverse metric on the matter shell. The physical stress normalization is
#display[$ T_(mu nu) = -frac(2 c,sqrt(-g)) frac(delta S_m, delta g^(mu nu)). $ <N-stress>]
The matter contribution to the coefficient of $sqrt(-g) delta g^(mu nu)$ is $-T_(mu nu)/(2 c)$. The curvature and volume terms give $c^3 (G_(mu nu)+Lambda g_(mu nu))/(16 pi G)$ in the bulk. Stationarity for arbitrary compactly supported variations then gives
#display[$ G_(mu nu)+Lambda g_(mu nu) = frac(8 pi G,c^4) T_(mu nu). $ <eq:einstein_lambda_note>]
With $Lambda=0$, this is
#display[$ G_(mu nu) = frac(8 pi G,c^4) T_(mu nu). $ <eq:einstein>]
Compact support removes the boundary contribution for this bulk calculation. A finite-boundary problem requires a compatible boundary action and prescribed data. _Dynamics_ gives the explicit variation in the adopted GR model @Carroll1997.

#anchor("N-coefficient-reasoning")
For the classical bulk equation the combined coefficient must be continuous and the admissible variations must allow a localized test in each independent symmetric component. A bump supported where a nonzero component has fixed sign contradicts stationarity. After that step, the ratio of the matter prefactor $1/(2 c)$ to the gravitational prefactor $c^3/(16 pi G)$ gives $8 pi G/c^4$. Both prefactors are nonzero under the stated benchmark assumptions, so the field equation sets the same bulk coefficient to zero. The full derivation and its limits are in the reading guide under _Dynamics_. The component algebra and the geometric variation have separate formal obligations.


#anchor("N-matter")
The matter sector must be specified before numerical predictions can follow. Coupling to a common metric leaves the matter equations and their propagation and stability conditions to be checked. The usual clock and optical interpretation assumes the appropriate standard locally Lorentz-invariant matter laws.

= Meaning of exact closure <N-equivalence>

Exact closure fixes the effective equations throughout the stated classical GR domain, including regimes beyond the Newtonian limit. The same-model comparison by adoption takes the matter action, constants, admissible solution class, initial and boundary data, and measurement rules to be common. When these agree and the interpretation adds no coupling or restriction, both descriptions evaluate the same measurement on the corresponding physical solution. The conditional identity concerns that matched effective model.

#anchor("N-matched-state-test")
For the relabeling treated in the checked state construction, compare the same physical inputs and probe. If a state map has an inverse and both admissibility and evaluation in the second presentation are defined through that inverse, the image of an admissible state produces its original value. Applying the inverse to every admitted state of the second presentation gives the other inclusion. Equality of the attainable values follows for that probe and data. Independently specified models require the actual global matching premises of the comparison.


Selecting a proper subset of GR solutions, adding a matter coupling, or changing a clock or light law would change the comparison. An unchanged Einstein equation alone leaves those cases open. They must be excluded by the benchmark definition or studied explicitly in the proposed extension.

= Clocks, light, and local relativity <N-measurement>

The metric classifies a nonzero tangent as timelike, null, or spacelike by the sign of its squared interval. In vacuum geometric optics for standard Maxwell theory, the ray tangent is null.
#display[$ g_(mu nu) k^mu k^nu = 0. $ <eq:null>]
The rays are affinely parametrized null geodesics. Locally the associated covector is the gradient of the optical phase. Its covariant derivatives are symmetric, so the derivative of its zero squared norm yields the geodesic transport equation. The vacuum and geometric-optics assumptions are part of this result.

#anchor("N-conditional-ray")
The contraction of the derivative of the null norm is $k^nu nabla_mu k_nu=0$. Symmetry yields $k^nu nabla_nu k_mu=0$ on the eikonal region, and metric compatibility lets the raised ray tangent obey the same transport equation. Proper time uses the timelike norm along a specified worldline. Calibrating a proposed S-time would require an independent link from source order to that measured duration.


#anchor("N-clock")
An ideal clock following a future-directed timelike path measures proper time, with positive increments given by
#display[#proper-time-equation("eq:propertime")]
Integrating the positive square root along the worldline gives its elapsed duration. A neutral structureless test particle follows a timelike geodesic in the absence of nongravitational forces and relevant finite-size effects. A supported observer, a charged particle in an external field, and a light signal in a medium require their respective motion or propagation laws.

#anchor("N-local")
At an event, an orthonormal frame gives the Minkowski tangent-space metric and ordinary local Lorentz transformations. The frame can be adapted to a normalized future timelike observer, whose components in this frame are $(c,0,0,0)$. In normal coordinates the first metric derivatives vanish at the event, while curvature can produce finite-region corrections. The local measurement conditions and the choice of observer family leave the effective laws Lorentz invariant. A spacetime construction and its precise finite-region estimate require their own geometric support.

#anchor("N-source-clock")
S-time has no calibration to #equation-ref("eq:propertime"). An operational source account must still recover elapsed duration, causal relations, and their observer dependence. The proper-time formula is one comparison target for that account.

= Cosmological completion <N-lambda>

A constant $Lambda$ admits an exact rewriting on the matter side as the stress tensor of a vacuum component.
#display[$ T^( (Lambda) )_(mu nu) = -frac(Lambda c^4,8 pi G) g_(mu nu), quad p_Lambda=-rho_Lambda c^2, quad rho_Lambda=frac(Lambda c^2,8 pi G). $ <eq:de_sector_note>]
The mass-equivalent density is $rho_Lambda$. The tensor is covariantly conserved because $Lambda$ is constant and the connection is metric-compatible. This description counts the vacuum term once, on the chosen side of the equation.

#anchor("N-dark")
A general dark-energy model must specify its action or effective stress, equation of state, perturbations, and possible exchanges. Conservation by itself leaves equivalence to #equation-ref("eq:de_sector_note") undetermined. Use the adopted Friedmann–Lemaître–Robertson–Walker (FLRW) metric with positive scale factor $a$ and comoving proper time $t$. In the comoving perfect fluid, $rho$ and $p$ are the total non-$Lambda$ mass-equivalent density and pressure. The sign of $ddot(a)/a$ is the sign of $frac(Lambda c^2,3) - frac(4 pi G,3)(rho+frac(3 p,c^2))$. The supernova and Planck references motivate the adopted accelerated-expansion benchmark @Riess1998 @Perlmutter1999 @Planck2018Parameters. This note makes no new fit, determines no value of $Lambda$, and gives no source explanation of acceleration.

= The restricted weak-field result <N-weak>

Consider an isolated, slowly moving source with negligible leading pressure and anisotropic stress. Choose the quasi-static weak-field regime, an isotropic chart and isolated boundary data. With $frac(|Phi|,c^2) << 1$ and a negligible cosmological contribution on the local scale, the adopted GR solution has the leading metric
#display[$ dd s^2 approx -(1+frac(2 Phi,c^2)) c^2 dd t^2 + (1-frac(2 gamma Phi,c^2)) dd bold(x)^2, $ <eq:weakfield>]
where $dd bold(x)^2$ is the Euclidean spatial interval, $nabla^2 Phi=4 pi G rho$ and $rho$ denotes mass density. Comparing the spatial coefficient with the same potential gives
#display[$ gamma=1. $ <eq:gamma>]
These are weak-field relations under the stated gauge and source conditions. Their derivation uses the adopted GR equations. A source mechanism would have to recover both metric potentials independently. At nonzero $Lambda$, its local contribution involves the separate dimensionless scale $|Lambda|L^2$.

#anchor("N-newton")
With $epsilon = frac(sup |Phi|,c^2)$, $frac(v^2,c^2) = O(epsilon)$, and a regular variation scale $L$, the leading connection coefficient in length-valued coordinates is
$ Gamma^i_(0 0) = frac(partial_i Phi,c^2). $ <N-connection>
Converting to time $t$ in seconds gives
#display[$ ddot(x)^i = -partial_i Phi + O(frac(c^2 epsilon^2,L)). $ <N-acceleration>]
This acceleration remainder has units of length per time squared. It presupposes a controlled slow-motion, quasi-static metric family and its derivative bounds, with $Lambda=0$ for the displayed remainder. When the cosmological term is retained, it has the separate local acceleration scale $c^2 |Lambda| L$. _Relativistic Recovery_ develops this limit and the associated clock and light relations.

= Observer flow within GR <N-congruence>

A future timelike field $u = frac(dd x, dd tau)$ normalized by $g(u,u)=-c^2$ defines an observer congruence. The spatial tensor $h$ projects the two derivative slots into the observer rest space. Its projected derivative has a trace part, symmetric trace-free part, and antisymmetric part. With $a_nu=u^mu nabla_mu u_nu$ and $theta=nabla_mu u^mu$, the split takes the form
#display[$ nabla_mu u_nu = frac(1,3) theta h_(mu nu)+sigma_(mu nu)+omega_(mu nu)-frac(u_mu a_nu,c^2), quad
  h_(mu nu)=g_(mu nu)+frac(u_mu u_nu,c^2). $ <N-split>]
Contracting the first derivative slot with $u$ returns $a_nu$. Raising the first index of $h$ gives the pointwise mixed projector. Applying it to $X$ gives $X + (g(u,X)/c^2)u$ with the fixed ordered pairing. The retained ordered-map results have their algebraic scope. Public proof acceptance of the full covariant-to-mixed tensor correspondence remains an individual obligation. The split describes volume expansion, anisotropic deformation, local twist, and acceleration away from geodesic motion in the chosen observers @EllisVanElst1999.

#anchor("N-ordered-check")
For the ordered map the contraction with $u$ is $g(u,X)+[g(u,X)/c^2]g(u,u)=0$. The normalization and $c>0$ make this cancellation possible. Reapplying the map leaves its output fixed because the correction vanishes. The attached _Geometry_ argument separates this real bilinear algebra from the Lorentzian hypotheses needed for the covariant tensor and its spatial restriction.


#anchor("N-diagnostics")
In a static region, the supported congruence can have zero expansion, shear, and vorticity while the spacetime is curved. With positive lapse $N$, its normalized velocity is $N^(-1) partial_t$. The spatial lapse gradient gives its support acceleration $c^2 D log N$ within the static model. A zero-angular-momentum observer can be hypersurface normal in a stationary, axisymmetric frame-dragging geometry, and its vorticity can vanish @Gourgoulhon2010[revised preprint, version 2, 2011]. Flat spacetime can also be expressed in rotating coordinates, where rotating observers may have nonzero vorticity. _Geometry_ uses such examples and the electric Weyl tensor to distinguish observer shear, curvature, and wave strain. In a linearized vacuum transverse-traceless (TT) metric, strain is the metric perturbation. Its first time derivative sets the leading shear of freely falling fixed-spatial-coordinate observers. Its second time derivative sets the leading tidal response at small separation in local geodesic deviation.

#anchor("N-modes")
The adopted action includes no independent congruence field to vary. The usual local ADM count leaves two gravitational configuration degrees of freedom, provided the four first-class constraints and their gauge directions are independent in the stated sector @ADM1962. In the regular linearized plane-wave calculation, the transverse-traceless spatial amplitude has the two familiar independent polarization coefficients. That special case illustrates the mode content under its own assumptions. The undefined source proposal still needs its own consistency and degree-of-freedom analysis.

= The open source derivation <N-open-source>

A source action would have the schematic form
#display[$ S_(upright("src")) [q] = integral_Sub cal(L)_(upright("src")) [q]. $ <eq:substrateaction>]
To give this expression meaning, specify the configuration $q$, an integrable density or top-degree form, the domain, the permitted variations, and boundary assumptions. The available source placeholder supplies none of these inputs. A metric or volume measure would need an explicit source justification.

#anchor("N-target")
A reconstruction must identify which source assumptions give each declared target. A causal relation leaves the clock rule to be derived. A metric leaves the Einstein dynamics and the coupling of matter to be recovered. The source-to-effective map must identify its regime and any restriction on admissible effective solutions. A controlled approximation must specify what is compared and how the error is bounded.

= Research outcomes and AI-assisted use <N-method>

The physics question asks whether an independently specified source can recover a declared part of GR under admissible assumptions. The AI research question asks whether a system can produce independently checkable progress on that task, including a justified negative result. Sys4AI is the proposed coordination framework. The present case study describes the protocol and reports no completed system evaluation.

#anchor("N-observed-pilot")
The project used AI agents to produce and review a two-part benchmark pilot. Its first reconstructions, technical checks, six observed pages, and completed local installation are documented in the reading guide. That exercise covers the ordered rest-space projector and a separate component calculation. A controlled comparison of AI performance on source recovery remains a proposed study.


#anchor("N-premises")
Before starting, freeze the assumptions, permitted constructions, target, and validity domain. A fixed-assumption audit retains its premises. Open construction records each added premise and states the result conditional on the strengthened assumptions. A renamed metric or Einstein–Hilbert action inserted as an input is still a premise. Physical recovery requires evidence that the full premises admit a model. If existence remains open, any derivation is conditional on it.

#anchor("N-outcomes")
A derivation establishes its target under the stated conditions. A counterexample satisfies the premises and violates the target, which refutes entailment while leaving the existence of a compatible completion open. A scoped obstruction excludes recovery for the stated class and permitted reconstructions. A search yielding none of these outcomes remains unresolved. One compatible example establishes existence at its own scope and leaves general entailment and uniqueness open.

#anchor("N-evaluation")
A valid obstruction can be both a physical result about a particular proposal and evidence of correct reasoning. Record the physical outcome and the quality of the argument separately. The synthesis article describes how to preserve the claim, assumptions, argument or witness, and checking record, and how to control the tasks, information, tools, and budgets used in a comparison. The protocol calls for recording actual model settings, resource use, interventions, and variation across trials. Research credit requires an inspectable step beyond restating the known gap. The manuscripts provide a case study and reference set with no validated measure of general scientific competence.

= Benchmark policy and conclusion <N-status>

A failed extension can leave GR available as a reference and expose a source assumption that conflicts with the target. Retaining the benchmark is a research policy. The status of each source hypothesis depends on the evidence about that hypothesis.

Exact closure adopts the GR equations with a specified matter sector and measurement interpretation. Its observable relations and local gravitational modes are inherited within their stated domains. The physical source hypothesis and its explanatory connection to that benchmark remain open. For the AI case study, the desired output is a checkable derivation or scoped negative argument, with an unresolved category when neither is obtained. The status of the physical candidate and the correctness of the argument are separate judgments.

#references()
