#set document(title: "Polarized light fronts across a Ricci rank change in affine gravity", date: datetime(year: 2026, month: 11, day: 30))
#set page(paper: "us-letter", margin: (x: 0.88in, top: 0.78in, bottom: 0.76in), numbering: "1", number-align: center)
#set text(font: "Libertinus Serif", size: 11.1pt, lang: "en", fill: rgb("#17282d"))
#set par(justify: false, leading: 0.53em, spacing: 0.78em)
#set heading(numbering: "1.")
#show raw: set text(font: "Libertinus Serif")
#show heading.where(level: 1): it => block(above: 7pt, below: 7pt, text(size: 16pt, weight: "bold", fill: rgb("#17474e"), it))
#show math.equation.where(block: true): set block(above: 5pt, below: 5pt)
#let diag = math.op("diag")
#let tr = math.op("tr")
#let ric = math.op("Ric")
#let grad = math.op("grad")
#let rr = math.bb("R")

#text(size: 24pt, weight: "bold")[Polarized light fronts across a Ricci rank change in affine gravity]
#v(3pt)
#text(size: 10pt)[Æther-Flow research study · 30 November 2026]

*Abstract.* If two affine field theories reconstruct the same expanding magnetic spacetime, must two polarizations emitted together reach a comoving receiver together? We construct an explicit counterexample on a common axisymmetric Bianchi I solution. A stationary Einstein–Maxwell generator defines the first source law. Adding the square of the electromagnetic Pfaffian changes its electric response while preserving the entire magnetic background and the metric reconstructed from curvature momentum. A rolling scalar labels emission and reception. We place the receiver so that the ordinary light front reaches it when the symmetric Ricci tensor loses one rank. The metric and the tensor entering the source action remain regular there. In the Maxwell theory the two fronts arrive together. In the modified theory the parallel electric polarization arrives later. For scalar emission gaps #text("0 < ε ≤ 0.01"), the scalar interval between receptions divided by #text("ε") is #text("0.4375905769−0.4079442467 ε") up to coefficient rounding and a proven error smaller than #text("14 ε²") for the exact coefficients. The comparison concerns leading wavefronts of the constrained linear equations. It isolates a constitutive assumption needed for a unique optical prediction in this family.

= What the comparison holds fixed <question>

The Æther-Flow hypothesis proposes a four-dimensional physical reality with intrinsic ordered change. Its present mathematical specification supplies a smooth manifold and an unresolved order symbol. The general-relativistic metric, its matter equations and its rules for measurement are separately adopted benchmarks. We ask how much optical information survives when an explicit source construction reproduces one such metric. A change in the rank of its Ricci tensor supplies an identifiable event against which to compare wavefronts.

One can change the second derivative of a field Lagrangian on a solution while preserving its value and its first derivatives there. The first derivatives enter the background equations. The second derivatives enter linear propagation. A purely magnetic field makes this distinction accessible through two polarizations of the *same* field. A complication arises in a theory whose metric depends on derivatives of an independent connection. We first show that the two polarized modes survive the change of variables and the constraints. We then integrate their group velocities to the same worldline. A speed measured only at the crossing cannot determine the first finite correction to that experiment.

We use compactly supported variations, a fixed orientation, signature #text("(−, +, +, +)") and #text("c = κ = Λ = 1"). Time and distance use the curvature length $Λ^(-1/2)$, the fields use the gravitational units of the action, and the scalar has the kinetic normalization specified below. The calculations concern smooth local backgrounds and infinitesimal high-frequency disturbances. The reader needs standard variational calculus, relativistic field theory, geometric optics and local ordinary differential equations.

#pagebreak()
= From a stationary generator to an affine density <source>

On an oriented chart choose an independent torsion-free connection #text("Γ"), a real scalar #text("φ") and a gauge potential #text("A"). Write #text("V = d φ"), #text("F = d A"), $K_(a b)=R_((a b))(Γ)-V_a V_b$ and $D_S=sqrt(-det S)$ for a Lorentzian covariant matrix #text("S"). The oriented coefficient #text("Q") of $frac(1,2) F∧F$ and $D_K$ each carry density weight one. On the branch connected to the positive-#text("Λ") vacuum, solve for a stationary Lorentzian auxiliary metric #text("h") in
$ cal(G)(h,K,F)=D_h (frac(1,2) h^(a b)K_(a b)-1-frac(1,4) h^(a c)h^(b d)F_(a b)F_(c d)). $
Define $L_(0) (K,F)=cal(G)(h(K,F),K,F)$ and $L_λ=L_0+λ Q^2/D_K$, #text("λ ∈ {0, 1}"). Eliminating #text("h") leaves densities on the affine fields alone. The gravitational generator, the choice of electromagnetic action, the rolling scalar as a local realization of order and its normalization each add physical assumptions to the original proposal. Chruściel developed branch-dependent affine Maxwell and Born–Infeld constructions in §§4–6. Popławski showed why separately adding the two affine terms fails to give the affine transform of the coupled Einstein–Maxwell–#text("Λ") action in §§VII–VIII. The scalar enters here through the shift in #text("K"). @chrusciel @poplawski

