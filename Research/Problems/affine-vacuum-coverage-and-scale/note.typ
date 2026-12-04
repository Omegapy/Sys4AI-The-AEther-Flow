#set document(title: "The vacuum limit of affine oscillator dust: curvature and clock calibration")
#set page(paper: "us-letter", margin: (x: .88in, top: .79in, bottom: .76in),
  footer: context [#set text(size: 8.5pt, fill: rgb("#365663"))
    Affine oscillator dust · Vacuum limit #h(1fr) #counter(page).display()])
#set text(font: "Libertinus Serif", size: 12.2pt, lang: "en")
#set par(leading: .57em, spacing: .94em, justify: false)
#set heading(numbering: "1.")
#show heading.where(level: 1): set text(size: 17pt, fill: rgb("#173f4b"))
#show math.equation: set text(font: "New Computer Modern Math"); #show heading.where(level: 2): set text(size: 13pt, fill: rgb("#173f4b"))
#let Ric = math.op("Ric")
#let diag = math.op("diag")
#let LC = math.op("LC")
#let dd = math.upright("d")
#text(size: 9pt, fill: rgb("#365663"))[Æther-Flow Research Project · 3 December 2026 · Reading edition 2]
#v(4pt)
#text(size: 24pt, weight: "bold", fill: rgb("#173f4b"))[The vacuum limit of affine oscillator dust]
#text(size: 16pt, fill: rgb("#365663"))[Curvature and clock calibration]
#v(6pt)
*Abstract.* In an incremental affine theory a torsion-free connection and a particle current carrying harmonic oscillators determine a Lorentz metric at positive density. We exhibit an exact family on a common time slab whose current vanishes smoothly while its tidal curvature approaches that of a nonflat Kasner vacuum. The limiting connection determines a line of parallel metrics. The effective mass and limiting contact covector select one metric in fixed units. This covector adds the oscillator momentum times its displacement gradient to the gradient of the current potential. At the same source configuration the original affine density admits no continuous extension on its full local domain. For bounded curvature momentum and bounded clock-potential data, the full density tends to zero. Three directions with the potential data fixed already rule out an ambient first derivative. A changed action with independent momentum and a signed density multiplier admits local Ricci-flat solutions. Its vacuum labels include a motionless oscillator that cannot be approached by calibrated material oscillators. Those labels encode prescribed data at zero current.

= Which vacuum is being tested? <question>

In general relativity (GR), a region empty of matter can still produce tidal accelerations. In an earlier affine clock model, the amount and direction of matter enter the formula for the metric itself @affine. Can the last particles disappear while a finite curved metric survives? If so, can the surviving source fields distinguish two metrics assigning different durations to the same marked interval?

The underlying Æther-Flow proposal supplies a smooth four-dimensional manifold and an intrinsic order whose mathematical type is unspecified. The action below is an added physical law. We identify source and spacetime events point by point and interpret a nonzero oriented current as the source of the future direction. For comparison we adopt four-dimensional, time-oriented GR with zero cosmological constant. We use its metric proper time for a unit timelike trajectory. Interpreting the material phase as a clock uses the specified oscillator dynamics and a common frequency calibration. The project's software ontology records scientific statements and supplies no field equation.

We first vary the regular source law, then compare prescribed approaches in field space with one family of stationary solutions. At the vacuum endpoint we ask separately which metric the complete limiting data select and what equations a changed action would impose.

#pagebreak()
= The incremental affine law <law>

Take length coordinates, $c=ℏ=1$, signature $(-,+,+,+)$, and spacetime indices $a,b=0,…,3$. Our curvature convention is $R^a_(b c d)=partial_c Gamma^a_(d b)-partial_d Gamma^a_(c b)+dots$, $R_(b d)=R^a_(b a d)$. On an oriented patch the independent fields are a torsion-free connection $Gamma$, a weight-one contravariant particle current $J$, its potential $theta$, a canonical oscillator pair $(q,p)$, a scalar $phi$ and an electromagnetic potential $A$. Write
$ K_(a b)=frac(Ric_((a b)) lr((Gamma)),kappa)-phi_a phi_b, quad phi_a=partial_a phi, quad F=dd A, $
$ chi=dd theta+p dd q, quad mu=m+(p^2+omega^2 q^2)/2. $
The positive constants are $kappa,m,omega,lambda$. The oscillator energy contributes to the effective mass $mu$. In powers of a length $L$, $[kappa]=L^2$, $[q]=L^(1/2)$, $[p]=L^(-1/2)$, $[m]=[omega]=[mu]=[chi_a]=L^(-1)$, $[J]=L^(-3)$, $[phi_a]=[F_(a b)]=L^(-2)$ and $[K]=L^(-4)$. The metric and $lambda$ are dimensionless in these coordinates.

At zero electromagnetic coupling use a positive definite symmetric form $K$ and $J!=0$. Define $D=sqrt(det K)$, $W=K(J,J)$, $s=mu^2 W/(4D)$ and the weight-one seed density $L_0=-s$. The incremental action and its curvature momentum are
$ cal(S)=integral (L_I+J^a chi_a) dd^4 x, quad P=partial_K L_I, quad pi=2P. $
On the nondegenerate Lorentz branch, $V=sqrt(-det pi)$ and $g=V pi^(-1)$. In four dimensions $V=sqrt(-det g)$ and $pi=V g^(-1)$. A colon in a tensor contraction counts both orders of an off-diagonal symmetric pair. Increasing the coupling at fixed $K,J,mu,F$ adds Maxwell energy at the *current* momentum,
$ partial_lambda L_I=Q(P,F)=-frac(pi^(a c) pi^(b d) F_(a b) F_(c d),4V), quad L_I lr((lambda=0))=L_0. $
To see how this rule supplies a metric, start at $F=0$. Differentiating $W$ and $D$ gives
$ pi=s(K^(-1)-2 J J^top/W), quad
g=(s/D)(K-2(K J)(K J)^top/W), quad V=s^2/D. $
In a $K$-orthonormal frame the bracket in $pi$ reverses the sign along the current and preserves the three transverse directions. It has Lorentz signature. The zero-field formulas therefore select their own timelike current line. Compare the regular dust constitutive law of #cite(<kw>, form: "prose"), §3, Eqs. 26–29 and 33.

#pagebreak()
= Stationarity before taking the vacuum sector <variation>

For a general field $F$ write $Y$ for the seed input, $P_0=partial_Y L_0$, and evaluate the Maxwell tensor $T^M_(a b)=F_(a c)F_b^c-g_(a b)F^2/4$ using the seed metric of $Y$, with $F^2=F_(a b)F^(a b)$. The regular chart solves $K=Y+lambda T^M$ for positive $Y$. At $F=0$ this shift has identity derivative with respect to $Y$. On the open positive seed chart with nondegenerate momentum the shift is smooth in $Y$ and the parameters. Holding $J,mu$ near a regular base point, the parameter-dependent local inverse function theorem therefore gives a unique smooth inverse $Y(K,F,lambda)$ near that zero-field point. Continuation beyond this neighbourhood requires another invertibility check. The determinant variation of $V$ gives $delta_P Q=-T^M:delta P$. Consequently in
$ L_I=L_0 lr((Y))+P_0:(K-Y)+lambda Q(P_0,F) $
the $delta Y$ terms cancel and the coefficient of $delta P_0$ vanishes by the shifted equation. Thus $P=P_0 lr((Y))$. The direct comparator $L_0+lambda Q(partial_K L_0,F)$ agrees through first variation at $F=0$, since $Q$ is quadratic in $F$. Its finite-field behavior is a separate question.

Define $N=sqrt(-g(J,J))$, $u=J/N$, $n=N/V$, $rho=mu n$ and $ell=g(u,dot)$. Here $u$ is the future unit velocity. In its local rest frame the seed inverse is $Y=rho(g/2+ell⊗ell)$ and $s=rho V/2$. The contraction $pi:Y=-2L_0$ and $N=2s/mu$ give $P:Y-L_0=mu N$. The resulting Legendre transform yields the regular mixed density
$ frac(V,2kappa)g^(a b) Ric_((a b)) lr((Gamma)) - frac(V,2)g^(a b)phi_a phi_b
 - frac(lambda V,4)F_(a b)F^(a b) -mu N + J^a chi_a . $
Only in this regular correspondence may the metric be varied independently. Its equation gives $G_(a b)=kappa(T^phi_(a b)+lambda T^M_(a b)+rho ell_a ell_b)$, where $T^phi_(a b)=phi_a phi_b-g_(a b)g^(c d)phi_c phi_d/2$.

Use smooth compactly supported variations of *every* source field before imposing homogeneity or zero field. Integration by parts removes the divergence from the Ricci variation. Arbitrariness of the torsion-free connection variation gives
$ nabla_c pi^(a b)=(delta_c^a nabla_d pi^(d b)+delta_c^b nabla_d pi^(a d))/2. $
Tracing $c=a$ in four dimensions gives zero divergence. It follows that $nabla pi=0$ and $Gamma=LC(g)$. The scalar and electromagnetic equations are $partial_a lr((pi^(a b)phi_b))=0$, $partial_a lr((lambda V F^(a b)))=0$ and $dd F=0$. The potential, current and oscillator variations give
$ partial_a J^a=0, quad chi_a=-partial_(J^a)L_I, quad
 J^a partial_a q=-p partial_mu L_I, quad J^a partial_a p=omega^2 q partial_mu L_I . $
The last equality uses current conservation. The mixed density yields $chi=-mu ell$, $-partial_mu L_I=N$, hence $u(q)=p$, $u(p)=-omega^2 q$. Only now set $F=dd phi=0$.

#pagebreak()
= Holding curvature fixed and approaching a Ricci-flat jet <whole>

At zero field, $Ric_(a b)/kappa=rho(g_(a b)/2+ell_a ell_b)$ on the regular branch. As a control independent of this equation, scale the inputs $K mapsto a K$, $J mapsto b J$ with $a,b>0$, at fixed $mu$. The determinant root acquires a factor $a^2$ and $W$ a factor $a b^2$. Inserting both into the formulas of §2 gives the multiplicative factors
#align(center, table(columns: 6, align: center, inset: (x: 8pt, y: 8pt), stroke: .4pt+luma(180),
 [$L_0$], [$pi, g$], [$V$], [$-partial_J L_0$], [$N$], [$rho$],
 [$b^2/a$], [$(b/a)^2$], [$(b/a)^4$], [$b/a$], [$b^2/a$], [$a^3/b^2$]))
