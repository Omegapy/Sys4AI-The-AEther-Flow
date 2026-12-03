#set document(title: "Two affine laws for a gravitating clock and a returning light pulse")
#set page(paper: "us-letter", margin: (x: .77in, top: .74in, bottom: .73in), footer: context [#set text(8.2pt, fill: luma(80)); Æther-Flow · Magnetic clock comparison #h(1fr) #counter(page).display()])
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(leading: .56em, justify: false)
#set heading(numbering: "1.")
#show heading.where(level: 1): set text(size: 17pt, fill: rgb("#183849"))
#show heading.where(level: 2): set text(size: 12.5pt)
#let tr=math.op("tr")
#let diag=math.op("diag")
#let Ric=math.op("Ric")
#let dd=math.upright("d")
#let weak=rgb("#eaf1f3")
#let display(body) = block(width: 100%, inset: (y: 2pt), align(center, text(size: 13pt,math.display(body))))
#text(size: 9.3pt, fill: luma(65))[Æther-Flow research collaboration · Study 7 · 2 December 2026]
#v(5pt)
#text(size: 25pt, weight: "bold", fill: rgb("#183849"))[Two affine laws for a gravitating clock and a returning light pulse]
#v(3pt)
An emitter reads a material oscillator and a massless scalar when a polarized light pulse leaves and when it returns. Can two actions with the same weak-field normalization predict different readings when the material, magnetic field and clock all gravitate? For one action, each electromagnetic increment adds Maxwell energy at fixed gravitational momentum. For the other, the finite electromagnetic density is added directly to the affine action. We calculate both the clock rate and the light speed on the resulting homogeneous solutions.

At matched initial magnetic biases $1/16$ and $1/4$, doubling the field gives a limiting phase-to-scalar double ratio of one under incremental coupling and $1.009557227941$–$1.009557227942$ under direct coupling. Finite error enclosures on the homogeneous solutions still separate the two predictions. The direct material has a nonreal compressive speed, which restricts the finite experiment to its smooth homogeneous background and weak axial probe. In a separate coarser experiment both laws can give exactly $251/250$ for the double ratio. Either single-channel field ratio still separates them. These statements use constructed readings or bounds on physical histories. Overlap of Cartesian enclosures alone leaves attainability open.

= The physical question <question>
The proposed Æther-Flow substrate supplies a smooth four-dimensional manifold and an intrinsic order whose mathematical type is unresolved. Its foundations distinguish that order, a clock reading, and a measured proper duration. We choose to identify source and effective events point by point. We add an orientation, a torsion-free affine connection, a timelike material current with a chosen future, a local oscillator, a scalar reference, electromagnetism and instruments. Treating the current direction as the substrate's future is a further interpretation. The GR benchmark used for comparison separately supplies a Lorentz metric, its Levi-Civita connection, Einstein gravity and specified matter. The project's ontology software records these distinctions.

The argument first determines which metric and material equations each action supplies. It then follows a real axial signal on evolving solutions and asks which information survives measurement. Later sections give a pointwise inverse-curvature result, the role of distant clock settings, and the precise arithmetic statement checked by Lean. All predictions concern the declared models.

#pagebreak()
= Two actions with the same zero-field limit <laws>

