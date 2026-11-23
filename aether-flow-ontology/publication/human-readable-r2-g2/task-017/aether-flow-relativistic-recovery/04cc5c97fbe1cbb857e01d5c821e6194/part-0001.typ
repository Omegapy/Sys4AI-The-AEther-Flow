#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark

#import "/aether-flow-ontology/publication/shared/paper.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": Aether, Aflow, Sub, PhiSrc, Ph, dd

#let eqref(name) = [(#ref(label(name), supplement: none))]
#let anchor(name) = [#metadata(name) #label(name)]
#let display(body) = block(breakable: false, above: 0.55em, below: 0.6em, body)
#let timedotdot(body) = math.accent(body, "̈")

#show: paper.with(
  title: "Relativistic Recovery and\nOperational Predictions",
  short-title: "Relativistic recovery",
  abstract: [The effective #Aflow model adopts general relativity (GR), so corresponding predictions agree when matter, constants, allowed solutions and measurement procedures match. Newtonian acceleration, vacuum light propagation, redshift, proper time and homogeneous cosmology each require their stated approximation and operational conditions. They supply comparison targets for a future source theory. Recovery has different evidentiary demands for a selected solution, a declared solution class, a controlled approximation and exact equivalence. These distinctions permit checkable partial progress and preserve the open problem of constructing a metric and clock from the source ontology.],
)

#anchor("R-aim")
*Research edition.* The linked claim record documents the scoped Lean checks, their assumptions and the individual open proof and model obligations.

#reading-navigation("04cc5c97fbe1cbb857e01d5c821e6194", "aether-flow-relativistic-recovery", 1, 1, [Relativistic Recovery and Operational Predictions], [#raw("../../../publication/human-readable-r2-g2/task-017/") #raw("aether-flow-relativistic-recovery/") #raw("04cc5c97fbe1cbb857e01d5c821e6194/guide.md")])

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

= Weak-field gravity

== Newtonian potential and spatial curvature <R-weak>

Assume an isolated slowly moving source, negligible leading pressure and anisotropic stress, weak quasi-static fields and boundary data selecting the isolated-source solution. For the leading matter comparison take $Lambda = 0$, or assume $abs(Lambda) L^2 = o(epsilon)$ locally on scale $L$, with $epsilon = frac(sup |Phi|, c^2)$. Write
#display[$ g_(mu nu) = eta_(mu nu) + h_(mu nu), quad |h_(mu nu)| << 1. $ <eq:linearizedmetric>]
The leading field equation gives
#display[$ nabla^2 Phi = 4 pi G rho, $ <eq:poisson>]
where $rho$ is mass density and #Ph has dimensions of velocity squared. The isotropic first-order metric is
#display[$ dd s^2 approx -(1 + frac(2 Phi, c^2)) c^2 dd t^2
  + (1 - frac(2 gamma Phi, c^2)) delta_(i j) dd x^i dd x^j, $ <eq:weakfield>]
with
#display[$ gamma = 1. $ <eq:ppngamma>]
The parameter $gamma$ measures the spatial curvature coefficient relative to the Newtonian potential. Its value in this regime comes from the adopted GR model @Carroll1997.

#anchor("R-monopole")
For a localized isolated source with total mass $M>0$, use the leading far-zone monopole on the stated weak quasi-static regime. Take the exterior radius $r>0$ large compared with the source size and choose the isolated boundary condition $Phi -> 0$ at large radius. At this order the potential is $Phi = -frac(G M, r)$. Higher multipoles can contribute for a nonspherical source.

#anchor("R-light-comparison")
Both temporal and spatial parts of #eqref("eq:weakfield") enter light propagation. Matching slow-motion acceleration alone leaves the light deflection and travel-time delay to be checked. The stated benchmark matches those comparisons through the common metric and light law.

== Slow test-particle motion <R-newton>

