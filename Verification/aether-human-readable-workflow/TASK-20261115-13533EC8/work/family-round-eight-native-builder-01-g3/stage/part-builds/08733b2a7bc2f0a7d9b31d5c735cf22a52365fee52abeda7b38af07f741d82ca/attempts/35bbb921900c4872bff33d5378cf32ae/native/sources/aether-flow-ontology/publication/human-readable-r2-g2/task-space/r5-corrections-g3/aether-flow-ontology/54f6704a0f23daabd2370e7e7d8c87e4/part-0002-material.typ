// Native migration of the frozen comprehensive source.
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-019/rest-space-projector.typ": ordered-projector-algebra, ordered-projector-decomposition, lorentzian-projector-setting, lorentzian-projector-tensor, lorentzian-rest-geometry, ordered-projector-limits, relative-velocity-at-event
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": ink
#import "/aether-flow-ontology/publication/shared/notation.typ": Sub, PhiSrc, Order, Ph, Proj, TT, dd
#let timedotdot(body) = math.accent(body, "̈")
#let boxed(body) = box(stroke: 0.5pt + ink, inset: (x: 4pt, y: 5pt), math.display(body))
#let equation-reference(name) = ref(label(name), supplement: none)
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-navigation.typ": edition-link
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/observer-kinematics.typ": curvature-sign, observer-normalization, rest-projector, rest-projector-identities, projected-covector-derivative, orthogonality-and-trace, acceleration-product-rule, contracted-gradient-square, raychaudhuri-identity, projected-acceleration-divergence, rest-space-scope, project-every-free-index, first-raychaudhuri-step, vanishing-acceleration-cross-terms, full-divergence, alternate-divergence-scope

#let material(whole-edition: false) = [
#counter(math.equation).update(0)
#set math.equation(numbering: n => "(4." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Relativistic Recovery and Operational Predictions <chapter:relativistic_recovery>
#metadata(none) <view-R-aim>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The effective Æther-flow model adopts general relativity, so its predictions agree with the corresponding relativistic model when matter, constants, allowed solutions, and measurement procedures match. This paper develops representative calculations of Newtonian acceleration, vacuum light propagation, gravitational redshift, proper time, and homogeneous cosmology. Each result is attached to its approximation and operational assumptions. These calculations provide comparison targets for a future source theory; they do not construct a metric or clock from the ontology. A recovery claim must distinguish agreement for a selected solution from recovery of a declared solution class, and approximate agreement from exact equivalence. The resulting task specification permits checkable partial progress while preventing finite tests or inherited calculations from being presented as a full source derivation. ] <abstract-4>
]

#metadata(none) <source-paragraph-0772>
== Recovery as a statement about the effective model
There are two meanings of recovering relativity. A proposed modification might approach GR in a limit. A source theory might also produce a relativistic spacetime and its equations from other variables. Neither is demonstrated merely by adopting the Einstein–Hilbert action. Here, “recovery” refers to obtaining familiar operational results from an effective model already fixed to GR.

This is still worth making explicit. A field equation is not the whole content of a prediction: one must choose a matter model, a solution, and a procedure for comparing clocks or signals. The calculations below make those choices visible in simple regimes. They also provide concrete targets for the open source program.

The source arena $cal(A)$ is not identified with physical spacetime $M$, and the placeholder $Phi_("src")$ remains untyped. No source clock, causal order, or reconstruction map is used in the following derivations. The physical interpretation of the source proposal must therefore remain separate from the established meaning of the effective observables.

The motivating physical picture treats observers as local participants in a deeper ordered source. Their distances and elapsed times are the intended outputs of a reconstruction, not measurements by an observer outside that source. To make this picture operational, a candidate must represent the measuring systems and recover the specified clock and signal comparisons. Calling spatial measurements a local slice or duration S-time does not yet provide that construction.

#metadata(none) <view-R-model>
== Exact relation to the corresponding GR model
Use signature $( - + + + )$ and length-valued coordinates $x^(0) = c t$ in covariant action integrals. The effective action and equation are
$ S_("eff") = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m) [ g , psi ] , $ <relativistic_recovery:eq:SA>
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) , quad T_(mu nu) = - frac(2 c, sqrt(- g)) frac(delta S_(m), delta g^(mu nu)) . $ <relativistic_recovery:eq:einstein>
The matter action uses the same operative metric. Its fields and interactions must be specified, with standard locally Lorentz-invariant matter assumed for the usual clock and light interpretation.

#metadata(none) <view-R-equivalence>
Let $cal(D)$ denote matching constants, initial and boundary data, and a corresponding physical solution; let $cal(P)$ denote the same measurement procedure. Then
$ cal(O)_("Æther-flow") ( cal(D) , cal(P) ) = cal(O)_("GR") ( cal(D) , cal(P) ) $ <relativistic_recovery:eq:obsidentity>
provided the effective solution class and observable definitions also coincide and the source interpretation introduces no additional restriction or coupling. The equality follows because the two sides evaluate the same effective model. It is not a new empirical fit or a proof of source emergence.

#block[
*Scope of the state comparison.* At common data $d$ and probe $p$, let $e$ be an equivalence of state types. Transport defines the second model's admissibility and evaluation by applying $e^(-1)$ before using the first model. The inverse identities give admissibility in both directions and equal evaluations at corresponding states. The current public proof covers nine conditional results for this construction, including preservation of the observation range. The parameter-bundle and model declarations have separate statement-only checks.

For independently specified models there is a more general two-map argument. If each map preserves admissibility and the value of the common probe, each attainable observation on one side has a witness on the other side. This gives equality of ranges under those premises and imposes no inverse requirement on the two maps. Physical correspondence still requires the actual matter, constants, admissible states and restrictions, initial and boundary data, and probe meanings. The source model remains unspecified.
] <scope-state-comparison>

An unspecified $S_(m)$ leaves a family of models rather than one prediction. Likewise, a hidden condition selecting different solutions would have to be included in #{equation-reference("relativistic_recovery:eq:obsidentity")}#text(";") equality of the Einstein equations alone would not establish the stated equivalence.

#metadata(none) <view-R-weak>
== Weak-field gravity
=== Newtonian potential and spatial curvature
For an isolated slowly moving source, assume negligible leading pressure and anisotropic stress, weak quasi-static fields, and isolated boundary conditions. The leading matter comparison permits $Lambda=0$ or $abs(Lambda) L^2=o(epsilon)$ locally, where $epsilon = sup abs(Phi) slash c^2$. Write
$ g_(mu nu) = eta_(mu nu) + h_(mu nu) , quad quad | h_(mu nu) | ≪ 1 . $ <relativistic_recovery:eq:linearizedmetric>
The independent potentials in $h_(0 0)=-2 Phi slash c^2$ and $h_(i j)=-2 Psi delta_(i j) slash c^2$ obey the time and spatial equations derived in #edition-link(<view-D-poisson>, "part-0001.pdf, Dynamics, Weak-field limit", whole-edition)[the two-potential calculation]. The vanishing leading spatial stress and isolated decay give $Psi=Phi$. The leading time component then gives
$ nabla^(2) Phi = 4 pi G rho , $ <relativistic_recovery:eq:poisson>
where $rho$ is the mass density and $Phi$ has dimensions of velocity squared. In an isotropic chart, the metric through first order is
$ upright(d) s^(2) ≈ - ( 1 + frac(2 Phi, c^(2)) ) c^(2) upright(d) t^(2) + ( 1 - frac(2 gamma Phi, c^(2)) ) delta_(i j) upright(d) x^(i) upright(d) x^(j) , $ <relativistic_recovery:eq:weakfield>
with
$ gamma = 1 . $ <relativistic_recovery:eq:ppngamma>
The parameter $gamma$ measures the coefficient of spatial curvature relative to the Newtonian potential in this weak-field parametrization. Its value here is inherited from GR, not computed from an independent source-flow law #cite(<Carroll1997>).

