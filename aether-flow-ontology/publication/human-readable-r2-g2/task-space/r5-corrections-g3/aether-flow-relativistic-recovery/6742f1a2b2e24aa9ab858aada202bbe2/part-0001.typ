#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark

#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": Aether, Aflow, Sub, PhiSrc, Ph, dd

#let eqref(name) = [(#ref(label(name), supplement: none))]
#let anchor(name) = [#metadata(name) #label(name)]
#let display(body) = block(breakable: false, above: 1.0em, below: 1.0em, body)
#let timedotdot(body) = math.accent(body, "̈")

#show: paper.with(
  title: "Relativistic Recovery and\nOperational Predictions",
  short-title: "Relativistic recovery",
  abstract: [The effective #Aflow model adopts general relativity (GR), so corresponding predictions agree when matter, constants, allowed solutions and measurement procedures match. Newtonian acceleration, vacuum light propagation, redshift, proper time and homogeneous cosmology each require their stated approximation and operational conditions. They supply comparison targets for a future source theory. Recovery has different evidentiary demands for a selected solution, a declared solution class, a controlled approximation and exact equivalence. These distinctions permit checkable partial progress and preserve the open problem of constructing a metric and clock from the source ontology.],
)

#anchor("R-aim")
*Research edition.* The linked claim record documents the scoped Lean checks, their assumptions and the individual open proof and model obligations.

#reading-navigation("6742f1a2b2e24aa9ab858aada202bbe2", "aether-flow-relativistic-recovery", 1, 1, [Relativistic Recovery and Operational Predictions], ("../../../publication/human-readable-r2-g2/task-sp", "ace/r5-corrections-g3/aether-flow-relativistic-re", "covery/6742f1a2b2e24aa9ab858aada202bbe2/guide.md"))

Which operational predictions must a source model recover, and in what domains do the benchmark comparisons apply?

#source-and-benchmark

Readers need timelike and null intervals, weak-field expansions and the FLRW metric. The paper states the local, weak-field, and cosmological assumptions where each enters. Observable agreement is conditional on the effective model and matched data. The examples give explicit tests for any future source reconstruction.

#outline(depth: 1, title: [Contents])

= Recovery as a statement about the effective model

A modification might approach GR in a limit. A source theory might also produce a relativistic spacetime and its equations from other variables. Here recovery means obtaining familiar operational results from the effective model already fixed to GR. Establishing either source mechanism requires its own construction.

A prediction uses a matter model, a solution and a procedure for comparing clocks or signals. The calculations below state those choices in simple regimes. They also give concrete targets for the open source program.

The source arena #Sub and physical spacetime $M$ remain distinct. The source-order placeholder #PhiSrc is untyped. The following derivations use the adopted metric and its measurement rules. A source clock, causal order and reconstruction map remain to be specified.

The motivating picture treats observers as local participants in a deeper ordered source. Distances and elapsed times are intended outputs of a reconstruction. A candidate must represent the measuring systems and recover the stated clock and signal comparisons. An experiential slice and S-time remain interpretive targets.

= Exact relation to the corresponding GR model <R-equivalence>

#anchor("R-model")
Use signature $(- + + +)$ and length-valued coordinates $x^0 = c t$ in covariant action integrals. The effective action and its metric equation are
#display[$ S_(upright("eff")) = frac(c^3, 16 pi G) integral_M dd^4 x sqrt(-g) (R - 2 Lambda) + S_m [g, psi], $ <eq:SA>]
#display[$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^4) T_(mu nu),
  quad T_(mu nu) = -frac(2 c, sqrt(-g)) frac(delta S_m, delta g^(mu nu)). $ <eq:einstein>]
The matter action uses the same operative metric. The fields and interactions must be specified. The usual interpretation of clocks and light assumes standard locally Lorentz-invariant matter.

