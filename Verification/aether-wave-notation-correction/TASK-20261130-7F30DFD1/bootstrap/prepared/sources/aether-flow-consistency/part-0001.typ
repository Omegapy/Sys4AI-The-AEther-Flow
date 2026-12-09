#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark

#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": Aflow, Sub, PhiSrc, Ph, dd

#let eqref(name) = [(#ref(label(name), supplement: none))]

#set text(hyphenate: false)
#show: paper.with(
  title: "Gravitational Degrees of Freedom and Perturbative Consistency",
  short-title: "Consistency",
  abstract: [#block[The effective gravitational sector of the #Aflow Interpretation of Relativity is general relativity (GR). We display the linearized equation on a Ricci-flat background, the scalar–vector–tensor decomposition on Minkowski spacetime and the Hamiltonian count of two local gravitational configuration degrees of freedom under regular first-class reduction. In the flat vacuum radiative sector, the adopted reduced transverse–traceless action gives nonnegative quadratic energy for positive Newton's constant and massless dispersion under the stated boundary conditions. These checks concern the adopted effective metric theory. Background stability and the consistency of a source model require their own equations and domains. A future source-consistency task must state what its witness or proof excludes and distinguish that result from an unresolved search.] <consistency-abstract>],
)

#set text(hyphenate: true)

*Research edition.* The linked correspondence records the checked mathematical statements and the individual derivation and specification duties.

#reading-navigation("b809db9a807b972c8d61efa4ad025b9e", "aether-flow-consistency", 1, 1, [Gravitational Degrees of Freedom and Perturbative Consistency], ("../../../publication/human-readable-r2-g2/task", "-space/r5-corrections-g3/aether-flow-consisten", "cy/b809db9a807b972c8d61efa4ad025b9e/guide.md"))

What gravitational degrees of freedom follow from the adopted model, and what would a separate consistency argument for the source require?

#source-and-benchmark

Readers need Hamiltonian constraints, gauge freedom and linearized GR. The paper supplies the regularity and background assumptions used in the mode count and examples. The regular local ADM count and the flat-vacuum perturbation calculation have their own hypotheses. The unspecified source has no established mode count.

#outline(depth: 1, title: [Contents])

= The consistency question <consistency-aim>
Negative kinetic energy, local well-posedness, stability of a particular background and singularity avoidance are different properties of an evolution problem. The effective model here uses the Einstein–Hilbert action with the metric as its gravitational field. The source proposal supplies a smooth four-dimensional arena #Sub and an unresolved source-order placeholder #PhiSrc. Its state space, action and evolution remain to be specified before a source-consistency claim can be checked.

The main calculation concerns vacuum radiation about Minkowski spacetime. The Ricci-flat equation displays how curvature modifies the linearized operator. Matter and nonzero cosmological constant backgrounds need a separate assessment of the coupled equations, boundary conditions and permitted perturbations.

= Action and admissible backgrounds <consistency-background>
Use signature $(- + + +)$ and length-valued covariant coordinates with $x^0 = c t$. The curvature convention and Ricci contraction are
$ [nabla_mu, nabla_nu] V^rho = R^rho_(sigma mu nu) V^sigma, quad R_(mu nu) = R^rho_(mu rho nu). $ <consistency-curvature-convention>

For Newton's constant $G > 0$ and constant cosmological term $Lambda$, the adopted action is
$ S_(upright("eff"))[g,psi] = frac(c^3, 16 pi G) integral_M dd^4 x sqrt(-g) (R - 2 Lambda) + S_(m)[g,psi]. $ <eq:SA>
The physical-action stress tensor is $T_(mu nu) = -frac(2 c, sqrt(-g)) frac(delta S_m, delta g^(mu nu))$, with the factor of $c$ set by the length-coordinate convention. The field equation is
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^4) T_(mu nu). $ <eq:einstein>

The background solves this equation and the equations for the chosen matter fields on their admissible domain. For the flat vacuum calculation, $Lambda = 0$, the background matter is absent and $overline(g)_(mu nu) = eta_(mu nu)$. The displayed curved vacuum equation uses a Ricci-flat background with $overline(R)_(mu nu) = 0$. Initial-value statements refer to suitable globally hyperbolic regions and appropriate initial and boundary data. Such data are part of the problem specification.