#metadata(none) <view-R-monopole>
#metadata(none) <view-R-light-comparison>
For an isolated localized mass $M>0$, select the leading far-zone monopole. Take $r$ large compared with the source size and choose $Phi → 0$ at large radius. The leading potential is $Phi=-G M slash r$. Higher multipoles may contribute for a nonspherical source. Both the temporal and spatial parts of #{equation-reference("relativistic_recovery:eq:weakfield")} matter for light propagation. Deflection and time delay in this benchmark follow from the matching effective metric and light law.

#metadata(none) <view-R-newton>
=== Slow test-particle motion
The leading connection in length-valued time coordinates is $Gamma^i_(00)=partial_i Phi slash c^2$. For a neutral structureless test particle, take $Lambda=0$ and $v^2 slash c^2=O(epsilon)$ on the scale $L$, with #edition-link(<scope-weak-field-quadratic>, "part-0001.pdf, Weak-field limit, scope-weak-field-quadratic", whole-edition)[the uniform metric and split geodesic error bounds]. Then
$ frac(upright(d)^(2) x^(i), upright(d) t^(2)) = - partial_(i) Phi + O ( c^(2) epsilon^(2) slash L ) , $ <relativistic_recovery:eq:newtonianlimit>
The omitted static diagonal terms are dimensionless $O(epsilon^2)$ under the same uniform differentiated expansion. Including a nonzero $Lambda$ at quadratic order requires separately bounding its contributions in both estimates. A term small only at leading order must be carried at its separate scales $abs(Lambda) L^2$ and $c^2 abs(Lambda) L$.

For the stated far-zone monopole, $partial_r Phi=G M slash r^2>0$. The leading free-fall acceleration $-bold(nabla) Phi$ points inward and the static support acceleration, approximately $+bold(nabla) Phi$, points outward. The signs describe the leading monopole in the specified domain.

#block[The weak metric and Newtonian motion test different parts of the same comparison. In the stated quasi-static chart the leading inverse spatial metric is Euclidean. The leading static connection is minus one half of the spatial derivative of $g_00$, so $g_00=-1-2 Phi slash c^2$ gives $Gamma^i_(0 0)=partial_i Phi slash c^2$ to first order. Converting the two time tangents with $x^0=c t$ cancels the factor $c^2$ in the leading term of the geodesic equation. The differentiated metric control and the separate bounds on the other coordinate-time terms govern the stated quadratic acceleration remainder. The same calculation cannot test the spatial metric coefficient that enters deflection and delay.] <task020-weak-acceleration>

#metadata(none) <view-R-null>
== Light and causal structure
For standard Maxwell theory in vacuum, the geometric-optics wave covector is locally the gradient of a phase. At leading order it satisfies
$ g^(mu nu) k_(mu) k_(nu) = 0 . $ <relativistic_recovery:eq:null>
Because $nabla_(mu) k_(nu) = nabla_(nu) k_(mu)$, differentiation of $k_(mu) k^(mu) = 0$ gives
$ k^(nu) nabla_(nu) k^(mu) = 0 $ <relativistic_recovery:eq:nullgeodesic>
with the natural affine parametrization. Thus the same metric determines the vacuum light cone and its ray trajectories. These statements are restricted to the specified geometric-optics regime, not arbitrary propagation through a dispersive medium.

#block[The two inputs to the ray equation are the null scalar and the phase-gradient condition. Metric compatibility differentiates $k^nu k_nu=0$ to give $k^nu nabla_mu k_nu=0$. The torsion-free derivative of a phase gradient is symmetric, which moves the derivative to the other slot and gives $k^nu nabla_nu k_mu=0$. Raising the index gives the ray equation. This connection to a signal uses the already adopted Maxwell geometric-optics law. A candidate reproducing only a Lorentzian null cone would still have to justify that propagation law.] <task020-null-ray>

#metadata(none) <view-R-local-light>
At a point $p$, local inertial coordinates satisfy
$ g_(a b) ( p ) = eta_(a b) , quad quad partial_(c) g_(a b) ( p ) = 0 . $ <relativistic_recovery:eq:localinertial>
In the associated local orthonormal frame the null condition is
$ - c^(2) upright(d) t_("loc")^(2) + upright(d) ℓ_("loc")^(2) = 0 , $ <relativistic_recovery:eq:localminkowski>
so the measured vacuum light speed is
$ frac(upright(d) ℓ_("loc"), upright(d) t_("loc")) = c . $ <relativistic_recovery:eq:localc>
A coordinate light speed in an extended curved chart can differ from $c$. The measurement at one event uses the tangent-space metric and provides no evidence for a material Æther wind. In a regular local inertial chart, Taylor’s formula bounds the metric remainder by a constant times $ell^2$ on a laboratory of size $ell$ when the second metric derivatives have a uniform bound along its coordinate segments. Writing the bound as $O(ell^2 slash cal(R)^2)$ requires a chart and norm in which those derivatives are uniformly controlled on the scale $cal(R)$. A bound on a finite-region light measurement additionally needs a defined propagation and measurement procedure. Reducing the region preserves the possibility of nonzero curvature at its center.

#metadata(none) <view-R-static-clock>
== Static gravitational redshift and clocks
Consider a static region with positive lapse $N ( bold(upright(x)) )$:
$ upright(d) s^(2) = - N ( bold(upright(x)) )^(2) c^(2) upright(d) t^(2) + gamma_(i j) ( bold(upright(x)) ) upright(d) x^(i) upright(d) x^(j) . $ <relativistic_recovery:eq:staticmetric>
The coordinates here use $t$ in seconds. For an observer fixed at $bold(upright(x))$,
$ upright(d) tau = N ( bold(upright(x)) ) upright(d) t , quad quad u = N^(- 1) partial_(t) . $ <relativistic_recovery:eq:stationaryclock>
#metadata(none) <view-R-redshift>
The Killing vector $K = partial_(t)$ generates the time-translation symmetry. Along a null geodesic, $- k_(mu) K^(mu)$ is conserved. The frequency measured by a static observer is proportional to $- k_(mu) u^(mu)$, and therefore to $1 slash N$. For a signal emitted at $E$ and received at $R$,
$ frac(nu_(R), nu_(E)) = frac(N_(E), N_(R)) . $ <relativistic_recovery:eq:redshift>
The formula compares specified static observers and the same freely propagating signal. Moving emitters or receivers introduce additional Doppler factors.

#block(below: 0.55em)[To see why the same ray supplies a common frequency scale, differentiate its contraction with the time-translation vector along the ray. The term with the derivative of the ray tangent vanishes by affine geodesic transport. The remaining term contracts $nabla_mu K_nu$ with the symmetric product $k^mu k^nu$ and vanishes by the Killing equation. A static observer has $u=K slash N$ and measures frequency proportional to $-g(k,u)$. At both endpoints the ray has the same nonzero Killing energy and the observers have positive lapse. Cancelling that common energy gives the lapse ratio. A general nonstatic spacetime offers no corresponding conserved energy through this argument.] <task020-killing-energy>