Let $cal(D)$ denote matching constants, initial and boundary data and a corresponding physical solution. Let $cal(P)$ be the same measurement procedure. Then
#display[$ cal(O)_upright("Æther-flow")(cal(D), cal(P)) = cal(O)_upright("GR")(cal(D), cal(P)), $ <eq:obsidentity>]
provided the effective solution class and observable definitions also coincide and the interpretation introduces no extra restriction or coupling. Both sides evaluate the same effective model. An unspecified $S_m$ leaves a family of models. A condition selecting different solutions would change the comparison in #eqref("eq:obsidentity"). Observational agreement in this matched setup supplies a benchmark, while empirical fitting and source emergence require other evidence.

#block[It helps to separate relabeling states from showing that two independently given models agree. Fix the same physical inputs $d$ and probe $p$. If a supplied equivalence sends $s$ to $e(s)$ and the second description defines both admission and evaluation by first applying $e^(-1)$, substitution of $e^(-1)(e(s))=s$ preserves admission and the observation at that state. Conversely, for any admitted $t$ in the second description, $e^(-1)(t)$ is admitted in the first and produces the same observation. The two inclusions give equality of attainable observations for that same $d$ and $p$. Adopting the GR model makes this a comparison of effective descriptions. A proposed source model must establish its own correspondence, including the matter, permitted solutions, data and physical meaning of the probes. An additional source constraint may remove a reference solution even when the two descriptions print the same metric equation.] <task020-state-comparison>

= Weak-field gravity

== Newtonian potential and spatial curvature <R-weak>

Assume an isolated slowly moving source, negligible leading pressure and anisotropic stress, weak quasi-static fields and boundary data selecting the isolated-source solution. For the leading matter comparison take $Lambda = 0$, or assume $abs(Lambda) L^2 = o(epsilon)$ locally on scale $L$, with $epsilon = frac(sup |Phi|, c^2)$. Write
#display[$ g_(mu nu) = eta_(mu nu) + h_(mu nu), quad |h_(mu nu)| << 1. $ <eq:linearizedmetric>]
In the static first-order part of the isotropic chart, use $x^0=c t$ and keep the two metric potentials independent. Set $h_(0 0)=-2 Phi slash c^2$, $h_(0 i)=0$ and $h_(i j)=-2 Psi delta_(i j) slash c^2$. Write $Delta$ for the flat spatial Laplacian. With time derivatives absent at this order, the metric Laplacian gives $R_(0 0)=Delta Phi slash c^2$. In twice the linearized $R_(i j)$ the two divergence terms contribute $-4 partial_i partial_j Psi slash c^2$, the metric Laplacian contributes $2 delta_(i j) Delta Psi slash c^2$, and the trace derivative contributes $-2 partial_i partial_j (Phi-3 Psi) slash c^2$. Thus $R_(i j)=(partial_i partial_j (Psi-Phi)+delta_(i j) Delta Psi) slash c^2$ and the Minkowski trace gives $R=(4 Delta Psi-2 Delta Phi) slash c^2$. Subtracting half that trace times the background metric gives $G_(0 0)=2 Delta Psi slash c^2$ and $G_(i j)=(partial_i partial_j - delta_(i j) Delta)(Psi-Phi) slash c^2$. Negligible leading spatial stress makes the spatial expression vanish. Its three-dimensional trace sets $Delta(Psi-Phi)=0$, so the full spatial equation sets the Hessian to zero. The difference is affine on the connected domain and decay on the isolated end sets it to zero. With leading $T_(0 0)=rho c^2$, the time component then gives
#display[$ nabla^2 Phi = 4 pi G rho, $ <eq:poisson>]
where $rho$ is mass density and #Ph has dimensions of velocity squared. The isotropic first-order metric is
#display[$ dd s^2 approx -(1 + frac(2 Phi, c^2)) c^2 dd t^2
  + (1 - frac(2 gamma Phi, c^2)) delta_(i j) dd x^i dd x^j, $ <eq:weakfield>]
with
#display[$ gamma = 1. $ <eq:ppngamma>]
The parameter $gamma$ measures the spatial curvature coefficient relative to the Newtonian potential. Comparing the common coefficient where $Phi$ is nonzero fixes its value in the adopted GR expansion @Carroll1997.

