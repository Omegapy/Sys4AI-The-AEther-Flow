#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/dynamics-variation.typ": metric-variation, interior-stationarity, scalar-equivalence, variational-formal-scope
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark

#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": Aflow, Sub, PhiSrc
#import "/aether-flow-ontology/publication/shared/dark-energy-specification.typ": dark-energy-specification

#let eqref(name) = [(#ref(label(name), supplement: none))]
#let boxed(body) = box(stroke: 0.5pt + black, inset: (x: 4pt, y: 6pt), math.display(body))

#show: paper.with(
  title: "Effective Dynamics and Matter Coupling",
  short-title: "Dynamics",
  abstract: [#block[The effective dynamics of the #Aflow Interpretation of Relativity use the Einstein–Hilbert action with ordinary matter and an optional cosmological constant. This is an adopted benchmark. We fix the units of the action and stress tensor, derive the bulk field equation, distinguish total and separate component conservation, and state the assumptions behind particle, light, and clock descriptions. The isolated, weak quasi-static comparison gives Poisson's equation. The leading test-particle acceleration uses the supplied metric and its separate differentiated bounds. A source-based recovery requires independently specified laws, an explicit reconstruction, and control of any approximation or added assumption. The source origin of this action and the performance of an AI research protocol remain open.] <dynamics-abstract>],
)

*Research edition.* The linked claim correspondence records the exact formal checks and the individual mathematical and specification duties that remain.

#reading-navigation("f1ef200c10e5951fe28176b063f84a2e", "aether-flow-dynamics", 1, 1, [Effective Dynamics and Matter Coupling], ("../../../publication/human-readable-r2-g2/tas", "k-space/r5-corrections-g3/aether-flow-dynamic", "s/f1ef200c10e5951fe28176b063f84a2e/guide.md"))

What follows from the adopted action and specified matter, and what would count as a non-circular source derivation of the dynamics?

#source-and-benchmark

Readers need inverse-metric variation and covariant tensor notation. Keep the matter-shell and compact-support premises with the bulk variation and the weak-field assumptions with its approximation. The action and bulk equation belong to the GR benchmark. The conditional coefficient checks leave the functional setting, geometric variation and passage from stationarity to a local equation with their own obligations.

#outline(depth: 1, title: [Contents])

= What is being specified <dynamics-aim>
An interpretation becomes a predictive physical model only after its fields, equations, and measurement rules have been fixed. The effective model uses the standard gravitational field of general relativity (GR) as its sole low-energy gravitational field. The action below specifies the resulting dynamics.

Foundations assumes #Sub as a smooth four-dimensional source arena and leaves #PhiSrc as an unresolved source-order or evolution structure. The effective fields in this paper live on a separate manifold $M$. The source proposal supplies no identification of #Sub with physical spacetime, no observer velocity for #PhiSrc, and no derivation of the adopted action. The project seeks a source construction that reproduces the benchmark's predictions. The benchmark remains the comparison target when a candidate source construction fails it.

= Conventions and model specification <dynamics-conventions>
The spacetime $(M,g)$ is a smooth, time-oriented four-dimensional Lorentzian manifold with signature $(- + + +)$ and Levi-Civita connection $nabla$. Greek indices range over $0,1,2,3$. The curvature convention is
$ [nabla_(mu),nabla_(nu)] V^rho = R^rho_(sigma mu nu) V^sigma, quad R_(mu nu) = R^rho_(mu rho nu). $ <dynamics-curvature>
Coordinates in the covariant action have length units. In a time-adapted chart $x^0 = c t$. A metric written with $t$ in seconds displays $upright(d) t$ and the factors of $c$ for that change of coordinates. Tensor equations apply in either chart.

#block[
  The fields $psi$ denote a chosen matter model. Ordinary matter here uses specified locally Lorentz-invariant laws and standard coupling to $g$. Characteristics, stability, and interactions require separate checks for the selected action, equations, and solution domain.

  The adopted action contains no direct matter force from a flow wind. A future source reduction must account for that coupling and for the metric dynamics and admissible solutions. Metric-only matter coupling by itself leaves the question of observable preferred structure open. Source-dependent gravitational dynamics or restrictions on the solutions could affect the comparison.
] <dynamics-matter-scope>