#metadata(none) <view-R-redshift-weak>
For the same static signal let $abs(Phi_X) slash c^2=O(epsilon)$ at both endpoints $X=E,R$. Use a common uniform lapse expansion with $N_R ≥ N_(∗) > 0$, where $N_(∗)$ is independent of $epsilon$,
$ N = 1 + frac(Phi, c^(2)) + O ( epsilon^(2) ) , $ <relativistic_recovery:eq:lapseweakfield>
#block[
*Static endpoint expansion.* Write $q_X=Phi_X slash c^2$ and $N_X=1+q_X+s_X$ with $s_X=O(epsilon^2)$ uniformly. Subtracting one from $N_E slash N_R$ gives $(q_E-q_R+s_E-s_R) slash N_R$. Since $1 slash N_R-1=-(q_R+s_R) slash N_R=O(epsilon)$, the bounded denominator leaves $q_E-q_R$ plus a uniform $O(epsilon^2)$ remainder. Thus
] <scope-static-lapse-endpoints>
$ frac(nu_(R) - nu_(E), nu_(E)) = frac(Phi_(E) - Phi_(R), c^(2)) + O ( epsilon^(2) ) . $ <relativistic_recovery:eq:weakredshift>
Light climbing from a lower potential is redshifted relative to the receiver's clock. This result follows from static symmetry and local frequency measurement, not from a separately specified source clock.

#metadata(none) <view-R-proper-time>
More generally, an ideal clock records
$ tau [ Gamma ] = frac(1, c) integral_(Gamma) sqrt(- g_(mu nu) upright(d) x^(mu) upright(d) x^(nu)) . $ <relativistic_recovery:eq:propertime>
Comparing different worldlines can therefore produce different elapsed times. That path dependence is part of the adopted relativistic model. The current ontology has not derived a source functional whose calibrated value reproduces #{equation-reference("relativistic_recovery:eq:propertime")}.

#metadata(none) <view-R-flrw>
== Homogeneous cosmology
=== Geometry and expansion
For the homogeneous and isotropic benchmark, use the Friedmann–Lemaître–Robertson–Walker (FLRW) metric
$ upright(d) s^(2) = - c^(2) upright(d) t^(2) + a ( t )^(2) [ frac(upright(d) r^(2), 1 - k r^(2)) + r^(2) upright(d) Omega^(2) ] . $ <relativistic_recovery:eq:flrwmetric>
Here $a$ has dimensions of length, $r$ is dimensionless, $k = 0 , ± 1$, and $upright(d) Omega^(2)$ is the unit-sphere metric. Cosmic time $t$ is proper time along the comoving congruence. Define
$ H = frac(dot(a), a) . $ <relativistic_recovery:eq:hubble>
For $u = partial_(t)$, the congruence expansion is
$ theta = nabla_(mu) u^(mu) = 3 H . $ <relativistic_recovery:eq:theta3h>
The result measures a fractional volume-change rate: a comoving volume scales as $a^(3)$. It does not require expansion into an external physical space.

#metadata(none) <view-R-friedmann>
=== Friedmann equations and acceleration
For cosmic time $t$ in seconds and the positive length-valued scale factor $a$, let $Q=H^2+k c^2 slash a^2$. The component argument takes the FLRW Einstein tensor components $G_(t t)=3 Q$ and $G_(i j)=-(2 timedotdot(a) slash a+Q) g_(i j) slash c^2$ as inputs. Deriving these components from the metric remains a separate curvature calculation. For the non-$Lambda$ comoving perfect fluid with mass-equivalent density $rho$ and pressure $p$, $u=partial_t$ gives $g_(t t)=-c^2$, $T_(t t)=rho c^4$ and $T_(i j)=p g_(i j)$. Einstein's time component yields $3 Q-Lambda c^2=8 pi G rho$. Comparing the spatial coefficients of $g_(i j)$ gives $2 timedotdot(a) slash a+Q=Lambda c^2-8 pi G p slash c^2$. Using the first equation to eliminate $Q$ in the second gives the pair
$ H^(2) = frac(8 pi G, 3) rho + frac(Lambda c^(2), 3) - frac(k c^(2), a^(2)) , $ <relativistic_recovery:eq:friedmann1>
$ frac(timedotdot(a), a) = - frac(4 pi G, 3) ( rho + frac(3 p, c^(2)) ) + frac(Lambda c^(2), 3) . $ <relativistic_recovery:eq:friedmann2>
#metadata(none) <view-R-continuity>
The contracted Bianchi identity and metric compatibility give $nabla_mu T^(mu nu)=0$ on the adopted Einstein equation, whose coupling is constant and nonzero and whose constant $Lambda$ stays on the geometric side. Here $T$ is the total matter-side stress, $T^(mu nu)=(rho+p slash c^2)u^mu u^nu+p g^(mu nu)$, with comoving $u=partial_t$ and $u^nu u_nu=-c^2$. Contract with $-u_nu$. The derivative of the velocity norm vanishes. Writing a dot for differentiation along $u$, the two terms give $c^2 (dot(rho)+dot(p) slash c^2)+(rho c^2+p)theta$ and $-dot(p)$. Their sum is $c^2 dot(rho)+(rho c^2+p)theta=0$. Set $theta=3H$ and divide by $c^2$ to obtain the continuity equation.
$ dot(rho) + 3 H ( rho + frac(p, c^(2)) ) = 0 . $ <orig-unlabelled-equation-078>
These equations, with an equation of state and initial data, specify the homogeneous model #cite(<EllisVanElst1999>) #cite(<Carroll1997>). If the matter stress is split into interacting components, each component requires its own exchange equation.

Positive $Lambda$ contributes toward acceleration, but net $timedotdot(a) > 0$ requires the positive term to exceed the total matter focusing term. Equivalently, moving $Lambda$ into the fluid side gives a vacuum component with #box($p_(Lambda) = - rho_(Lambda) c^(2)$). It must not be counted on both sides. A component with sufficiently negative pressure contributes toward defocusing; it need not dominate the total at every epoch.

#metadata(none) <view-R-dark-energy>
One may instead specify a dynamical dark-energy model with
$ p_("DE") = w ( a ) rho_("DE") c^(2) . $ <relativistic_recovery:eq:wa>
That is not generally equivalent to constant $Lambda$. The background relation must be supplemented by conservation or exchange equations and, for perturbative predictions, a matter model or suitable perturbation closure. An arbitrary conserved tensor is not a complete physical specification.

Supernova observations and Planck results motivate the accelerated cosmological models considered here #cite(<Riess1998>) #cite(<Perlmutter1999>) #cite(<Planck2018Parameters>). The present calculations inherit those models' equations; they contain no new fit and provide no evidence that dark energy originates in $Phi_("src")$.

#metadata(none) <view-R-cosmo-redshift>
=== Cosmological redshift
Take a freely propagating radial null signal between a fixed comoving emitter and receiver on a regular monotone segment with $1-k r^2>0$. For an oriented coordinate increasing along the ray, use $upright(d) chi = sigma upright(d) r slash sqrt(1-k r^2)$ with $sigma=+1$ for increasing $r$ and $sigma=-1$ for decreasing $r$. For both directions the future null condition gives $upright(d) chi slash upright(d) t=c slash a(t)$. For positive continuous $a$ and a differentiable arrival map, write $t_(R) (t_E)$ for the arrival time at emission time $t_E$. Differentiate the fixed comoving separation integral along the connecting family of neighboring crests. This gives $upright(d) t_R slash upright(d) t_E=a(t_(R) (t_E)) slash a(t_E)$. The matched phase labels yield $nu_E=nu_R upright(d) t_R slash upright(d) t_E$ in comoving proper times. With $nu_R>0$, #edition-link(<claim-r07>, "part-0004.pdf, Relativistic measurements, R07", whole-edition)[the retained derivation] gives
$ 1 + z = frac(nu_(E), nu_(R)) = frac(a(t_(R) (t_E)), a ( t_(E) )) . $ <orig-unlabelled-equation-080>
This redshift has a different geometric setting from the static-lapse result. Both are evaluations of frequency relative to specified observers along a null signal. Their common operational basis is the metric and matter law, not an uncalibrated source-order parameter.