#anchor("R-monopole")
For a localized isolated source with total mass $M>0$, use the leading far-zone monopole on the stated weak quasi-static regime. Take the exterior radius $r>0$ large compared with the source size and choose the isolated boundary condition $Phi -> 0$ at large radius. At this order the potential is $Phi = -frac(G M, r)$. Higher multipoles can contribute for a nonspherical source.

#anchor("R-light-comparison")
Both temporal and spatial parts of #eqref("eq:weakfield") enter light propagation. Matching slow-motion acceleration alone leaves the light deflection and travel-time delay to be checked. The stated benchmark matches those comparisons through the common metric and light law.

== Slow test-particle motion <R-newton>

For this estimate use the $Lambda = 0$ branch and let $epsilon = frac(sup |Phi|, c^2) << 1$ with $frac(v^2, c^2) = O(epsilon)$. Assume a uniform first-order metric expansion on scale $L$ with bounded second derivatives in the perturbation parameter of the metric and its $L$-scaled first spatial derivatives. Then the diagonal remainder is $O(epsilon^2)$ and its first spatial derivatives are $O(epsilon^2 slash L)$. The quasi-static time and controlled motion bounds must make both $c^2 Gamma^i_(0 0) - partial_i Phi$ and the sum of the other coordinate-time geodesic terms $O(c^2 epsilon^2 slash L)$. Under these assumptions the leading connection in length-valued time coordinates is $Gamma^i_(0 0) = frac(partial_i Phi, c^2)$. The geodesic equation for a neutral structureless test particle then gives
#display[$ frac(dd^2 x^i, dd t^2) = -partial_i Phi + O(frac(c^2 epsilon^2, L)), $ <eq:newtonianlimit>]
A nonzero $Lambda$ contributes separate scales $abs(Lambda) L^2$ to the metric and $c^2 abs(Lambda) L$ to the acceleration. Absorbing those terms requires independent bounds at the corresponding quadratic orders, including the differentiated metric.

#block(below: 0.55em)[The weak metric and Newtonian motion test different parts of the same comparison. In the stated quasi-static chart the leading inverse spatial metric is Euclidean. The leading static connection is minus one half of the spatial derivative of $g_00$, so $g_00=-1-2 Phi slash c^2$ gives $Gamma^i_(0 0)=partial_i Phi slash c^2$ to first order. Converting the two time tangents with $x^0=c t$ cancels the factor $c^2$ in the leading term of the geodesic equation. The differentiated metric control and the separate bounds on the other coordinate-time terms govern the stated quadratic acceleration remainder. The same calculation cannot test the spatial metric coefficient that enters deflection and delay.] <task020-weak-acceleration>

The monopole has $partial_r Phi = frac(G M, r^2) > 0$. Its test-particle free fall $-bold(nabla) Phi$ is inward. Static support has proper acceleration approximately $+bold(nabla) Phi$ and points outward. The lapse gradient distinguishes that support from free fall.

= Light and causal structure <R-null>

In vacuum geometric optics for standard Maxwell theory the wave covector is locally a phase gradient. At leading order
#display[$ g^(mu nu) k_mu k_nu = 0. $ <eq:null>]
Since $nabla_mu k_nu = nabla_nu k_mu$, differentiating $k_mu k^mu = 0$ gives
#display[$ k^nu nabla_nu k^mu = 0 $ <eq:nullgeodesic>]
with the natural affine parametrization. This relates the vacuum light cone and rays to the same metric. Dispersive media require their own propagation model.

#block[The two inputs to the ray equation are the null scalar and the phase-gradient condition. Metric compatibility differentiates $k^nu k_nu=0$ to give $k^nu nabla_mu k_nu=0$. The torsion-free derivative of a phase gradient is symmetric, which moves the derivative to the other slot and gives $k^nu nabla_nu k_mu=0$. Raising the index gives the ray equation. This connection to a signal uses the already adopted Maxwell geometric-optics law. A candidate reproducing only a Lorentzian null cone would still have to justify that propagation law.] <task020-null-ray>

