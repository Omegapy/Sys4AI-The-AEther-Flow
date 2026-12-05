#set document(title: "A curved vacuum at the edge of an affine dust model")
#set page(paper: "us-letter", margin: (x: .82in, top: .72in, bottom: .76in),
  footer: context [#set text(size: 8.4pt, fill: rgb("#37535d"))
    Affine dust and curved vacuum #h(1fr) #counter(page).display()])
#set text(font: "Libertinus Serif", size: 11.6pt, lang: "en")
#set par(leading: .51em, spacing: .65em, justify: false)
#set heading(numbering: "1.")
#show heading.where(level: 1): set text(size: 16.8pt, fill: rgb("#193d49"))
#show math.equation: set text(font: "New Computer Modern Math")
#let Ric = math.op("Ric")
#let diag = math.op("diag")
#let LC = math.op("LC")
#let dd = math.upright("d")

#text(size: 23pt, weight: "bold", fill: rgb("#193d49"))[A curved vacuum at the edge of an affine dust model]
#v(3pt)
#text(size: 10pt)[Scientific synthesis · 3 December 2026 · Single-part research edition]
#v(5pt)

An affine theory builds its spacetime metric from curvature and a material current. What happens to proper time and tidal curvature when the last carriers disappear? A family of exact solutions of the specified dust model approaches a curved Kasner vacuum. Its limiting connection and calibrated clock fields identify the metric. At those same endpoint data the original action has no continuous density on its full space of nearby configurations. Bounding its curvature momentum restores a limiting density of zero, while three admissible directions already exclude a common linear first variation. A revised action admits exact vacuum metrics by adding independent momentum and a clock-normalization law. It also admits a frozen oscillator outside the regular material limit.

= What the model supplies <source>

The Æther-Flow proposal supplies a smooth four-manifold and an intrinsic order of unspecified mathematical type. The incremental affine model adds orientation, pointwise identification of source and spacetime events, a torsion-free connection $Gamma$, a weight-one contravariant particle current $J$, its potential $theta$, an oscillator $(q,p)$, a scalar $phi$ and an electromagnetic potential $A$. It identifies order with the oriented line of a nonzero material current. Its separately adopted GR benchmark is a local, time-oriented, four-dimensional spacetime with zero cosmological constant. Vacuum requires vanishing matter stress and Ricci tensor. The selected curved benchmark has nonzero tidal curvature. The project's software ontology records these distinctions.

Use signature $(-,+,+,+)$ and $R^a_(b c d)=partial_c Gamma^a_(d b)-partial_d Gamma^a_(c b)+dots$, $R_(b d)=R^a_(b a d)$. In length coordinates, set $c=ℏ=1$ and fix positive $kappa,m,omega,lambda$. Define
$ K_(a b)=frac(Ric_((a b)) lr((Gamma)),kappa)-phi_a phi_b, quad
 phi_a=partial_a phi, quad F=dd A, $
$ chi=dd theta+p dd q, quad mu=m+(p^2+omega^2 q^2)/2. $
Here $[kappa]=L^2$, $[m]=[mu]=[omega]=L^(-1)$, $[p]=L^(-1/2)$, $[q]=L^(1/2)$, $[J]=L^(-3)$, $[K]=L^(-4)$, $[phi_a]=[F]=L^(-2)$ and $[chi_a]=L^(-1)$. The metric and $lambda$ are dimensionless. On a carrier the clock observable is the unwrapped phase difference between marked events. Proper duration and tidal curvature are predictions in the same fixed units.

This account assumes tensor calculus and the stationary action principle. Sections 2–3 give the field equations and the two boundary obstructions. Sections 4–6 establish the physical dilution and what identifies its endpoint. Sections 7–8 specify the changed vacuum law and a clock preparation that tests it. Section 9 locates the evidence and remaining questions.

#pagebreak()
= Variation on the regular branch <variation>

Write $W=K(J,J)$, $D=sqrt(det K)$ and $s=mu^2 W/(4D)$ on $K>0$, $J!=0$. The original incremental action @affine is $integral (L_I+J^a chi_a) dd^4 x$. Starting from $L_0=-s$ at zero coupling, it obeys
$ partial_lambda L_I=Q(P,F)=-frac(pi^(a c) pi^(b d)F_(a b)F_(c d),4V), quad
 P=partial_K L_I, quad pi=2 P, quad V=sqrt(-det pi), $
at fixed $K,J,mu,F$, with $g=V pi^(-1)$. The branch has regular Lorentzian momentum. Contractions include both off-diagonal symmetric slots. With $P_0=partial_Y L_0$ and $T^M_(a b)=F_(a c)F_b^c-g_(a b) F^2/4$ with $F^2=F_(c d)F^(c d)$, evaluated at the seed metric of $Y$, the implicit equation is $K=Y+lambda T^M$. Indeed $delta_P Q=-T^M:delta P$, so in $L_0 lr((Y))+P_0:(K-Y)+lambda Q(P_0,F)$ the variations through $P_0$ cancel. It follows that $P=P_0 lr((Y))$. Invertibility of the shifted map is required. At $F=0$ its derivative is the identity. The direct alternative $L_0+lambda Q(partial_K L_0,F)$ agrees through first variation on that slice.

Vary all fields with compact support. Integrating the variation of symmetric Ricci by parts gives
$ nabla_c pi^(a b)=(delta_c^a nabla_d pi^(d b)+delta_c^b nabla_d pi^(a d))/2 . $
Tracing in four dimensions gives zero divergence and then metric-density compatibility, hence $Gamma=LC(g)$. The scalar and gauge equations are $partial_a lr((pi^(a b)phi_b))=0$, $partial_a lr((lambda V F^(a b)))=0$ and $dd F=0$. Variation of $theta,J,p,q$ gives
$ partial_a J^a=0, quad chi_a=-L_(J^a), quad
 J^a partial_a q=-p L_mu, quad J^a partial_a p=omega^2 q L_mu . $
The last equation uses conservation of the number current.

For the zero-field seed, differentiating $D,W$ gives
$ pi=s(K^(-1)-2 J J^top/W), quad g=(s/D)(K-2(K J)(K J)^top/W), quad V=s^2/D . $
In a $K$-orthonormal frame the current eigenline changes sign. Put $N=sqrt(-g(J,J))$, $u=J/N$, $n=N/V$, $rho=mu n$, $ell=g(u,dot)$. In the rest frame the inverse is $Y=rho(g/2+ell ⊗ ell)$, with $s=rho V/2$ and $P:Y-L_0=mu N$. It is positive definite for $rho>0$. The regular incremental Legendre transform gives
$ frac(V,2kappa) g^(a b) Ric_((a b)) lr((Gamma))
 -frac(V,2)g^(a b)phi_a phi_b -frac(lambda V,4)F_(a b)F^(a b)-mu N+J^a chi_a . $
Metric variation gives $G_(a b)=kappa(T^phi_(a b)+lambda T^M_(a b)+rho ell_a ell_b)$ with $T^phi_(a b)=phi_a phi_b-g_(a b)g^(c d)phi_c phi_d/2$. The other variations give $chi=-mu ell$, $-L_mu=N$, $u(q)=p$, $u(p)=-omega^2 q$. The affine constitutive family of #cite(<kw>, form: "prose"), §3, Eqs. 26–29 and 33, includes dust. Its regular correspondence supplies no boundary variation.

#pagebreak()
= Three distinct boundary tests <boundary>

Set $F=0$ and $dd phi=0$ after variation. The regular curvature equation is $Ric_(a b)/kappa=rho(g_(a b)/2+ell_a ell_b)$. Scale $K,J$ by independent positive factors $a,b$ at fixed $mu$. Direct substitution in §2 gives
#align(center, table(columns: 6, align: center, inset: (x: 8pt, y: 4pt), stroke: .4pt+luma(185),
 [$L_0$], [$pi, g$], [$V$], [$-L_J$], [$N$], [$rho$],
 [$b^2/a$], [$(b/a)^2$], [$(b/a)^4$], [$b/a$], [$b^2/a$], [$a^3/b^2$]))