Vary the full generator before choosing a magnetic or homogeneous ansatz. Set $I=F_(a b)F_h^(a b)/4$, raising both indices with #text("h"). In four dimensions the trace of the inverse-metric equation gives $h^(a b)K_(a b)=4$ because the Maxwell stress is trace free. Substitution gives
$ K_(a b)=T_(a b) (h,F)=(1-I)h_(a b)+F_(a c)h^(c d)F_(b d). $
Thus $L_0=D_(h) (1-I)$ evaluated on this local solution. For a magnetic orthonormal frame let #text("F₁₂ = B"), #text("u = B²/2"), #text("T") denote the #text("x, y") coordinate plane in the following block calculation, and #text("C") the #text("t, z") complement. Holding the covariant two-form fixed gives $δ I=-u tr X_T$ for a symmetric metric variation #text("X"). Differentiating the stationary relation gives the three blocks of its Jacobian #text("Jₕ"),
$ (J_h X)_T=(1+u)X_T-u(tr X_T)I_2, quad (J_h X)_(T C)=(1-u) X_(T C), $
$ (J_h X)_C=(1-u)X_C+u h_C tr X_T. $
Two transverse trace-free entries carry #text("1+u"). The transverse trace, four mixed entries and three complementary entries carry #text("1−u") on the diagonal of the triangular map. Its determinant $(1+u)^2(1-u)^8$ is nonzero for #text("0 ≤ u < 1"). Continuation to #text("F = 0"), #text("K = h"), selects the vacuum-connected inverse. The criterion tests all ten symmetric variations, including off-diagonal ones.

Write $Π=2 frac(∂ L_λ,∂ K)$ and $cal(H)=-2 frac(∂ L_λ,∂ F)$ using contractions over ordered indices. Stationarity cancels derivatives of the implicit #text("h") in the first variation. With $J_F^(a b)=epsilon^(a b c d)F_(c d)/2$ and $δ Q=J_F^(a b)δ F_(a b)/2$, one obtains
$ Π=D_h h^(-1)-λ Q^2 K^(-1)/D_K, quad cal(H)^(a b)=D_h F_h^(a b)-2λ Q J_F^(a b)/D_K. $
At #text("Q = 0") the derivative of #text("Dₕ h⁻¹") is $D_(h) [frac(1,2) (tr_h X) h^(-1)-h^(-1) X h^(-1)]$. Its kernel vanishes by taking the trace in four dimensions. Combined with the stationary inverse this makes $Π_K$ invertible locally. The physical metric used below is reconstructed from the *full* density momentum via $D_g=sqrt(-det Π)$ and $g^(-1)=Π/D_g$.

#pagebreak()
= One evolving metric in both theories <history>

Symmetric connection variation gives $δ R_(a b)=∇_c δ Γ^c_(a b)-∇_b δ Γ^c_(a c)$. Integrate by parts, use compact support and symmetrize the lower connection indices. The equation for the weight-one density becomes
$ 2∇_c Π^(a b)=δ_c^a ∇_d Π^(b d)+δ_c^b ∇_d Π^(a d). $
Contracting #text("c, a") gives zero divergence in four dimensions, so $∇Π=0$. Its Lorentzian reconstruction and the torsion-free condition give the Levi-Civita connection of #text("g"). Scalar and potential variations give $∂_(a) (Π^(a b) V_b)=0$ and $∂_a cal(H)^(a b)=0$, with #text("d V = d F = 0"). Equivalently, writing #text("P = Π/2"), invert #text("P(K, F)") locally and form $U(P,F)=P^(a b)K_(a b)-L_λ$. The first-order density $P^(a b)(R_((a b))-V_a V_b)-U$ reproduces the same curvature equation by variation in #text("P"). For #text("λ = 0"), $U=D_(g) (1+frac(1,4) F_(a b) F_g^(a b))$.

Take the expanding metric and flux
$ dif s^2=-dif t^2+a^2(dif x^2+dif y^2)+b^2 dif z^2, quad F=m dif x∧dif y, quad m=1/sqrt(2). $
Here #text("t") is comoving metric proper time, and #text("B = m/a²") points along #text("z"). Let $H=dot(a)/a$, $J=dot(b)/b$, #text("θ = 2H+J") and $s=dot(φ)=sqrt(3)/(2a^2 b)>0$. On this entire history #text("Q = 0"), #text("g = h"), and the full first variations of the added term vanish. Its Hessian is $frac(2λ,D_K) dif Q⊗dif Q$ at each magnetic point. Both theories therefore have the same gravitational, scalar and Maxwell background equations and different quadratic responses to an electric perturbation. Away from the magnetic locus the auxiliary stationary metric and the momentum metric can differ.

Magnetic dilution gives #text("u = m²/(2a⁴)"). The spatial Ricci eigenvalues in the magnetic frame are $dot(H)+θ H$ and $dot(J)+θ J$. Inserting the magnetic pressures and the homogeneous scalar yields
$ dot(H)=1+u-θ H, quad dot(J)=1-u-θ J, quad dot(u)=-4H u, quad dot(s)=-θ s. $
The Maxwell divergences and flux equation hold for this spatially constant magnetic flux. The temporal constraint $C=H^2+2H J-1-u-s^2/2$ obeys $dot(C)=-2θ C$ on the evolution equations. Choose #text("a = b = 1"), #text("H = 1/2"), #text("J = 11/8"), #text("u = 1/4"), $s=sqrt(3)/2$ at #text("t = 0"). Direct substitution gives #text("C = 0"). Smooth ODE existence and propagation of #text("C") give a common history on both sides. King and Coles derive magnetic dilution and the unequal pressures in the axisymmetric vacuum-energy model. The rolling scalar and the selected crossing are additional here. @king