The constants include $G > 0$ and a constant $Lambda$, with $c > 0$. A particular prediction also requires initial and boundary data, topology, and a solution domain. The exact-closure choice does not select those inputs.

= Action and bulk field equation <dynamics-action>
The adopted gravitational and matter action is
$ S_(upright("eff")) [g,psi] = frac(c^3, 16 pi G) integral_M upright(d)^4 x sqrt(-g) (R - 2 Lambda) + S_(m)[g, psi]. $ <eq:SA_lambda>
Here $sqrt(-g)$ uses the determinant of the metric components.
#block(breakable: false)[
  At $Lambda = 0$ the action is
  $ S_(upright("eff")) |_(Lambda = 0) = frac(c^3, 16 pi G) integral_M upright(d)^4 x sqrt(-g) R + S_(m)[g, psi]. $ <eq:SA>
]
#block[Both terms have action units. With mass, length, and time dimension symbols $M$, $L$, and $T$, the coordinate volume has dimension $L^4$, the scalar curvature has dimension $L^(-2)$, and $c^3/G$ has dimension $M/T$. The product has dimension $M L^2 slash T$.] <dynamics-action-units>

#v(0.65em)

Define the physical stress-energy tensor by
$ T_(mu nu) := -frac(2 c, sqrt(-g)) frac(delta S_m, delta g^(mu nu)). $ <eq:stress>
The factor $c$ accompanies the length-coordinate convention $x^0 = c t$ and a physical matter action. A rescaled matter action requires its own variational definition. With #eqref("eq:stress"), the matter contribution on its equations of motion is
$ delta S_m = -frac(1, 2 c) integral_M upright(d)^4 x sqrt(-g) T_(mu nu) delta g^(mu nu), $ <dynamics-matter-variation>
apart from boundary terms associated with the chosen variations.

#metric-variation([@Carroll1997])

With the matter term included, the bulk first variation is
$ delta S_(upright("eff")) = integral_M upright(d)^4 x sqrt(-g) [
  frac(c^3, 16 pi G) (G_(mu nu) + Lambda g_(mu nu)) - frac(T_(mu nu), 2 c)
] delta g^(mu nu). $ <dynamics-bulk-variation>
#interior-stationarity

#scalar-equivalence

At the benchmark value $pi_"arg"=pi$, the ratio is
#align(center)[
  #set math.equation(numbering: none)
  $ frac(1, 2 c) times frac(16 pi G, c^3) = frac(8 pi G, c^4). $
] <dynamics-coefficient-ratio>
When the classical interior coefficient vanishes, the equation is

#v(0.25em)
$ boxed(G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^4) T_(mu nu).) $ <eq:einstein_lambda>
#v(0.25em)

At $Lambda = 0$ it becomes
$ G_(mu nu) = frac(8 pi G, c^4) T_(mu nu). $ <eq:einstein>
#block[This is the standard GR metric variation with the units made explicit in the adopted action #eqref("eq:SA_lambda"). #variational-formal-scope] <dynamics-coefficient-boundary>

#block[
  A finite-boundary variational problem needs appropriate boundary data and an action with a compatible boundary term. The Einstein–Hilbert integrand produces a boundary variation involving derivatives of $delta g$. Compact support removes that term in the bulk argument. A specified finite-boundary problem must demonstrate cancellation for its own admissible variations. The retained boundary algebra assumes this cancellation.
] <dynamics-boundary>

= Cosmological constant and other dark-energy models <dynamics-cosmological-constant>
Equation #eqref("eq:einstein_lambda") can instead place the constant term on the matter side as
$ T^( (Lambda) )_(mu nu) = -frac(Lambda c^4, 8 pi G) g_(mu nu). $ <eq:de_sector>
The two arrangements describe the same constant term, counted once. In the perfect-fluid notation below, the mass-equivalent density and pressure are
$ rho_Lambda = frac(Lambda c^2, 8 pi G), quad p_Lambda = -rho_Lambda c^2. $ <dynamics-vacuum-fluid>
The coefficient of $u_mu u_nu$ vanishes for this pair, so the pressure multiplies the metric with no dependence on a fluid velocity. Constancy of $Lambda$ and metric compatibility give covariant conservation of #eqref("eq:de_sector").