At *fixed* $K>0$ the quadratic seed and its momentum extend to zero at $J=0$. Volume tends to zero, the limiting zero form has no Lorentz inverse, and on the approach the inferred rest density grows as $b^(-2)$. Genuine material dilution requires a changing curvature.

At a Ricci-flat zero-field jet, $K=J=0$. Starting with a positive $H$, a nonzero current density $v$ and fixed bounded clock and gauge germs, take $K=a H$, $J=b v$. The paths $(a,b)=(t,t)$ and $(t^2,t)$ give different limits of $L_0$, respectively zero and the negative unscaled seed magnitude. The contact contribution tends to zero on both. These are admissible connection jets. In coordinates normal at the event, add $C^a_(b c)=(kappa a/3)x^a H_(b c)$ to the vacuum connection. At the origin its value is zero and the two derivative traces give $(4-1)kappa a H/3$. Quadratic terms therefore contribute zero there. A cutoff equal to one locally preserves the result at a Weyl-curved event. The unchanged local density lacks a continuous value on the full old neighborhood.

On each subset with a *common finite bound* on components of $pi$ in a smooth frame, homogeneity of $L_0$ of degree $-1$ in $K$ gives $pi:K=-2 L_0$. Thus $K arrow.r 0$ forces $L_0 arrow.r 0$. The full value tends to zero when $J arrow.r 0$ and $chi$ stays bounded. This narrower statement still allows finite inequivalent momenta and metrics. The rays $(a,b)=(t,c t)$ give $c^2 pi_*$ and $c^2 g_*$ for every positive $c$.