In the orthonormal frame the symmetric Ricci diagonal is $(-1+u+s^2,1+u,1+u,1-u)$. The temporal entry vanishes at zero with slope $dot(u)-2θ s^2=-65/16$. The three spatial entries are positive. Ricci has ranks four, three and four in succession. Subtracting $V⊗V$ gives the temporal entry #text("−1+u") for #text("K"), and $D_K/D_g=1-u^2=15/16$ at the crossing. The reconstructed metric and its affine inversion thus remain nonsingular while the crossing supplies the ordinary reception event.

#pagebreak()
= Carrying a front through the change of field variables <jets>

A curvature-dependent change of fields can miscount wave amplitudes if their derivative orders are discarded. Introduce independent first-order fields #text("(K, Γ, V, F)") subject to the Ricci definition $R_((a b))(Γ)=K_(a b)+V_a V_b$, the two curls, the divergences and density compatibility. The curls restore local potentials up to the scalar constant and electromagnetic gauge. On the metric side use #text("q = δ g"), $X_(r a b)=∇_r q_(a b)$, #text("v = d δ φ") and #text("f = δ F"). Let $c^a_(b d)=δ Γ^a_(b d)$ with $c_(a b d)=g_(a l)c^l_(b d)$. Terms involving the background connection are included in $∇$. At the magnetic history #text("δ g = δ h") because the correction to #text("Π") begins at #text("Q²"). Linearization in either direction gives
$ δ R_("sym") (c)=T_h q+T_F f+V⊗v+v⊗V, $
$ q=T_h^(-1) [δ R_("sym") (c)-V⊗v-v⊗V-T_F f]. $
Here #text("Tₕ = Jₕ") from @source. Its field derivative at fixed metric acts as
$ (T_F f)_(a b)=f_(a c)g^(c d)F_(b d)+F_(a c)g^(c d)f_(b d)-frac(1,2)g_(a b)F^(c d)f_(c d). $
The compatibility and Christoffel formulas give a second pair of inverses,
$ X_(r a b)=c_(a r b)+c_(b r a), quad 2c_(a b d)=X_(b a d)+X_(d a b)-X_(a b d). $
These exchange forty torsion-free connection components with forty metric derivative components. The Ricci row differentiates #text("c") once. In the original variables #text("K") involves first derivatives of #text("Γ") and #text("φ"), and #text("F") involves one derivative of #text("A"). In the lifted system, differentiating #text("K") probes the next connection derivative. This bookkeeping is needed even at a characteristic shared with gravity.