#block[#dark-energy-specification] <dynamics-dark-energy>
The supernova evidence for accelerated expansion and the conventional $Lambda$CDM benchmark are historical reference points @Riess1998 @Perlmutter1999 @Planck2018Parameters. The physical origin of vacuum energy and the source derivation of GR from #Sub and #PhiSrc remain unresolved.

= Matter equations and conservation <dynamics-conservation>
Variation of the matter fields supplies their equations of motion. On a solution, the contracted Bianchi identity $nabla^mu G_(mu nu) = 0$, metric compatibility, and constant $Lambda$ eliminate both geometric contributions to the divergence of #eqref("eq:einstein_lambda"). With constant nonzero coupling this gives
#v(0.55em)
$ nabla^mu T_(mu nu) = 0. $ <eq:conservation>
This is a local conservation law for total nongravitational stress-energy. A global energy charge requires suitable symmetry or boundary structure. A local gravitational energy tensor does not follow from this law @Carroll1997 @ADM1962.

For a finite collection of matter components with interactions, the exchange law can have the form
$ nabla^mu T^( (A) )_(mu nu) = Q^( (A) )_nu, quad sum_A Q^( (A) )_nu = 0. $ <dynamics-exchange>
The second relation follows by linearity when the total is conserved. Each component is separately conserved exactly when its own $Q^( (A) )_nu$ vanishes. A modeled dark-energy component must specify its exchange law or impose the additional no-exchange condition.

The selected perfect-fluid model uses a normalized comoving four-velocity $u$ and mass-equivalent density $rho$. Its stress tensor is
$ T_(mu nu) = (rho + frac(p,c^2)) u_mu u_nu + p g_(mu nu), quad u^mu u_mu = -c^2. $ <dynamics-perfect-fluid>
Contracting twice with $u$ and dividing by $c^2$ gives the measured energy density $rho c^2$. The pressure contributions cancel through the normalization. This is the convention used when the fluid supplies the stress tensor in the Friedmann and Raychaudhuri equations.

= Metric, trajectories, and measurements <dynamics-measurements>
A nonzero tangent direction $X$ is classified by the sign of its squared metric length:
$ g(X,X) < 0 quad "timelike", quad g(X,X) = 0 quad "null", quad g(X,X) > 0 quad "spacelike". $ <eq:causalclassification>
The time orientation chooses the future timelike cone. Measuring observers are specified by the physical question.

An ideal clock along a timelike trajectory measures
$ upright(d) tau^2 = -frac(1, c^2) g_(mu nu) upright(d) x^mu upright(d) x^nu. $ <eq:propertime>
For a neutral structureless test particle of mass $m>0$ with fixed endpoints, $S_p = -m c^2 integral upright(d) tau$. The first variation and proper-time parametrization give
$ frac(upright(d)^2 x^mu, upright(d) tau^2) + Gamma^mu_(alpha beta)
  frac(upright(d) x^alpha, upright(d) tau) frac(upright(d) x^beta, upright(d) tau) = 0. $ <eq:geodesic>
Use the central curve’s proper time $tau$ as the common parameter and write $u$ for its tangent and $V$ for the variation field. Metric compatibility differentiates the squared speed and torsion freedom exchanges the commuting family derivatives. At $g(u,u)=-c^2$ this gives $delta (upright(d) tau) = -g(u,nabla_(u) V) upright(d) tau slash c^2$. The first variation is therefore $m integral g(u,nabla_(u) V) upright(d) tau$. Integration by parts leaves $-m integral g(nabla_(u) u,V) upright(d) tau$ because the endpoint term vanishes. Smooth variation fields supported on a compact interior subarc are arbitrary there. Sufficiently small variations preserve timelikeness on that subarc. Stationarity and $m>0$ let the fundamental lemma set the covector with value $g(nabla_(u) u,V)$ on $V$ to zero pointwise. Nondegeneracy gives the stated vector equation in proper time. This description neglects external forces, spin, finite size, and significant self-gravity. A charged particle or supported observer can have nonzero covariant acceleration.