In length-valued coordinates set $c=ℏ=1$, use signature $(-,+,+,+)$ and zero cosmological constant. Let $Gamma$ be the independent connection, $phi$ the real scalar, $J$ a nonzero vector density of weight one, $theta$ a current potential, $(q,p)$ the canonical oscillator, and $F=dd A$ a gauge two-form. Put
$ K_(a b)=frac(Ric_((a b)) lr((Gamma)),kappa)-phi_a phi_b, quad phi_a=partial_a phi, quad
mu=m+(p^2+omega^2 q^2)/2. $
Here $kappa,m,omega>0$ and $K$ is positive definite. Define $W=K(J,J)$, $D=sqrt(det K)$, $s=mu^2 W/(4D)$ and $L_0=-s$. The bulk action is
$ cal(S)_j=integral [L_j+ J^a lr((partial_a theta+p partial_a q))] dd^4 x, quad j in {I,D}. $
The equal zero-field density fixes a constitutive law. In the affine fluid family, a density linear in the mass-current invariant gives dust (#cite(<kw>, form: "prose"), §3, Eqs. 26–29 and 33). The oscillator energy contributes to gravitating mass. In these coordinates $[kappa]=L^2$, $[mu]=[omega]=L^(-1)$, $[J]=L^(-3)$, $[dd phi]=[F]=L^(-2)$ and $[K]=L^(-4)$. The positive coupling $lambda$ is dimensionless in this normalization.

Define $P=partial_K L$, $pi=2P$, $V=sqrt(-det pi)$ and $g=V pi^(-1)$ on the Lorentzian branch. A colon sums both index orders, so the two entries of an independent symmetric off-diagonal variation both contribute. Differentiating $W$ and $D$ gives
$ pi_0=s(K^(-1)-2 J J^T/W), quad g_0=(s/D)(K-2(K J)(K J)^T/W). $
In a positive $K$-orthonormal frame the bracket in $pi_0$ reverses the current eigenline. Thus $V=s^2/D>0$. For a timelike current set $N=sqrt(-g(J,J))$, $u=J/N$, $n=N/V$, $rho=mu n$, and $ell=g(u,dot)$. Substitution gives the dust inverse $Y=rho(g/2+ell ell^T)$ and $P:Y-L_0=rho V$ there. These formulae require positive density and a nondegenerate momentum.

The Maxwell generator at a given momentum is
$ Q(P,F)=-frac(pi^(a c) pi^(b d) F_(a b) F_(c d),4V). $
The direct law is $L_D=L_0+lambda Q(P_0 lr((K)),F)$. The incremental law solves $partial_lambda L_I=Q(partial_K L_I,F)$ at fixed $K,J,mu,F$, with $L_I lr((0))=L_0$. Restricting each increment to total momentum and $F$, demanding parity-even local Lorentz covariance and quadratic dependence, and fixing the weak electric normalization select this contraction. The bare source supplies none of those optical restrictions.

#pagebreak()
= Variation before imposing spatial symmetry <variation>

The identity $frac(delta V,V)=frac(tr(pi^(-1)delta pi),2)$ gives $delta_P Q=-T^M:delta P$, where $T^M_(a b)=F_(a c)F_b^c-g_(a b)F_(c d)F^(c d)/4$. Hence $P_D=P_0-lambda (D_K P_0)^*T^M lr((g_0,F))$, with the star denoting the transpose under full contraction. For the incremental density first solve for $Y$ on a regular chart.
$ K=Y+lambda T^M lr((g_0 lr((Y)),F)), quad
L_I=L_0 lr((Y))+P_0 lr((Y)):(K-Y)+lambda Q(P_0 lr((Y)),F). $
The coefficient of $delta P_0$ vanishes. The remaining terms give $P=P_0 lr((Y))$ and the required derivative in $lambda$. The map $Y mapsto K$ has identity derivative at zero coupling. At regular points its Legendre transform $U=P:K-L$ gives the ordinary incremental mixed density
$ frac(V,2kappa) g^(a b) Ric_((a b))(Gamma)-frac(V,2)g^(a b)phi_a phi_b -mu N
-lambda V F_(a b) F^(a b)/4+J^a lr((partial_a theta+p partial_a q)). $
This recovers Einstein–Maxwell–scalar gravity with neutral oscillator dust *conditional on this constitutive choice*. Direct addition to the affine density changes the dual material term. #cite(<pop>, form: "prose") demonstrated a related distinction for electromagnetism and a cosmological term (§VII, Eq. 63 compared with Eq. 70).

For either law, compactly supported symmetric connection variation gives
$ nabla_c pi^(a b)=(delta_c^a nabla_d pi^(d b)+delta_c^b nabla_d pi^(a d))/2. $
The trace kills the divergence in four dimensions. Metric-density compatibility then fixes the Levi-Civita connection. Metric variation gives $G_(a b)=kappa(T^phi_(a b)+K_(a b)-g_(a b)frac(tr_g lr((K)),2))$. The full scalar contraction is
#display($T^phi_(a b)=phi_a phi_b-frac(1,2)g_(a b)lr((g^(c d)phi_c phi_d)).$)
Scalar, gauge and number variations give $partial_a lr((pi^(a b)phi_b))=0$, $dd F=0$, $partial_a L_(F_(a b))=0$ and $partial_a J^a=0$. The current sets $dd theta+p dd q=-L_J$. At fixed original $K$ the direct derivative includes $-lambda(D_J P_0)^* T^M$ and $L_F=lambda Q_F lr((P_0,F))$. The stationary incremental derivatives evaluate $L_(0,J)$ and $L_(0,mu)$ at $Y$, and $L_F=lambda Q_F lr((P,F))$.

The oscillator obeys $u(q)=r p$ and $u(p)=-r omega^2 q$, with $r=-L_mu/N$. Thus $I=(mu-m)/omega>0$ is conserved and an unwrapped phase obeys $u(alpha)=omega r$. The incremental law has $r=1$. The current-potential construction covers the stated single-stream sector. #cite(<brown>, form: "prose") derives number conservation and stress for relativistic fluid actions (§2, Eqs. 2.5–2.8) and includes additional dust label potentials (§6.3, Eq. 6.11).

#pagebreak()
= Two regular curvature laws and a fold <branches>

Use the orthonormal rest frame of $g$ and $F_(23)=B$. The dimensionless bias is $b=lambda B^2/rho$. The incremental comoving inverse gives $Y=rho bb(1)_4/2$ and $K=(rho/2)diag(1+b,1-b,1+b,1+b)$. Normalizing $Y=bb(1)_4$, $J^0=1$, $mu=2$, $F_(23)=1$ and $lambda=2b$ allows a test of all ten independent curvature directions.

For $U=delta Y$, $e_0=(1,0,0,0)^T$, $z=U e_0$ and $eta=diag(-1,1,1,1)$, differentiate the momentum reflection,
$ delta g_0=(U_(00)-tr U)eta+U-2(e_0 z^T+z e_0^T-U_(00)e_0e_0^T). $
Use $delta g_0^(-1)=-eta delta g_0 eta$ in the Maxwell stress. Applying $delta K=U+2b delta T^M$ to the ten symmetric basis elements gives
#display($det(D_Y K)=(1-2b)(1-b)^2(1+b)^7.$)
For example the $12$ shear is multiplied by $1-b$. The ranks are ten at $b=1/16,1/4$ and nine at $b=1/2$, where $(-1,3,-1,-1)$ gives a diagonal null direction. Let $w=Y_(11)$ be the longitudinal diagonal entry of the inverse input $Y$ in these fixed coordinates. The corresponding output $K_(11)$ is given by $w mapsto w(1-beta w)$ at fixed coordinate input, $beta=lambda F_(23)^2/2$ in the normalized frame. Its turning point is a fold. The lower root continues to zero coupling at fixed source. The other regular local chart of the metric dual need not share that limit. The positive covariant tensor $K$ alone cannot select a unique inverse.

For the direct model the complementary minor in the affine density gives
$ -L_D=frac(s_0 K_(00)+t_0 lr((K_(00)K_(11)-K_(01)^2)),sqrt(det K)), quad
s_0=frac(mu^2 (J^0)^2,4), quad t_0=lambda F_(23)^2/2. $
Set $t=t_0 K_(11)/s_0$. At $2P=eta$, the diagonal equations give $K_(00)=K_(22)=K_(33)$ and $K_(11)/K_(00)=(1-t)/(1+t)$. With $r=(1-t^2)^(-1/4)$ they imply
$ K=(rho r/2)diag(1+t,1-t,1+t,1+t), quad b^4=frac(t^4 (1+t),(1-t)^3). $
The defining right side increases strictly for $0<t<1$, with zero-field solution $t=0$. In the normalized ten-entry Hessian the $01$ shear contributes $-(1-t)$ and the five other shears $-(1+t)$. The diagonal block has determinant $-(1+t)^2 (2+2t-t^2)/16$, giving
#display($det cal(H)_D=-frac((1-t)(1+t)^7 (2+2t-t^2),16).$)
It stays nonzero throughout the stated range. The two independent calculations used $t$ and $x$ related by $x^2=(1+t)/(1-t)$.

#pagebreak()
= A movable current and the axial light speed <modes>

At fixed number and magnetic flux the rest energy and principal pressures are $e=w+M$ and $(p_1,p_2,p_3)=(-M,M,M)$. Incrementally $w=rho$, $M=lambda B^2/2$. Directly $w=rho r$, $M=w t/2$. Varying $rho$ at fixed $B$ gives $e_rho=r$. Varying the scale along or across the flux gives $p_1=rho e_rho-e$ and $p_2=p_1+B e_B$. Thus magnetic strength affects the clock and the gravitational source.

The two metric duals have the Einstein tensor and canonical scalar kinetic terms, so gravitational waves in harmonic coordinates and the scalar have the gravitational null principal cone. Incremental Maxwell theory sends both transverse polarizations along it. To determine the actual direct speed, consider an axial wave covector in the $01$ plane, with electric probe $delta F_(02)$ and magnetic probe $delta F_(12)$. At fixed gravitational momentum let $f=frac(delta F_(02),B)$, $j=frac(delta J^3,J^0)$ and $k=frac(delta K_(03),K_(00))$. Reflection symmetries decouple density and scalar perturbations. The quadratic electric density in units $w/2$ is
$ -(1+t)k^2/2-2k j+(2t-1)j^2-2t k f-4t j f+t f^2. $
This expansion retains both the current variation in $W$ and the inverse-metric contribution in $Q$. Stationarity in the curvature shear adds $2(j+t f)^2/(1+t)$. The remaining $j^2$ coefficient is $(1+t+2t^2)/(1+t)>0$. The axial disturbance has zero transverse gradient of the current potential, so its transverse equation also requires stationarity in $j$. The electric coefficient becomes $t(1+t)(1+2t)/(1+t+2t^2)$. Rotating the proper magnetic vector and using $B e_B=w t$ gives a magnetic coefficient $-t$ in the same units. The transverse Maxwell equations take the ratio of magnetic stiffness to electric response.
#display($v_D^2=frac(1+t+2t^2,(1+t)(1+2t)).$)
The second polarization follows by a rotation around the magnetic axis. The two Gauss constraints remove longitudinal gauge modes at nonzero wavenumber. Direct axial light propagates in both directions and $v_D$ tends to one at zero bias.

With the material current clamped, the squared speed at fixed gravitational momentum would be $(1+t)/(1+3t)$. Freezing the original affine curvature and the current gives the reflected-metric coefficient $x^2$. For $x=5/4$ the moving and clamped values are $1106/1475$ and $25/34$. A finite-difference Hessian of the original action independently recovers the moving-current result. The returning pulse in the experiment uses that response.

#pagebreak()
= A material instability and homogeneous solutions <background>

Take a compression parallel to $B$ at fixed oscillator action. The magnetic flux and its transverse excitation can have only the $23$ component on this subspace. Their two divergence constraints and evolution remain satisfied. Number continuity and the curl of the current-potential equation give
$ partial_0 delta n+n partial_1 delta u=0, quad
partial_0 delta u+(mu e_(rho rho)/e_rho)partial_1 delta n=0. $
Differentiation of the direct branch at fixed $B$ yields $c_m^2=rho e_(rho rho)/e_rho=-t^2/(2+2t-t^2)<0$ at every nonzero regular bias. Stress is algebraic in the harmonic first-order Einstein system. Metric first derivatives are reduction variables and the scalar has a separate wave block. Thus zero gravitational and scalar principal amplitudes leave this density–velocity block admissible. A Fourier mode grows as $exp(abs(k_1)sqrt(-c_m^2)tau)$. The frozen system fails the real-characteristic condition needed for a uniform energy estimate (#cite(<kreiss>, form: "prose"), §2.1, Eqs. 2–4 and Theorem 1). A generic stable inhomogeneous direct experiment remains unresolved. Incremental dust has $c_m^2=0$ with a repeated transport root and nonzero nilpotent Eulerian block. The comparison uses a smooth single stream before crossing.

There are nevertheless smooth, exactly homogeneous magnetized solutions. In Bianchi I choose proper time $tau$, longitudinal scale $a$, transverse scale $c_t$, and initially unit scales. Their volume is $V_s=a c_t^2$ and $H_1=dot(a)/a$, $H_2=H_3=dot(c)_t/c_t$, $Theta=H_1+2H_2$. In comoving coordinates $F=B_0 dd y∧dd z$. Conservation gives
$ B=B_0/c_t^2, quad rho=rho_0/V_s, quad sigma=dot(phi)=sigma_0/V_s, quad dot(I)=0, quad dot(alpha)=omega r. $
Set $epsilon=e+sigma^2/2$, $P_i=p_i+sigma^2/2$ and $C=2H_1H_2+H_2^2-kappa epsilon$. The spatial Einstein equations and energy law read
$ dot(H)_i=-Theta H_i+kappa[P_i+(epsilon-sum_j P_j)/2], quad
dot(epsilon)=-sum_i H_i lr((epsilon+P_i)). $
Differentiation gives $dot(C)=-2Theta C$. Isotropic initial $H_i=sqrt(kappa epsilon_0/3)$ therefore propagates the energy constraint. Spatial homogeneity with zero flux of energy through the comoving frame gives the momentum constraints. The trace-reversed curvature of each history reproduces its stationary $K$; the time component of the current equation supplies the potential. Smooth ordinary differential evolution provides local gravitating histories at each of $B,2B$ for each law on the admitted branch. In his dissertation abstract #cite(<jacobs>, form: "prose") describes the associated homogeneous Einstein–Maxwell geometry with uniform comoving field, zero cosmological constant and barotropic matter. Here the two material laws produce their own gravitational evolution.

#pagebreak()
= What changes when the full curvature is given? <rigidity>

A different preparation fixes coordinate matter data at an event. Set $kappa=lambda=1$, $mu=2$, $J^0=1$, $F_(23)^2=2/3$. In the common chart $(x^0,x^1,x^2,x^3)$ choose the positive scalar covector $dd phi=dd x^0$, with components $(1,0,0,0)$. Here $x^0$ is the time coordinate of the chart. The difference $Ric/kappa-K=diag(1,0,0,0)$ verifies its outer product and leaves its sign to the chosen preparation. The two dust preimages $Y=bb(1)_4$ and $Y=diag(4/5,2,4/5,4/5)$ give the same incremental $K=diag(4/3,2/3,4/3,4/3)$. Their metrics are
#display($ g_1=diag(-1,1,1,1), quad g_2=diag lr(( -frac(5,8), frac(25,16), frac(5,8), frac(5,8) )). $)
Isotropic constrained initial expansions complete the two algebraic roots to distinct local histories. Initially $H_i^2=17/18$ and $316/225$. The respective proper densities are 2 and $64/25$ and their proper field squares are $2/3$ and $128/75$. They lie on different regular inverse sheets. The covariant Ricci tensors agree at this event, $Ric=kappa(K+dd phi⊗dd phi)=diag(7/3,2/3,4/3,4/3)$. Raising an index and tracing use each history's metric. The resulting Ricci scalars are 1 and $24/25$. The mixed tidal component $R^1_(2 1 2)$ is $17/18$ and $79/90$, respectively. Covariant Ricci at one event gives less data than the full $(1,3)$ curvature of the connection. The equality concerns this one event on two separately constructed histories.

Suppose an actual four-dimensional Lorentz metric $g$ lowers the first index of the given $(1,3)$ curvature tensor to a tensor with Riemann symmetries, and that covariant Ricci is positive definite. To recover its conformal line, solve $h R_(c d)+R_(c d)^T h=0$ for every symmetric form $h$. Define $S=g^(-1)h$, including singular $h$. Then $S$ is $g$-self-adjoint and commutes with every curvature endomorphism. Moving $S$ across the last pair in the four-tensor and interchanging pairs gives $R(S X,Y)=R(X,S Y)$. Define $A(Z)=R(Z,X)Y$. The expressions for $Ric(S X,Y)$ and $Ric(X,S Y)$ are the traces of $A S$ and $S A$. They agree. The positive Ricci inner product therefore makes $S$ diagonalizable over the reals. Distinct eigenspaces are $g$-orthogonal and nondegenerate. Their mixed curvature vanishes by the displayed identity.

A one-dimensional summand has zero Ricci on its line. With no lines, the only nontrivial split in four dimensions is two plus two. The Lorentz two-plane would have Ricci proportional to its own metric, by the one-dimensionality of algebraic curvature in two dimensions. Its Ricci cannot be positive definite. Therefore $S$ is scalar and every compatible symmetric form lies on one line. For two metrics parallel under the same connection on a connected domain, a constant proportionality at one point propagates by parallel transport.

#cite(<hall>, form: "prose") already classified the possible compatible forms. Their equations (9)–(10) describe all compatible symmetric forms. Equation (5) gives a Lorentz two-plane factor for class B. In C and D a common curvature-null direction annihilates Ricci. Class O has zero curvature. Thus strict Ricci positivity selects class A, where equation (10a) gives the conformal line. The commutant proof above is an alternative supplied by the project Director. A fresh sparse four-dimensional example has positive Ricci $(1,1,3,1)$ and curvature-operator rank three, yet only one compatible form up to scale. A flat line with semidefinite Ricci admits two. A five-dimensional product with positive Ricci $(2,1,1,1,1)$ also admits two. These exact tests distinguish the roles of dimension, strict positivity and curvature rank.

#pagebreak()
= Recovering the absolute metric scale <scale>

In the augmented model $Ric=kappa(K+dd phi ⊗ dd phi)>0$ on its selected solutions. Choose the sign of a line representative $h$ so $J$ is timelike with positive orthogonal space. If $g=c h$, the current density gives $rho_h=mu sqrt(-h(J,J))/sqrt(-det h)$. The covariant dust term scales as $c^(-1/2)$, and the trace-free covariant Maxwell stress as $c^(-1)$. Taking the $h$-trace of the incremental source therefore gives $tau_h=tr(h^(-1)K)=rho_h/sqrt(c)>0$, hence
$ g=frac(mu^2[-h(J,J)],(-det h) tau_h^2) h. $
This coefficient compensates for any positive rescaling of $h$. Under a coordinate basis change $M$, $J$ transforms as $abs(det M)M^(-1)J$. In a new determinant-six frame, a representative seven times the physical metric gives scale $1/7$. Using the ordinary-vector rule gives $1/252$. This normalization uses $K$ (or Ricci, $kappa$ and $dd phi$), the incremental material trace, the weight-one current and $mu$. The curvature classification supplies the line. The matter trace fixes its normalization.

To see the scaling explicitly, under $g=c h$ we have $V_g=c^2 V_h$, $N_g=sqrt(c)N_h$, $rho_g=c^(-3/2)rho_h$ and $ell_g=sqrt(c)ell_h$. Thus $rho_g lr((g/2+ell_g ell_g^T))$ equals $c^(-1/2)$ times the same dust term constructed with $h$. The magnetic stress, with fixed covariant $F$, scales as $c^(-1)$ and is trace-free. The $h$-trace of $h/2+ell_h ell_h^T$ is $2-1=1$ in four dimensions. Positivity of $rho_h$ and $tau_h$ fixes the positive scale.

This yields an operational inverse test on the positive incremental sector. Solve the linear skew-compatibility equations for the full curvature, check a single Lorentzian line with the observed current timelike, then compute $tau_h$ and the displayed scale. Substitute the result in $K=Y+lambda T^M$ with the actual $F$. If the observed field is erased at fixed curvature the trace still selects a scale, but the trace-free residual fails. A proposed spacetime field must also be smooth, have the stated metric connection and solve the full matter and gravitational equations. Positive $K$ without the full connection admits the fold witnesses just given. Semidefinite Ricci, a vanishing or nontimelike current, missing scalar subtraction or failure of the residual each invalidates the corresponding inverse step.

A coordinate change with non-unit determinant tests the distinction between a number-current density and an ordinary vector. With $h'=M^T h M$ and $J'=abs(det M) M^(-1)J$, the squared density in $h'(J',J')$ and determinant acquire the same factor. With $abs(det M)=6$ the incorrect vector rule misses a factor of 36 in the calibration. The curvature calculation accompanying this paper gives the source residual and basis changes for the two explicit geometries.

#pagebreak()
= A finite round trip at two magnetic strengths <observations>

A comoving emitter at $chi=0$ launches a weak polarized axial pulse. An immediate comoving mirror at initial proper distance $L$ reflects it without changing the axial polarization. Both the unwrapped oscillator phase and the increasing scalar are sampled *on the emitter*, at the emission and return events of that very pulse. Let
#display($ integral_0^T frac(v(tau),a(tau))dd tau=2L, quad S(B,L)=frac(Delta alpha,Delta phi), quad R(L)=frac(S(2B,L),S(B,L)). $)
The equality defines the ideal path. Since $dot(phi)=sigma_0/V_s>0$, $S$ is a positive scalar-weighted mean of $omega r V_s/sigma_0$. The exact short-return limit for the matched preparations is $R(0^+)=r(4b)/r(b)$. The common density, initial phase and action, bare frequency, scalar rate, and initial proper length define what is held fixed. The operating rates are predictions. The geometry preparation realizes $n_0=1$, $m=1$, $I=1/8$, $alpha_0=pi/6$ with $q=sqrt(2I/omega)sin alpha$, $p=sqrt(2I omega)cos alpha$. Both investigators use $kappa=lambda=1$ and isotropic initial expansion on each solution's own constraint.

The table gives outward enclosures for time-paired physical double ratios, including the specified instrument errors. Enclosure endpoints need not be attainable. They differ from dividing four independent interval endpoints drawn across different histories.

#table(columns:(1.06fr,1.0fr,1.44fr,1.44fr),inset:4pt,stroke:.35pt+luma(160),fill:(x,y)=>if y==0{weak},
 [*Preparation*],[*Initial distance*],[*Incremental finite $R$*],[*Direct finite $R$*],
 [Preparation A],[$10^(-5)$],[0.99909728–1.00090354],[1.00863527–1.01047531],
 [Preparation B],[$2^(-13)$],[0.99924485–1.00075572],[1.00878620–1.01032491],
 [C (see @raw)],[0.000020],[0.99938023–1.00062015],[1.00722974–1.00848899],
)

Preparations A and B used $b=1/16,1/4$ and initially isotropic constrained expansion. A used $(rho_0,sigma_0,omega)=(2,1,8)$, $B^2=1/8,1/2$, distance error $10^(-8)$, projected path error $10^(-9)$, and phase/scalar increment errors $10^(-10),2 times 10^(-11)$. Its measured low-field $S>7.99998$ and true $Delta phi>1.996 times 10^(-5)$. B used $(1,1/2,8192)$, $B=1/4,1/2$, distance error $2^(-27)$, ray-speed error $2^(-12)$, and increment errors $2^(-20),2^(-32)$. Its measured $Delta phi>0.00012194$ and $Delta alpha>1.99938$. Each used positive action and matched phase, bare frequency, proper density and scalar rate across its preparations. Their ideal direct ratio lies between 1.009557227941 and 1.009557227942. At their coarser settings the outer intervals overlap. A common physical reading requires an attainability argument.

In A, before proper time $10^(-4)$ the trial bounds $0<=H_i<=2$ and $1<=a,c_t<=1.0003$ put the ODE derivatives strictly inside the proposed growth bounds. The scale increase is at most $2(1.0003)10^(-4)$ and positive expansion prevents a downward exit. Dividing the two-leg path bounds by the strictly positive bounds on $v/a$ places every return inside that time. B's independent box lasts to $1/3000$. In A the stated path uncertainty is total projected length and both readout allowances apply to an increment. B's ray-speed uncertainty is pointwise. The allowances in C apply separately to each endpoint. The original generator programs and exact bounds accompany the paper.

#pagebreak()
= Finite distance and initial shear <controls>

Let $b=lambda B^2/rho_0$ be the initial magnetic energy scale in units of the initial material density of the lower-field run. Doubling the actual field changes its bias to $4b$. Let $L$ be the common initial proper emitter–mirror distance and $H_0=sqrt(kappa(rho_0+sigma_0^2/2)/3)$ the common expanding, zero-field, initially isotropic constraint value. The two finite dimensionless readings $R_D lr((L))$ and $R_I lr((L))$ compare phase-to-scalar increments under the direct and incremental laws. At weak bias and short distance both the gravitational volume and the signal travel time enter their difference.

In either initially isotropic preparation $dot(V)_s=3H_j$ and $dot(b)=-H_j b$ at emission. Integrating $r_j$ and $1/V_s$ in the same proper time interval gives $sigma_0 S_j/omega=r_j+(dot(r)_j+3H_j r_j)T/2+O(T^2)$. The optical return gives $T=2L/v_j+O(L^2)$. If $D_j=(H_j/v_j)(3-b r'_j/r_j)$, the finite ratio starts as $[frac(r_j lr((4b)),r_j lr((b)))] [1+(D_j lr((4b))-D_j lr((b)))L+O(L^2)]$. At zero bias the two initial energy derivatives agree. The direct branch has $r_D=1+b^2/4+O(b^3)$ and $v_D=1-b+O(b^2)$, giving $D'_D lr((0))-D'_I lr((0))=3H_0$. Therefore, with $xi=H_0 L$,
#display($R_D lr((L))-R_I lr((L))=frac(15,4)b^2+9b xi+O(b^3+b^2 xi+b xi^2).$)
The first term survives when the initial separation tends to zero. The mixed term is the longer direct optical flight sampling the expanding volume against the scalar clock. Smooth homogeneous evolution and the nonzero emission ray speed extend the rate ratio to zero distance. At $b=0$ both field preparations coincide at each sufficiently small $L$, excluding a pure distance term. At $xi/b=1/4$ and 1 the leading gap divided by $b^2$ tends to 6 and 12.75. Integrations with $b=1/2048$ yield 5.96998 and 12.66804. These are numerical convergence checks on the asymptotic coefficient.

Even with proper clocks and Maxwell light, the finite ratio responds to initial shear. For the matched-expansion control $rho_0=193/80$, $B=1/5,2/5$, $sigma_0=omega=1$ and $L=1/160$. Write $H_1=H+2s$, $H_2=H-s$. At $H=1$, constrained initial shears $3/20,1/20$ give the coefficient $-14/25$ of $L^2$ and $R$ in $[0.99997770093,0.99997904267]$. Zero initial shear in both runs requires different $H$ and gives $[1.00018606158,1.00018740214]$. Their ideal limit is one. A separate bias sweep uses $1/36$ and $1/25$ as initial lower biases and finds finite separation for both solver protocols. At $1/64$ their enclosures overlap. A separate replay matches the two parametrizations at $1/32,7/50,9/40$. These checks share the original generators.

#pagebreak()
= Spacelike phase order <order>

A material clock has both a rate and an initial phase. Choose a single-stream patch with spatially constant conserved action $I>0$. A continuous local lift of the periodic oscillator gives $p dd q=I dd alpha+dd(p q/2)$. Thus the one-form paired with the current can be written $dd overline(theta)+I dd alpha$, with $overline(theta)=theta+p q/2$. For any smooth comoving $f$ with $u(f)=0$, set
#display($alpha_f=alpha+f, quad overline(theta)_f=overline(theta)-I f.$)
The added one-form terms cancel and the proper-time phase rate stays $omega r$. The fixed action preserves $mu$, stress, gauge field, metric and scalar. Central echoes and their phase readings agree between preparations when $f=0$ on the emitter. If $I$ varies, the transformed one-form acquires $-f dd I$.

For example use preparation C, $omega=1$, $f(chi)=chi/4$ and the smooth lifted phase on its bounded patch. With $a>=1$ and $1<=dot(alpha)<1.02$, the squared norm of the shifted phase gradient is at most $-15/16$. Mark the mirror on the emission scalar slice and the emitter $1/400000$ units of time later. In the metric $-(dd tau)^2+a^2 (dd chi)^2+c_t^2 lr(((dd y)^2+(dd z)^2))$, every future-directed causal curve satisfies $a^2 (frac(dd chi,dd tau))^2+c_t^2[(frac(dd y,dd tau))^2+(frac(dd z,dd tau))^2]<=1$. The transverse terms are nonnegative, so $abs(frac(dd chi,dd tau))<=1/a<=1$, including for nonaxial curves. Its axial displacement during $1/400000$ is at most $0.0000025$. The smallest allowed separation is $1/50000-10^(-9)=0.000019999$. This excludes any metric-causal connection between the marked events. The weak constitutive pulse separately determines the observed round trip. The emitter-minus-mirror lifted phase difference is at least $1/400000$ in the uniform preparation and at most $-9799/4000000000$ after the tilt. Both increasing time functions can therefore rank these same spacelike events in opposite orders. A positive global relabelling cannot reverse a strict phase comparison.

The material preparations are distinguishable by a remote oscillator with a declared phase origin. If individual phase origins are treated as conventional, an ordering inferred from them also depends on the convention. Beyond a cycle a periodic display requires a lift or a cycle count. A rule connecting intrinsic order to an observable clock phase or to a distinguished synchronization would add physical information. The present experiment compares what can be inferred from the specified central readings.

Conversely, a spacetime supplied with this nonzero current selects its material rest line. Vacuum GR generally supplies neither the current nor its oscillator phases. Even in the positive-curvature sector where matter calibrates the metric, recovering an absolute substrate time or all of GR from the starting ontology remains an independent question.

#pagebreak()
= One common ratio at coarse resolution <raw>

Preparation C takes $kappa=lambda=1$, unit initial scales, $n_0=1$, $mu=2$, $rho_0=2$, and $omega=sigma_0=1$. One common oscillator preparation has $m=3/2$, $q_0=0$, $p_0=1$. Isotropic initial expansion solves each model's own constraint. The emitter and instantaneous axial reflector are comoving. The initial fields are $1/3,2/3$, each within $10^(-6)$, and $L=1/50000$ is known within $10^(-9)$. An unwrapped, nonzero-action oscillator is read independently of the scalar on the emitter. Phase and scalar errors per endpoint are $10^(-10)$ for the finite comparison and $10^(-7)$ for the coarse comparison. At coarse resolution the measured scalar increment exceeds $0.0000397740$. The central double ratio can equal $R_(star)=251/250$ in either model. In the balanced construction let $a,b_1,c,d$ be the two high-field then two low-field positive increments, with true ratio $z=frac(a d,b_1 c)$. Put
$ u=frac(R_(star)-z,R_(star)+3z), quad v=frac(R_(star)-z,3R_(star)+z). $
Multiply the four increments respectively by $1+u,1-u,1-v,1+v$. The first pair contributes $frac(R_(star)+z,2z)$ and the second pair contributes $frac(2R_(star),R_(star)+z)$ to the multiplicative change in $z$. Both absolute relative shifts are at most $1/800$ on the supplied ranges. The zero-error ratios lie within the fine enclosures for C. Every true increment is below $1.02 times 0.000060015001$. Multiplying by $1/800$ costs less than $10^(-7)$, so the shifts can be assigned entirely to the returns while the emissions remain exact. This constructs a physical measurement in each law at the same target.

*Independent test of the raw record.* Any physical ambiguity of all four increments would require a common high-field scalar increment. For this preparation, the established box has $1<=a,c_t<=U=5001/5000$ and $dot(phi)=1/(a c_t^2)$. At the high field, $b$ is bounded below by $(2/3-10^(-6))^2/(2U^2)$ and above by $(2/3+10^(-6))^2 U/2$. Monotonicity of the direct branch gives $1/6<t<1/4$. The direct squared speed decreases on this interval and is less than $11/14<(9/10)^2$. Let $delta$ be the coarse endpoint error and $d_L$ the distance error. Bounding the flight time and scalar rate yields
$ Delta phi_"I, recorded" &<= 2(L+d_L)U+2delta=0.0000402100004, \ 
 Delta phi_"D, recorded" &>= frac(2(L-d_L),0.9 U^3)-2delta > 0.00004421556755. $
The threshold 0.000042 separates all allowed high-field scalar increments. The scalar records the longer flight. Compressing four readings to $R$ loses this information. This result uses preparation C and its stated bounds.

The quantity crossing 0.000042 is one calibrated scalar increment. Here the scalar has the same positive initial proper rate in both laws. A longer direct optical flight leaves more elapsed time for it to change. The separation in this channel depends on the declared scalar units and absolute error budget. It supplies an observational prediction of the coupled model. The numerical values are theoretical predictions.

#pagebreak()
= Four differences or eight endpoint readings <endpoints>

Keep the four preparations and distance tolerances of preparation C in @observations. Set the true initial material phase and scalar origins to zero in both field runs and both laws. Each of the eight endpoint errors can vary independently within $[-e,e]$ in its declared nondimensional reading unit. Phase is unwrapped. The oscillator, scalar preparation, ideal reflector and earlier homogeneous bounds apply. Distinguish four increments from the eight numbers recorded before the subtraction.

For one allowed pair of physical histories define $D$ as the largest absolute difference between corresponding true increments, in these calibrated numerical units. An error $e$ on each endpoint permits a signed shift of $2e$ in an increment. If the laws can give identical four observed increments then $D<=4e$. Conversely, use each component’s midpoint and split its required signed shift equally and oppositely between the emission and return readings. Each endpoint moves by at most $D/4$. Emission readings can then differ between the two fitted records. For *all eight* recorded values to coincide, the departures from each common true start must also coincide. Two return errors have at most $2e$ to bridge the difference. Common exact starts and midpoint returns attain it for $D<=2e$.

The follow-up calculation bounded all four true increments for each law and compared the differences pairwise. At these specific units and preparations, the smallest possible high-field phase difference exceeds the largest possible difference in any of the other three components. Thus the high-field phase controls $D$. Its conservative enclosure runs from $5.85802175$ to $5.88613078$, in millionths of the calibrated readout. The per-pair thresholds $D/4$ and $D/2$ are enclosed respectively by $[1.46450543,1.47153270]$ and $[2.92901087,2.94306539]$ in the same millionths. Endpoints of these enclosures need not occur in a physical pair.

#table(columns:(.75fr,1.5fr,1.8fr),inset:4pt,stroke:.35pt+luma(160),fill:(x,y)=>if y==0{weak},
 [*Error $e$*],[*Four increments*],[*Eight endpoints*],
 [0.1 millionth],[Distinguishable],[Distinguishable, although $R$ can agree],
 [2 millionths],[Midpoints can agree for each pair],[Distinguishable with common true starts],
 [3 millionths],[A common fixed record exists],[The same eight readings fit every admitted pair],
)
At three millionths one may set the four recorded starts to zero, the low-field phase and scalar returns to 41 millionths each, and the high-field phase and scalar returns to 42.921 and 42.75 millionths, respectively. For each component compare its fixed return with both endpoints of the true band in each model. The maximum absolute deviation lies at a band endpoint. Taking the larger of the two model maxima gives $1.002$, $1.02598921$, $2.96313078$, and $2.77598921$ calibrated millionths, in the same order as the four returns just listed. All four are less than three. Thus every admissible physical history fits this single fixed record by shifting only its four returns. The extrema of different enclosing bands need not occur together. The recorded double ratio is exactly $251/250$. An independent rational replay checked every extremum. Absolute differences between phase and scalar components are being compared in explicitly calibrated units. With unequal tolerances the corresponding shift inequalities apply component by component.

The first raw-record comparison used the high-field *scalar* to establish separation at 0.1 millionth. The per-pair equivalences use independent additive errors in four calibrated channels. Their numerical envelopes bound the effects of the allowed histories and instrument settings.

#pagebreak()
= A single channel can separate the two laws <channels>

Let $Q_phi=frac(Delta phi_2,Delta phi_1)$ and $Q_alpha=frac(Delta alpha_2,Delta alpha_1)$, with index 2 denoting the higher field. Then $R=Q_alpha/Q_phi$. We bound these two field ratios on exactly the preceding eight readings at $e=10^(-7)$ per endpoint. Enlarge each positive increment band by $2e$ and divide the high-field lower bound by the low-field upper bound for the lower ratio bound, reversing the endpoints for the upper bound. The low-field lower bounds stay positive. Outward enclosures are

#table(columns:(1fr,1.55fr,1.55fr),inset:5pt,stroke:.35pt+luma(160),fill:(x,y)=>if y==0{weak},
 [*Measured field ratio*],[*Incremental*],[*Direct*],
 [Phase alone],[0.98975378–1.01035230],[1.08260309–1.10328646],
 [Scalar alone],[0.98915718–1.01096168],[1.07347535–1.09538239],
)
A cutoff of 1.04 separates the laws in either channel although their quotient $R$ can agree. Both protocols compare matched initial proper scalar rates, clock preparations and calibrated distances. They use the same channel calibration across magnetic runs, with the specified endpoint error in those units. Subtraction removes an additive offset constant within a run. A common positive unit conversion in one channel multiplies both its increments *and* its absolute error bound. A different gain in each magnetic run generally survives in that channel’s field ratio. No assumption about equal phase and scalar physical units is needed for the two dimensionless field ratios.