Across a surface of nonzero conormal #text("ξ"), write the derivative jump of a continuous first-order field as $[∂_r Y]=ξ_r hat(Y)$. The metric definition forces $hat(q)=0$. Its curl gives $hat(X)_(r a b)=ξ_r j_(a b)$. The other curls give $hat(v)=σ ξ$ and $hat(f)=ξ∧β$, with #text("β") defined modulo a multiple of #text("ξ"). For $p(g)=D_g g^(-1)$ the differential of the curvature momentum reads
$ p'(g)hat(q)=Π_K hat(K)+Π_F hat(f), quad
hat(K)=Π_K^(-1)[p'(g)hat(q)-Π_F hat(f)]. $
With a pure leading optical wave choose $hat(X)=hat(v)=0$ and nonzero $hat(f)$ satisfying Maxwell's constraints. Its source lift has $hat(c)=0$ and $hat(K)=-Π_K^(-1)Π_F hat(f)=T_F hat(f)$. Conversely the same equations project a constrained source jet to its metric jet. They leave the next connection derivative subject to its defining Ricci equation. Neither direction divides by $g^(-1)(ξ,ξ)$. A residual harmonic coordinate displacement of geometric-optics order #text("ω⁻²") changes the leading metric derivative while its variation of background #text("F") is one amplitude order lower. Electromagnetic potential gauge leaves #text("f") invariant. Thus nonzero optical increments survive both quotients.

A check in two charts differentiates the 26-variable stationary generator. After eliminating the auxiliary metric, fixing curvature instead of momentum gives electric and inverse magnetic diagonals #text("(γ, γ, α)") and #text("(γ, γ, γ²)"), with #text("γ = (1+u)/(1−u)"). The correct diagonals are #text("(1, 1, α)") and #text("(1, 1, 1)"). Five entries change at #text("u = 1/4"). For a wave along #text("x") the incorrect squared speeds are #text("γ") and #text("γ/α"), or #text("5/3") and #text("25/31") at the crossing for #text("λ = 1"). Both oblique physical roots are lost under this restriction. The two-chart check is in #raw("arithmetic/programs/connection-response.py").

#pagebreak()
= Constraints, energy and the common time direction <constraints>

Choose generalized harmonic coordinates with a smooth gauge source admitting this background. The reduced Ricci equation has principal part $g^(μ ν)∂_μ∂_ν q_(a b)$, and the scalar wave operator has the same cone. In the first-order variables, stress perturbations contain #text("q, v, f") algebraically. Derivatives of #text("q") in the scalar and electromagnetic equations become the undifferentiated field #text("X"). The principal blocks on the common comoving slicing are therefore metric waves, scalar waves and the Maxwell curl system. For each metric component the local wave reduction has $∂_t X_0=∑_i ∂_i X_i$ and $∂_t X_i=∂_i X_0$. The initial metric data must satisfy $X_i=∇_i q$, their reduction curls, the scalar-gradient curl, the two Maxwell Gauss constraints and the four Einstein constraints.

At nonzero spatial covector rotate its direction to the first axis. The Hamiltonian principal constraint contains $|k|^2(q_(22)+q_(33))$. Up to convention the momentum constraints act on the extrinsic-curvature amplitudes #text("l") by $i|k|(-l_(22)-l_(33),l_(12),l_(13))$. These four independent maps are onto, so next-order data can accommodate the algebraic matter forcing. Choose the initial lapse and shift derivatives to impose harmonic gauge. The four normal Einstein equations supply the vanishing normal derivative of the harmonic constraint. The divergence identity for the variational field equations gives stress conservation. In particular $∂_a J_F^(a b)=0$ and $F_(ν b)J_F^(a b)=0$ on a magnetic background, so the extra current exerts zero linear force on it. The contracted Bianchi identity now gives a homogeneous subsidiary wave equation for the harmonic constraint. Zero initial value and normal derivative propagate. Curl commutation and divergence of the curls propagate the gradient and Maxwell constraints.

On a metric-null conormal the harmonic conditions remove four of the ten symmetric amplitudes $j_(a b)$ and four residual coordinate directions remove another four. Two tensor polarizations and one independent scalar amplitude remain. Away from the metric cone their free leading amplitudes vanish. A pure optical principal vector in @jets can thus exist on either sheet, including a repeated characteristic.

For electric increment #text("eᵢ = fᵢ₀") in the scalar-normal orthonormal frame, $δ Q=±D_g B e_z$ with sign set by orientation. The added quadratic action contributes $λ D_g B^2 e_z^2/(1-u^2)$. Define the relative permittivity $cal(E)=diag(1,1,α)$ with $α=1+4λ u/(1-u^2)$. Displacement and magnetic intensity are $bold(D)=cal(E)e$ and $bold(b)_1$, respectively. The Maxwell symmetrizer $diag(cal(E), I_3)$ gives physical electromagnetic energy $(e⋅cal(E)e+|bold(b)_1|^2)/2>0$ for a nonzero field. In the finite box of @bounds its eigenvalues lie between #text("1") and #text("21439/9039").

Use the direct sum of this symmetrizer and positive componentwise metric and scalar wave energies. Multiply the symmetric first-order system by the state and integrate over a slice. Integration by parts sends the symmetric spatial derivative to boundary flux and derivatives of the coefficients. For compactly supported data the boundary flux vanishes. Bounded coefficient derivatives, inverse field maps and lower-order terms on the compact interval give $|dot(cal(U))|≤C_0 cal(U)$ with finite #text("C₀"). Grönwall gives $cal(U)(t)≤exp(C_0 |t|)cal(U)(0)$. On a local domain of dependence retain the outgoing flux. This estimate extends through the rank change and repeated wave speeds. Its harmonic metric norm is a mathematical norm for the reduced system.

#pagebreak()
= The electric determinant and its physical roots <cones>

Spatial rotations about #text("B") put any wave covector in the form $k=(p,0,q_z)$. Take #text("k ≠ 0") and use angular frequency #text("ω"). The Fourier curl equations and Gauss constraints are
$ k×e=ω bold(b)_1, quad k×bold(b)_1=-ω bold(D), quad k⋅bold(D)=k⋅bold(b)_1=0. $
For #text("ω ≠ 0"), eliminate $bold(b)_1$ to obtain #text("M e = 0") with $M=ω^2 cal(E)+k k^T-|k|^2 I_3$. In this frame
$ M=mat(ω^2-q_z^2,0,p q_z;0,ω^2-p^2-q_z^2,0;p q_z,0,α ω^2-p^2). $
Expanding on the middle row gives the ordinary factor times the determinant of the #text("x, z") block. Its latter polynomial simplifies without division, giving
$ det M=ω^2 (ω^2-p^2-q_z^2)[α(ω^2-q_z^2)-p^2]. $
In local nonlinear electrodynamics the corresponding optical factors are factors of a polynomial in *wave covectors*. Obukhov and Rubilar develop this Fresnel interpretation and the connection to birefringence. @obukhov

Before imposing dispersion, $k⋅cal(E)e=0$ leaves two electric directions. At a simple root only its associated direction solves the vector equation. The ordinary polarization $e_o=(0,1,0)$ gives $ω_o^2=p^2+q_z^2$. The extraordinary polarization $e_e=(α q_z,0,-p)$ gives $ω_e^2=p^2/α+q_z^2$ by substitution. Each gives one amplitude at each simple signed frequency. For #text("p = 0") or #text("α = 1") the two physical factors coincide and both electric directions survive at the repeated root. At #text("ω = 0") return to the original curls, which force both #text("e") and $bold(b)_1$ parallel to #text("k"). Gauss and positive $cal(E)$ force both fields to vanish. The extra #text("ω²") in the eliminated determinant therefore describes no propagating or static physical mode at nonzero #text("k").

The positive-frequency group velocities are #text("k/ωₒ") and $frac(1,ω_e) (frac(p,α),0,q_z)$. A wave normal and a group direction need separate identification for oblique rays. For the transverse normal #text("+x") used in the experiment, both travel along #text("+x"). The ordinary electric direction is perpendicular to #text("B"), the extraordinary electric direction parallel to #text("B"). At the crossing #text("u = 1/4") gives #text("α = 31/15") for #text("λ = 1"). The two transverse squared speeds are #text("1") and #text("15/31"). Along #text("B") both speeds are one. In the Maxwell theory #text("α = 1") for either direction.

*An on-shell and two off-shell checks.* At #text("α = 31/15") take #text("k = (31, 0, 44)"), #text("ω = 49"), #text("e = (44, 0, −15)"). Then $bold(D)=(44,0,-31)$, $bold(b)_1=(0,49,0)$, and both curls and divergences above hold exactly. The electromagnetic energy is 2401. The extraordinary squared frequency is 2401 while the ordinary one at the same #text("k") is 2897. Changing #text("ω") to 48 or replacing #text("α") by 1 fails the field equations for this vector. At the off-shell points $(ω,p,q_z)=(2,1,3)$ and #text("(2, 2, 1)") the same determinant takes the nonzero values 272 and #text("−44/5"). These checks test the distinction between a polynomial identity and a physical wave.

#pagebreak()
= Transport on a shared light cone <transport>

The ordinary optical root coincides with the metric root. A transverse-traceless gravitational wave can therefore exchange amplitude with an ordinary electromagnetic wave during transport. To see which part of the calculation changes, freeze a local inertial frame, take the #text("+x") ordinary front from @cones, and let $q_(y y)=-q_(z z)=h_+$ be its plus tensor polarization. Let $e=e_y$ and $b_1=f_(x y)$ here. The magnetic background picks out #text("B") along #text("+z").

Hold the background coordinates and transverse screen fixed. For real #text("η") take the diagonal metric #text("(−1, 1, 1+ηh₊, 1−ηh₊)"). The two-form has xy component #text("B+ηb₁") and y0 component #text("ηe"), with antisymmetry supplying their partners. The metric is Lorentzian for #text("|ηh₊| < 1"). In the Maxwell stress $T_(a b)=F_(a c)g^(c d)F_(b d)-g_(a b)I$, put #text("N = (B+ηb₁)² − η²e²"). Raising indices gives #text("I = N/[2(1+ηh₊)]"). The first product in the stress gives #text("N") in the #text("yy") entry and zero in the #text("zz") entry. The projected stress and its derivative at zero are
$ S_(+) (η)=frac(T_(y y)-T_(z z),2)=frac(N,2(1+η h_+)), quad δ S_+=B b_1-u h_+. $
Thus the electromagnetic variation at fixed metric is #text("Bb₁"). At the crossing a pure metric perturbation with #text("h₊ = 1"), #text("b₁ = e = 0") instead gives #text("−1/4"). The finite remainder beyond constant and linear terms is $frac(η^2,2(1+η h_+))[(b_1-B h_+)^2-e^2]$. The incident electric amplitude first enters at quadratic order. Setting it to zero gives the magnetic-only remainder. Adding the metric component #text("ηc") in yz and the field component #text("ηζ") in xz gives the cross-screen derivative $δ T_(y z)=B ζ-u c$.

At first order the excitation gives $δ cal(H)^(0 y)=e$ and $δ cal(H)^(x y)=b_1-B h_+$. The Maxwell contribution to the linear plus metric equation is #text("2δS₊ = 2Bb₁ − B²h₊"). The first term drives the metric from the electromagnetic field. The second has no metric derivative. In the first-order wave grading #text("e, b₁, ∂h₊") are of order one and #text("h₊") is one inverse frequency smaller. The term belongs to the lower-order evolution, along with other background terms. The curl equations contribute #text("B ∂ₓh₊") to #text("∂ₜe + ∂ₓb₁"), with #text("∂ₜb₁ + ∂ₓe = 0"). Project onto $G=(∂_t h_+-∂_x h_+)/2$ and #text("E = (e+b₁)/2"). Only the reciprocal off-diagonal terms enter the following pair.
$ (∂_t+∂_x) G=B E, quad (∂_t+∂_x) E=-B G/2. $
Their contribution to the derivative of #text("G²+2E²") cancels. The numerical coefficients refer to this normalization of fields in this local frame. Terms from expansion and varying coefficients enter the full transport equation. For propagation along #text("B"), the projection of the magnetic cross-stress onto the transverse tensor screen vanishes and so does the reciprocal projected current.

Gertsenshtein identified resonant gravitational forcing by the interference of a light wave and an external field, and described the reverse effect in the 1962 English edition of his 1961 work. Raffelt and Stodolsky derived the dependence on the external field transverse to propagation in §II.B, Eqs. (9)–(10). Our projection identifies that mechanism on the common magnetic solution and specifies its coefficients for #text("G, E"). The cited historical results concern different backgrounds and normalizations. @gertsenshtein @raffelt

A pure electromagnetic principal vector can be launched on the common cone. The projected coefficients and both optical sheets survive the complete stress variation. Smooth transport keeps an initially nonzero electromagnetic component nonzero for sufficiently short rays. Finite-interval amplitude floors and detector thresholds require an integrated transport and response model. The independent first reader of edition R2 identified the missing metric term. The senior’s signed qualification corrects the original synthesis, §4 line 67, and the supporting explanation for claim C04-C6. Its stated off-diagonal restriction and the resulting ray comparison remain valid. The evidence guide locates the reader’s result and the independent stress calculations.

#pagebreak()
= Choosing one receiver and computing its two events <receiver>

The future unit normal to the scalar levels is $n^a=-g^(a b)V_b/s$ on this homogeneous solution. Integral curves of #text("n") are comoving and timelike. Choose an emitter curve, the plane orthogonal to the magnetic axis, and any positive transverse launch direction in that plane. Translations conserve the spatial coordinate covector along a Hamiltonian ray. A launch with $k_y=k_z=0$ remains transverse, and planar rotational symmetry removes dependence on the chosen azimuth. The orthonormal speeds #text("1") and $v=1/sqrt(α)$ give transverse coordinate velocities #text("1/a") and #text("v/a") respectively. An axial launch would give #text("1/b") for both.

Put $χ=φ-φ_*$, where $φ_*$ is the value at the Ricci crossing, and emit the two fronts at one event #text("χ = −ε"). Set the emitter's transverse comoving coordinate to zero. Since $dif χ=s dif t$ and #text("s > 0"), define #text("U = 1/(a s)"), #text("W = v U"). For this emission place the receiver at fixed comoving coordinate
$ x_(R) (ε)=integral_(-ε)^0 U(χ) dif χ. $
The ordinary front reaches that curve at #text("χ = 0"). Keep the same curve for both polarizations and both laws. Varying #text("ε") selects a different member of the family of receiver curves. A common rescaling of #text("x") rescales both distances, leaving the intersection events invariant. If #text("y") is the extraordinary reception label, it satisfies
$ integral_(-ε)^y W(χ) dif χ=x_(R) (ε), quad Δ_(λ) (ε)=frac(φ_parallel-φ_perp, ε)=y/ε. $
The integrand is positive, so the root is locally unique. For #text("λ = 0"), #text("W = U") and #text("Δ₀ = 0") exactly. For #text("λ = 1"), #text("0 < v < 1") on the magnetic interval. The parallel front has covered less distance by #text("χ = 0") and arrives at #text("y > 0"). The axial control gives coincident receptions in both laws.

The zero-gap limit tests the crossing speed. The finite correction also tests how the emitter and receiver sample the evolving solution. Write $r=1/v(0)=sqrt(31/15)$ and $y=d ε+ℓ ε^2+O(ε^3)$. A prime denotes $frac(dif,dif χ)$. Set $M_0=(log U)'_0=(H+J)_0/s_*=15/(4sqrt(3))$. To differentiate #text("v") use $dot(u)_0=-1/2$ and $v^2=(1-u^2)/(1+4u-u^2)$, which give $P_0=(log v)'_0=544/(465sqrt(3))$. Hence $W'_0=W_(0) (M_0+P_0)$. Expanding both distance integrals gives, at orders one and two,
$ W_(0) (1+d)=U_0, quad 2W_0 ℓ+W'_(0) (d^2-1)=-U'_0. $
Eliminating #text("U₀/W₀") yields
$ d=r-1, quad ℓ=frac(r,2)[(1-r)M_0+(2-r)P_0], quad Δ_1=d+ℓ ε+O(ε^2). $
Numerically #text("d = 0.43759057685652…") and #text("ℓ = −0.407944246730535…"). The limit depends on #text("v(0)") alone. Magnetic dilution, transverse expansion and the scalar rate all enter the coefficient in this specified scalar normalization.

#pagebreak()
= A uniform bound and a finite-distance measurement <bounds>

To bound every emission in a real interval use the box #text("|t| ≤ 1/50"), #text("0.4 ≤ H ≤ 0.6"), #text("1.2 ≤ J ≤ 1.6"), #text("0.20 ≤ u ≤ 0.31"), #text("0.78 ≤ s ≤ 0.96") and #text("0.95 ≤ a ≤ 1.05"). A first-exit argument bounds the five derivatives in @history by substituting the endpoints in the evolution equations. Multiplication by #text("1/50") gives bounds strictly smaller than the initial distances to their respective faces. For example $|dot(u)|≤4(0.6)(0.31)$ and $|dot(s)|≤(2·0.6+1.6)0.96$. The axial scale factor remains positive because $dot(b)=J b$. Positivity of #text("s") gives a scalar range containing #text("|χ| ≤ 0.0156"). The same bounds keep #text("R₀₀") decreasing, and #text("0.64 < v < 0.74") throughout for #text("λ = 1").

Rewrite the receiver equation as $integral_0^y W=integral_(-ε)^0 U(1-v)$. Bound #text("U") by #text("1/(1.05·0.96)") and #text("1/(0.95·0.78)") and #text("W") by these bounds times the corresponding speed endpoints. Dividing the distance deficit by the post-crossing speed yields
$ 3211/12432≤Δ_1≤189/247, quad 0<ε≤1/100. $
The upper bound places the entire path inside the scalar range. To bound the finite correction use $[(H+J)/s]'=2/s^2$, $u''=4u(4H^2-1-u)/s^2$ and the expression for #text("v²") in @receiver. For #text("v") the logarithmic derivative with respect to #text("u") is #text("−u/(1−u²) − (2−u)/(1+4u−u²)"). Substituting the box endpoints in the differentiated #text("U") and #text("W") gives respective upper bounds 15.173 for #text("|U″|"), 4.118 for #text("|W′|") and 25.759 for #text("|W″|"). The exact rational bounds are reproduced by #raw("arithmetic/programs/reader-interval.py") and the conservative estimates by #raw("arithmetic/programs/reviewed-bound.py"). Thus #text("|U″| < 16"), #text("|W″| < 26"), #text("|W′| < 4.2"). Set $y_c=d ε+ℓ ε^2$. Here $|y_c|<0.45ε$. In the distance residual evaluated at $y_c$, the two orders in @receiver cancel. Integrated Taylor remainders contribute at most $[16+26(1+0.45^3)] ε^3/6$. The quadratic endpoint term contributes at most $4.2(0.44·0.42+0.42^2/200)ε^3$. Divide by #text("W ≥ 0.64/(1.05·0.96)") using the mean-value theorem, then by #text("ε"). The resulting error factor is $2575042911/200000000<14$. We obtain
$ |Δ_1-d-ℓ ε|<14ε^2. $
Rational enclosures of the radicals in #text("ℓ") give $0.39 < −ℓ < 0.42$. Dividing the remainder by #text("ε") costs at most #text("14/100"). Therefore
$ ε/4 < d-Δ_(1) (ε)<(14/25) ε, quad 0<ε≤0.01. $
Every finite normalized delay in this interval is below its common zero-gap limit. This is a value bound relative to #text("d"). A pointwise derivative sign would require additional information.

#align(center)[#table(columns: (1.24in,1.76in,2.26in), align: (right,right,right), stroke: (x: none,y: 0.36pt+rgb("#91a0a1")), inset: (x: 6pt, y: 5pt),
[*Scalar gap #text("ε")*], [*Normalized delay #text("Δ₁")*], [*Reception gap $φ_parallel-φ_perp$*],
[0.001], [0.437182835840], [0.000437182836],
[0.004], [0.435962060703], [0.001743848243],
[0.010], [0.433531624624], [0.004335316246])]
The entries are rounded samples from a separate certified volume-time integration. At #text("ε = 0.01") its outward-rounded bounds give $0.433531624623971144892≤Δ_1≤0.433531624623971144895$. Relative to the zero-gap estimate the normalized delay is smaller by about 0.00406. The reception gap itself is positive in the calibrated scalar units.