At fixed positive $K$, the current goes to zero as $b$ goes to zero. Both the momentum and the reconstructed metric vanish quadratically, and the volume vanishes quartically. Along the approach the inferred rest-energy density *grows* as $b^(-2)$. The factor in $N/V$ accounts for the sign of this exponent. At $J=0$ the seed and its curvature derivative have zero value for this fixed $K$. The zero tensor has no inverse, so $u$, a Lorentz metric and its rest-density interpretation cease to exist there.
== When both curvature and current vanish <joint>
At an actual Ricci-flat, zero-field source configuration both $K$ and $J$ vanish. To test whether the old local action itself has a value there, an *off-shell* test allows fields that need not obey the stationarity equations. Fix a marked event, positive $H$, a nonzero current density $v$, and all potential germs. Put $K=a H$, $J=b v$, and $s_*=mu^2 H(v,v)/(4 sqrt(det H))>0$. For $t>0$ the two admissible approaches
$ (a,b)=(t,t) quad "and" quad (a,b)=(t^2,t) $
give $L_0=-t s_*$ and $L_0=-s_*$, respectively. The term $J^a chi_a$ tends to zero on both. Hence the full original density has no continuous extension to the joint zero jet from its entire local domain.

These curvature directions can be realized by actual torsion-free connection variations. In normal coordinates centred at the event add $C^a_(b c)=(kappa a/3)x^a H_(b c)$ to the vacuum connection. Its value at the origin vanishes. The two derivative traces in Ricci contribute $(4-1)kappa a H/3$ there, while the quadratic terms vanish. A smooth cutoff equal to one near the event localizes the perturbation. Background Weyl curvature may be nonzero. The second approach above has unbounded momentum, so a bounded class requires its own test.