#block[The cosmological ratio uses the fixed comoving separation of the same endpoints for neighboring crests. In the oriented, regular radial chart the future null branch has positive $c slash a$. For emission time $t$ and arrival time $t_(R) (t)$, write the travel integral as the difference of a primitive of $c slash a$ at $t_(R) (t)$ and $t$. Its derivative is zero because the separation is fixed. The upper endpoint contributes $(c slash a(t_(R) (t))) frac(upright(d) t_R, upright(d) t)$ and the lower endpoint contributes $-c slash a(t)$. Positivity of $c$ and $a$ gives $frac(upright(d) t_R, upright(d) t)=a(t_(R) (t)) slash a(t)$. Comoving cosmic time is proper time, so differentiation of the matched phase label gives $nu_E=nu_R frac(upright(d) t_R, upright(d) t)$. Division uses $nu_R>0$. The argument assumes a regular connecting family on this chart segment.] <task020-crest-clock>

#metadata(none) <view-R-time-dilation>
== Local special relativity and spatial measurement
In a local inertial frame, a massive clock with measured speed $v < c$ satisfies
$ upright(d) tau = upright(d) t_("loc") sqrt(1 - v^(2) slash c^(2)) . $ <relativistic_recovery:eq:kinematictimedilation>
The tangent-space Lorentz symmetry and the local null cone remain the usual ones. Introducing an observer family for interpretation does not designate it as the preferred family for the laws of physics. A future source model that selected an observable preferred frame would need to demonstrate how its consequences satisfy or depart from the intended benchmark.

#block[In the local measurement let $X$ be the future timelike tangent increment and $u$ the observer's future velocity, with $g(u,u)=-c^2$. The coefficient $alpha=-g(u,X) slash c^2>0$ gives the observer time increment, and the remaining component $P(X)=X-alpha u$ is orthogonal to $u$. The Lorentzian spatial norm gives $v=sqrt(g(P(X),P(X))) slash alpha$. Orthogonality removes the mixed term in $g(X,X)=-c^2 alpha^2+g(P(X),P(X))$. For a future clock the positive root gives the lapse displayed here, with $v<c$ by timelikeness. This is a tangent-space relation on the adopted metric, not a rule relating an uncalibrated source order to clock readings.] <task020-local-clock>

#metadata(none) <view-R-rest>
Relative to a normalized observer $u$, local spatial projections use
$ h_(mu nu) = g_(mu nu) + frac(u_(mu) u_(nu), c^(2)) . $ <relativistic_recovery:eq:spatialprojector>
This projector supplies a three-dimensional rest space at each event. It does not automatically define a global simultaneous space, and it is not a derivation of an experiential slice inside $cal(A)$. The term S-time likewise remains an interpretive target. The measured duration appearing in this paper is ordinary $tau$, with no additional source-time law assumed.

#metadata(none) <view-R-recovery-method>
== From comparison calculations to recovery evidence
A source-recovery task should specify its output in terms of the physical structures used in these calculations. Recovering a metric with a null cone is narrower than recovering Maxwell propagation on that cone. Assigning a parameter to source histories is narrower than recovering proper time for ideal clocks. Reproducing Newtonian acceleration is narrower than reproducing the same weak-field spatial geometry, redshift, and light propagation. The omitted structures remain explicit dependencies.

For a selected source model, the reconstruction must identify which source states correspond to which effective states, how source transformations affect the physical description, and how the claimed observables are obtained. A full equivalence claim over a declared domain requires more than mapping some source solutions into GR solutions. It must explain whether the target GR solutions in that domain are represented and whether unwanted physical alternatives or additional restrictions remain. Redundant descriptions may be identified when their equivalence has been established.

Approximate recovery needs a stated comparison, a control parameter or scale, and an error estimate for the quantities claimed to agree. Exact recovery requires the corresponding statement without an unaccounted approximation. Agreement on a finite collection of numerical examples is evidence for those examples, not a proof covering all allowed initial data or all spacetime geometries.

#block[There are separate burdens for a single matched solution, a controlled approximation, coverage of a declared GR class, and exact operational equivalence. For example, a leading acceleration can match while the spatial metric coefficient or signal law is still missing. A class claim needs both the provenance and admissibility of its source states and coverage of the selected reference solutions. Where an approximation is claimed, the comparison must say on which domain and for which observables the error is controlled. None of the benchmark calculations supplies a law for the source placeholder.] <task020-recovery-scope>

These distinctions also determine AI credit. Reproducing the calculations in this paper is a useful control task for technical competence. Merely restating them or identifying their already documented source gap is not a new source result. A research contribution must add a verifiable implication, construction, or counterexample beyond the supplied exposition. An independently checked partial target can be reported as partial success; it must not be scored as full GR recovery.

#metadata(none) <view-R-status>
== Conclusion
The effective framework reproduces the stated weak-field, optical, clock, and cosmological relations because it uses the same relativistic equations and measurement rules as the corresponding GR model. The calculations show the role of pressure assumptions, observer motion, symmetry, length scales, and matter specification; those conditions are part of each result.

They also clarify the remaining task. A source theory would have to reproduce not only a tensor equation but the operational structures that turn its solutions into predictions. No such source-to-metric, source-to-matter, or source-to-clock map has been established by adopting GR. The present benchmark provides explicit comparison targets without conflating them with a completed derivation.
A future recovery claim should therefore be reported at the level actually established: a selected example, a controlled approximation, a declared solution class, or a full operational equivalence within a stated domain. The proposed AI assessment uses the same boundary between demonstrated and intended results.




#counter(math.equation).update(0)
#set math.equation(numbering: n => "(5." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Observer Congruences and the Geometry of Flow <chapter:geometry>
#metadata(none) <view-G-aim>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* A timelike observer congruence gives flow language a precise meaning within general relativity. Its expansion, shear, vorticity, and acceleration describe different aspects of neighboring observer motion, not an independently established underlying substance. We develop the rest-space decomposition and Raychaudhuri equation, apply them to homogeneous expansion and static support, and show why frame dragging need not coincide with congruence vorticity. Tidal curvature, deformation rate, and wave strain are distinguished. These effective geometric results define possible reconstruction targets for source research. A geometry-first task must specify its source data and map, distinguish local from global claims, and account for every imported metric or observer structure. Neither the source variable nor its relation to spacetime is determined by the congruence calculations. ] <abstract-5>
]

#metadata(none) <source-paragraph-0998>
== Why a congruence is useful
#metadata(none) <source-paragraph-0999>
Flow language can express several different physical ideas. A fluid can expand, a family of supported observers can accelerate, neighboring freely falling bodies can acquire relative motion, and a rotating family can fail to define orthogonal spatial hypersurfaces. General relativity (GR) distinguishes these situations mathematically. Treating all of them as a literal swirl would obscure those distinctions.

A #emph[congruence] is a smooth family of nonintersecting worldlines on a region of spacetime. A timelike congruence describes a family of observers, or the motion of a suitable continuous matter model. Its geometric quantities give a disciplined effective meaning to the word flow. This is standard relativistic kinematics #cite(<Raychaudhuri1955>) #cite(<EllisVanElst1999>)#text(";") the present use does not introduce an additional gravitational field.

The source hypothesis seeks a physical origin for the geometry accessible to local observers. Foundations assumes a smooth source manifold $cal(A)$ and leaves $Phi_("src")$ undefined. No source-to-metric or source-to-congruence map is given. The calculations below supply a geometric dictionary within GR, not a derivation from the source.