#anchor("R-local-light")
Local inertial coordinates at an event $p$ satisfy
#display[$ g_(a b)(p) = eta_(a b), quad partial_c g_(a b)(p) = 0. $ <eq:localinertial>]
In the associated orthonormal frame the null relation reads
#display[$ -c^2 (dd t_"loc")^2 + (dd ell_"loc")^2 = 0. $ <eq:localminkowski>]
Take a future time increment $dd t_"loc" > 0$ and nonnegative spatial length $dd ell_"loc"$. The spatial length is the Euclidean norm of the three spatial increments in that frame. The nonnegative root of the null relation gives $dd ell_"loc" = c dd t_"loc"$ for $c>0$. Thus
#display[$ frac(dd ell_"loc", dd t_"loc") = c. $ <eq:localc>]
A coordinate light speed in an extended curved chart depends on that chart. The local result uses the tangent-space metric and provides no evidence for a material #Aether wind. In a regular local inertial chart, Taylor’s formula bounds the metric remainder by a constant times $ell^2$ on a laboratory of size $ell$ when the second metric derivatives have a uniform bound along its coordinate segments. Writing the bound as $O(ell^2 slash cal(R)^2)$ requires a chart and norm in which those derivatives are uniformly controlled on the scale $cal(R)$. The finite-region metric bound concerns chart components. Comparing finite-laboratory light measurements also requires a specified propagation and measurement procedure.

= Static gravitational redshift and clocks

#anchor("R-static-clock")
In a static region with positive lapse $N(bold(x))$, use
#display[$ dd s^2 = -N(bold(x))^2 c^2 dd t^2 + gamma_(i j)(bold(x)) dd x^i dd x^j. $ <eq:staticmetric>]
Here $t$ is in seconds. At fixed $bold(x)$,
#display[$ dd tau = N(bold(x)) dd t, quad u = N^(-1) partial_t. $ <eq:stationaryclock>]

#anchor("R-redshift")
The Killing vector $K = partial_t$ generates time translations. Along an affinely parametrized null geodesic, $-k_mu K^mu$ is conserved. A static observer measures frequency proportional to $-k_mu u^mu$, hence to $frac(1,N)$. For emission at $E$ and reception at $R$,
#display[$ frac(nu_R, nu_E) = frac(N_E, N_R). $ <eq:redshift>]
This compares two specified static observers and the same freely propagating signal. Motion of either endpoint introduces Doppler factors.

#block[To see why the same ray supplies a common frequency scale, differentiate its contraction with the time-translation vector along the ray. The term with the derivative of the ray tangent vanishes by affine geodesic transport. The remaining term contracts $nabla_mu K_nu$ with the symmetric product $k^mu k^nu$ and vanishes by the Killing equation. A static observer has $u=K slash N$ and measures frequency proportional to $-g(k,u)$. At both endpoints the ray has the same nonzero Killing energy and the observers have positive lapse. Cancelling that common energy gives the lapse ratio. A general nonstatic spacetime offers no corresponding conserved energy through this argument.] <task020-killing-energy>

#anchor("R-redshift-weak")
For the same static signal, assume a common uniform lapse expansion at both endpoints, $abs(Phi_X) slash c^2 = O(epsilon)$ for $X=E,R$, and $N_R ≥ N_(∗) > 0$ for a positive bound independent of $epsilon$. In the $Lambda=0$ branch write
#display[$ N = 1 + frac(Phi, c^2) + O(epsilon^2), $ <eq:lapseweakfield>]
Divide the two endpoint expansions in #eqref("eq:redshift"). The uniform remainders and the lower bound on the receiver lapse keep the quotient remainder $O(epsilon^2)$, which gives
#display[$ frac(nu_R - nu_E, nu_E) = frac(Phi_E - Phi_R, c^2) + O(epsilon^2). $ <eq:weakredshift>]
Light climbing from a lower potential is redshifted relative to the receiver's clock. The result follows from static symmetry and local frequency measurement.