Can a differentiable function on the ambient *old source variables* agree with the zero value and the original density on these rays? Write $s_*=mu^2 H(v,v)/(4 sqrt(det H))>0$. For each $c$ its required first-order slope is
$ frac(L_0+J^a chi_a,t)=-s_* c^2+c v^a chi_a . $
The tangent in the actual connection and current variables has a fixed connection component and current component $c v$. An ambient differential must give $A+c B$. Along three distinct evenly spaced positive values of $c$ the required slopes instead have second difference $-2s_*(Delta c)^2$. Scaling all three values downward meets any prescribed positive upper bound on momentum. The unchanged density cannot have such an ambient differential even on data containing only these three bounded rays. A fixed potential adds a linear term and cancels in this test. This conclusion concerns off-shell jets at a point. The constraint equations of a calibrated solution impose further restrictions (§6).

#pagebreak()
= A common slab of constrained dust solutions <family>

Fix coordinates $(T,x_1,x_2,x_3)$ on a bounded Cartesian patch, a reference time $T_*>0$, and a compact interval $0<T_-<T_*<T_+$. Choose two marks on the same comoving line and common units for every member. With exponents $(k_1,k_2,k_3)=(-1/3,2/3,2/3)$ and $beta>0$ of inverse-length dimension define
$ a_i=(T/T_*)^(k_i) ((1+beta T)/(1+beta T_*))^(2/3-k_i), quad
 g_beta=-dd T^2+sum_i a_i^2 dd x_i^2, $
$ V=product_i a_i=(T/T_*) (1+beta T)/(1+beta T_*), quad
 kappa rho=frac(4beta,3T(1+beta T)). $
Each $a_i lr((T_*))=1$. The common finite-slice normalization matters. Late-time normalization gives a singular coordinate convention when the dust parameter is taken to zero in #cite(<kt>, form: "prose"), §4, Eqs. 46–55 and the paragraph following Eq. 55. The metric-side comparison motivates this family. Its source lift requires separate verification.