= Linearization and gauge symmetry <consistency-linearized>
#block(breakable: false)[
  Split the metric and matter fields into background and perturbation,
  $ g_(mu nu) = overline(g)_(mu nu) + h_(mu nu), quad psi = overline(psi) + delta psi, $ <eq:split>
  and retain first-order terms.
]
#v(0.4em)
The metric equation at that order is
$ delta G_(mu nu)[h] + Lambda h_(mu nu) = frac(8 pi G, c^4) delta T_(mu nu)[h, delta psi]. $ <eq:linearizedeinstein>
The background equation cancels the zeroth-order term. The constant $Lambda$ multiplies the metric variation without its own perturbation. In matter backgrounds the linearized matter equations complete the system. The accompanying Lean statement checks the coefficient of the supplied first variations. Identifying those coefficients with actual differential and functional derivatives is a separate step.

#block[At first order each varied term has the same background at order zero. Subtracting its field equation removes that common term. The factor multiplying the matter variation is held fixed, as is $Lambda$, so only the metric varies in $Lambda g_(mu nu)$. The retained coefficient check takes the first-variation slots as inputs. The geometric identification of the slots, including the matter functional derivative, is part of the perturbation calculation and does not follow from coefficient algebra.] <task020-first-variation>

== Active gauge transformation <consistency-gauge>
An infinitesimal active diffeomorphism changes the perturbations by the Lie derivatives of the background fields,
$ h_(mu nu) arrow.r h_(mu nu) + overline(nabla)_mu xi_nu + overline(nabla)_nu xi_mu, quad
  delta psi arrow.r delta psi + cal(L)_xi overline(psi). $ <eq:gaugetransform>
Parentheses on indices use weight $1/2$. The first term follows from metric compatibility and the torsion-free background connection. The matter term uses the Lie derivative appropriate to its field type. Using the opposite coordinate convention reverses the signs consistently. Gauge equivalence relates descriptions of the same perturbative geometry and matter configuration.

== Trace reversal <consistency-trace-reversal>
Contract with the inverse background metric to define the trace and reverse it,
$ h = overline(g)^(mu nu) h_(mu nu), quad
  tilde(h)_(mu nu) = h_(mu nu) - frac(1, 2) overline(g)_(mu nu) h. $ <eq:tracereverse>
In four dimensions $overline(g)^(mu nu) overline(g)_(mu nu) = 4$. Hence the new trace is $-h$ and applying the operation twice gives the original tensor.

== Ricci-flat wave equation <consistency-ricci-wave>
#block(breakable: false)[
  The de Donder gauge condition is
  $ overline(nabla)^mu tilde(h)_(mu nu) = 0. $ <eq:dedonder>
]
The connection variation contains the symmetrized first derivatives of $h$ and the subtraction of its raised derivative,
$ delta Gamma^rho_(mu nu) = frac(1, 2) overline(g)^(rho sigma)
  (overline(nabla)_mu h_(nu sigma) + overline(nabla)_nu h_(mu sigma) - overline(nabla)_sigma h_(mu nu)). $ <consistency-connection-variation>
Substitute this into $delta R_(mu nu) = overline(nabla)_rho delta Gamma^rho_(mu nu) - overline(nabla)_nu delta Gamma^rho_(mu rho)$. Commuting the background derivatives acts on both covariant indices of $h$, with a minus sign on each covariant index in the stated convention. After trace reversal and gauge reduction, the surviving wave and curvature terms give
$ overline(nabla)^rho overline(nabla)_rho tilde(h)_(mu nu)
  + 2 overline(R)_(mu rho nu sigma) tilde(h)^(rho sigma) = 0. $ <eq:curvedwave>
The Ricci-flat, vacuum assumptions remove the background Ricci terms and matter variation in this expression. The remaining Riemann tensor need not vanish. This is the equation for the stated curved vacuum sector @Carroll1997 @Gourgoulhon2007. The full tensor differential identity and its exact domain remain individual formal duties.

#block[Three steps set the scope of this reduction. Taking the trace of the reversed tensor in four dimensions gives $h-4h slash 2=-h$, so the map is its own inverse. In the stated curvature convention, antisymmetrizing the derivative of the connection variation gives the Ricci variation. The de Donder condition cancels the longitudinal derivatives after trace reversal; moving background derivatives past each other contributes their curvature action on the two tensor indices. Ricci-flatness sets the Ricci contractions to zero but leaves the displayed Riemann term. On Minkowski space that term also vanishes. These are geometric steps under the stated connection and background assumptions. The complete tensor identity and its domain retain their separate formal obligation.] <task020-curved-reduction>