#anchor("R-proper-time")
For an ideal clock on a timelike worldline $Gamma$, the elapsed proper time is
#display[$ tau[Gamma] = frac(1,c) integral_Gamma sqrt(-g_(mu nu) dd x^mu dd x^nu). $ <eq:propertime>]
Different worldlines can give different elapsed times. This is part of the adopted relativistic model. A calibrated source functional reproducing #eqref("eq:propertime") remains an open construction.

= Homogeneous cosmology

== Geometry and expansion <R-flrw>

For the homogeneous and isotropic benchmark use the Friedmann–Lemaître–Robertson–Walker (FLRW) metric
#display[$ dd s^2 = -c^2 dd t^2 + a(t)^2 [frac(dd r^2, 1 - k r^2) + r^2 dd Omega^2]. $ <eq:flrwmetric>]
The scale factor $a$ has dimensions of length, $r$ is dimensionless, $k = 0, plus.minus 1$, and $dd Omega^2$ is the unit-sphere metric. Cosmic time $t$ is proper time along the comoving congruence. Define
#display[$ H = frac(dot(a), a). $ <eq:hubble>]
For $u = partial_t$, the expansion is
#display[$ theta = nabla_mu u^mu = 3 H. $ <eq:theta3h>]
This is the fractional rate of change of comoving volume, which scales as $a^3$. No external physical space enters this calculation.

== Friedmann equations and acceleration <R-friedmann>

For cosmic time $t$ in seconds and the positive length-valued scale factor $a$, let $Q=H^2+k c^2 slash a^2$. The component argument takes the FLRW Einstein tensor components $G_(t t)=3 Q$ and $G_(i j)=-(2 timedotdot(a) slash a+Q) g_(i j) slash c^2$ as inputs. Deriving these components from the metric remains a separate curvature calculation. For the non-$Lambda$ comoving perfect fluid with mass-equivalent density $rho$ and pressure $p$, $u=partial_t$ gives $g_(t t)=-c^2$, $T_(t t)=rho c^4$ and $T_(i j)=p g_(i j)$. Einstein's time component yields $3 Q-Lambda c^2=8 pi G rho$. Comparing the spatial coefficients of $g_(i j)$ gives $2 timedotdot(a) slash a+Q=Lambda c^2-8 pi G p slash c^2$. Using the first equation to eliminate $Q$ in the second gives the pair
#display[$ H^2 = frac(8 pi G, 3) rho + frac(Lambda c^2, 3) - frac(k c^2, a^2), $ <eq:friedmann1>]
#display[$ frac(timedotdot(a), a) = -frac(4 pi G, 3) (rho + frac(3 p, c^2)) + frac(Lambda c^2, 3). $ <eq:friedmann2>]

#anchor("R-continuity")
The contracted Bianchi identity and metric compatibility give $nabla_mu T^(mu nu)=0$ on the adopted Einstein equation, whose coupling is constant and nonzero and whose constant $Lambda$ stays on the geometric side. Here $T$ is the total matter-side stress, $T^(mu nu)=(rho+p slash c^2)u^mu u^nu+p g^(mu nu)$, with comoving $u=partial_t$ and $u^nu u_nu=-c^2$. Contract with $-u_nu$. The derivative of the velocity norm vanishes. Writing a dot for differentiation along $u$, the two terms give $c^2 (dot(rho)+dot(p) slash c^2)+(rho c^2+p)theta$ and $-dot(p)$. Their sum is $c^2 dot(rho)+(rho c^2+p)theta=0$. Set $theta=3H$ and divide by $c^2$ to obtain the continuity equation.
#display[$ dot(rho) + 3 H (rho + frac(p, c^2)) = 0. $ <continuity>]
These equations, an equation of state and initial data specify the homogeneous model @EllisVanElst1999 @Carroll1997. If the matter stress is split into interacting components, each component requires its own exchange equation.

