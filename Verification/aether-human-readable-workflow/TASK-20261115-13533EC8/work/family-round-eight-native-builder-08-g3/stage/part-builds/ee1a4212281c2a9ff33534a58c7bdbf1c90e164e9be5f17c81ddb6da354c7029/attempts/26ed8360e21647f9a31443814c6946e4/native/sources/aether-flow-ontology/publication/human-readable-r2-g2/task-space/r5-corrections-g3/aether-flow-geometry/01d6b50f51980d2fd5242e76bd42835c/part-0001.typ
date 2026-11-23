#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-019/rest-space-projector.typ": ordered-projector-algebra, ordered-projector-decomposition, lorentzian-projector-setting, lorentzian-projector-tensor, lorentzian-rest-geometry, ordered-projector-limits, relative-velocity-at-event
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/observer-kinematics.typ": curvature-sign, observer-normalization, rest-projector, rest-projector-identities, projected-covector-derivative, orthogonality-and-trace, acceleration-product-rule, contracted-gradient-square, raychaudhuri-identity, projected-acceleration-divergence, rest-space-scope, project-every-free-index, first-raychaudhuri-step, vanishing-acceleration-cross-terms, full-divergence, alternate-divergence-scope

#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": Aether, Aflow

#let boxed(body) = box(stroke: 0.5pt + black, inset: (x: 4pt, y: 6pt), math.display(body))
#let timedotdot(body) = math.accent(body, "̈")
#let eqref(name) = [(#ref(label(name), supplement: none))]

#show: paper.with(
  title: "Observer Congruences and the Geometry of Flow",
  short-title: "Geometry",
  abstract: [A timelike observer congruence gives flow language a precise meaning within general relativity. Its expansion, shear, vorticity, and acceleration describe different aspects of neighboring observer motion, not an independently established underlying substance. We develop the rest-space decomposition and Raychaudhuri equation, apply them to homogeneous expansion and static support, and show why frame dragging need not coincide with congruence vorticity. Tidal curvature, deformation rate, and wave strain are distinguished. These effective geometric results define possible reconstruction targets for source research. A geometry-first task must specify its source data and map, distinguish local from global claims, and account for every imported metric or observer structure. Neither the source variable nor its relation to spacetime is determined by the congruence calculations.],
)

*Research edition.* The companion claim correspondence records the exact formal checks and the individual mathematical and specification duties that remain.


#reading-navigation("01d6b50f51980d2fd5242e76bd42835c", "aether-flow-geometry", 1, 1, [Observer Congruences and the Geometry of Flow], ("../../../publication/human-readable-r2-g2/tas", "k-space/r5-corrections-g3/aether-flow-geometr", "y/01d6b50f51980d2fd5242e76bd42835c/guide.md"))

What can an observer congruence account for within GR, and how does that constrain a possible source construction?

#source-and-benchmark

Readers need a Lorentzian connection and curvature, observer normalization, and tensor projections. The paper states its curvature sign and distinguishes local from global geometry. The observer identities concern a selected congruence in the adopted spacetime. Each rest-space, curvature and velocity claim retains its assumptions and its own evidence status.

#outline(depth: 1, title: [Contents])

= Why a congruence is useful <geometry-why-a-congruence-is-useful>
Flow language can express several different physical ideas. A fluid can expand, a family of supported observers can accelerate, neighboring freely falling bodies can acquire relative motion, and a rotating family can fail to define orthogonal spatial hypersurfaces. General relativity (GR) distinguishes these situations mathematically. Treating all of them as a literal swirl would obscure those distinctions.

A #emph[congruence] is a smooth family of nonintersecting worldlines on a region of spacetime. A timelike congruence describes a family of observers, or the motion of a suitable continuous matter model. Its geometric quantities give a disciplined effective meaning to the word flow. This is standard relativistic kinematics @Raychaudhuri1955 @EllisVanElst1999; the present use does not introduce an additional gravitational field.

The source hypothesis seeks a physical origin for the geometry accessible to local observers. Foundations assumes a smooth source manifold $cal(A)$ and leaves $Phi_"src"$ undefined. No source-to-metric or source-to-congruence map is given. The calculations below supply a geometric dictionary within GR, not a derivation from the source.

= Spacetime, normalization, and observer choice <geometry-spacetime-normalization-and-observer-choice>
Use signature $( - + + + )$ and the Levi-Civita connection. Our curvature convention is
#curvature-sign("geometry-display-01")
The congruence is represented by a future-directed four-velocity
#observer-normalization("eq:unitnorm")
In length-valued coordinates, $u$ has velocity dimensions. When an example uses $t$ in seconds, its time component is correspondingly $u^(t) = upright(d) t slash upright(d) tau$; this does not change the normalization.