For this estimate use the $Lambda = 0$ branch and let $epsilon = frac(sup |Phi|, c^2) << 1$ with $frac(v^2, c^2) = O(epsilon)$. Assume a uniform first-order metric expansion on scale $L$ with bounded second derivatives in the perturbation parameter of the metric and its $L$-scaled first spatial derivatives. Then the diagonal remainder is $O(epsilon^2)$ and its first spatial derivatives are $O(epsilon^2 slash L)$. The quasi-static time and controlled motion bounds must make both $c^2 Gamma^i_(0 0) - partial_i Phi$ and the sum of the other coordinate-time geodesic terms $O(c^2 epsilon^2 slash L)$. Under these assumptions the leading connection in length-valued time coordinates is $Gamma^i_(0 0) = frac(partial_i Phi, c^2)$. The geodesic equation for a neutral structureless test particle then gives
#display[$ frac(dd^2 x^i, dd t^2) = -partial_i Phi + O(frac(c^2 epsilon^2, L)), $ <eq:newtonianlimit>]
A nonzero $Lambda$ contributes separate scales $abs(Lambda) L^2$ to the metric and $c^2 abs(Lambda) L$ to the acceleration. Absorbing those terms requires independent bounds at the corresponding quadratic orders, including the differentiated metric.

The monopole has $partial_r Phi = frac(G M, r^2) > 0$. Its test-particle free fall $-bold(nabla) Phi$ is inward. Static support has proper acceleration approximately $+bold(nabla) Phi$ and points outward. The lapse gradient distinguishes that support from free fall.

= Light and causal structure <R-null>

In vacuum geometric optics for standard Maxwell theory the wave covector is locally a phase gradient. At leading order
#display[$ g^(mu nu) k_mu k_nu = 0. $ <eq:null>]
Since $nabla_mu k_nu = nabla_nu k_mu$, differentiating $k_mu k^mu = 0$ gives
#display[$ k^nu nabla_nu k^mu = 0 $ <eq:nullgeodesic>]
with the natural affine parametrization. This relates the vacuum light cone and rays to the same metric. Dispersive media require their own propagation model.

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

Let $rho$ and $p$ be the mass-equivalent density and pressure of all non-$Lambda$ matter in a comoving perfect-fluid description. Einstein's equation gives
#display[$ H^2 = frac(8 pi G, 3) rho + frac(Lambda c^2, 3) - frac(k c^2, a^2), $ <eq:friedmann1>]
#display[$ frac(timedotdot(a), a) = -frac(4 pi G, 3) (rho + frac(3 p, c^2)) + frac(Lambda c^2, 3). $ <eq:friedmann2>]

#anchor("R-continuity")
The continuity equation is
#display[$ dot(rho) + 3 H (rho + frac(p, c^2)) = 0. $ <continuity>]
These equations, an equation of state and initial data specify the homogeneous model @EllisVanElst1999 @Carroll1997.

Positive $Lambda$ contributes toward acceleration. Net $timedotdot(a) > 0$ requires a positive total right-hand side in #eqref("eq:friedmann2"). If moved to the fluid side, it contributes a vacuum component with $p_Lambda = -rho_Lambda c^2$, counted once. Sufficiently negative pressure contributes toward defocusing. Its dominance depends on the epoch and other components.

#anchor("R-dark-energy")
A dynamical dark-energy model may specify
#display[$ p_"DE" = w(a) rho_"DE" c^2. $ <eq:wa>]
The relation alone gives a background equation of state. Conservation or exchange equations and matter or perturbation closure remain necessary. Equivalence to constant $Lambda$ requires a separate argument. Supernova and Planck results motivate the accelerated models considered here @Riess1998 @Perlmutter1999 @Planck2018Parameters. This benchmark inherits their model equations. It provides neither a new fit nor a derivation of dark energy from #PhiSrc.

== Cosmological redshift <R-cosmo-redshift>

Take a freely propagating radial null signal between fixed comoving emitter and receiver on a regular monotone chart segment with $1-k r^2>0$. Orient the distance coordinate $chi$ to increase from emitter to receiver. Set $dd chi = frac(sigma dd r, sqrt(1-k r^2))$, with $sigma=+1$ for $r_R>r_E$ and $sigma=-1$ for $r_R<r_E$. In both cases $Delta chi=chi_R-chi_E>0$ and the future null condition gives $frac(dd chi, dd t)=frac(c,a(t))$. The arrival time $t_R(t_E)$ varies across neighboring crests, while their fixed comoving pair has the same separation:
#display[$ Delta chi = integral_(t_E)^(t_R(t_E)) frac(c, a(t)) dd t. $ <wavecrest-integral>]
With positive continuous $a$ and a differentiable arrival map, differentiating the fixed-separation integral gives $frac(c,a(t_R)) frac(dd t_R,dd t_E)=frac(c,a(t_E))$. The comoving endpoint clocks measure cosmic proper time, with no peculiar-velocity factor. Differentiating the equality of phase labels for corresponding crests gives $nu_E=nu_R frac(dd t_R,dd t_E)$. The received frequency $nu_R>0$ is nonzero, so the instantaneous ratio is
#display[$ 1 + z = frac(nu_E, nu_R) = frac(a(t_R), a(t_E)). $ <cosmological-redshift>]
The static-lapse calculation uses a time-translation symmetry in a different metric regime. Both compare measured frequencies of a null signal using specified observers and the adopted metric. The wavecrest argument assumes a regular connecting family. Existence across arbitrary domains or multiple paths requires more information.