#pagebreak()
= Independent calculations and the scalar calibration <checks>

The two initial candidates used different variables for the distance integral. One expanded in #text("a−1") to degree 28, bounded the complex-series tails and enclosed the two inversions with rational arithmetic. Its assigned reviewer repeated the four expansion-selected emissions with degree-26 proper-time recurrences. For #text("aₑ−1 = −1/1024") the scalar gap is #text("0.00169642437275081694…"), rounding to #text("0.001696424") at nine decimals, and #text("Δ₁ ≈ 0.43689911554639"). The first candidate printed 0.001696425 for the gap. Its certified interval stands.

The other candidate used a real first-exit estimate and integrated in $log a$ with 55-digit Runge–Kutta arithmetic. Its first uniform bound was #text("50 ε²"). The independent optical assessment sharpened the real bound to @bounds. Step refinement tests numerical convergence. The interval guarantee follows from the derivative bounds and the positive speed in that section.

A post-candidate enclosure uses $d t=a^2 b dif τ$, so $χ=(sqrt(3)/2)τ$. With $Y=log a$, $Z=log b$, primes now denoting $frac(dif,dif τ)$, the two equations are
$ Y''=e^(4Y+2Z)+frac(1,4)e^(2Z), quad Z''=e^(4Y+2Z)-frac(1,4)e^(2Z). $
The ordinary and extraordinary distance primitives have derivatives $e^(Y+Z)$ and $v e^(Y+Z)$. Their Taylor recurrences are rational after factoring #text("v(0)") from the extraordinary primitive. On the complex disk #text("|τ| ≤ 1/16") the integral equations are a contraction in #text("|Y| ≤ 1/20"), #text("|Z| ≤ 1/10"). The bounded primitives have degree-32 Cauchy tails at most #text("2q³³/(1−q)") for #text("q = 16|τ| < 1"). On the real search interval #text("|τ| ≤ 1/64") positive lower bounds on the derivatives enclose the inversions. This calculation produced the table in @bounds and the independent endpoint enclosure. The optional proof in #link("evidence/volume-time-bounds.md")[#raw("evidence/volume-time-bounds.md")] uses analytic fixed points, a holomorphic square root and Cauchy coefficient bounds. The real interval estimate in @bounds requires none of these complex-analytic steps.