== Flat limit and residual gauge <consistency-flat-wave>
On Minkowski spacetime the curvature term in #eqref("eq:curvedwave") vanishes, leaving the d'Alembertian wave equation
$ partial^rho partial_rho tilde(h)_(mu nu) = 0, quad partial^rho partial_rho = -frac(1, c^2) partial_t^2 + nabla^2. $ <eq:minkwave>
For the flat active transformation, the change in the trace-reversed divergence is
$ partial^mu (partial_mu xi_nu + partial_nu xi_mu - eta_(mu nu) partial^rho xi_rho) = partial^rho partial_rho xi_nu. $ <consistency-residual-gauge>
The mixed derivatives commute and the two derivatives of the gauge-vector divergence cancel. Thus a residual transformation of a harmonic perturbation has $partial^rho partial_rho xi_nu = 0$. The constraints and that residual freedom are both needed to determine the physical radiative mode count from a symmetric ten-component metric.

= Scalar, vector and tensor perturbations <consistency-svt>
With the Euclidean metric $delta_(i j)$ for the spatial indices, write
$ h_00 = -2 phi, quad h_(0 i) = S_i + partial_i B, $ <eq:decomp1>
$ h_(i j) = h^(upright("TT"))_(i j) + frac(1, 2) (partial_i F_j + partial_j F_i)
  + (partial_i partial_j - frac(1, 3) delta_(i j) nabla^2) E + frac(1, 3) delta_(i j) H. $ <eq:decomp2>
The vector components are divergence-free and the transverse-traceless (TT) component obeys
$ partial^i S_i = partial^i F_i = 0, quad
  partial^i h^(upright("TT"))_(i j) = 0, quad delta^(i j) h^(upright("TT"))_(i j) = 0. $ <eq:ttconditions>
The trace of the scalar Hessian part cancels in three spatial dimensions. The fields $phi$, $B$, $E$ and $H$ belong to this decomposition. Their dimensions follow from the displayed derivatives. The source placeholder #PhiSrc and the Newtonian potential #Ph are separate quantities. Decomposition and uniqueness require an appropriate spatial domain and boundary or Fourier conditions. Global zero modes and boundary variables have to be treated separately.

== Radiative vacuum gauge <consistency-tt-reduction>
In the flat radiative vacuum sector, the constraints and residual gauge freedom allow the choice
$ h_00 = h_(0 i) = 0, quad partial^i h_(i j) = 0, quad delta^(i j) h_(i j) = 0. $ <eq:ttgauge>
One can exhibit this reduction on a nonzero Fourier mode along $+z$. Normalize its null covector to $(-1,0,0,1)$ and write $A_(mu nu)$ for its symmetric amplitude. After absorbing the nonzero wave scale and the phase factor into a gauge amplitude $b_mu$, the shift is $A_(mu nu) arrow.r A_(mu nu) + k_mu b_nu + k_nu b_mu$. Choose
#v(0.48em)
$ b_0 = A_00 / 2, quad b_1 = A_01, quad b_2 = A_02, quad b_3 = A_03 + A_00 / 2. $ <consistency-plane-wave-gauge>
This choice sets the time row to zero. The harmonic relations for the trace-reversed amplitude set the shifted longitudinal row to zero and force the remaining two diagonal entries to sum to zero. The nonzero mode and the harmonic constraints are essential. Extending mode-by-mode gauge fixing to a full field requires control of Fourier reconstruction, boundary conditions and zero modes.

#block[With signature $(-+++)$ the raised covector is $(1,0,0,1)$. After the time row is set to zero, the zero component of the harmonic contraction is half of the shifted trace: the trace term contributes through the time-time metric component, and the time-longitudinal amplitude is already zero. Thus the trace vanishes. The spatial components of the contraction then set the longitudinal row to zero. The symmetric transverse two-by-two block has opposite diagonal entries and one off-diagonal entry. This leaves the two polarizations below.] <task020-nonzero-mode>

== Polarizations <consistency-polarizations>
The spatial amplitude for a wave moving along $z$ then has the form
$ h^(upright("TT"))_(i j) = mat(h_+, h_times, 0; h_times, -h_+, 0; 0, 0, 0). $ <consistency-polarization-matrix>
The entries in the first row select the two independent amplitudes, the plus and cross polarizations. The effective action contains no independent source-flow perturbation. In sourced problems scalar or vector metric perturbations may describe constrained fields with observable effects. Cosmological matter also has its own degrees of freedom.