#pagebreak()
= Two failures of a first variation <bounded>

On a subset with one *common bound* for the components of $pi$ in a fixed smooth frame, the seed is homogeneous of degree $-1$ in $K$. Euler's identity gives $pi:K=-2L_0$. It bounds $abs(L_0)$ by a constant times the norm of $K$. Thus $K,J arrow.r 0$ gives a uniform zero-value limit under a common bound on $chi$ as well. A limiting value is only a zeroth-order statement.

For a first derivative, fix the same $H,v$ and potential germs on three rays $K=t H$, $J=t c v$. Along each ray the momentum and metric have finite limits $c^2 pi_*$ and $c^2 g_*$. The slope of the full density through its required zero value is
$ frac(L_0+J^a chi_a,t)=-s_* c^2+c v^a chi_a . $
An ambient derivative on the original fields would be linear on their tangent space. The connection-jet component in §4 is the same on all three rays and the current component is $c v$. Such a derivative would give $A+c B$ for fixed $A,B$. At three equally spaced positive $c$ its second difference would be zero. The displayed slopes give $-2s_* (Delta c)^2!=0$. Taking all three $c$ small accommodates any prescribed positive momentum bound. This excludes an ambient differentiable extension agreeing on those three directions. It leaves narrower classes that omit such directions open.