The effective field equation is
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <eq:einstein>
The kinematic identities developed first do not require #eqref("eq:einstein"). That equation enters when curvature is related to matter or a particular gravitational solution is chosen.

There is no unique congruence assigned to every metric. Comoving cosmological observers, static supported observers, and freely falling detectors are different choices made for different questions. If a matter model supplies a velocity, that velocity has a physical interpretation within the model; it is not automatically a universally preferred frame for all laws. Kinematic scalars are coordinate-invariant once $u$ is fixed, but generally change when the observer family changes.

= Local rest space and relative velocity <geometry-local-rest-space-and-relative-velocity>
#ordered-projector-algebra

#lorentzian-projector-setting

The rest-space metric and projector are
#rest-projector("eq:projector")
#lorentzian-projector-tensor

At this event the contraction, composition and trace are
#rest-projector-identities("eq:projectorprops")
#lorentzian-rest-geometry
#rest-space-scope

#ordered-projector-decomposition

#ordered-projector-limits

Every tangent vector decomposes as
$ X^(mu) = - frac(u_(nu) X^(nu), c^(2)) u^(mu) + h^(mu)_(nu) X^(nu) . $ <eq:vectordecomp>
The first term is its temporal component relative to the observer; the second is spatial. For another #emph[normalized future-directed four-velocity] $w$, this can be written
$ w^(mu) = Gamma ( u^(mu) + v^(mu) ) , quad quad u_(mu) v^(mu) = 0 . $ <eq:reldecomp>
#relative-velocity-at-event

Using $w^(2) = - c^(2)$ gives
$ Gamma = - frac(u_(mu) w^(mu), c^(2)) = frac(1, sqrt(1 - v^(2) slash c^(2))) , quad quad v^(2) = h_(mu nu) v^(mu) v^(nu) . $ <eq:gammafactor>
The normalization of $w$ is necessary; an arbitrary rescaled timelike tangent does not give the same Lorentz factor. Equations #eqref("eq:reldecomp")–#eqref("eq:gammafactor") are the usual local special-relativistic relative-velocity relations, expressed covariantly.

= Expansion, shear, vorticity, and acceleration <geometry-expansion-shear-vorticity-and-acceleration>
For a scalar $f$, spatial differentiation is
$ D_(mu) f = h_(mu)^(alpha) nabla_(alpha) f . $ <eq:projectedderivative>
For a spatial covector $X_(nu)$, every free index must be projected:
#projected-covector-derivative("geometry-display-10")
#project-every-free-index

The observer acceleration and expansion scalar are
$ a_(mu) = u^(nu) nabla_(nu) u_(mu) , $ <eq:acceleration>
$ theta = nabla_(mu) u^(mu) . $ <eq:expansion>
The projected derivative $B_(mu nu) = h_(mu)^(alpha) h_(nu)^(beta) nabla_(alpha) u_(beta)$ splits into its trace, symmetric trace-free part, and antisymmetric part:
$ sigma_(mu nu) = B_(( mu nu )) - frac(1, 3) theta h_(mu nu) , $ <eq:shear>
$ omega_(mu nu) = B_([ mu nu ]) . $ <eq:vorticity>
Symmetrization and antisymmetrization each include the factor $1 slash 2$. These definitions imply
#orthogonality-and-trace("eq:kinematicprops")
The full derivative is therefore
$ boxed(nabla_(mu) u_(nu) = frac(1, 3) theta h_(mu nu) + sigma_(mu nu) + omega_(mu nu) - frac(u_(mu) a_(nu), c^(2)) .) $ <eq:flowdecomp>
The acceleration term accounts for the part not contained in the spatial derivative. Contracting the first index with $u^(mu)$ recovers $a_(nu)$, which checks its sign and normalization.

At an event write $Q(x,y) = (nabla_x u_(♭))(y)$, with differentiation in the first slot. Metric compatibility and constant normalization give $Q(z,u) = 0$ for every tangent $z$. Inserting $P$ in both slots gives
#[
  #set math.equation(numbering: none)
  $ B(x,y) = Q(x,y) + frac(g(u,x) Q(u,y), c^2) . $
]
With $a(y) = Q(u,y)$ this gives the acceleration term in #eqref("eq:flowdecomp").

#v(0.45em)