Consider a changed reporting convention. Apply an unknown positive high-to-low gain factor to a single field ratio *after* the bounded measurements. For gain factors within 1% of one, multiplying the enclosures still puts all incremental values below 1.04 and all direct values above 1.04. If a fit admits separate nuisance gains within 6% of one, the factor $1.04/Q$ can take every originally enclosed value of either law to 1.04. This proves loss of discrimination in that one channel under the changed convention. It neither changes the original instrument nor claims one common nuisance gain for the two fits or simultaneous agreement in both channels.

The scalar-only ratio also has a simple optical interpretation. With $A$ the longitudinal scale and $C$ the transverse scale, $frac(abs(dd chi),dd tau)=frac(v,A)$ on either ray leg and $frac(dd phi,dd tau)=frac(sigma_0,A C^2)$. The axial scale cancels. Integrating $sigma_0/(v C^2)$ over the two legs gives $Delta phi$. Bounding $C$ and $v$ directly sharpens the earlier high-field scalar bounds at $e=10^(-7)$ to at most 0.000040202 incrementally and at least 0.00004487554 directly.

For matched exact $L$ and emission rates, $frac(Delta phi,2 sigma_0 L)$ tends to $1/v_0$. Hence the incremental short-return scalar field ratio tends to one. Directly $v_D lr((b))=1-b+O(b^2)$, so $Q_phi$ tends to $1+3b+O(b^2)$ at weak lower bias $b$, taking short distance first. The scalar-alone change begins at order $B^2$. The double ratio cancels that leading flight-time effect and its direct ideal change begins at order $B^4$. Realizing the ideal limit requires relative distance uncertainty and absolute scalar error divided by $sigma_0 L$ to tend to zero. The finite table uses its actual nonzero errors.