For example, take $H=diag(1,4,9,16)$, $v=(1,1,0,0)$, $mu=2$, $v^a chi_a=3/5$ and $c=1/2,3/4,1$. The slopes are $119/480$, $213/640$ and $47/120$. Their second difference is $-5/192$. This is an off-shell variation of the *full* original density with a fixed potential. The physical limit below also constrains the potential and the connection along entire solutions.
== The tip of the timelike current cone <tip>
There is a second obstruction even if one retains the metric as an independent variable. At the tip $J=0$ of the future-timelike cone, a differential of the mixed material term $-mu sqrt(-g(J,J))$ would have to reproduce all one-sided slopes. In a Lorentz-orthonormal frame take $v=(5/4,3/4,0,0)$ and $w=(5/4,-3/4,0,0)$. Each has timelike norm one, while the norm of $v+w$ is $5/2$. The one-sided slopes therefore fail additivity. Adding the linear contact term preserves the failure. This test fixes the metric. It explains why introducing independent momentum alone does not supply a vacuum current variation.

#pagebreak()
= Dilution along an exact anisotropic dust solution <family>

Fix one bounded Cartesian patch, a compact interval $0<T_-<T_*<T_+$, two events on the same comoving line, and a common unit system. The events and coordinates are identified for every member. Take $k=(-1/3,2/3,2/3)$, $beta>0$ with $[beta]=L^(-1)$ and
$ a_i=(T/T_*)^(k_i) ((1+beta T)/(1+beta T_*))^(2/3-k_i),
quad g_beta=-dd T^2+sum_i a_i^2 dd x_i^2, $
$ V=product_i a_i=(T/T_*) (1+beta T)/(1+beta T_*), quad
 kappa rho=frac(4beta,3T(1+beta T)). $
The physical spatial normalization is $a_i lr((T_*))=1$ for every $beta$. The Heckmann–Schücking dust solution described by #cite(<kt>, form: "prose"), §4, Eqs. 46–55, uses a late-time normalization. Their paragraph following Eq. 55 explains why setting the dust parameter to zero in that convention is singular. The common finite reference slice keeps our event identification fixed as $beta$ vanishes. The density and metric solve a target-side dust model. The source lift in §7 also has to satisfy the connection, current and oscillator equations.

Set $A_0=1/T$, $B_0=beta/(1+beta T)$, $H_i=dot(a)_i/a_i=k_i A_0+(2/3-k_i) B_0$, and $S=sum_i H_i=A_0+B_0$. Dots are derivatives in $T$. We have $dot(A)_0=-A_0^2$, $dot(B)_0=-B_0^2$ and $sum k_i=sum k_i^2=1$. Hence $sum_i H_i^2=A_0^2-2A_0 B_0/3+B_0^2$ and the Hamiltonian constraint becomes
$ (S^2-sum_i H_i^2)/2=4A_0 B_0/3=kappa rho . $
Each slice is spatially flat. Its extrinsic curvature is diagonal with entries $-a_i^2 H_i$, spatially homogeneous, and the comoving dust has zero spatial momentum. These facts give all three momentum constraints. The nonzero connection components are $Gamma^0_(i i)=a_i^2H_i$ and $Gamma^i_(0 i)=Gamma^i_(i 0)=H_i$. Their Ricci components are
$ Ric_(0 0)=-sum_i (dot(H)_i+H_i^2)=2 A_0 B_0/3, quad
 Ric_(i i)/a_i^2=dot(H)_i+S H_i=2 A_0 B_0/3 . $
All mixed components vanish. Thus the evolution equations and $dot(rho)+S rho=0$ hold alongside the constraints.