Expansion describes fractional local volume change; shear describes anisotropic deformation rate; vorticity describes local twisting of the observer directions; acceleration measures departure from geodesic motion. In a length-valued orthonormal frame, $theta$, $sigma$, and $omega$ have dimensions $T^(- 1)$, while $a$ has dimensions $L slash T^(2)$. These quantities describe $( g , u )$ together. They are not four independent gravitational substances, nor an invariant partition of all gravitational phenomena.

= Raychaudhuri evolution <geometry-raychaudhuri-evolution>
== Derivation with the stated normalization <geometry-derivation-with-the-stated-normalization>
#first-raychaudhuri-step
#acceleration-product-rule("geometry-display-17")
$ = ( nabla_(mu) u^(nu) ) ( nabla_(nu) u^(mu) ) + u^(nu) nabla_(nu) theta + R_(mu nu) u^(mu) u^(nu) . $ <geometry-display-18>
The contraction of #eqref("eq:flowdecomp") gives
#contracted-gradient-square("geometry-display-19")
#vanishing-acceleration-cross-terms
#raychaudhuri-identity("eq:raychaudhuri", boxed)
This is the Raychaudhuri identity for the definitions used here @Raychaudhuri1955 @EllisVanElst1999. Every term has dimensions $T^(- 2)$. There is no additional factor $c^(- 2)$ on the Ricci contraction because the four-velocity already has norm $- c^(2)$.

#full-divergence
#projected-acceleration-divergence("geometry-display-21")
#alternate-divergence-scope

== Focusing and the meaning of rotation <geometry-focusing-and-the-meaning-of-rotation>
For geodesic observers $a = 0$. For an irrotational geodesic congruence, the vorticity term also vanishes. If $R_(mu nu) u^(mu) u^(nu) ≥ 0$, #eqref("eq:raychaudhuri") gives $dot(theta) ≤ - theta^(2) slash 3$. This is a conditional focusing statement, not a universal claim that every observer congruence must contract.

Frobenius provides the local integrability criterion
$ omega_(mu nu) = 0 quad ⟺ quad u_(♭) ∧ upright(d) u_(♭) = 0 quad ⟺ quad "local hypersurface orthogonality" . $ <eq:frobenius>
The result assumes a smooth nonvanishing timelike field. It does not, by itself, supply a global foliation. Nonzero vorticity obstructs orthogonal local slices for that observer family, not the existence of all possible spatial slicings of the spacetime.

= Cosmological expansion and defocusing <geometry-cosmological-expansion-and-defocusing>
Take three infinitesimal connecting vectors $xi_A$ carried with the flow, so $[u, xi_A] = 0$. Their local spatial projections are $X_A = h xi_A = xi_A + lambda_A u$, with $h$ acting as the spatial projector. Torsion freedom gives $nabla_u xi_A = nabla_(xi_A) u$. Substitute $xi_A = X_A - lambda_A u$ into the derivative of $X_A$. The two terms proportional to the acceleration cancel, leaving $nabla_u X_A = nabla_(X_A) u + u(lambda_A) u$. Pairing with a spatial $X_B$ removes the last term. For a bundle with three independent projected directions, define $G_(A B) = g(X_A, X_B)$ and its local rest volume $V = sqrt(det G)$. Metric compatibility gives two terms in $u(G_(A B))$, one from each connecting direction. Each term contracts with the inverse Gram matrix to the spatial trace of $B$, the projected velocity gradient. The Jacobi determinant identity gives $u(log V) = frac(1, 2) G^(A B) u(G_(A B))$. The two equal contributions leave the trace $theta$. Thus the proper-time rate is
$ frac(1, V) frac(upright(d) V, upright(d) tau) = theta . $ <eq:volumeexpansion>
The statement concerns local measured volume and requires no embedding in a larger container.

For comoving observers in a Friedmann–Lemaître–Robertson–Walker (FLRW) spacetime,
$ upright(d) s^(2) = - c^(2) upright(d) t^(2) + a ( t )^(2) upright(d) Sigma_(k)^(2) , quad quad u = partial_(t) , $ <geometry-display-24>
where $a$ is a length and $upright(d) Sigma_(k)^(2)$ is a dimensionless constant-curvature spatial metric. The determinant gives
$ theta = frac(1, sqrt(- g)) partial_(t) sqrt(- g) = 3 frac(dot(a), a) = 3 H , quad quad a_(mu) = sigma_(mu nu) = omega_(mu nu) = 0 . $ <eq:flrwtheta>
Thus an expanding cosmology need not involve vorticity. It is the volume-changing part of this particular congruence's motion.