#metadata(none) <view-G-normalization>
== Spacetime, normalization, and observer choice
Use signature $( - + + + )$ and the Levi-Civita connection. Our curvature convention is
#curvature-sign("orig-unlabelled-equation-083")
#metadata(none) <source-paragraph-1011>
The congruence is represented by a future-directed four-velocity
#observer-normalization("geometry:eq:unitnorm")
In length-valued coordinates, $u$ has velocity dimensions. When an example uses $t$ in seconds, its time component is correspondingly $u^(t) = upright(d) t slash upright(d) tau$; this does not change the normalization.

#metadata(none) <source-paragraph-1018>
The effective field equation is
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <geometry:eq:einstein>
#metadata(none) <source-paragraph-1023>
The kinematic identities developed first do not require #{equation-reference("geometry:eq:einstein")}. That equation enters when curvature is related to matter or a particular gravitational solution is chosen.

#metadata(none) <source-paragraph-1025>
There is no unique congruence assigned to every metric. Comoving cosmological observers, static supported observers, and freely falling detectors are different choices made for different questions. If a matter model supplies a velocity, that velocity has a physical interpretation within the model; it is not automatically a universally preferred frame for all laws. Kinematic scalars are coordinate-invariant once $u$ is fixed, but generally change when the observer family changes.

#metadata(none) <view-G-projector>
== Local rest space and relative velocity
#ordered-projector-algebra

#lorentzian-projector-setting

The rest-space metric and projector are
#rest-projector("geometry:eq:projector")
#lorentzian-projector-tensor

#metadata(none) <view-G-rest-rank>
At this event the contraction, composition and trace are
#rest-projector-identities("geometry:eq:projectorprops")
#metadata(none) <view-G-rest-positive>
#lorentzian-rest-geometry
#rest-space-scope


#block[
#ordered-projector-decomposition

#ordered-projector-limits
] <scope-ordered-projector>
#metadata(none) <view-G-vector-split>
Every tangent vector decomposes as
$ X^(mu) = - frac(u_(nu) X^(nu), c^(2)) u^(mu) + h^(mu)_(nu) X^(nu) . $ <geometry:eq:vectordecomp>
#metadata(none) <view-G-relative>
The first term is its temporal component relative to the observer; the second is spatial. For another #emph[normalized future-directed four-velocity] $w$, this can be written
$ w^(mu) = Gamma ( u^(mu) + v^(mu) ) , quad quad u_(mu) v^(mu) = 0 . $ <geometry:eq:reldecomp>
#metadata(none) <source-paragraph-1053>
#relative-velocity-at-event

#v(0.55em) Using $w^(2) = - c^(2)$ gives
$ Gamma = - frac(u_(mu) w^(mu), c^(2)) = frac(1, sqrt(1 - v^(2) slash c^(2))) , quad quad v^(2) = h_(mu nu) v^(mu) v^(nu) . $ <geometry:eq:gammafactor>
The normalization of $w$ is necessary; an arbitrary rescaled timelike tangent does not give the same Lorentz factor. Equations #{equation-reference("geometry:eq:reldecomp")}–#{equation-reference("geometry:eq:gammafactor")} are the usual local special-relativistic relative-velocity relations, expressed covariantly.

#metadata(none) <view-G-spatial-derivative>
== Expansion, shear, vorticity, and acceleration
For a scalar $f$, spatial differentiation is
$ D_(mu) f = h_(mu)^(alpha) nabla_(alpha) f . $ <geometry:eq:projectedderivative>
For a spatial covector $X_(nu)$, every free index must be projected:
#projected-covector-derivative("orig-unlabelled-equation-092")
#project-every-free-index

#metadata(none) <view-G-kinematics>
The observer acceleration and expansion scalar are
$ a_(mu) = u^(nu) nabla_(nu) u_(mu) , $ <geometry:eq:acceleration>
$ theta = nabla_(mu) u^(mu) . $ <geometry:eq:expansion>
The projected derivative $B_(mu nu) = h_(mu)^(alpha) h_(nu)^(beta) nabla_(alpha) u_(beta)$ splits into its trace, symmetric trace-free part, and antisymmetric part:
$ sigma_(mu nu) = B_(( mu nu )) - frac(1, 3) theta h_(mu nu) , $ <geometry:eq:shear>
$ omega_(mu nu) = B_([ mu nu ]) . $ <geometry:eq:vorticity>
#metadata(none) <view-G-kinematic-properties>
Symmetrization and antisymmetrization each include the factor $1 slash 2$. These definitions imply
#orthogonality-and-trace("geometry:eq:kinematicprops")
#metadata(none) <view-G-derivative-split>
The full derivative is therefore
$ boxed(nabla_(mu) u_(nu) = frac(1, 3) theta h_(mu nu) + sigma_(mu nu) + omega_(mu nu) - frac(u_(mu) a_(nu), c^(2)) .) $ <geometry:eq:flowdecomp>
The acceleration term accounts for the part not contained in the spatial derivative. Contracting the first index with $u^(mu)$ recovers $a_(nu)$, which checks its sign and normalization.

#metadata(none) <source-paragraph-1100>
Expansion describes fractional local volume change; shear describes anisotropic deformation rate; vorticity describes local twisting of the observer directions; acceleration measures departure from geodesic motion. In a length-valued orthonormal frame, $theta$, $sigma$, and $omega$ have dimensions $T^(- 1)$, while $a$ has dimensions $L slash T^(2)$. These quantities describe $( g , u )$ together. They are not four independent gravitational substances, nor an invariant partition of all gravitational phenomena.

== Raychaudhuri evolution
#metadata(none) <view-G-ricci-step>
=== Derivation with the stated normalization
#metadata(none) <source-paragraph-1104>
#first-raychaudhuri-step
#acceleration-product-rule("orig-unlabelled-equation-099")
$ nabla_(mu) a^(mu) = ( nabla_(mu) u^(nu) ) ( nabla_(nu) u^(mu) ) + u^(nu) nabla_(nu) theta + R_(mu nu) u^(mu) u^(nu) . $ <orig-unlabelled-equation-100>
#metadata(none) <view-G-raychaudhuri>
The contraction of #{equation-reference("geometry:eq:flowdecomp")} gives
#contracted-gradient-square("orig-unlabelled-equation-101")
#metadata(none) <source-paragraph-1118>
#vanishing-acceleration-cross-terms
#raychaudhuri-identity("geometry:eq:raychaudhuri", boxed)
This is the Raychaudhuri identity for the definitions used here #cite(<Raychaudhuri1955>) #cite(<EllisVanElst1999>). Every term has dimensions $T^(- 2)$. There is no additional factor $c^(- 2)$ on the Ricci contraction because the four-velocity already has norm $- c^(2)$.

#metadata(none) <view-G-accel-divergence>
#full-divergence
#projected-acceleration-divergence("orig-unlabelled-equation-103")
#alternate-divergence-scope

#metadata(none) <view-G-focusing>
=== Focusing and the meaning of rotation
For geodesic observers $a = 0$. For an irrotational geodesic congruence, the vorticity term also vanishes. If $R_(mu nu) u^(mu) u^(nu) ≥ 0$, #{equation-reference("geometry:eq:raychaudhuri")} gives $dot(theta) ≤ - theta^(2) slash 3$. This is a conditional focusing statement, not a universal claim that every observer congruence must contract.

#metadata(none) <view-G-frobenius>
Frobenius provides the local integrability criterion
$ omega_(mu nu) = 0 quad ⇔ quad u_("[" mu) nabla_(nu) u_(rho "]") = 0 quad ⇔ quad "local hypersurface orthogonality" . $ <geometry:eq:frobenius>
The result assumes a smooth nonvanishing timelike field. It does not, by itself, supply a global foliation. Nonzero vorticity obstructs orthogonal local slices for that observer family, not the existence of all possible spatial slicings of the spacetime.