At $beta=0$, $a_i=(T/T_*)^(k_i)$ gives a Kasner metric $g_K$. Its Ricci tensor vanishes. In its orthonormal frame $R_(0 i 0 i)=k_i lr((1-k_i))/T^2=(-4,2,2)_i/(9T^2)$ and $R_(i j i j)=k_i k_j/T^2$. Squaring all independent components gives
$ C_(a b c d)C^(a b c d)=frac(4,T^4)[sum_i (k_i lr((1-k_i)))^2+sum_(i<j)(k_i k_j)^2]=frac(64,27T^4). $
Here the Weyl and full curvature tensors agree. The curved example also appears in the independent GR benchmark @vacuum.

#pagebreak()
= Lifting the metric, potential and oscillator together <lift>

Choose $Gamma=LC(g_beta)$, constant $phi$, and $A=0$ in a local gauge. For $u=partial_T$ we have $ell=-dd T$. Hold $Q_0>0$ and the phase origin $delta$ fixed. A material oscillator and a current potential solving *all three* clock equations are
$ z=omega T+delta, quad q=Q_0 cos z, quad p=-omega Q_0 sin z, $
$ mu=m+omega^2 Q_0^2/2, quad theta=m T+(Q_0^2 omega/4) sin(2z)+theta_0 . $
Indeed $dot(q)=p$, $dot(p)=-omega^2 q$ and $dot(theta)=mu-p^2$. The oscillation in $theta$ cancels $p dd q$ in the contact form, giving $chi=mu dd T$. This cancellation is essential when comparing complete source data.

The spatial components of $J$ vanish. Its time component
$ J^0=rho V/mu=frac(4beta,3kappa mu T_*(1+beta T_*)) $
is positive and independent of $T$. This gives $partial_a J^a=0$. From the Ricci tensor in §6 we obtain the *actual* source input and determinant
$ K=(rho/2) diag(1,a_1^2,a_2^2,a_3^2), quad D=rho^2 V/4,
quad W=rho(J^0)^2/2, quad s=rho V/2 . $
Thus $K>0$ in the interior. Substitution into the momentum in §2 returns $pi^(0 0)=-V$, $pi^(i i)=V/a_i^2$ and vanishing off-diagonal components. It recovers $g_beta$ from the affine fields. Moreover $-partial_J L_0=mu^2 K J/(2D)=mu dd T$ and $-partial_mu L_0=2s/mu=J^0=N$. The current and oscillator equations of §3 follow. Metric compatibility solves the connection equation. The scalar, Maxwell and Bianchi equations hold because their field strengths or gradients vanish. This completes the source lift and the common-slab stationarity test.

All simplified fields are smooth jointly in $beta,T$ near $beta=0$ on the compact positive-time slab. Their differences from the limits are $O(beta)$ in every fixed finite $C^k$ norm on compact coordinate sets. Two metric derivatives suffice for curvature and one derivative of the material fields suffices for $chi$. The current, every derivative of this constant current, $K$ and the stress tend to zero, but $pi$ tends to $V_K g_K^(-1)$. Here $V_K=T/T_*$. In the original pointwise formula $D=W=0$ at the endpoint. The finite momentum is a *limit*, not a value of that formula.

In the interior the unwrapped phase accumulated between the marks is $omega(T_2-T_1)$. Proper time along these unit comoving carriers is $T$ with the stipulated metric convention. In vacuum the functions $theta,q,p$ still have definite limiting germs, but the material flux has vanished. The endpoint contains a phase trace and no operating carrier.

#pagebreak()
= How curvature narrows the parallel metrics to one line <parallel>

Any nondegenerate limiting metric compatible with the limiting connection must be parallel. We compare fields on the same marked, connected Kasner patch. Let $H$ be a symmetric parallel two-tensor there. Applying the commutator of covariant derivatives to $H$ gives $H(R v,w)+H(v,R w)=0$ for $R=R(X,Y)$. In the orthonormal frame of §6 the curvature planes are diagonal. Raising the timelike index, each $R(e_0,e_i)$ is a nonzero scalar multiple of the boost $B_i$ that interchanges $e_0,e_i$ and kills the two other axes. Each of the three tidal components is nonzero on the given slab, so its factor can be cancelled.