Define $A_0=1/T$, $B_0=beta/(1+beta T)$, $H_i=dot(a)_i/a_i=k_i A_0+(2/3-k_i)B_0$ and $S=sum_i H_i=A_0+B_0$. Derivatives by $T$ give $dot(A)_0=-A_0^2$ and $dot(B)_0=-B_0^2$. Using $sum k_i=sum k_i^2=1$ gives $sum_i H_i^2=A_0^2-2 A_0 B_0/3+B_0^2$. The Hamiltonian constraint follows from $(S^2-sum_i H_i^2)/2=4 A_0 B_0/3=kappa rho$. On each flat spatial slice the extrinsic curvature is diagonal with components $-H_i a_i^2$ for the chosen future normal. Spatial homogeneity and the absence of comoving momentum flux give the three momentum constraints.

The nonzero connection components are $Gamma^0_(i i)=a_i^2 H_i$ and $Gamma^i_(0 i)=Gamma^i_(i 0)=H_i$. Substitution gives
$ Ric_(0 0)=-sum_i (dot(H)_i+H_i^2)=2 A_0 B_0/3, quad
 frac(Ric_(i i),a_i^2)=dot(H)_i+S H_i=2 A_0 B_0/3 . $
The mixed components vanish. These equations give the full time and spatial evolution for comoving dust, and $dot(rho)+S rho=0$.

At $beta=0$ the result is a finite-slice Kasner metric $g_K$. In its orthonormal frame the vacuum tidal components $R_(0 i 0 i)=k_i lr((1-k_i))/T^2$ are $(-4,2,2)/(9T^2)$ and $R_(i j i j)=k_i k_j/T^2$ for $i!=j$. Its Ricci tensor vanishes, and its squared curvature is
$ C_(a b c d) C^(a b c d)=frac(4,T^4)
 [sum_i (k_i lr((1-k_i)))^2+sum_(i<j)(k_i k_j)^2]=frac(64,27T^4). $
This agrees with the separate benchmark @vacuum. The simplified solutions are smooth jointly in $beta,T$ on a neighborhood of this compact positive-time slab. In every fixed finite $C^k$ norm on compact coordinate sets, the differences from their limits are $O(beta)$. Metric convergence through two derivatives suffices for curvature. The original affine denominators $D,W$ still vanish at vacuum.

#pagebreak()
= Lifting the whole family to the source <lift>

Set $Gamma=LC(g_beta)$, $phi$ constant, $A=0$ in a local gauge, $u=partial_T$, and $ell=-dd T$. Fix amplitude $Q_0>0$ and phase origin $delta$ throughout. For $z=omega T+delta$ choose
$ q=Q_0 cos z, quad p=-omega Q_0 sin z, quad mu=m+omega^2 Q_0^2/2, $
$ theta=m T+(Q_0^2 omega/4) sin(2z)+theta_0 . $
Then $dot(q)=p$, $dot(p)=-omega^2 q$ and $dot(theta)=mu-p^2$. The combination that enters the action is $chi=mu dd T$. The sine parametrization of the other candidate describes this preparation after a constant phase adjustment and the corresponding choice of potential.

Give $J$ the single component $J^0=rho V/mu=frac(4 beta,3 kappa mu T_* lr((1+beta T_*)))$. It is constant in time, so the particle number equation holds. The Ricci tensor in §4 gives
$ K=(rho/2)diag(1,a_1^2,a_2^2,a_3^2), quad D=rho^2 V/4, quad
 W=rho (J^0)^2/2, quad s=rho V/2. $
For $beta>0$, $K$ is positive definite. Substitution returns $pi=V g_beta^(-1)$, including both time and spatial blocks. The original constitutive current equation is $-L_J=mu^2 K J/(2D)=mu dd T$. Its mass derivative is $-L_mu=2s/mu=J^0=N$. Thus the unrestricted oscillator equations reduce to the two time derivatives above. Metric-density compatibility solves the independent connection equation. The scalar and Maxwell variations and $dd F=0$ vanish for the chosen background. The positive-density fields therefore solve the actual affine equations and all constraints on the common slab.