A further expansion uses signed ordinary comoving distance #text("X"), $dif X=frac(dif t,a)$, with #text("X = 0") at crossing and #text("Xₑ = −h"). The extraordinary reception #text("X = f(h)") obeys $integral_(-h)^(f(h))v(X)dif X=h$, while $frac(dif χ,dif X)=a s$. Expand $f=d h+g_2 h^2+g_3 h^3$. Equating coefficients gives $g_2=(v'_0/v_0)(1-d^2)/2$ and $v_0 g_3=-v'_0 d g_2-frac(v''_(0),6) (d^3+1)$, where primes refer to #text("X"). The first three #text("X") derivatives of #text("χ") are $sqrt(3)/2$, $-15sqrt(3)/16$, $161sqrt(3)/64$. For the scalar conversion, set #text("y = dε + ℓε² + k₂ε³"). At third order the receiver equation gives $k_2=frac(1,W_0)[frac(U″_0,6)-W′_0 d ℓ-frac(W″_0,6)(1+d^3)]$, with derivatives in #text("χ") at zero. This yields #text("d"), #text("ℓ") and the next coefficient #text("+0.203036103499265…") in #text("Δ₁"). For the Maxwell control all three coefficients vanish.

*What a different clock would read.* Increasing relabelings preserve the order of the two events. With readout $z=f(χ)=A_1χ+B_2χ^2+O(χ^3)$, #text("A₁ > 0"), its emission gap is #text("−f(−ε)"). Expanding the quotient $f(y)/[-f(-ε)]$ in that new gap gives slope $ℓ/A_1+B_2 d(d+1)/A_1^2$. Even $f(χ)=χ+χ^2$ reverses the sign of the slope. The metric proper-time label $z=s_* t$ agrees with #text("χ") to first order, yet $z=χ+θ_*χ^2/(2s_*)+O(χ^3)$ gives slope #text("+0.4546492215…"). These transformations preserve the later reception. The scalar normalization determines the quoted finite correction. A working material clock would need a specified dynamical system and a readout law.