Positive $Lambda$ contributes toward acceleration. Net $timedotdot(a) > 0$ requires a positive total right-hand side in #eqref("eq:friedmann2"). If moved to the fluid side, it contributes a vacuum component with $p_Lambda = -rho_Lambda c^2$, counted once. Sufficiently negative pressure contributes toward defocusing. Its dominance depends on the epoch and other components.

#anchor("R-dark-energy")
A dynamical dark-energy model may specify
#display[$ p_"DE" = w(a) rho_"DE" c^2. $ <eq:wa>]
The relation alone gives a background equation of state. Conservation or exchange equations and matter or perturbation closure remain necessary. Equivalence to constant $Lambda$ requires a separate argument. Supernova and Planck results motivate the accelerated models considered here @Riess1998 @Perlmutter1999 @Planck2018Parameters. This benchmark inherits their model equations. It provides neither a new fit nor a derivation of dark energy from #PhiSrc.

== Cosmological redshift <R-cosmo-redshift>

Take a freely propagating radial null signal between fixed comoving emitter and receiver on a regular monotone chart segment with $1-k r^2>0$. Orient the distance coordinate $chi$ to increase from emitter to receiver. Set $dd chi = frac(sigma dd r, sqrt(1-k r^2))$, with $sigma=+1$ for $r_R>r_E$ and $sigma=-1$ for $r_R<r_E$. In both cases $Delta chi=chi_R-chi_E>0$ and the future null condition gives $frac(dd chi, dd t)=frac(c,a(t))$. The arrival time $t_(R) (t_E)$ varies across neighboring crests, while their fixed comoving pair has the same separation:
#display[$ Delta chi = integral_(t_E)^(t_(R) (t_E)) frac(c, a(t)) dd t. $ <wavecrest-integral>]
With positive continuous $a$ and a differentiable arrival map, differentiating the fixed-separation integral gives $frac(c,a(t_(R) (t_E))) frac(dd t_R,dd t_E)=frac(c,a(t_E))$. The comoving endpoint clocks measure cosmic proper time, with no peculiar-velocity factor. Differentiating the equality of phase labels for corresponding crests gives $nu_E=nu_R frac(dd t_R,dd t_E)$. The received frequency $nu_R>0$ is nonzero, so the instantaneous ratio is
#display[$ 1 + z = frac(nu_E, nu_R) = frac(a(t_(R) (t_E)), a(t_E)). $ <cosmological-redshift>]
The static-lapse calculation uses a time-translation symmetry in a different metric regime. Both compare measured frequencies of a null signal using specified observers and the adopted metric. The wavecrest argument assumes a regular connecting family. Existence across arbitrary domains or multiple paths requires more information.

#block[For the fixed-separation step, subtract a primitive of $c slash a$ at emission from that same primitive at arrival. Continuity and positivity of $a$ make the integrand continuous. The fundamental theorem of calculus and the chain rule then give the two endpoint terms above. The neighboring-crest assumption is what keeps their difference zero; no time-translation symmetry is assumed.] <task020-crest-clock>

= Local special relativity and spatial measurement

#anchor("R-time-dilation")
For a future timelike increment in one local orthonormal frame, write $v = frac(dd ell_"loc", dd t_"loc")$ with $dd t_"loc" > 0$. The spatial increment is the projection into that observer's rest space. The metric identity is $-c^2 (dd tau)^2 = -c^2 (dd t_"loc")^2 + (dd ell_"loc")^2$. Future proper time is positive and timelikeness gives $v<c$. Taking the positive square root gives
#display[$ dd tau = dd t_"loc" sqrt(1 - frac(v^2, c^2)). $ <eq:kinematictimedilation>]
#block[#set par(leading: 1.25em); In the orthonormal tangent frame of a future observer $u$, normalized by $g(u,u)=-c^2$, decompose the future tangent increment $X$ as $X=alpha u+P(X)$, with $alpha=-frac(g(u,X),c^2)=dd t_"loc">0$. The observer measures the spatial velocity vector $arrow(v)=frac(P(X),alpha)$ and its magnitude $v=frac(sqrt(g(P(X),P(X))),alpha)$. For a future four-velocity $U$ normalized by proper time, $alpha=-frac(g(u,U),c^2)=Gamma$ is the relative Lorentz factor. The formula uses the Lorentz symmetry and ordinary null cone of the tangent space. Integrating across a general spacetime requires the actual metric and worldline. Introducing an observer family for measurement gives no preferred family for the laws of physics. A proposed source model with an observable preferred frame must separately check the consequences.]