For ten independent symmetric components the finite claim is the equivalence
$ B_i^top H+H B_i=0 quad (i=1,2,3)
 quad arrow.l.r quad H=h diag(-1,1,1,1), quad h in ℝ. $
The diagonal matrix is the orthonormal Kasner metric at *one event*. Its coefficient $h$ is free. To prove necessity, apply the $i$th equation to $(e_0,e_i)$. It gives $H_(i i)=-H_(0 0)$. At $(e_0,e_j)$ for $j!=i$ it gives $H_(i j)=0$. For a fixed $i$ choose $j!=i$ and apply the $j$th equation to $(e_j,e_i)$. This gives $H_(0 i)=0$. These are all six mixed components. Conversely the time and space diagonal contributions cancel for each boost, and the mixed equations vanish. The ordinary Lorentz form supplies an invertible real witness. With just the first two boosts, $diag(-1,1,1,4)$ also passes. The missing third equation would require the last entry to be one.

The Kasner metric is already parallel. Once a second parallel field agrees with $h g_K$ at one event, parallel transport of their zero difference gives agreement on the connected patch. Thus $h$ is constant. A second Lorentz metric of the chosen signature requires $h>0$. This uses both compatibility and connectedness. The finite component statement by itself supplies neither fact.

Lean 4.34.0 checked the finite equivalence for the ten independent components $H_(t t),H_(t x),H_(t y),H_(t z),H_(x x),H_(x y),H_(x z),H_(y y),H_(y z),H_(z z)$ of a symmetric form in the ordered time–space frame. Read each pair as one matrix entry. The abstract theorem assumes a type with addition, a designated zero $z$ and an operation $"opp"$ satisfying $a+z=a$ and $a+b=z$ if and only if $a="opp"(b)$ for all $a,b$. Over the reals these are right-zero and the usual zero-sum/negation law. Its three blocks express skewness for the three given normalized nonzero real boosts. The spatial diagonal is the opposite of the free temporal entry and the six mixed entries vanish, and conversely. Independent scientific and nonvacuity checks linked this encoding to the real Lorentz witness and the two-boost control above. An independently signed target, compiled proof, declaration export and fresh kernel replay underlay the check. The installed allowlist contains #raw("propext"). The proof used zero axioms. These two explicit scalar hypotheses still apply. Computing the Kasner curvature in coordinates, extending a parallel form, fixing its scale from $chi,mu$, and the source, dust and vacuum equations remain analytic.

#pagebreak()
= Which surviving fields fix a duration? <calibration>

Comparison requires the complete source germs, including the connection with the derivatives used for curvature, the zero current and its derivatives, the constant scalar, locally pure-gauge electromagnetic potential, and $theta,q,p$ with the derivatives used for $chi$. Keep the units, constants, future choice and marked events fixed. We identify a common diffeomorphism carrying *all* fields and marks, $A mapsto A+dd Lambda$, additive origins of $phi$ and $theta$, and constant phase-origin rotations with the compensating shift of $theta$ preserving $chi,mu$. Altering one clock with no such compensation changes the data. Equality of full germs is stronger than equality of the pair $(chi,mu)$.

In the regular material solutions $chi=-mu g(u,dot)$, $g(u,u)=-1$, so $g^(-1)(chi,chi)=-mu^2$. This identity passes to any limit under consideration with convergent nondegenerate inverse metric and $C^1$ material germs. Since $mu>=m>0$, an endpoint with $chi=0$ cannot belong to this calibrated closure. On the positive metric line of §8, any representative $H$ gives the same metric
$ g=-frac(H^(-1)(chi,chi),mu^2) H . $
Indeed, for $g=c H$, the inverse scales by $1/c$, and normalization fixes $c$. One marked value of the norm suffices once the parallel line is known.

What if only the connection and the vanishing current are kept? For any constant $h>0$, rescaling the full dust metric by $g'_beta=h^2g_beta$ retains its Levi-Civita connection and $K$. Keep the same mass, take $rho'=rho/h^2$, $J'=h J$, and evaluate the clock functions on $h T$. Then $chi'=h mu dd T$, $u'=partial_T/h$ and the interior field equations still hold. In the same units the marked durations and phase differences both acquire a factor $h$. The rescaled germs are distinct because their contact forms differ. In unmarked Kasner coordinates $(T,x_i) mapsto (h T,h^(1-k_i)x_i)$ pulls $g_K$ back to $h^2g_K$, but this homothety moves the specified time marks. Changing the unit of time would also change the calibration.