#pagebreak()
= What the finite proof checks <formal>

Use four independent reals $w,p,q,s_L$ for frequency #text("ω"), transverse wave number #text("p"), axial wave number $q_z$ and parallel relative permittivity #text("α"). The Lean declaration uses the actual binder names #raw("w p q s"). Its fourth binder denotes permittivity. The rolling scalar velocity denoted by #text("s") in @history and the inverse transverse speed #text("r") in @receiver are distinct quantities. The formal result has no nonzero or positivity hypotheses. The definitions translate into ordinary algebra as
$ P(x,z,m,n)=m(x n-z^2), $
$ D(w,p,q,s_L)=P(w^2-q^2,p q,w^2-p^2-q^2,s_L w^2-p^2). $
For every ordered quadruple in $rr^4$ the theorem gives
$ D=w^2(w^2-p^2-q^2)[s_(L) (w^2-q^2)-p^2]. $
Indeed, with #text("W = w²"), #text("P₀ = p²"), #text("Z = q²"), expansion gives $(W-Z)(s_L W-P_0)-P_0 Z=W[s_(L) (W-Z)-P_0]$. Multiplication by the middle diagonal entry yields the identity. All signs and zero inputs are allowed. The physical interpretation needs #text("k ≠ 0"), positive #text("α"), both curls and divergences and the source lift. The double static factor disappears under those constraints, and at axial or Maxwell coincidence the two propagating factors coincide. The independent model reviewer checked both the field correspondence and its nonvacuity using, among other cases, the oblique solution in @cones.