= Hamiltonian degree-of-freedom count <consistency-adm-setup>
The Arnowitt–Deser–Misner (ADM) formulation separates the spatial metric from the lapse and shift @ADM1962. The symmetric spatial metric $gamma_(i j)$ and its conjugate momentum $pi^(i j)$ have six components each, giving twelve ambient gravitational phase-space coordinates per point before the constraints are imposed. The lapse and shift are multipliers for one Hamiltonian and three momentum constraints in this formulation.

#block(breakable: false)[
  At a regular point four independent first-class constraints leave eight tangent dimensions on the constraint surface. With a regular local quotient, removing their four independent gauge directions leaves four physical phase-space dimensions. The combined dimension reduction is
  $ 2 times 4 = 8, $ <eq:firstclassremoval>
  leaving
  $ 12 - 8 = 4 $ <eq:phasespacecount>
  phase dimensions, or
  $ 4 / 2 = 2 $ <eq:configcount>
  gravitational configuration degrees of freedom per point. <consistency-adm>
]
#v(0.45em)
This count agrees with the flat TT mode calculation in its scope. The derivation of the constraints, their Poisson brackets and independence, and regularity of the local quotient are the mathematical inputs to the count. Matter modes, boundary observables and global moduli require their own analysis. The dimension of the reduced phase space alone gives no evolution or stability estimate.

= Quadratic radiative action and its implications <consistency-tt-action>
For weak flat-vacuum perturbations with $Lambda=0$, we take the following reduced transverse–traceless (TT) action as the benchmark input for the energy and dispersion calculations. Deriving this normalization from the Einstein–Hilbert second variation by imposing the constraints, fixing gauge and controlling the boundary terms on the chosen field space remains open.
$ S_(upright("TT"))^("(2)") = frac(c^3, 64 pi G) integral dd^4 x [
    frac(dot(h)^(upright("TT"))_(i j) dot(h)^(upright("TT"))_(i j), c^2)
    - partial_k h^(upright("TT"))_(i j) partial_k h^(upright("TT"))_(i j)
  ]. $ <eq:ttaction>
Here the dot is $partial_t$ and $dd^4 x = c dd t dd^3 x$. Thus the time–space density has coefficient $c^2 / (64 pi G)$ multiplying the difference of the squared velocity and $c^2$ times the squared spatial gradient. The coordinate-factor calculation keeps the action normalization fixed. This conversion starts with the reduced input and preserves its supplied normalization.

== Quadratic energy <consistency-energy>
With the TT tensor contraction as inner product, the reduced momentum is twice the time–space coefficient times the velocity. Subtracting the Lagrangian from its momentum–velocity contraction gives
$ H_(upright("TT"))^("(2)") = frac(c^2, 64 pi G) integral dd^3 x [
    dot(h)^(upright("TT"))_(i j) dot(h)^(upright("TT"))_(i j)
    + c^2 partial_k h^(upright("TT"))_(i j) partial_k h^(upright("TT"))_(i j)
  ]. $ <consistency-energy-integral>
For $G > 0$, $c > 0$ and the usual positive $pi$, both terms are nonnegative squares. On the stated integration domain this excludes a wrong-sign radiative kinetic energy in the reduced quadratic flat sector. The expression uses the chosen flat time coordinate and TT reduction. It is a quadratic mode energy with that scope.

#block[Write $K=c^2 slash (64 pi G)$ for the coefficient in the time–space integral. Differentiating its quadratic velocity term gives the reduced momentum $2 K dot(h)$ in the TT tensor inner product. Subtracting the original density from the momentum–velocity contraction gives the energy, with a positive spatial-gradient term. The argument assumes the displayed reduced action and spatial boundary conditions. Neither its sign calculation nor the regular ADM count proves global, nonlinear or matter-coupled stability.] <task020-tt-energy>