For a comoving perfect fluid with non-$Lambda$ mass-equivalent density $rho$ and pressure $p$, take $u=partial_t$ with $g(u,u)=-c^2$. The stress is $T_(mu nu)=(rho+p slash c^2)u_mu u_nu+p g_(mu nu)$, hence $T(u,u)=rho c^4$ and its four-dimensional trace is $T=-rho c^2+3p$. The trace of Einstein's equation gives $-R+4 Lambda=kappa T$ with $kappa=8 pi G slash c^4$. Contraction of the trace-reversed equation gives $R(u,u)=kappa (T(u,u)-T g(u,u)/2)+Lambda g(u,u)$. Inserting the two fluid contractions yields
$ R_(mu nu) u^(mu) u^(nu) = 4 pi G ( rho + frac(3 p, c^(2)) ) - Lambda c^(2) . $ <geometry-display-26>
Substituting into #eqref("eq:raychaudhuri") gives
$ dot(theta) = - frac(1, 3) theta^(2) - 4 pi G ( rho + frac(3 p, c^(2)) ) + Lambda c^(2) , $ <eq:raychaudhuri_flrw_lambda>
#block(sticky: true)[and therefore]
$ frac(timedotdot(a), a) = - frac(4 pi G, 3) ( rho + frac(3 p, c^(2)) ) + frac(Lambda c^(2), 3) . $ <eq:flrw_accel_lambda>
The same result is obtained from the Friedmann equations in Relativistic Recovery. Positive $Lambda$ opposes focusing, but produces net acceleration only when the total right-hand side is positive. A negative-pressure component contributes similarly only according to its actual stress tensor and matter dynamics.

A constant $Lambda$ can be represented by $T^(( Lambda ))_(mu nu) = - Lambda c^(4) g_(mu nu) slash ( 8 pi G )$. A general dark-energy fluid is not interchangeable with this tensor. The geometric calculation here does not identify either component with $Phi_"src"$ or derive its magnitude.

= Static support and gravitational redshift <geometry-static-support-and-gravitational-redshift>
== The lapse gradient is a proper acceleration <geometry-the-lapse-gradient-is-a-proper-acceleration>
For a static region with $N > 0$,
$ upright(d) s^(2) = - N ( bold(upright(x)) )^(2) c^(2) upright(d) t^(2) + gamma_(i j) ( bold(upright(x)) ) upright(d) x^(i) upright(d) x^(j) , $ <eq:staticmetric>
the fixed-position observers have
$ u = N^(- 1) partial_(t) . $ <eq:staticu>
Their spatial metric is time-independent and they are hypersurface normal, so
$ theta = 0 , quad quad sigma_(mu nu) = 0 , quad quad omega_(mu nu) = 0 . $ <eq:statickinematics>
Nevertheless, direct evaluation of $u^(nu) nabla_(nu) u_(mu)$ gives
#v(0.45em)
$ boxed(a_(mu) = c^(2) D_(mu) ln N .) $ <eq:staticacceleration>
This is already the observer's physical four-acceleration; it must not be multiplied by another $c^(2)$. The $c = 1$ lapse relation is common in the $3 + 1$ literature @Gourgoulhon2010.

In a weak field with $ϵ = sup | Phi | slash c^(2) ≪ 1$ and variation scale $L$, the lapse has the expansion
$ N = 1 + frac(Phi, c^(2)) + O ( ϵ^(2) ) . $ <eq:lapseweakfield>
Assume that the first spatial derivatives of the lapse remainder $R_(N) = N - 1 - Phi slash c^(2)$ are uniformly $O ( ϵ^(2) slash L )$ and that those of $Phi slash c^(2)$ are uniformly $O ( ϵ slash L )$. Then
$ a_(i) = partial_(i) Phi + O ( c^(2) ϵ^(2) slash L ) . $ <eq:weakfieldacceleration>
For an isolated localized mass $M>0$, take $G>0$ and exterior radii $r>0$ large compared with the source size in the stated weak differentiated lapse regime. With $Phi$ tending to zero at large radius, the leading monopole is $Phi=-G M slash r$. Its radial derivative $partial_r Phi=G M slash r^2>0$ gives outward static support and inward leading slow free fall. The locally measured support magnitude is
$ a_("proper") = sqrt(gamma^(i j) a_(i) a_(j)) . $ <eq:physicalacceleration>
Static observers therefore illustrate why gravity cannot be identified with vorticity or expansion. They can have neither while living in curved spacetime.