#pagebreak()
= A sharp statement for four reading bands <finiteproof>

For low-field phase and scalar increments $a,s$ and their high-field counterparts $b,t$, the comparison is $R=frac(b s,t a)$. Each belongs to a closed real interval whose lower endpoint is positive and whose upper endpoint is at least its lower. For $k>=0$, the checked theorem states that *every* point of that four-dimensional Cartesian product has $R>k$ if and only if
#display($k t_("hi") a_("hi") < b_("lo") s_("lo").$)
For necessity, substitute the included adverse corner and multiply by its positive denominator. For sufficiency, every numerator is at least this corner’s numerator, and every denominator at most its denominator. Nonnegative $k$ preserves the latter inequality when multiplying. Equality at the corner defeats strict universal excess. The theorem concerns a product of closed sets, including zero-width positive bands.

The exact declaration is identified in the reproducibility section. Its proof uses only ordered real arithmetic.

The scientific reviewer checked correspondence for the finite bands, strict corner condition and model scope. For preparation A’s direct-law data a cutoff of 1.007 fails on the Cartesian box even though its time-paired lower bound exceeds 1.0086. The separate admissibility reviewer constructed two pre-caustic incremental preparations with $rho_0=3/2$, $B=1/5,2/5$, $omega=2048$, $sigma_0=3/4$, and $L=1/6144$. At cut $199/200$, the fine box has minimum above 0.99716. Increasing just the high-phase error to $1/80$ admits a physical readout below the cut after an allowed $-1/100$ shift. These demonstrations supply nonempty physical examples. The illustrative source already assumes the incremental Einstein–matter benchmark. The theorem’s five hypotheses specify four positive bands and a nonnegative cutoff.