The limit includes the full connection germ, locally pure-gauge electromagnetic potential, constant scalar, and all clock germs. The current, $K$ and matter stress vanish, while the *derived* momentum tends to $V_K g_K^(-1)$. The inverse metric stays finite. Along each interior member the current equation gives $g_beta^(-1)(chi,chi)=-mu^2$. Passing it to the limit requires convergence of the inverse metric and $C^1$ convergence of the material potentials; both hold. With $m>0$, a limiting $chi=0$ would contradict $-mu^2<=-m^2$. In particular, an endpoint with all three material potentials constant lies outside this nondegenerate calibrated closure.

Every interior carrier accumulates phase difference $omega(T_2-T_1)$ between fixed comoving marks. The surviving functions at zero density encode a limiting trace. Exactly zero current has no material carrier and provides no oriented material trajectory. The original affine chart supplies no vacuum Euler equations even though the family of solutions has converged.

#pagebreak()
= What identifies the endpoint metric? <scale>

Compare complete limiting germs in fixed units, at the same marked events and with the same parameter values. Include the connection and derivatives needed for curvature, $J$ and its limiting derivatives, the scalar and electromagnetic data, and all of $theta,q,p$ with their derivatives. The comparison allows a common diffeomorphism carrying every field and mark, local $A mapsto A+dd Lambda$, additive scalar and current-potential origins, and oscillator phase-origin rotations with the compensating potential shift preserving $chi$ and $mu$. Equality of all material germs is stronger than equality of the pair $(chi,mu)$. The latter already supplies the needed norm on this Kasner patch.

For any second parallel Lorentz metric $H$, commuting covariant derivatives gives $H(R v,w)+H(v,R w)=0$ for $R=R(X,Y)$. In the orthonormal Kasner frame each $R(e_0,e_i)$ is a nonzero multiple of the boost that interchanges $e_0,e_i$ and kills the other two axes. This follows from the diagonal curvature planes, the raised timelike sign, and the three nonzero $R_(0 i 0 i)$ in §4. The boost equation on $(e_0,e_i)$ gives $H_(i i)=-H_(0 0)$ and on $(e_0,e_j)$ with $j!=i$ gives $H_(i j)=0$. For each $i$, applying another boost in direction $j$ to $(e_j,e_i)$ gives $H_(0 i)=0$. Thus the space of parallel symmetric forms is one-dimensional at the event. Parallel transport extends the same proportionality constant across this connected patch. The chosen signature makes it positive.

Pick any compatible parallel representative $H$ on that positive line. The inherited interior norm at one mark selects
$ g=-frac(H^(-1)(chi,chi),mu^2) H . $
This expression is unchanged by rescaling $H$. A flat connection illustrates why the curvature qualification matters. Both $diag(-1,1,1,1)$ and $diag(-1,4,1,1)$ are parallel for the same zero connection and normalize $mu dd T$, yet they assign different lengths to a fixed marked spatial displacement.

Rescaling the entire dust family by $g'_beta=h^2 g_beta$ leaves its connection and $K$ unchanged. With the same effective mass one needs $rho'=rho/h^2$, $J'=h J$, and clock fields evaluated at $h T$, giving $chi'=h mu dd T$. Then $u'=partial_T/h$, and all material and metric equations still hold. Marked durations and phase differences acquire a factor $h$. The full calibrated germs are distinguishable. The unmarked Kasner homothety $(T,x_i) mapsto (h T,h^(1-k_i)x_i)$ pulls $g_K$ back to $h^2 g_K$ but moves the time marks. A change of units would also change the stated calibration. Consequently, one can recover the prepared metric representative within this class of regular limits. The singular source action supplies no vacuum normalization of its own.


#pagebreak()
= One variational continuation <continuation>