The curvature condition matters. For a flat zero connection, $diag(-1,1,1,1)$ and $diag(-1,4,1,1)$ both normalize the same $mu dd T$, but give different lengths to one marked spatial displacement. Thus on this *Kasner* patch the limiting complete calibrated germs select a unique scale in the regular closure. At exact vacuum the original affine action supplies no field equation asserting the norm or defining that limiting metric.

#pagebreak()
= A signed multiplier gives a different vacuum theory <continuation>

We now change the action. Give the system its own independent nondegenerate Lorentz momentum $pi$, equivalently $g$, and keep the independent torsion-free connection and the kinetic terms of §3. Introduce a scalar $r$, $[r]=L^(-2)$, and replace the dust and contact terms by
$ L_m=-frac(V r,2)(g^(-1)(chi,chi)+mu^2). $
Allow arbitrary compactly supported signed variations of $r$, including at zero. Select $r>=0$ for physical solutions after variation. This order preserves a norm equation at zero. The new independent metric data and the variational prescription are additional assumptions.

On the overlap $r>0$, the parent material density
$ J^a chi_a+frac(g(J,J),2V r)-frac(V r mu^2,2) $
explains both the equivalence and its limits. Its $r$ equation gives $V r=N/mu$ on the timelike branch and substitution returns $J^a chi_a-mu N$. Alternatively the $J$ equation gives $J_e^a=-V r g^(a b)chi_b$ and substitution returns $L_m$. Stationarity in the eliminated variable makes its implicit derivative drop out of the remaining equations. Since $rho=mu N/V$, the positive-density identification is $r=rho/mu^2$. #cite(<brown>, form: "prose"), §6.3, Eqs. 6.11–6.12, supplies this auxiliary-density construction for constant rest mass. Here $mu$ depends on the oscillator, and the signed variation at $r=0$ belongs to the changed action.

Varying the reduced density with respect to $r$ gives $g^(-1)(chi,chi)=-mu^2$. Varying $theta,p,q$ gives
$ partial_a J_e^a=0, quad J_e^a partial_a q=V r mu p, quad
J_e^a partial_a p=-V r mu omega^2 q. $
Metric variation gives stress $r chi_a chi_b$ on the norm constraint. The connection, scalar and electromagnetic equations retain their form. On an *open* $r=0$ region with $dd phi=F=0$ they imply $J_e=0$, $Gamma=LC(g)$ and $Ric(g)=0$. The three current and oscillator equations reduce to identities. The signed $r$ equation still fixes the norm. The unit field $-g^(-1)chi/mu$ can thus label a direction at zero stress because its stress coefficient vanishes.

To construct a local Gaussian proper time $sigma$, choose a sufficiently small spacelike hypersurface through the event and its future unit normal. Shoot unit-speed timelike normal geodesics from the slice. Their exponential map has invertible derivative at the slice. Restrict to a neighbourhood where it is a diffeomorphism, before geodesics intersect or a focal point forms. The Gauss lemma gives $g_(sigma sigma)=-1$ and zero time–space cross terms in these coordinates, hence $g^(-1)(dd sigma,dd sigma)=-1$. This local construction applies to each smooth time-oriented Ricci-flat metric. Choose $r=0$, take $Gamma=LC(g)$, and evaluate the oscillator and potential of §7 on $sigma$. Their contact covector is $mu dd sigma$ of precisely the required norm. This explicitly lifts the local metric into the *revised* theory. The Einstein–Palatini kinetic term and the new norm equation enter this construction as inputs. Approximation of an arbitrary such vacuum by positive-current solutions of the original action remains open.

#pagebreak()
= A prescribed vacuum label and a frozen oscillator <control>