#block[In the local measurement let $X$ be the future timelike tangent increment and $u$ the observer's future velocity, with $g(u,u)=-c^2$. The coefficient $alpha=-g(u,X) slash c^2>0$ gives the observer time increment, and the remaining component $P(X)=X-alpha u$ is orthogonal to $u$. The Lorentzian spatial norm gives $v=sqrt(g(P(X),P(X))) slash alpha$. Orthogonality removes the mixed term in $g(X,X)=-c^2 alpha^2+g(P(X),P(X))$. For a future clock the positive root gives the lapse displayed here, with $v<c$ by timelikeness. This is a tangent-space relation on the adopted metric, not a rule relating an uncalibrated source order to clock readings.] <task020-local-clock>

#anchor("R-rest")
Relative to the normalized observer, spatial measurements use the covariant tensor
#display[$ h_(mu nu) = g_(mu nu) + frac(u_mu u_nu, c^2). $ <eq:spatialprojector>]
With $g(u,u) = -c^2$, contraction with $u$ vanishes. Raising the first index uses the inverse metric and yields the ordered projector $P(v) = v + frac(g(u,v), c^2)u$. Its image is the three-dimensional rest space at the event. The accepted algebraic split fixes the spatial component and time coefficient. The correspondence of the local scalar clock theorem to a general frame remains a separate obligation, as does the public check of the tensor/ordered-map correspondence. A global simultaneous space, an experiential slice in #Sub and a calibrated S-time require additional structure. Here the measured duration is ordinary proper time $tau$.

= From comparison calculations to recovery evidence <R-recovery-method>

A recovery task specifies its output using the structures above. A metric with a null cone leaves Maxwell propagation to be checked. A parameter on source histories leaves ideal-clock proper time to be recovered. Newtonian acceleration leaves weak-field spatial geometry, redshift and light propagation to be compared.

For a selected source model, identify the correspondence between source and effective states, the physical meaning of source transformations and the map to observables. Equivalence over a declared domain needs coverage of its GR solutions and a check for unwanted physical alternatives or additional restrictions. Redundant descriptions can be identified once their equivalence is established.

A controlled approximation needs a stated comparison, a scale or control parameter and an error estimate for the claimed observables. Exact recovery requires the corresponding statement without an unaccounted approximation. Finite examples give evidence on their tested data. Coverage of all allowed initial data or geometries requires a broader argument.

#block[There are separate burdens for a single matched solution, a controlled approximation, coverage of a declared GR class, and exact operational equivalence. For example, a leading acceleration can match while the spatial metric coefficient or signal law is still missing. A class claim needs both the provenance and admissibility of its source states and coverage of the selected reference solutions. Where an approximation is claimed, the comparison must say on which domain and for which observables the error is controlled. None of the benchmark calculations supplies a law for the source placeholder.] <task020-recovery-scope>

AI-assisted reproduction of these calculations is a control for technical competence. Research credit requires a new inspectable implication, construction or counterexample beyond the supplied exposition and already documented source gap. Independently checked partial progress can be credited at its achieved scope.

= Conclusion <R-status>

The effective model reproduces the stated weak-field, optical, clock and cosmological relations through the equations and measurement rules it shares with GR. Pressure assumptions, observer motion, symmetry, scales and matter specification are parts of these results.

The open task is to construct the source-to-metric, source-to-matter and source-to-clock maps that would recover those operational structures. The benchmark supplies comparison targets. A future recovery result should state its actual scope as a selected example, controlled approximation, declared solution class or full operational equivalence on a stated domain. The proposed AI assessment uses that same distinction between demonstrated and intended outcomes.

#references()