The original mixed density still contains $-mu sqrt(-g(J,J))$. At the tip $J=0$ its one-sided derivative along a future-timelike vector $v$ would equal $-mu sqrt(-g(v,v))$. In an orthonormal frame the vectors $(5/4,3/4,0,0)$ and $(5/4,-3/4,0,0)$ each have norm one. Their sum has norm $5/2$. No linear first variation in unrestricted timelike directions gives all three values. An independent momentum alone leaves this distinct problem in the dust term.

Keep an independent nondegenerate Lorentz momentum $pi$ (equivalently $g$) and the torsion-free connection, scalar, gauge and clock potentials. Add a scalar multiplier $r$ with $[r]=L^(-2)$. Keep the gravitational, scalar and Maxwell terms of the mixed action in §2. Replace its dust and contact terms by
$ L_m=-frac(V r,2)(g^(-1)(chi,chi)+mu^2). $
Vary $r$ freely through zero, then select future-directed physical solutions with $r>=0$. Independent nondegenerate momentum and this signed variational rule are added assumptions. #cite(<brown>, form: "prose"), §6.3, Eqs. 6.11–6.12, already introduced an auxiliary density and eliminated the current for constant-mass dust. Here the effective mass depends on both oscillator fields, and the behavior at zero density requires the explicit signed variation.

On $r>0$ begin with the parent material density
$ J^a chi_a+frac(g(J,J),2V r)-frac(V r mu^2,2). $
Its $r$ equation gives $V r=N/mu$, recovering $J^a chi_a-mu N$. Its $J$ equation instead gives $J_e^a=-V r g^(a b)chi_b$, recovering $L_m$. Stationary substitution preserves the remaining first variations in either order. On the regular timelike chart $r=rho/mu^2$. This is the claimed overlap with the incremental theory.

Variation of $r$ in the reduced action enforces $g^(-1)(chi,chi)=-mu^2$ even at $r=0$. The potential and oscillator equations are
$ partial_a J_e^a=0, quad J_e^a partial_a q=V r mu p, quad
 J_e^a partial_a p=-V r mu omega^2 q . $
Metric variation on the norm constraint gives dust stress $r chi_a chi_b$. On an open region with $r=0$, $dd phi=0$ and $F=0$, the full equations give $J_e=0$, $Gamma=LC(g)$, $Ric(g)=0$, and the norm equation. The three equations above become identities. The unit label direction $-g^(-1)chi/mu$ can persist with zero stress because the coefficient $r$ vanishes. It carries no particle flux. Every smooth time-oriented Ricci-flat metric has a sufficiently small Gaussian proper-time neighborhood before normal geodesics form caustics. Substituting that time into §5’s fields gives an explicit local lift for the revised theory. The independent Einstein–Palatini term and normalization rule are inputs to this result.

#pagebreak()
= A changed clock preparation <test>

On the reference slice set $T_*=1$ in fixed units. Choose $b_1=1/2$, $b_2=1$, $b_3=0$ and the vacuum scale factors of §4. A tilted time is
$ tau(T,x)=integral_(T_*)^T sqrt(1+sum_i frac(b_i^2,a_i lr((s))^2)) dd s+sum_i b_i x_i . $
It satisfies $g_K^(-1)(dd tau,dd tau)=-1$ by direct contraction. For $h=4/3$ and the mass, frequency and amplitude $m=2$, $omega=2$, $Q_0=1/2$ in their corresponding units, prescribe $sigma=h tau$, $chi=mu dd sigma$ and $mu=5/2$. At the marked slice $dd tau=(3/2,1/2,1,0)$ and $chi=(5,5/3,10/3,0)$. The normalization residual $g^(-1)(chi,chi)+mu^2$ is $-175/36$ in $g_K$ and zero in $h^2g_K$. The corresponding squared curvatures are $64/27$ and $3/4$ at the mark because they scale by $h^(-4)$. These checks use a given connection and a prescribed covector.