The Director also varied the reflector distance from 0.000010 to 0.000020 on the bounded incremental backgrounds at fields $1/3,2/3$, with endpoint error $10^(-10)$. Since both increments in a run share a return, all physical observed double ratios lie within 0.99936024–1.00064017. Yet every covering Cartesian product contains a tuple with ratio at most 0.25025011 by mixing a phase from one return time with a scalar from another. The threshold of 0.99 holds on the physical set and fails on the marginal product. Independent additive endpoint errors for a *fixed* actual history can realize the corners of its own error box. Confusing that box with a product across different histories would reverse the inference.

The four bands are ordered as low-field phase $a$, low-field scalar $s$, high-field phase $b$, high-field scalar $t$. Each bound describes a calibrated positive *increment*, including its stated readout errors. For preparation B a Cartesian box calculation gives $R_I$ within $[0.997526498,1.002479636]$ and $R_D$ within $[1.006867401,1.012250299]$. The cut $201/200$ separates both full boxes (use the reciprocal for the incremental upper cut). A's marginal boxes instead extend through that cut even though the time-paired finite bounds in @observations separate its physical predictions. For the independent witness, the exact interval construction in the calculation companion uses fine phase error $1/32768$ and scalar error $1/17179869184$. Outward to seven decimal places, its low and high phase intervals are enclosed by $[0.6665852,0.6670740]$ and both scalar intervals by $[0.0002437,0.0002443]$. The strict numerical cut reported above is computed from the exact rational endpoints, before decimal rounding.