#block(breakable: false)[
  For standard Maxwell matter in vacuum, the leading geometric-optics limit gives
  #v(0.25em)
  $ g_(mu nu) k^mu k^nu = 0, quad k^nu nabla_nu k^mu = 0. $ <eq:null>
]
#block[The parameter is affine. For an eikonal phase $S$, the wave covector is $k_mu = nabla_mu S$. In the leading vacuum Maxwell symbol the transverse nonzero polarization forces $k^2 = 0$. The torsion-free phase Hessian is symmetric. Metric compatibility then gives $k^nu nabla_nu k_mu = frac(1, 2) nabla_mu(k^nu k_nu) = 0$ where the null eikonal equation holds smoothly. Finite wavelengths, material media, and modified electromagnetic dynamics require their own analysis. The adopted vacuum limit uses the same metric as the clocks and particles.] <dynamics-optics-scope>

At an event $p$, local inertial coordinates give
$ g_(a b)(p) = eta_(a b), quad partial_c g_(a b)(p) = 0. $ <eq:localinertial>
#block[The local inertial metric is Minkowskian at the chosen event. In a regular local inertial chart, Taylor’s formula bounds the metric remainder by a constant times $ell^2$ on a laboratory of size $ell$ when the second metric derivatives have a uniform bound along its coordinate segments. Writing the bound as $O(ell^2 slash cal(R)^2)$ requires a chart and norm in which those derivatives are uniformly controlled on the scale $cal(R)$.] <dynamics-inertial-scope>

= Weak-field limit <dynamics-weak-field>
Consider an isolated, slowly moving source, negligible pressure at leading order, no leading anisotropic stress, and weak nearly static fields. Write
$ g_(mu nu) = eta_(mu nu) + h_(mu nu), quad abs(h_(mu nu)) << 1. $ <eq:linearizedmetric>
For the leading matter comparison take $Lambda = 0$ or work locally on scale $L$ with $abs(Lambda) L^2 = o(epsilon)$ and $epsilon = sup abs(Phi) slash c^2$. Isolated matter boundary data select the decaying potential. A nonzero $Lambda$ contributes separate scales $abs(Lambda) L^2$ to the metric and $c^2 abs(Lambda) L$ to the acceleration. These can exceed the quadratic remainders below.

In the static first-order part of the isotropic chart, use $x^0=c t$ and keep the two metric potentials independent. Set $h_(0 0)=-2 Phi slash c^2$, $h_(0 i)=0$ and $h_(i j)=-2 Psi delta_(i j) slash c^2$. Write $Delta$ for the flat spatial Laplacian. With time derivatives absent at this order, the metric Laplacian gives $R_(0 0)=Delta Phi slash c^2$. In twice the linearized $R_(i j)$ the two divergence terms contribute $-4 partial_i partial_j Psi slash c^2$, the metric Laplacian contributes $2 delta_(i j) Delta Psi slash c^2$, and the trace derivative contributes $-2 partial_i partial_j (Phi-3 Psi) slash c^2$. Thus $R_(i j)=(partial_i partial_j (Psi-Phi)+delta_(i j) Delta Psi) slash c^2$ and the Minkowski trace gives $R=(4 Delta Psi-2 Delta Phi) slash c^2$. Subtracting half that trace times the background metric gives $G_(0 0)=2 Delta Psi slash c^2$ and $G_(i j)=(partial_i partial_j - delta_(i j) Delta)(Psi-Phi) slash c^2$. Negligible leading spatial stress makes the spatial expression vanish. Its three-dimensional trace sets $Delta(Psi-Phi)=0$, so the full spatial equation sets the Hessian to zero. The difference is affine on the connected domain and decay on the isolated end sets it to zero. With leading $T_(0 0)=rho c^2$, the time component then gives
$ nabla^2 Phi = 4 pi G rho. $ <eq:poisson>
This argument uses the specified static perturbative gauge and the absence of leading anisotropic stress. The retained formal results check selected coefficient and Hessian steps. The exact chart, matter expansion and uniform remainders for a specified family retain separate formal obligations.

The leading perturbation has both metric coefficients
$ h_(0 0) = -frac(2 Phi, c^2), quad h_(i j) = -frac(2 Phi, c^2) delta_(i j). $ <eq:hweakfield>
Thus through first order
$ upright(d) s^2 ≃ -(1 + frac(2 Phi, c^2)) c^2 upright(d) t^2
  + (1 - frac(2 Phi, c^2)) delta_(i j) upright(d) x^i upright(d) x^j. $ <eq:weakfield>