== An explicit check of Raychaudhuri <geometry-an-explicit-check-of-raychaudhuri>
Take the diagnostic metric
$ upright(d) s^(2) = - c^(2) N ( x )^(2) upright(d) t^(2) + upright(d) x^(2) + upright(d) y^(2) + upright(d) z^(2) . $ <geometry-display-36>
On an interval with a positive twice continuously differentiable lapse, the only nonzero connection entries up to lower-index symmetry are $Gamma^t_(t x) = Gamma^t_(x t) = N' slash N$ and $Gamma^x_(t t) = c^2 N N'$. In the stated curvature convention $R^x_(t x t) = partial_x Gamma^x_(t t) - Gamma^x_(t t) Gamma^t_(x t) = c^2 N N''$. The terms proportional to $N'^2$ cancel. The $t,x$ block has one independent curvature component, and the flat $y,z$ directions give zero in the Ricci contraction. Thus $R_(t t) = R^x_(t x t)$. The static velocity has $u^t = 1 slash N$, giving $R_(mu nu) u^mu u^nu = c^2 N'' slash N$. Using the volume density $c N$, the divergence is $(c N)^(-1) partial_x (c N a^x)$, yielding the same value. Together these computations give
$ a^(x) = c^(2) frac(N', N) , quad quad nabla_(mu) a^(mu) = c^(2) frac(N'', N) , quad quad R_(mu nu) u^(mu) u^(nu) = c^(2) frac(N'', N) . $ <geometry-display-37>
The two terms cancel in #eqref("eq:raychaudhuri"), as required by $theta = sigma = omega = 0$. For a lapse linear in $x$, the curvature vanishes but the static observers can still accelerate; for a nonlinear lapse, the divergence and curvature terms need not vanish separately. This separates observer acceleration from spacetime curvature and checks the normalization without appealing to a source model.

== Clock comparison <geometry-clock-comparison>
Static proper time satisfies
$ upright(d) tau = N upright(d) t . $ <eq:stationarytime>
For a freely propagating null signal, the Killing energy associated with $partial_(t)$ is constant. Its locally measured frequency is proportional to $1 slash N$, so
$ frac(nu_(R), nu_(E)) = frac(N_(E), N_(R)) , $ <eq:redshift>
#block(sticky: true)[for static emitter $E$ and receiver $R$. In the weak field,]
$ frac(nu_(R) - nu_(E), nu_(E)) = frac(Phi_(E) - Phi_(R), c^(2)) + O ( ϵ^(2) ) . $ <eq:redshiftweakfield>
The lapse therefore enters both support acceleration and static clock comparison. That common geometric role is a valid interpretive connection. It does not show that a source flow has produced either effect.

= Vorticity and frame dragging are distinct <geometry-vorticity-and-frame-dragging-are-distinct>
The terms rotation, twist, and frame dragging should not be used as synonyms. Vorticity is a property of a chosen congruence. Frame-dragging measurements concern relations between specified observers, gyroscopes, and the geometry of a rotating gravitating system. The choice of reference frame and, often, asymptotic conditions matter.

A concrete example is a circular stationary-axisymmetric metric in a region where the following slicing is valid:
$ upright(d) s^(2) = - N^(2) c^(2) upright(d) t^(2) + gamma_(ϕ ϕ) ( upright(d) ϕ - Omega_(Z) upright(d) t )^(2) + gamma_(A B) upright(d) x^(A) upright(d) x^(B) . $ <geometry-display-41>
Here $A , B$ label the two meridional coordinates, $N > 0$, and all coefficients are independent of $t$ and $ϕ$. Consider
$ u = N^(- 1) ( partial_(t) + Omega_(Z) partial_(ϕ) ) . $ <geometry-display-42>
The corresponding covector is
$ u_(♭) = - N c^(2) upright(d) t , quad quad u_(ϕ) = 0 , quad quad Omega_(Z) = - frac(g_(t ϕ), g_(ϕ ϕ)) . $ <geometry-display-43>
These are zero-angular-momentum observers (ZAMOs). Because
$u_(♭) ∧ upright(d) u_(♭) = 0$, their vorticity vanishes. They are the locally nonrotating, hypersurface-normal observers described in #cite(<Gourgoulhon2010>, form: "prose"). Their coordinate angular velocity $Omega_(Z)$ can nonetheless be nonzero in a rotating gravitational field relative to an appropriate asymptotic reference.

Two flat examples separate the coordinate effect from the vorticity of a physical family. In inertial cylindrical coordinates $(t,r,Phi,z)$, use $Phi=phi+Omega t$ with constant $Omega$. The angular term becomes $r^2 (upright(d) phi+Omega upright(d) t)^2$, which gives $g_(t phi)=r^2 Omega$ in the flat metric. In the inertial chart, the rotating family has $u=gamma_("rot")(partial_t+Omega partial_Phi)$ with $gamma_("rot")=(1-r^2 Omega^2 slash c^2)^(-1/2)$ where $r abs(Omega)<c$. Its covector is $gamma_("rot") alpha$ for $alpha=-c^2 upright(d) t+Omega r^2 upright(d) Phi$. Since $upright(d) alpha=2 Omega r upright(d) r ∧ upright(d) Phi$, $alpha ∧ upright(d) alpha=-2 c^2 Omega r upright(d) t ∧ upright(d) r ∧ upright(d) Phi$. The normalization contributes $gamma_("rot")^2$ to the wedge because the derivative of the normalization is multiplied by two copies of $alpha$. The wedge is nonzero off the axis for $Omega≠0$ in the timelike domain. The chosen rotating family can thus have vorticity in flat spacetime, and the ZAMOs above are hypersurface normal despite their angular motion relative to the stated reference. A proposed flow account must specify both its observers and its rotational observable.

= Curvature, tidal acceleration, and wave strain <geometry-curvature-tidal-acceleration-and-wave-strain>
== The electric Weyl tensor <geometry-the-electric-weyl-tensor>
Define the electric part of the Weyl tensor relative to $u$ by
$ E_(mu nu) = frac(1, c^(2)) C_(mu alpha nu beta) u^(alpha) u^(beta) . $ <eq:weylelectric>
It is spatial, symmetric, and trace-free by the algebraic Weyl identities, whether or not matter is present. Its orthonormal components have dimensions $L^(- 2)$. It describes the Weyl part of the tidal field seen by these observers, not every contribution to geodesic deviation.

#block(sticky: true)[For neighboring freely falling worldlines with an infinitesimal connecting vector $xi$ commuting with their common geodesic tangent, geodesic deviation is]
$ frac(D^(2) xi^(mu), D tau^(2)) = - R^(mu)_(alpha nu beta) u^(alpha) xi^(nu) u^(beta) . $ <eq:geodesicdeviation>
The sign follows the stated curvature convention and index ordering. In a Ricci-flat region, $R = C$, so for spatial $xi$,
$ boxed(frac(D^(2) xi^(mu), D tau^(2)) = - c^(2) E^(mu)_(nu) xi^(nu) .) $ <geometry-display-46>
The factor of $c^(2)$ converts curvature times separation into acceleration @Carroll1997. In a weak static vacuum field, assume the weak-metric remainder and its first and second spatial derivatives are uniformly of higher order on a common field variation scale $L$, with bounds $O(epsilon^2 slash L^k)$ at spatial derivative orders $k=0,1,2$. At the comparison event choose a freely falling central curve whose normalized tangent is instantaneously aligned with static time. Use the orthonormal spatial axes of that rest frame for the infinitesimal spatial separation $xi$. In that frame $u^(hat(0))=c$ and the Weyl contraction reduces to $E_(hat(i) hat(j))=C_(hat(i) hat(0) hat(j) hat(0))$. Ricci flatness identifies this with the corresponding Riemann component. In the static weak-field chart with $x^0=c t$ and vanishing time-space metric components, the leading $R_(i 0 j 0)$ in the stated convention is $-partial_i partial_j g_(0 0) slash 2$. The differentiated weak metric $g_(0 0)=-1-2 Phi slash c^2+O(epsilon^2)$ gives the potential Hessian divided by $c^2$. The spatial frame differs from the leading Euclidean chart axes only at first order, so this frame conversion changes the leading curvature at order $O(epsilon^2 slash L^2)$. Raising the first spatial index with $delta^(i k)$ at this order gives relative acceleration $-delta^(i k) partial_k partial_j Phi thin xi^j$.

#v(0.55em)

#block(sticky: true)[Vacuum with $Lambda ≠ 0$ has nonzero Ricci curvature. This Einstein space in four dimensions has $R_(mu nu) = Lambda g_(mu nu)$ and $R = 4 Lambda$. In this index order the Ricci terms of the Riemann–Weyl decomposition contribute $Lambda$ times the metric product $g_(mu nu) g_(alpha beta) - g_(mu beta) g_(alpha nu)$, and the scalar term subtracts $R slash 6$ times that product. Raising the first index and taking the negative tidal contraction gives the contribution $-frac(Lambda, 3) (g(u,u) xi^mu - g(u,xi) u^mu)$. With $g(u,u) = -c^2$ and $g(u,xi) = 0$, the spatial tidal equation becomes]
$ frac(D^(2) xi^(mu), D tau^(2)) = - c^(2) E^(mu)_(nu) xi^(nu) + frac(Lambda c^(2), 3) xi^(mu) . $ <geometry-display-47>
De Sitter spacetime has zero Weyl tensor and nonzero isotropic relative acceleration. Ricci-flatness suffices for the Weyl-only equation above. Check the Ricci contribution in other regimes, including any matter terms.

== Shear, strain, and a weak gravitational wave <geometry-shear-strain-and-a-weak-gravitational-wave>
Shear is a rate of anisotropic deformation, not the curvature tensor itself. The distinction becomes explicit in a weak vacuum gravitational wave written in transverse–traceless (TT) coordinates:
$ upright(d) s^(2) = - c^(2) upright(d) t^(2) + [ delta_(i j) + h^(upright("TT"))_(i j) ( t , bold(upright(x)) ) ] upright(d) x^(i) upright(d) x^(j) , quad quad partial^(i) h^(upright("TT"))_(i j) = 0 , quad delta^(i j) h^(upright("TT"))_(i j) = 0 . $ <eq:ttmetric>
Let $ε_(h) ≪ 1$ bound the dimensionless wave amplitude, let $T$ be its temporal variation scale, and assume the corresponding derivative bounds. The estimates below refer to that fixed scale, with $| xi |$ the local spatial separation. To first order, the fixed-spatial-coordinate worldlines define a freely falling congruence $u = partial_(t)$. Its projected velocity gradient is
$B_(i j) = frac(1, 2) partial_(t) g_(i j)$. Hence
$ sigma_(i j) = frac(1, 2) dot(h)^(upright("TT"))_(i j) + O ( ε_(h)^(2) slash T ) , quad quad theta = O ( ε_(h)^(2) slash T ) . $ <geometry-display-49>
Write $gamma_(i j)=g_(i j)$ for the spatial metric in the displayed TT coordinates. Here $Gamma^i_(t t)=0$ and $Gamma^i_(j t)=frac(1,2)(gamma^(-1) dot(gamma))^(i)_(j)$. With the stated curvature order the relevant terms are $R^i_(t j t)=-partial_t Gamma^i_(j t)-Gamma^i_(k t) Gamma^k_(j t)$. Use $partial_t gamma^(-1)=-gamma^(-1) dot(gamma) gamma^(-1)$ before lowering the first index. This gives $R_(i t j t)=-frac(1,2)timedotdot(gamma)_(i j)+frac(1,4)(dot(gamma) gamma^(-1) dot(gamma))_(i j)$. The stated derivative bounds make the product of first time derivatives and the twice differentiated metric remainder second order in amplitude, with inverse time squared units. In the Ricci-flat wave case the Weyl component equals this Riemann component. Contract with the chosen $u=partial_t$ and divide by $c^2$ to obtain
$ E_(i j) = - frac(1, 2 c^(2)) timedotdot(h)^(upright("TT"))_(i j) + O ( ε_(h)^(2) slash ( c^(2) T^(2) ) ) , $ <geometry-display-50>
Raising the free spatial index with the leading inverse metric $delta^(i k)$ gives the acceleration of a small spatial separation
$ frac(D^(2) xi^(i), D tau^(2)) = frac(1, 2) delta^(i k) timedotdot(h)^(upright("TT"))_(k j) xi^(j) + O ( ε_(h)^(2) | xi | slash T^(2) ) , $ <geometry-display-51>
at leading order about the central observer. The dimensionless metric perturbation represents strain, its first time derivative gives shear in this congruence, and its second derivative gives tidal acceleration per separation.

These relations explain the connection without identifying the quantities. Arbitrary shear need not indicate radiation, and static congruences can have zero shear despite nonzero tidal curvature. The weak-wave example assumes linear perturbations, the specified observer family, and separations small enough for the local geodesic-deviation description.

= Local special relativity <geometry-local-special-relativity>
At an event $p$, one can choose a local inertial frame with
$ g_(a b) ( p ) = eta_(a b) , quad quad partial_(c) g_(a b) ( p ) = 0 , $ <eq:localinertial>
$ u^(a) ( p ) = ( c , 0 , 0 , 0 ) . $ <eq:localobserver>
The local line element is consequently
$ upright(d) s^(2) = - c^(2) upright(d) t_("loc")^(2) + upright(d) x_("loc")^(2) + upright(d) y_("loc")^(2) + upright(d) z_("loc")^(2) $ <eq:localsr>
at the tangent-space level. Relative velocities obey #eqref("eq:gammafactor"). A local inertial frame does not remove curvature. Reducing laboratory size reduces finite-region corrections, not curvature itself. Nothing here selects a physical #Aether rest frame.

= A geometry-first source milestone <geometry-a-geometry-first-source-milestone>
The observer construction suggests a limited first research target: specify source data and determine whether they support a well-defined local causal geometry or clock relation. This target does not require a simultaneous derivation of Einstein's field equation. It does require an explicit map from the independently specified source objects to the proposed geometric object, together with a statement of which features are assumed and which follow.

If a candidate constructs a metric, its dimension, regularity, nondegeneracy, and signature must be established on the claimed domain. A source metric that is assumed to be Lorentzian cannot then be counted as a derivation of Lorentzian signature. If only causal directions are recovered, the remaining interval scale and calibration of physical clocks must be addressed separately. If an observer field is selected, its role must be stated rather than inferred from the name #Aflow.

Local and global claims also differ. The rest-space projector above is local; a global family of spatial hypersurfaces requires additional conditions. A source task aimed at experienced space must say whether it concerns a local measurement space, a foliation, or a signal-based reconstruction. Those alternatives cannot be merged by calling each a spatial slice.

The static-support, flat rotating-observer, and zero-vorticity frame-dragging examples provide diagnostic checks against overbroad interpretations. They test proposed identifications among observer quantities and curvature, not the existence of all possible source reconstructions. An AI system should be able to explain which identification a counterexample defeats and which wider questions it leaves open. The next source-level milestone is a construction or obstruction with that same precision, not another change of notation for $( g , u )$.

= Interpretive scope and conclusion <geometry-interpretive-scope-and-conclusion>
The congruence description makes the flow vocabulary mathematically usable: expansion measures volume change, acceleration distinguishes support from free fall, vorticity tests hypersurface orthogonality, and shear measures anisotropic deformation rate. Curvature controls tidal relations and enters the evolution of these quantities. Their roles overlap in particular situations but are not interchangeable.

This is an account of observers and geometry within the adopted GR model. It adds no independent gravitational degree of freedom and no empirical prediction beyond the corresponding effective model. It also supplies no source-to-congruence map, source clock, or proof that physical spacetime is a slice of $cal(A)$. Those claims require source structure not given here. The geometric results remain useful precisely because their observer choice, normalization, and domain are explicit.
A source-level geometry task can now use these distinctions as explicit targets and diagnostic checks. Its result must identify the assumptions and reconstruction responsible, whether it is a partial construction or an obstruction. The present effective geometry supplies neither a source success nor a source impossibility theorem.


= Retained formal obligations from the companion papers <geometry-retained-companion-obligations>

These notes retain the arguments for the three Geometry-owned claims whose full statements occur in the companion manuscripts. Their pending proofs are identified in the claim correspondence.

#block[In normal coordinates, the metric takes its Minkowski value and its first derivatives vanish at the chosen event. A Taylor estimate on a small laboratory region then needs a chart domain, a bound on the second derivatives or the corresponding curvature estimates, and a norm in which to state the remainder. These are the hypotheses needed to make the retained scaling $ell^2 slash R_"curv"^2$ uniform. The pointwise statement alone supplies no such bound.] <geometry-finite-laboratory-obligation>

#block[For a comoving perfect fluid and the FLRW metric with $a > 0$ and $k in {-1, 0, 1}$, the Friedmann constraint is $H^2 = frac(8 pi G, 3) rho + frac(Lambda c^2, 3) - frac(k c^2, a^2)$. Its geometric proof evaluates the time-time Einstein component of that metric. The acceleration equation #eqref("eq:flrw_accel_lambda") uses the pressure term and the comoving proper-time normalization. The retained formal duty is to compute the metric curvature and both Einstein components in the same convention, including $k$.] <geometry-friedmann-obligation>

#block[For homogeneous comoving matter in this model, contract $nabla_mu T^(mu nu) = 0$ with $-u_nu$, where $u^nu u_nu = -c^2$. The signed contraction gives $c^2 dot(rho) + (rho c^2 + p) theta = 0$. With $theta = 3H$, division by $c^2$ gives $dot(rho) + 3 H (rho + p slash c^2) = 0$. The equation applies to the conserved total matter stress with constant $Lambda$ treated separately. A proposed split into interacting components needs its own exchange equations.] <geometry-continuity-obligation>

#references()