The signed theorem proves only the arithmetic equivalence under four positive-band premises and a nonnegative cut. Field equations, stability, light, clocks, physical enclosure derivations and the source-to-readout correspondence have separate analytic and computational support. Use one of the two documented module imports per Lean environment. Each exports the same four declarations.

#pagebreak()
= What these models add to the six earlier studies <history>

The first study used a diagonal stretch preserving normalized flow, a clock covector and volume to exclude a nonsingular invariant conformal form at a fixed point. Rectification extended the bare-flow obstruction to every regular flow germ. An added spatial ruler and speed supported a Lorentz metric. Here a connection and explicit matter laws enter at the start.

The second study used vacuum boost symmetry to exclude a universal observer flow selected by a metric. Nondegenerate perfect-fluid stress could select a material rest line. Here the emitting worldline follows a current supplied to the action. The third obtained a regular Einstein–scalar branch from a specified affine scalar determinant and followed a scalar perturbation through a change in covariant Ricci rank. Here the momentum-calibration test uses positive shifted $K$ and oscillator matter.

The fourth study allowed two optical laws on one prepared expanding magnetic background and found different polarized arrivals. The fifth changed the material coupling at a common light arrival and obtained different display counts. Here we compute the stress, gravitational evolution, free-current polarization and material phase for each law at two different magnetic strengths. The sixth study used vacuum chronology and marked clock durations to constrain a specified spacetime map. Even a fixed observer's radar allowed different spacelike rankings. The present compensated phase preparation realizes that narrower central ambiguity with operating matter.