#metadata(none) <view-G-volume>
== Cosmological expansion and defocusing
Take three infinitesimal connecting vectors $xi_A$ carried with the flow, so $[u, xi_A] = 0$. Their local spatial projections are $X_A = h xi_A = xi_A + lambda_A u$, with $h$ acting as the spatial projector. Torsion freedom gives $nabla_u xi_A = nabla_(xi_A) u$. Substitute $xi_A = X_A - lambda_A u$ into the derivative of $X_A$. The two terms proportional to the acceleration cancel, leaving $nabla_u X_A = nabla_(X_A) u + u(lambda_A) u$. Pairing with a spatial $X_B$ removes the last term. For a bundle with three independent projected directions, define $G_(A B) = g(X_A, X_B)$ and its local rest volume $V = sqrt(det G)$. Metric compatibility gives two terms in $u(G_(A B))$, one from each connecting direction. Each term contracts with the inverse Gram matrix to the spatial trace of $B$, the projected velocity gradient. The Jacobi determinant identity gives $u(log V) = frac(1, 2) G^(A B) u(G_(A B))$. The two equal contributions leave the trace $theta$. Thus the proper-time rate is
$ frac(1, V) frac(upright(d) V, upright(d) tau) = theta . $ <geometry:eq:volumeexpansion>
The statement concerns local measured volume and requires no embedding in a larger container.

#metadata(none) <view-G-flrw>
For comoving observers in a Friedmann–Lemaître–Robertson–Walker (FLRW) spacetime,
$ upright(d) s^(2) = - c^(2) upright(d) t^(2) + a ( t )^(2) upright(d) Sigma_(k)^(2) , quad quad u = partial_(t) , $ <orig-unlabelled-equation-106>
where $a$ is a length and $upright(d) Sigma_(k)^(2)$ is a dimensionless constant-curvature spatial metric. The determinant gives
$ theta = frac(1, sqrt(- g)) partial_(t) sqrt(- g) = 3 frac(dot(a), a) = 3 H , quad quad a_(mu) = sigma_(mu nu) = omega_(mu nu) = 0 . $ <geometry:eq:flrwtheta>
Thus an expanding cosmology need not involve vorticity. It is the volume-changing part of this particular congruence's motion.

#metadata(none) <view-G-fluid-ricci>
For a comoving perfect fluid with non-$Lambda$ mass-equivalent density $rho$ and pressure $p$, trace reversal and the normalized contractions in #edition-link(<claim-g27>, "part-0004.pdf, Observer geometry, G27", whole-edition)[the G27 note] give
$ R_(mu nu) u^(mu) u^(nu) = 4 pi G ( rho + frac(3 p, c^(2)) ) - Lambda c^(2) . $ <orig-unlabelled-equation-108>
#metadata(none) <view-G-flrw-acceleration>
Substituting into #{equation-reference("geometry:eq:raychaudhuri")} gives
$ dot(theta) = - frac(1, 3) theta^(2) - 4 pi G ( rho + frac(3 p, c^(2)) ) + Lambda c^(2) , $ <geometry:eq:raychaudhuri_flrw_lambda>
and therefore
$ frac(timedotdot(a), a) = - frac(4 pi G, 3) ( rho + frac(3 p, c^(2)) ) + frac(Lambda c^(2), 3) . $ <geometry:eq:flrw_accel_lambda>
The same result is obtained from the Friedmann equations in Relativistic Recovery. Positive $Lambda$ opposes focusing, but produces net acceleration only when the total right-hand side is positive. A negative-pressure component contributes similarly only according to its actual stress tensor and matter dynamics.

#v(0.55em) A constant $Lambda$ can be represented by $T^(( Lambda ))_(mu nu) = - Lambda c^(4) g_(mu nu) slash ( 8 pi G )$. A general dark-energy fluid is not interchangeable with this tensor. The geometric calculation here does not identify either component with $Phi_("src")$ or derive its magnitude.

#metadata(none) <source-paragraph-1189>
== Static support and gravitational redshift
=== The lapse gradient is a proper acceleration
#metadata(none) <view-G-static>
For a static region with $N > 0$,
$ upright(d) s^(2) = - N ( bold(upright(x)) )^(2) c^(2) upright(d) t^(2) + gamma_(i j) ( bold(upright(x)) ) upright(d) x^(i) upright(d) x^(j) , $ <geometry:eq:staticmetric>
the fixed-position observers have
$ u = N^(- 1) partial_(t) . $ <geometry:eq:staticu>
Their spatial metric is time-independent and they are hypersurface normal, so
$ theta = 0 , quad quad sigma_(mu nu) = 0 , quad quad omega_(mu nu) = 0 . $ <geometry:eq:statickinematics>
#metadata(none) <source-paragraph-1206>
Nevertheless, direct evaluation of $u^(nu) nabla_(nu) u_(mu)$ gives
$ boxed(a_(mu) = c^(2) D_(mu) ln N .) $ <geometry:eq:staticacceleration>
This is already the observer's physical four-acceleration; it must not be multiplied by another $c^(2)$. The $c = 1$ lapse relation is common in the $3 + 1$ literature #cite(<Gourgoulhon2010>, supplement: [revised preprint, version 2, 2011]).

#metadata(none) <view-G-static-weak>
#v(0.55em) Let $epsilon = sup abs(Phi) slash c^2 ≪ 1$ and let $L$ be the variation scale. Assume that $N$ is uniformly bounded away from zero, the lapse remainder and its first spatial derivatives are uniformly $O(epsilon^2)$ and $O(epsilon^2 slash L)$, and $partial_i (Phi slash c^2)=O(epsilon slash L)$. Then
$ N = 1 + frac(Phi, c^(2)) + O ( epsilon^(2) ) , $ <geometry:eq:lapseweakfield>
so
$ a_(i) = partial_(i) Phi + O ( c^(2) epsilon^(2) slash L ) . $ <geometry:eq:weakfieldacceleration>
#metadata(none) <source-paragraph-1223>
For the isolated far-zone monopole specified in #link(<view-R-monopole>)[Relativistic Recovery], the positive radial gradient gives outward static support and inward leading free fall. The locally measured magnitude is
$ a_("proper") = sqrt(gamma^(i j) a_(i) a_(j)) . $ <geometry:eq:physicalacceleration>
#metadata(none) <source-paragraph-1228>
Static observers therefore illustrate why gravity cannot be identified with vorticity or expansion. They can have neither while living in curved spacetime.