A tilted preparation tests both the scale formula and the difference between the two vacuum solution spaces. In the same fixed units set $T_*=1$, choose $b=(1/2,1,0)$, and use the vacuum scale factors of §6. Define locally
$ tau(T,x)=integral_(T_*)^T sqrt(1+sum_i frac(b_i^2,(a_i lr((s)))^2)) dd s+sum_i b_i x_i. $
The spatial and temporal terms cancel in the excess over $-1$, so $g_K^(-1)(dd tau,dd tau)=-1$. Prescribe $sigma=h tau$ with $h=4/3$ and choose $m=2$, $omega=2$, $Q_0=1/2$, each in its stated unit. Then $mu=5/2$. At the mark on the reference slice, $dd tau=(3/2,1/2,1,0)$ and $chi=mu dd sigma=(5,5/3,10/3,0)$. The assigned fields give the following exact contractions.
#align(center, table(columns: (auto,auto,auto), align: center, inset: (x: 12pt, y: 8pt), stroke: .4pt+luma(180),
 [Metric at the mark], [$g^(-1)(chi,chi)+mu^2$], [Weyl tensor squared],
 [$g_K$], [$-175/36$], [$64/27$],
 [$h^2g_K$], [$0$], [$3/4$]))
The squared Weyl contraction $C_(a b c d)C^(a b c d)$ scales by $h^(-4)$. The Levi-Civita connection and its mixed-index curvature $R^a_(b c d)$ are unchanged by the constant metric rescaling. The tilted covector is prescribed. This calculation tests its consistency with a given metric and connection.

On the scaled metric assign the harmonic fields of §7 with argument $sigma$. A different vacuum assignment holds $q=Q_0!=0$, $p=0$ and $theta=mu sigma$ everywhere. Both have the same $chi,mu$, zero current, the same geometry and zero stress. Their full oscillator germs differ. Since $r=0$, both solve the continued equations. A regular $C^1$ limit of running material with convergent inverse metric would also inherit $u=-g^(-1)chi/mu$ and the per-particle equation $u(p)=-omega^2q$. The frozen assignment gives zero on the left and $-2$ on the right. It cannot be such a limit. At zero current no carrier traverses the marks to operate a material clock. The chosen label can test the metric normalization mathematically.
== Limits of the vacuum construction <limits>
A common finite-slice limit therefore exists for one explicitly lifted curved vacuum. Its scale depends on retaining the calibrated germs and the Kasner parallel line. The old local action cannot be varied at this endpoint in its original field space. The changed action covers additional labelled vacua by supplying metric momentum and a normalization law. General interface matching, generic original-solution approximation, other holonomy classes, stability, global clocks, and empirical calibration remain open. The underlying intrinsic order has supplied no necessity argument for either added law.

#pagebreak()
= Sources and reproducible checks <evidence>

Run #raw("python3 -I -B reproduce.py") from the study directory to check the five exact standard-library calculations. The printed preparation in §11 is #raw("changed_tilt") in #raw("calculations/family-and-scale.json"), produced by #raw("calculations/family-and-scale.py"). It has $h=4/3$, $mu=5/2$ and frozen residual $2$. The separate #raw("frozen-oscillator.py") program in that directory checks an earlier geometry preparation and a second one chosen by its reviewer. Its #raw("earlier_geometry_preparation") has $h=2$, $mu=3/2$, normalization residual $-27/4$ and frozen residual $1$. The three-ray, calibration and coordinate-curvature programs cover the slope, boost rank and independent curvature checks.

The regular affine and dust assumptions come from the preceding incremental-law study @affine, especially §§2–3. The preceding vacuum-clock paper derives the Kasner curvature benchmark in §13 @vacuum. The cited primary works below supply the regular dust precedent, finite-slice normalization comparison and auxiliary-density precedent identified at the points of use. The prior metric-side results supply comparisons. Section 7 establishes the source lift and its vacuum limit for the explicitly chosen affine theory.

The geometry candidate originally described the vacuum normalization as measured. Its assigned reviewer requested a correction, and the revised candidate supplied the frozen-versus-running control (§11). The calibration candidate already distinguished a prescribed covector from measurement. The ten analytic findings were accepted at research Task revision 76 on 3 December 2026. Reading edition 1 recorded the approved finite target. This edition incorporates the subsequent qualified proof of the component equivalence in §8. It does not extend formal coverage to curvature, transport, scale, dust or the singular boundary.

With the pinned Lean toolchain installed, run #raw("python3 -I -B lean/replay.py") for an isolated source compile, import, axiom printout and fresh kernel check. The qualified source is #raw("lean/AEtherFlow/Finite/ThreeBoosts.lean"). The guide #raw("README.md") gives the commands, #raw("sources.md") identifies primary equations, and #raw("claim-map.json") links CAL4 to its narrower checked result and exact proof receipt. The scientific reading order consists of this single paper.

#bibliography("references.yml", title: [References], style: "apa")