The selected proof uses ordinary real ring operations. Its elaborated statement matched the one frozen before proof development. A fresh pinned Lean kernel checked it. The dependency export contained 5,124 reachable declarations, comprising the proved theorem, two local definitions and 5,121 imported declarations that matched the reference inventories. The axiom inventory was propositional extensionality, classical choice and quotient soundness. The two validation interfaces inspect the same formal record and runtime. The affine variational equations, constraint propagation, geometric-optics transport and the finite receiver comparison have separate analytical and computational support.

A first proof replayed but its exported theorem row exceeded the permitted structural size. A second, smaller proof introduced two multiplicative instance aliases outside the frozen inventory. The third kept the existing ring projections and passed both checks. Independently, the source-model reviewer approved the mathematical interpretation and the existence of a physical instance in two separate judgments. The previously overbroad target-approval evidence was corrected before proof production. The proof source and the account of those decisions accompany the paper.

The qualified import is #raw("AEtherFlow.GRBenchmark.MagneticWaveSymbol"). The public checkout and portable folder contain the same declaration bytes in the module #raw("AEtherFlow.GRBenchmark.AffineMagneticOptics"). Both expose the unchanged namespace #raw("AEtherFlow.GRBenchmark.MagneticWaveSymbol") and theorem #raw("electricSymbol_factorization"). The portable check compiles the public import in a fresh tree, invokes the kernel rechecker and reads its axiom list. Full historical verification also requires the corresponding project archive and its pinned runtime.

#pagebreak()
= What the history determines <interpretation>

The two actions reproduce one entire evolving spacetime, including the magnetic flux, scalar levels and comoving observers. On that history the added density and its first variation vanish, while its positive electric Hessian changes the response parallel to the magnetic field. The affine constraint calculation preserves that mode. Once its group velocity is integrated, the extra response has a coordinate-independent consequence. Two polarized fronts sent from a single event reach one worldline at different scalar-labeled events. Selecting the Maxwell law yields simultaneous reception on the same setup. Thus the admitted background and the original ordering do not uniquely determine this optical law in the two-theory family.

The Ricci rank change provides a marker. The regular constitutive response exists on either side of it. The calculation does not assign an optical cause to the vanishing Ricci eigenvalue. An observation compatible with one member of this family would still leave the origin of its gravitational generator, the choice of possible matter laws and the proposed ontology underdetermined. Global nonlinear evolution, calibrated material clocks and detectors, and the reverse implication from general relativity to intrinsic ordered change remain open.

*Contributions and reproducibility.* The human research mandate asked what ordered change could explain about gravity, light and clocks and authorized independently tested additional laws. The AI project director selected the generator, deformation, initial history and trial transverse speeds. Two independent AI solvers worked from those common inputs. Each candidate received a separate initial scientific assessment. The director had independently sealed ray and stress calculations before the candidate returns. The precise volume-time enclosures in @checks came afterward. The senior supplied the synthesis, the ordinary-distance check and the reciprocal transport calculation. A separate model reviewer and a formal proof producer checked the finite statement within the scopes in @formal. The article author prepared the present mathematical exposition, executable package and native edition. These are internal computational and scientific contributions. The study reports an ideal local comparison under explicitly shared laws and assumptions.

The complete one-part reading is this article, in printed section order. The accompanying #raw("README.md") gives the reading order and reproduction commands for #raw("verify.py") and #raw("verify_lean.py"). The claim-to-source index and archived signed decisions identify the ordinary derivations, machine proof and numerical checks separately. Their archived technical paths are relative to the full research checkout. The paper and the bundled arithmetic can be read or run independently of that archive.

#bibliography("references.bib", style: "apa", title: [References])