= Local special relativity and spatial measurement

#anchor("R-time-dilation")
For a future timelike increment in one local orthonormal frame, write $v = frac(dd ell_"loc", dd t_"loc")$ with $dd t_"loc" > 0$. The spatial increment is the projection into that observer's rest space. The metric identity is $-c^2 (dd tau)^2 = -c^2 (dd t_"loc")^2 + (dd ell_"loc")^2$. Future proper time is positive and timelikeness gives $v<c$. Taking the positive square root gives
#display[$ dd tau = dd t_"loc" sqrt(1 - frac(v^2, c^2)). $ <eq:kinematictimedilation>]
In the orthonormal tangent frame of a future observer $u$, normalized by $g(u,u)=-c^2$, decompose the future tangent increment $X$ as $X=alpha u+P(X)$, with $alpha=-frac(g(u,X),c^2)=dd t_"loc">0$. The observer measures the spatial velocity vector $arrow(v)=frac(P(X),alpha)$ and its magnitude $v=frac(sqrt(g(P(X),P(X))),alpha)$. For a future four-velocity $U$ normalized by proper time, $alpha=-frac(g(u,U),c^2)=Gamma$ is the relative Lorentz factor. The formula uses the Lorentz symmetry and ordinary null cone of the tangent space. Integrating across a general spacetime requires the actual metric and worldline. Introducing an observer family for measurement gives no preferred family for the laws of physics. A proposed source model with an observable preferred frame must separately check the consequences.

#anchor("R-rest")
Relative to the normalized observer, spatial measurements use the covariant tensor
#display[$ h_(mu nu) = g_(mu nu) + frac(u_mu u_nu, c^2). $ <eq:spatialprojector>]
With $g(u,u) = -c^2$, contraction with $u$ vanishes. Raising the first index uses the inverse metric and yields the ordered projector $P(v) = v + frac(g(u,v), c^2)u$. Its image is the three-dimensional rest space at the event. The accepted algebraic split fixes the spatial component and time coefficient. The correspondence of the local scalar clock theorem to a general frame remains a separate obligation, as does the public check of the tensor/ordered-map correspondence. A global simultaneous space, an experiential slice in #Sub and a calibrated S-time require additional structure. Here the measured duration is ordinary proper time $tau$.

= From comparison calculations to recovery evidence <R-recovery-method>

A recovery task specifies its output using the structures above. A metric with a null cone leaves Maxwell propagation to be checked. A parameter on source histories leaves ideal-clock proper time to be recovered. Newtonian acceleration leaves weak-field spatial geometry, redshift and light propagation to be compared.

For a selected source model, identify the correspondence between source and effective states, the physical meaning of source transformations and the map to observables. Equivalence over a declared domain needs coverage of its GR solutions and a check for unwanted physical alternatives or additional restrictions. Redundant descriptions can be identified once their equivalence is established.

A controlled approximation needs a stated comparison, a scale or control parameter and an error estimate for the claimed observables. Exact recovery requires the corresponding statement without an unaccounted approximation. Finite examples give evidence on their tested data. Coverage of all allowed initial data or geometries requires a broader argument.

AI-assisted reproduction of these calculations is a control for technical competence. Research credit requires a new inspectable implication, construction or counterexample beyond the supplied exposition and already documented source gap. Independently checked partial progress can be credited at its achieved scope.

= Conclusion <R-status>

The effective model reproduces the stated weak-field, optical, clock and cosmological relations through the equations and measurement rules it shares with GR. Pressure assumptions, observer motion, symmetry, scales and matter specification are parts of these results.

The open task is to construct the source-to-metric, source-to-matter and source-to-clock maps that would recover those operational structures. The benchmark supplies comparison targets. A future recovery result should state its actual scope as a selected example, controlled approximation, declared solution class or full operational equivalence on a stated domain. The proposed AI assessment uses that same distinction between demonstrated and intended outcomes.

#references()