For an $O(epsilon^2)$ bound on the omitted diagonal metric terms take $Lambda = 0$ and a uniform first-order expansion on scale $L$, with bounded second parameter derivatives of the metric and their first spatial derivatives scaled by $L$. Velocity-dependent coefficients enter at their post-Newtonian orders. Comparing the leading spatial coefficient with $1 - 2 gamma Phi/c^2$ where $Phi$ is nonzero identifies
$ gamma = 1 $ <eq:gamma>
as the GR value in this weak isolated-source regime. The comparison fixes a coefficient in the adopted expansion. The source placeholder #PhiSrc remains open.

#v(0.65em)

The leading connection is $Gamma^i_(0 0) = partial_i Phi slash c^2$. With $upright(d) x^0 slash upright(d) t = c$, the time-time term contributes $-partial_i Phi$ to the spatial coordinate acceleration. For the quadratic acceleration estimate take $Lambda = 0$ and $v^2 slash c^2 = O(epsilon)$. Assume uniform spatial, quasi-static time and motion bounds that control both $c^2 Gamma^i_(0 0) - partial_i Phi$ and the remaining coordinate-time terms at order $c^2 epsilon^2 slash L$.

#block(breakable: false)[
  Under these bounds the coordinate acceleration is
  #v(0.25em)
  $ frac(upright(d)^2 x^i, upright(d) t^2) =
    -partial_i Phi + O(c^2 epsilon^2/L). $ <eq:newtonianlimit>
]
#block[These bounds are additional analytic inputs on scale $L$. Their sum has acceleration units. Higher-order terms require the corresponding post-Newtonian calculation.] <dynamics-newtonian-scope>

= What the flow language adds, and what it does not <dynamics-observers>
A solution $(M,g,psi)$ admits choices of observer congruence. Expansion, shear, vorticity, and acceleration describe neighboring worldlines and help organize cosmological expansion, static support, and relative motion. Geometry develops those quantities. The adopted action #eqref("eq:SA_lambda") contains no independent variation of an interpretive congruence. A fluid velocity follows the selected matter model. A measuring-observer family specifies the measurement setup. Both uses leave #PhiSrc undefined.

An action-based source proposal could have the schematic expression
$ S_(upright("src")) [q] = integral_(cal(A)) cal(L)_(upright("src")) [q]. $ <eq:substrateaction>
#block[This expression requires a defined source configuration $q$, an integrable top-degree form or density, a domain, admissible variations, and any boundary terms. The schematic integral supplies none of those choices. A source measure or metric would be an explicit addition to the proposal.] <dynamics-source-action>

= A non-circular dynamics-recovery task <dynamics-recovery>
The source research task starts from independently specified states and laws. It identifies how the effective metric and matter variables arise and compares their induced equations with a declared GR target. Deriving an effective action is one possible route. Evolution equations or constraints that establish equivalent dynamics are another. The untyped #PhiSrc does not select a route.

An action-based construction must track the measure, admissible variations, boundary terms, symmetries, and normalization. If it eliminates variables or takes a limit, state the regime and identify the discarded terms. Terms controlled only in a limit can remain finite away from that limit. Agreement at quadratic or Newtonian order leaves the nonlinear completion open.

A gravitational recovery task may take a specified matter sector as input. The origin of universal matter coupling would then remain a separate question. Constants can remain parameters if the stated target permits them. A fixed-assumption audit that adds #eqref("eq:SA_lambda") as a source premise has assumed that explanatory step. An open construction may label the same addition as a hypothesis. A scoped negative result needs a demonstrated contradiction with a required dynamical property or a counterexample to a precise implication. A finite unsuccessful search leaves the question open.

= Exact closure and remaining questions <dynamics-status>
The field equations coincide exactly with the corresponding GR equations under the adopted action. Matching the adopted matter laws, constants, admissible solution class, data and measurement procedure gives equality for corresponding observables at the stated scope. A comparison of independently specified models needs a justified correspondence for the actual states and probes, including source-imposed restrictions. A source selection rule or a new coupling requires a fresh comparison.

The normalized effective model supplies the equations and representative limits used in the companion analyses. The source origins of spacetime, gravity, matter, clocks, and the constants $G$ and $Lambda$ remain unresolved. The benchmark variation tests the effective equations. The explanatory task remains to obtain effective dynamics from independently stated source laws with their added assumptions and approximation errors visible.

#pagebreak(weak: true)
#references()