The vacuum norm permits two distinct material assignments with the same $chi,mu$. First take the harmonic functions of §5 evaluated at $sigma$. Then take $q=Q_0!=0$, $p=0$ identically and $theta=mu sigma$. The latter is frozen. Both solve all open-vacuum equations of the continuation, with the same metric and zero stress. Their full oscillator germs differ. For a $C^1$ limit of regular material solutions with convergent inverse metric, $u=-g^(-1)chi/mu$ converges. The per-particle equation $u(p)=-omega^2 q$ must then persist. The frozen fields give zero on its left and $-2$ on its right. Therefore the continuation has labelled vacuum solutions outside the closure of regular calibrated dust, and the prescribed tilted label is no operating clock.

The geometry investigator’s initial claim of a measured normalization in an empty spacetime was challenged by its assigned reviewer (RG-004-1). The investigator replaced that interpretation with prescribed data and added the frozen-versus-harmonic check. The same reviewer passed revision 3 after testing another preparation. The calibration investigator had independently separated the limiting trace from vacuum measurement. The two arguments now agree on the scientific scope.

The source with positive current thus approaches one genuinely curved vacuum. Its exact vacuum variational problem fails in the original chart. The revised law has a broader local vacuum solution space and gives up any claim that the original matter current supplies a physical time order there. Whether intrinsic order requires the revised momentum and clock law remains open, as do generic source-solution approximations, behavior at matter–vacuum interfaces, global time functions and empirical calibration. The next mathematical test would need a specified interface or a different holonomy class and a justified prescription for the extra data.

#pagebreak()
= Evidence, attribution and reproducibility <evidence>

The independent candidates began from the same published incremental law, the same Kasner exponents and the same anisotropic-dust comparison. Both obtained the finite-slice lift. The calibration investigator checked rational evolution identities. Its reviewer computed the coordinate Riemann tensor in a new time coordinate at sixteen positive-density and eight vacuum preparations. The geometry investigator checked all ten independent constitutive variations in changed frames. Its reviewer used a separate curvature computation and changed oscillator preparations. The Director released separate coordinate, singularity and finite Lean checks after the two first assessments. Shared source inputs limit what agreement alone establishes.

The senior investigator first retained the bounded-momentum zero-value identity and the nonunique bounded metric limits. The Director then supplied the three-ray test for the first variation. In the Director’s isotropic example the pure slopes are $(-1,-4,-9)$. Their second difference is $-2$. The manager obtained $-10/9$ in a nondiagonal test. The senior recheck used $H=diag(1,4,9,16)$, $v=(1,1,0,0)$, $mu=2$, $v^a chi_a=3/5$ and $c=1/2,3/4,1$. The full slopes $119/480,213/640,47/120$ have second difference $-5/192$. A separate projective connection perturbation $C^a_(b c)=delta_b^a f_c+delta_c^a f_b$ with $f_c=-kappa t H_(c d)x^d/3$ realizes $K=t H$. At the mark the derivative traces give $partial_b f_d-4partial_d f_b=kappa t H_(b d)$. The three bounded rays extend the off-shell first-variation result. They impose no additional restriction on the prepared on-shell family.

The candidate Lean theorem and original reviewer replay check the sixteen-entry boost-component identity under its specified three additive rules. Their axiom report lists #raw("propext"). The Director’s separate kernel replay checks that $(b/a)^2$ has no finite limit on the positive quadrant at the origin and identifies it as one spatial component on $K=a I$, $J=b e_0$, $mu=2$. The reported axioms are #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). An independently approved project *target type* concerns only the boost-component identity. The separate proof requires zero used axioms. The type approval in the synthesis inputs certifies the statement alone. Curvature, parallel transport, source dynamics and clock calibration depend on the mathematical argument above.

One directory above this edition, #raw("claims.json") gives the assumptions, source and review versions, check scopes and open obligations. #raw("synthesis.json") locates all companions. The two standard-library programs in that directory reproduce the senior’s exact arithmetic. Run #raw("python3 -I -B crosscheck.py") and #raw("python3 -I -B three-rays-check.py").

#bibliography("references.yml", title: [Scientific references], style: "apa")