== Wave equation and dispersion <consistency-dispersion>
Vary the reduced action and integrate by parts with the stated vanishing boundary terms. After the nonzero overall coefficient is removed, stationarity says that $partial_t^2 h^(upright("TT")) - c^2 nabla^2 h^(upright("TT"))$ pairs to zero with admissible TT variations. For a fixed nonzero spatial Fourier mode, the operator preserves the two TT polarizations because it commutes with the flat divergence and trace. Choose the two orthogonal polarization tensors displayed above. Their positive squared norms give a nondegenerate pairing on the amplitudes. Vary each time-dependent amplitude independently with compact temporal support in the boundary-admissible mode. The fundamental lemma applied to each amplitude then makes its residual zero. The resulting equation on this mode is
#v(0.48em)
$ partial_t^2 h^(upright("TT"))_(i j) - c^2 nabla^2 h^(upright("TT"))_(i j) = 0. $ <consistency-reduced-wave-equation>
Substitution of $exp(upright(i) (sum_i k_i x^i - omega t))$ replaces the two second derivatives by $-omega^2$ and $-abs(bold(k))^2$. For a nonzero amplitude,
$ omega^2 = c^2 abs(bold(k))^2. $ <consistency-massless-dispersion>
The reduced equation has zero mass and the stated spatial-gradient sign. Nonzero finite wave number gives real nonzero frequency and oscillatory flat vacuum modes. Zero modes and boundary conditions remain part of the specified problem.

#block[The residual for a time Fourier factor is $(-omega^2 + c^2 abs(bold(k))^2)$ times the polarization amplitude. At least one nonzero amplitude is required to set the multiplier to zero. With a vanishing multiplier the residual vanishes for either polarization. The checked scalar identity concerns this last equivalence. Extending stationarity to a pointwise equation on a full field requires a separating admissible TT test space on that domain. The unreduced curvature variation also remains open.] <task020-dispersion>

= Evolution and the field content <consistency-hyperbolic>
A suitable gauge-fixed Einstein system with constraints and suitable matter has a hyperbolic evolution formulation @Gourgoulhon2007. Its principal part governs local propagation. In the flat wave example the characteristic frequencies are $plus.minus c abs(bold(k))$. Lower-order terms can affect growth even with a hyperbolic principal part. The full local initial-value claim requires a selected formulation, constraint propagation, matter assumptions and data of the regularity required by its well-posedness theorem. Nonlinear stability, long-time existence, caustics and spacetime singularities each require separate analysis on the specified background.

== Additional gravitational fields <consistency-no-extra>
The absence of an independent #Aflow field in #eqref("eq:SA") fixes the field content of this adopted action. A theory with a dynamical æther vector has its own coupled mode calculation @JacobsonMattingly2004. Normalizing an observer velocity in a measurement rule adds no dynamical field to this action. A future source model may reconstruct the existing modes, introduce others or fail to supply consistent evolution. Those alternatives depend on the choice of source variables and laws.

The stated exact-GR target calls for the same effective gravitational content and one operative metric, with no additional observable force field. A candidate with an observable extra mode in that regime fails the specified target. Its model and reconstruction determine the result of that comparison.

= Source consistency and scoped obstruction <consistency-source-method>
A source-consistency task specifies mathematical variables, allowed configurations, evolution or constraints and a permitted reconstruction. It names the property to check, such as kinetic-energy sign, local well-posedness or agreement with a target mode count. The quantitative calculations above apply to the separately adopted metric model.

A counterexample to universal entailment needs a witness that satisfies the source hypotheses and fails the exact declared conclusion. A class-wide obstruction ranges over all reconstructions permitted by its hypotheses, or states the smaller class it excludes. Other admissible maps remain open after checking one map. An existence witness establishes compatibility for its declared choice. For example, if a proposed model were proved to force every permitted reconstructed metric to be flat, a target containing curved GR solutions would be excluded for that model and reconstruction class. A narrower target could ask only for flat kinematics. This example describes a possible test once a model is supplied.

The evaluation of AI-assisted reasoning distinguishes the physical outcome from the validity of the reasoning. A verified obstruction is a negative physical answer within its scope and successful reasoning. An unsuccessful search remains unresolved when the computation ends. Symbolic algebra, formal checking and independent scientific review address distinct parts of the argument. Each check identifies its exact inputs, scope and limits.

= Conclusion <consistency-status>
The adopted effective gravitational sector has the usual local GR gauge structure and two radiative gravitational degrees of freedom within the stated scope. The adopted reduced Minkowski vacuum action gives nonnegative kinetic energy for positive $G$ and massless dispersion under the stated boundary conditions. The background, matter and source assumptions needed for wider stability and consistency claims remain individual obligations. A future source result depends on a specified model, property and reconstruction. The present flat calculation supplies a checkable target for that comparison.

#references()