#metadata(none) <view-G-static-diagnostic>
=== An explicit check of Raychaudhuri
Take the diagnostic metric
$ upright(d) s^(2) = - c^(2) N ( x )^(2) upright(d) t^(2) + upright(d) x^(2) + upright(d) y^(2) + upright(d) z^(2) . $ <orig-unlabelled-equation-118>
On an interval with a positive twice continuously differentiable lapse, the only nonzero connection entries up to lower-index symmetry are $Gamma^t_(t x) = Gamma^t_(x t) = N' slash N$ and $Gamma^x_(t t) = c^2 N N'$. In the stated curvature convention $R^x_(t x t) = partial_x Gamma^x_(t t) - Gamma^x_(t t) Gamma^t_(x t) = c^2 N N''$. The terms proportional to $N'^2$ cancel. The $t,x$ block has one independent curvature component, and the flat $y,z$ directions give zero in the Ricci contraction. Thus $R_(t t) = R^x_(t x t)$. The static velocity has $u^t = 1 slash N$, giving $R_(mu nu) u^mu u^nu = c^2 N'' slash N$. Using the volume density $c N$, the divergence is $(c N)^(-1) partial_x (c N a^x)$, yielding the same value. Together these computations give
$ a^(x) = c^(2) frac(N', N) , quad quad nabla_(mu) a^(mu) = c^(2) frac(N'', N) , quad quad R_(mu nu) u^(mu) u^(nu) = c^(2) frac(N'', N) . $ <orig-unlabelled-equation-119>
The two terms cancel in #{equation-reference("geometry:eq:raychaudhuri")}, as required by $theta = sigma = omega = 0$. For a lapse linear in $x$, the curvature vanishes but the static observers can still accelerate; for a nonlinear lapse, the divergence and curvature terms need not vanish separately. This separates observer acceleration from spacetime curvature and checks the normalization without appealing to a source model.

#metadata(none) <view-G-static-clock>
=== Clock comparison
Static proper time satisfies
$ upright(d) tau = N upright(d) t . $ <geometry:eq:stationarytime>
#metadata(none) <source-paragraph-1249>
For a freely propagating null signal, the Killing energy associated with $partial_(t)$ is constant. Its locally measured frequency is proportional to $1 slash N$, so
$ frac(nu_(R), nu_(E)) = frac(N_(E), N_(R)) , $ <geometry:eq:redshift>
#metadata(none) <source-paragraph-1254>
for the same signal between the stated static emitter $E$ and receiver $R$. With #link(<scope-static-lapse-endpoints>)[the common weak endpoint expansion] and $N_R ≥ N_(∗) > 0$ uniformly, the quotient gives
$ frac(nu_(R) - nu_(E), nu_(E)) = frac(Phi_(E) - Phi_(R), c^(2)) + O ( epsilon^(2) ) . $ <geometry:eq:redshiftweakfield>
The lapse therefore enters both support acceleration and static clock comparison. That common geometric role is a valid interpretive connection. It does not show that a source flow has produced either effect.

#metadata(none) <source-paragraph-1261>
== Vorticity and frame dragging are distinct
The terms rotation, twist, and frame dragging should not be used as synonyms. Vorticity is a property of a chosen congruence. Frame-dragging measurements concern relations between specified observers, gyroscopes, and the geometry of a rotating gravitating system. The choice of reference frame and, often, asymptotic conditions matter.

#metadata(none) <view-G-zamo>
A concrete example is a circular stationary-axisymmetric metric in a region where the following slicing is valid:
$ upright(d) s^(2) = - N^(2) c^(2) upright(d) t^(2) + gamma_(phi phi) ( upright(d) phi - Omega_(Z) upright(d) t )^(2) + gamma_(A B) upright(d) x^(A) upright(d) x^(B) . $ <orig-unlabelled-equation-123>
Here $A , B$ label the two meridional coordinates, $N > 0$, and all coefficients are independent of $t$ and $phi$. Consider
$ u = N^(- 1) ( partial_(t) + Omega_(Z) partial_(phi) ) . $ <orig-unlabelled-equation-124>
The corresponding covector is
$ u_(♭) = - N c^(2) upright(d) t , quad quad u_(phi) = 0 , quad quad Omega_(Z) = - frac(g_(t phi), g_(phi phi)) . $ <orig-unlabelled-equation-125>
These are zero-angular-momentum observers (ZAMOs). Because
$u_(♭) ∧ upright(d) u_(♭) = 0$, their vorticity vanishes. They are the locally nonrotating, hypersurface-normal observers described in #cite(<Gourgoulhon2010>, form: "prose", supplement: [revised preprint, version 2, 2011]). Their coordinate angular velocity $Omega_(Z)$ can nonetheless be nonzero in a rotating gravitational field relative to an appropriate asymptotic reference.

#metadata(none) <view-G-rotation-counterexamples>
Two flat-spacetime examples separate rotation from curvature. In inertial cylindrical coordinates $(t,r,Phi,z)$, set $Phi=phi+Omega t$ with constant $Omega$. The angular term becomes $r^2 (upright(d) phi+Omega upright(d) t)^2$, so $g_(t phi)=r^2 Omega$ although curvature remains zero. Separately, physical rotation follows $partial_t+Omega partial_Phi$ in inertial coordinates. Its normalized timelike velocity is $u=gamma_("rot") (partial_t+Omega partial_Phi)$ with $gamma_("rot")=(1-r^2 Omega^2 slash c^2)^(-1 slash 2)$ on $r abs(Omega)<c$. In a regular chart with $r>0$ and $Omega≠0$, its dual has nonzero wedge as computed in #edition-link(<claim-g38>, "part-0004.pdf, Observer geometry, G38", whole-edition)[the G38 note]. The rotational examples use different objects: a metric component in a rotating chart and a chosen timelike congruence in flat spacetime.

#metadata(none) <source-paragraph-1285>
== Curvature, tidal acceleration, and wave strain
=== The electric Weyl tensor
#metadata(none) <view-G-weyl>
Define the electric part of the Weyl tensor relative to $u$ by
$ E_(mu nu) = frac(1, c^(2)) C_(mu alpha nu beta) u^(alpha) u^(beta) . $ <geometry:eq:weylelectric>
It is spatial, symmetric, and trace-free by the algebraic Weyl identities, whether or not matter is present. Its orthonormal components have dimensions $L^(- 2)$. It describes the Weyl part of the tidal field seen by these observers, not every contribution to geodesic deviation.

#metadata(none) <view-G-deviation>
For neighboring freely falling worldlines with an infinitesimal connecting vector $xi$ commuting with their common geodesic tangent, geodesic deviation is
$ frac(D^(2) xi^(mu), D tau^(2)) = - R^(mu)_(alpha nu beta) u^(alpha) xi^(nu) u^(beta) . $ <geometry:eq:geodesicdeviation>
#metadata(none) <source-paragraph-1300>
The sign follows the stated curvature convention and index ordering. In a Ricci-flat region, $R = C$, so for spatial $xi$,
$ boxed(frac(D^(2) xi^(mu), D tau^(2)) = - c^(2) E^(mu)_(nu) xi^(nu) .) $ <orig-unlabelled-equation-128>
#metadata(none) <source-paragraph-1304>
The factor of $c^2$ converts curvature times separation into acceleration #cite(<Carroll1997>). In a weak static Ricci-flat field, assume that the dimensionless metric remainder and its first and second spatial derivatives are uniformly higher order on the same scale $L$, with bounds $O(epsilon^2 slash L^k)$ for derivative orders $k=0,1,2$. At the comparison event choose a freely falling central curve whose normalized tangent is instantaneously aligned with static time. Use the orthonormal spatial axes of that rest frame for the infinitesimal spatial separation $xi$. In that frame $u^(hat(0))=c$ and the Weyl contraction reduces to $E_(hat(i) hat(j))=C_(hat(i) hat(0) hat(j) hat(0))$. Ricci flatness identifies this with the corresponding Riemann component. In the static weak-field chart with $x^0=c t$ and vanishing time-space metric components, the leading $R_(i 0 j 0)$ in the stated convention is $-partial_i partial_j g_(0 0) slash 2$. The differentiated weak metric $g_(0 0)=-1-2 Phi slash c^2+O(epsilon^2)$ gives the potential Hessian divided by $c^2$. The spatial frame differs from the leading Euclidean chart axes only at first order, so this frame conversion changes the leading curvature at order $O(epsilon^2 slash L^2)$. Raising the first spatial index with $delta^(i k)$ at this order gives relative acceleration $-delta^(i k) partial_k partial_j Phi thin xi^j$.

#metadata(none) <view-G-einstein-tides>
#v(0.55em) Vacuum with $Lambda ≠ 0$ is not Ricci-flat. An Einstein space in four dimensions has $R_(mu nu) = Lambda g_(mu nu)$ and $R = 4 Lambda$. In this index order the Ricci terms of the Riemann–Weyl decomposition contribute $Lambda$ times the metric product $g_(mu nu) g_(alpha beta) - g_(mu beta) g_(alpha nu)$, and the scalar term subtracts $R slash 6$ times that product. Raising the first index and taking the negative tidal contraction gives the contribution $-frac(Lambda, 3) (g(u,u) xi^mu - g(u,xi) u^mu)$. With $g(u,u) = -c^2$ and $g(u,xi) = 0$, the spatial tidal equation becomes
$ frac(D^(2) xi^(mu), D tau^(2)) = - c^(2) E^(mu)_(nu) xi^(nu) + frac(Lambda c^(2), 3) xi^(mu) . $ <orig-unlabelled-equation-129>
#metadata(none) <source-paragraph-1311>
De Sitter spacetime has zero Weyl tensor but nonzero isotropic relative acceleration. Matter supplies further Ricci contributions. These examples show why an expression involving only $E_(mu nu)$ needs a stated regime.

#metadata(none) <view-G-wave-kinematics>
=== Shear, strain, and a weak gravitational wave
Shear is a rate of anisotropic deformation, not the curvature tensor itself. The distinction becomes explicit in a weak vacuum gravitational wave written in transverse–traceless (TT) coordinates:
$ upright(d) s^(2) = - c^(2) upright(d) t^(2) + [ delta_(i j) + h^(upright("TT"))_(i j) ( t , bold(upright(x)) ) ] upright(d) x^(i) upright(d) x^(j) , quad quad partial^(i) h^(upright("TT"))_(i j) = 0 , quad delta^(i j) h^(upright("TT"))_(i j) = 0 . $ <geometry:eq:ttmetric>
Let $epsilon.alt_(h) ≪ 1$ bound the dimensionless wave amplitude, let $T$ be its temporal variation scale, and assume the corresponding derivative bounds. The estimates below refer to that fixed scale, with $| xi |$ the local spatial separation. To first order, the fixed-spatial-coordinate worldlines define a freely falling congruence $u = partial_(t)$. Its projected velocity gradient is
$B_(i j) = frac(1, 2) partial_(t) g_(i j)$. Hence
$ sigma_(i j) = frac(1, 2) dot(h)^(upright("TT"))_(i j) + O ( epsilon.alt_(h)^(2) slash T ) , quad quad theta = O ( epsilon.alt_(h)^(2) slash T ) . $ <orig-unlabelled-equation-131>
#metadata(none) <view-G-wave>
Write $gamma_(i j)=g_(i j)$ for the spatial metric in the displayed TT coordinates. Here $Gamma^i_(t t)=0$ and $Gamma^i_(j t)=frac(1,2)(gamma^(-1) dot(gamma))^(i)_(j)$. With the stated curvature order the relevant terms are $R^i_(t j t)=-partial_t Gamma^i_(j t)-Gamma^i_(k t) Gamma^k_(j t)$. Use $partial_t gamma^(-1)=-gamma^(-1) dot(gamma) gamma^(-1)$ before lowering the first index. This gives $R_(i t j t)=-frac(1,2)timedotdot(gamma)_(i j)+frac(1,4)(dot(gamma) gamma^(-1) dot(gamma))_(i j)$. The stated derivative bounds make the product of first time derivatives and the twice differentiated metric remainder second order in amplitude, with inverse time squared units. In the Ricci-flat wave case the Weyl component equals this Riemann component. Contract with the chosen $u=partial_t$ and divide by $c^2$ to obtain
$ E_(i j) = - frac(1, 2 c^(2)) timedotdot(h)^(upright("TT"))_(i j) + O ( epsilon.alt_(h)^(2) slash ( c^(2) T^(2) ) ) , $ <orig-unlabelled-equation-132>
#metadata(none) <source-paragraph-1331>
so a small spatial separation obeys
$ frac(D^(2) xi^(i), D tau^(2)) = frac(1, 2) delta^(i k) timedotdot(h)^(upright("TT"))_(k j) xi^(j) + O ( epsilon.alt_(h)^(2) | xi | slash T^(2) ) , $ <orig-unlabelled-equation-133>
#metadata(none) <source-paragraph-1336>
at leading order about the central observer. The dimensionless metric perturbation represents strain, its first time derivative gives shear in this congruence, and its second derivative gives tidal acceleration per separation.

These relations explain the connection without identifying the quantities. Arbitrary shear need not indicate radiation, and static congruences can have zero shear despite nonzero tidal curvature. The weak-wave example assumes linear perturbations, the specified observer family, and separations small enough for the local geodesic-deviation description.

The weak-amplitude expansion and the infinitesimal-separation expansion used in local geodesic deviation have separate validity conditions.

#metadata(none) <view-G-local-sr>
== Local special relativity
At an event $p$, one can choose a local inertial frame with
$ g_(a b) ( p ) = eta_(a b) , quad quad partial_(c) g_(a b) ( p ) = 0 , $ <geometry:eq:localinertial>
$ u^(a) ( p ) = ( c , 0 , 0 , 0 ) . $ <geometry:eq:localobserver>
The local line element is consequently
$ upright(d) s^(2) = - c^(2) upright(d) t_("loc")^(2) + upright(d) x_("loc")^(2) + upright(d) y_("loc")^(2) + upright(d) z_("loc")^(2) $ <geometry:eq:localsr>
at the tangent-space level. Relative velocities obey #{equation-reference("geometry:eq:gammafactor")}. A local inertial frame does not remove curvature. Reducing laboratory size reduces finite-region corrections, not curvature itself. Nothing here selects a physical Æther rest frame.

#metadata(none) <view-G-source-milestone>
== A geometry-first source milestone
The observer construction suggests a limited first research target: specify source data and determine whether they support a well-defined local causal geometry or clock relation. This target does not require a simultaneous derivation of Einstein's field equation. It does require an explicit map from the independently specified source objects to the proposed geometric object, together with a statement of which features are assumed and which follow.

If a candidate constructs a metric, its dimension, regularity, nondegeneracy, and signature must be established on the claimed domain. A source metric that is assumed to be Lorentzian cannot then be counted as a derivation of Lorentzian signature. If only causal directions are recovered, the remaining interval scale and calibration of physical clocks must be addressed separately. If an observer field is selected, its role must be stated rather than inferred from the name Æther-flow.

Local and global claims also differ. The rest-space projector above is local; a global family of spatial hypersurfaces requires additional conditions. A source task aimed at experienced space must say whether it concerns a local measurement space, a foliation, or a signal-based reconstruction. Those alternatives cannot be merged by calling each a spatial slice.

The static-support, flat rotating-observer, and zero-vorticity frame-dragging examples provide diagnostic checks against overbroad interpretations. They test proposed identifications among observer quantities and curvature, not the existence of all possible source reconstructions. An AI system should be able to explain which identification a counterexample defeats and which wider questions it leaves open. The next source-level milestone is a construction or obstruction with that same precision, not another change of notation for $( g , u )$.

#metadata(none) <view-G-status>
== Interpretive scope and conclusion
The congruence description makes the flow vocabulary mathematically usable: expansion measures volume change, acceleration distinguishes support from free fall, vorticity tests hypersurface orthogonality, and shear measures anisotropic deformation rate. Curvature controls tidal relations and enters the evolution of these quantities. Their roles overlap in particular situations but are not interchangeable.

This is an account of observers and geometry within the adopted GR model. It adds no independent gravitational degree of freedom and no empirical prediction beyond the corresponding effective model. It also supplies no source-to-congruence map, source clock, or proof that physical spacetime is a slice of $cal(A)$. Those claims require source structure not given here. The geometric results remain useful precisely because their observer choice, normalization, and domain are explicit.
A source-level geometry task can now use these distinctions as explicit targets and diagnostic checks. Its result must identify the assumptions and reconstruction responsible, whether it is a partial construction or an obstruction. The present effective geometry supplies neither a source success nor a source impossibility theorem.




]