The incremental law conditionally supplies the Einstein–Maxwell–scalar–clock-dust sector. Direct coupling supplies a counterexample to obtaining its finite-field predictions from the two laws' common zero-field normalization. The comparison leaves open which constitutive law nature follows. The inverse-curvature uniqueness result concerns existing solutions in a specified sector. It grants neither arbitrary source existence nor dynamical uniqueness across these actions. Forward derivation of full GR from the bare substrate and the separately requested independent overall assessment of the original question remain open.

== Research attribution <provenance>
Two separate AI investigators received the same proposals for the coupling generators, fold, instability, axial radar and scalar reference. Their first calculations used different parameters, reflector distances and error enclosures. Both independently chose the same normalized biases $1/16,1/4$. One original scientific assessment passed. The other rejected the measurement paper's first PDF because its scalar contraction was ambiguous and denominators touched following exponents. A corrected edition separated the scalar stress, two-preimage metric and Hessian determinant. The assigned reviewer passed it. The immutable original editions and their assessments are identified in the source inventory. Independent numerical calculations and the finite kernel check have distinct scopes.

After both first assessments, the Director and manager released their separate curvature, distance, shear, synchronization and readout controls. The senior's first raw-versus-compressed comparison separated the high-field scalar. The Director then supplied the sharp pairwise raw thresholds and common eight readings, the manager derived the scalar-only optical-path check, and the senior tested a changed gain. This paper implements the scientific result accepted from that sequence. All internal judgments used one AI model family. No external peer assessment or controlled comparison of research systems follows from it.

#pagebreak()
= References and reproducibility <references>

The article is the complete scientific reading path. The reading guide identifies the finite experiments, their exact rational bounds, the provenance of the original actions and the admitted proof. The calculation scripts run on the supplied initial data and can be rerun with an altered preparation. The formal source checks the one strict four-band predicate in @finiteproof. Exact accepted source and proof locations for all fourteen results are supplied with the article.

The exact Lean 4 declaration is #raw("AEtherFlow.GRBenchmark.MagneticEchoRatio.robust_threshold_iff_corner"). Its two explicit imports provide real numbers and ordered-field operations. Its reached dependency comparison verified 6,589 imported declaration rows out of 6,593 reached rows, with byte-identical reached imports and the original frozen theorem type. The reported logical axioms are #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). The build, fresh kernel and theorem export refer to the same source. Both the formal-check validator and the research-records gate returned current. The fresh replay uses the qualified Lean kernel implementation. The independent domain reviews assess the physics.

#link("README.md")[Reading guide] #h(.7em) #link("claim-map.json")[Claim and proof locations] #h(.7em) #link("evidence/primary-sources.json")[Primary-source locations]

#bibliography("references.yml",style:"apa",title:[Primary literature])
