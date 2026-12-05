#set document(title: "Does a material clock fix the scale of a curved affine vacuum?")
#set page(paper: "us-letter", margin: (x: .82in, top: .72in, bottom: .78in), footer: context [#set text(8.4pt, fill: luma(80)); Affine gravity and material clocks #h(1fr) #counter(page).display()])
#set text(font: "Libertinus Serif", size: 12pt, lang: "en")
#set par(leading: .58em, justify: false)
#set heading(numbering: "1.")
#show heading.where(level: 1): set text(size: 18pt, fill: rgb("#183849"))
#show heading.where(level: 2): set text(size: 12.4pt, fill: rgb("#183849"))
#let dd = math.upright("d")
#let diag = math.op("diag")
#let Ric = math.op("Ric")
#let tr = math.op("tr")
#let vol = math.op("vol")
#let ee = math.upright("e")
#let head(body) = text(weight: "bold", fill: rgb("#183849"), body)
#let rule() = line(length: 100%, stroke: .65pt + rgb("#a9bbbf"))
#text(size: 9pt, fill: luma(75))[Æther-Flow research collaboration · Independent research draft · 3 December 2026]
#v(6pt)
#text(size: 24pt, weight: "bold", fill: rgb("#183849"))[Does a material clock fix the scale of a curved affine vacuum?]
#v(4pt)
As the number of particles falls to zero, a metric built from their current can either collapse or approach a finite curved vacuum. The difference depends on how the curvature changes with the current. We exhibit a family of exact anisotropic dust solutions for which every affine field has a smooth limit on the same finite slab. The limiting connection fixes a Lorentz metric up to one positive constant. The clock potential carried through the limit fixes that constant if its calibration is retained. The original affine action, however, has no continuous value on a full neighborhood of the corresponding vacuum jet. An action with an independent metric density and a dust multiplier admits the curved vacuum and clarifies which extra data it supplies.

= Source, target and measurements <source>
The proposed substrate gives a manifold and an intrinsic order whose mathematical type is open. We add a local oriented four-manifold, a torsion-free connection $Gamma$, a future-directed, weight-one particle current $J^a$, its potential $theta$, an oscillator $(q,p)$, a real scalar $phi$ and an electromagnetic potential $A$. We interpret the order along positive-current trajectories. That interpretation supplies no trajectory at $J=0$. The variables, clock law and action are additional hypotheses. The comparison theory supplies Einstein gravity with zero cosmological constant, signature $(-,+,+,+)$, neutral dust, a free scalar and electromagnetism.

We use length coordinates, fixed units $c=ℏ=1$ and positive $kappa,m,omega,lambda$. Put $F=dd A$, $phi_a=partial_a phi$ and define
$ K_(a b)= frac(Ric_((a b)) lr((Gamma)),kappa)-phi_a phi_b, quad mu=m+(p^2+omega^2 q^2)/2, quad chi=dd theta+p dd q. $
The sign convention has $R^a_(b c d)=partial_c Gamma^a_(d b)-partial_d Gamma^a_(c b)+dots$ and $R_(b d)=R^a_(b a d)$. Here $[kappa]=L^2$, $[K]=L^(-4)$, $[J]=L^(-3)$, $[mu]=[omega]=L^(-1)$, $[q]=L^(1/2)$, $[p]=L^(-1/2)$, $[phi_a]=[F]=L^(-2)$. An ordinary coordinate change transports all fields and marks together. Gauge representatives also allow $A mapsto A+dd Lambda$, constant shifts of $theta,phi$, and oscillator phase-origin conventions preserving $mu$ and $chi$. A phase rotation changes $p dd q$ by an exact form, absorbed in $theta$. Time orientation and clock frequency are fixed. Unwrapped oscillator phase, elapsed proper time between marked events and orthonormal tidal readings are the proposed observables. Only positive-density preparations contain a material clock.

#pagebreak()
= Varying the regular action <variation>
Work where $K$ is positive definite and $J!=0$. Write $W=K(J,J)$, $D=sqrt(det K)$, $s=mu^2 W/(4D)$ and $L_0=-s$. The affine Lagrangian and coordinate volume density have weight one, $pi$ is a weight-one contravariant density, and $g$ has weight zero. The variational pairing is $P=partial_K L$, $pi=2P$, $V=sqrt(-det pi)$, $g=V pi^(-1)$ when the momentum is Lorentzian and nonsingular. Both symmetric off-diagonal slots enter a contraction. The incremental action of the earlier clock study @affine is
$ S=integral [L_I lr((K,J,mu,F,lambda))+J^a chi_a] dd^4 x, quad
 partial_lambda L_I=Q(P,F)=-frac(pi^(a c) pi^(b d)F_(a b)F_(c d),4V). $
At zero electromagnetic coupling $L_I=L_0$. Select the smooth chart connected to the zero-field solution with invertible shifted-curvature map. The direct alternative $L_D=L_0+lambda Q(partial_K L_0,F)$ shares the zero-field density and its first variations there. For fixed positive $K$, differentiating $W$ and $D$ gives
$ pi_0=s(K^(-1)-2 J J^T/W), quad g_0=(s/D)(K-2(K J)(K J)^T/W), quad V=s^2/D. $
The reflection in the $K$-orthonormal current direction gives one negative eigenvalue. Set $N=sqrt(-g(J,J))$, $u=J/N$, $n=N/V$, $rho=mu n$ and $ell=g(u,dot)$. Its inverse is $Y=rho (g/2+ell ell^T)$ and $P:Y-L_0=mu N$. This positive-density fluid correspondence is consistent with @kw, §3, Eqs. 26–29 and 33. For $F!=0$, stationarity under variation of $P$ gives $K=Y+lambda T^M(g,F)$, since $delta_P Q=-T^M:delta P$. At fixed $P$ the derivative of $P:K-L_I$ in $lambda$ is $-Q$. The mixed density on this chart is therefore
$ frac(V,2kappa)g^(a b) Ric_((a b))(Gamma)-frac(V,2)g^(a b)phi_a phi_b-frac(lambda V,4)F_(a b)F^(a b)-mu N+J^a chi_a. $
Use arbitrary smooth compactly supported bulk variations, with $delta Gamma$ torsion-free and independent. The connection equation reads $nabla_c pi^(a b)=(delta_c^a nabla_d pi^(d b)+delta_c^b nabla_d pi^(a d))/2$. Its trace gives vanishing divergence and hence metric-density compatibility and the Levi-Civita connection. Subscripts on $L$ denote partial derivatives with respect to the indicated fields. The affine scalar and gauge equations are $partial_a lr((pi^(a b)phi_b))=0$, $partial_a L_(F_(a b))=0$, $dd F=0$. Variation of $theta,J,p,q$, including integration by parts in $q$, gives
$ partial_a J^a=0, quad chi_a=-L_(J^a), quad J^a partial_a q=-L_mu p, quad J^a partial_a p=L_mu omega^2 q. $
In the incremental mixed action these are $chi=-mu ell$, $u(q)=p$, $u(p)=-omega^2 q$. The metric equation is $G_(a b)=kappa(rho ell_a ell_b+T^phi_(a b)+lambda T^M_(a b))$. Here $T^phi=dd phi ⊗ dd phi-g (dd phi)^2/2$ and $T^M_(a b)=F_(a c) F_b^c-g_(a b)F^2/4$. The gauge equation becomes $partial_a lr((V F^(a b)))=0$. Only now set $F=0$ and $dd phi=0$.

#pagebreak()
= What fails at zero density <boundary>
On the zero-field subspace replace $(K,J)$ by $(a K,b J)$ at fixed $mu$, with $a,b>0$. The contractions transform exactly as follows.
#align(center, table(columns: 6, align: center, inset: 6pt, stroke: .5pt+luma(180), [quantity], [$D$], [$W$], [$s$], [$pi_0, g_0$], [$V$], [factor], [$a^2$], [$a b^2$], [$b^2/a$], [$(b/a)^2$], [$(b/a)^4$]))
The material norm and rest density scale as $N mapsto (b^2/a)N$ and $rho mapsto (a^3/b^2)rho$, since $N^2=-g(J,J)$ and $rho=mu N/V$. At fixed $K$ the shrinking metric volume makes the reconstructed rest density diverge like $b^(-2)$. Only the constrained family in §4 describes dilution of the physical dust.

At fixed $K$ as $b$ tends to zero, $L_0$ and $pi_0$ have smooth zero extensions in $J$, and the volume tends to zero. The formula $V pi^(-1)$ itself ends at $pi=0$. One can continuously assign a zero bilinear form at this fixed $K$, but that form measures no proper time and has no inverse. At a genuine curved Ricci-flat endpoint with constant scalar, the covariant tensor $K$ also vanishes. Here $D=W=0$ and the original expression for $L_0$ has no value.

*Off-shell obstruction.* Fix a point in the vacuum connection, choose $K_(∗)>0$, $J_(∗)$ nonzero, and take the same potential and oscillator jets on both paths. For $(a,b)=(t,t)$ the density $-s$ tends to zero. For $(a,b)=(t^2,t)$ it tends to $-s_(∗) !=0$. The contact contribution $b J_(∗)^a chi_a$ vanishes on both paths, which approach the same complete field jet at the point. These curvature directions are available to a torsion-free connection. Perturb it by $delta Gamma^a_(b c)=delta_b^a f_c+delta_c^a f_b$, with $f=0$ at the point and $partial_b f_c=-kappa a(K_(∗))_(b c)/3$. The Ricci variation at that point is $-frac(3,2) lr((partial_b f_c+partial_c f_b))=kappa a (K_(∗))_(b c)$; it tends to zero with the connection jet. Thus the unchanged density lacks a continuous extension on the full local off-shell jet neighborhood. A differentiable extension of that density is excluded. This conclusion concerns the given variables and unrestricted interior directions, and leaves more constrained domains and altered actions open.

There is a separate obstruction after the regular Legendre transformation. For a nondegenerate fixed $g$, the one-sided directional derivative at $J=0$ of $-mu sqrt(-g(J,J))$ along future timelike $v$ equals $-mu sqrt(-g(v,v))$. In an orthonormal frame use $v=(1,0,0,0)$ and $w=(2,1,0,0)$. Their norms add to $1+sqrt(3)$, whereas the norm of $v+w$ is $sqrt(8)$. No linear first variation in general current directions can have these three values. Simply placing an independent momentum into this mixed dust action leaves that variation unresolved.

For a nonscalar arithmetic control take $K_(∗)=mat(2,1;1,1) ⊕ I_2$, $J_(∗)=(1,1,0,0)^T$ and $mu=2$. Then $(W,D,s,V)=(5,1,5,25)$. The upper block of $pi$ is $mat(3,-7;-7,8)$ and that of $g$ is $mat(-8,-7;-7,-3)$, with lower blocks $5I_2$. Perturb both $01$ entries of $K$ by $h$. The density $-(5+2h)/sqrt(1-2h-h^2)$ has derivative $-7$ at zero, so the off-diagonal momentum has the required factor.

#pagebreak()
= Positive-density solutions on one slab <family>
Choose $T_(∗)>0$ and the fixed event identification $(T,x_1,x_2,x_3)$ on $T_(∗)/2 <= T <= 9 T_(∗)$ and a bounded Cartesian spatial patch. Choose two events on one comoving worldline at $T=T_(∗),2T_(∗)$. Put $x=T/T_(∗)$, $epsilon>=0$, and $(s_1,s_2,s_3)=(-1/3,2/3,2/3)$. With all three scale factors fixed to one at $T_(∗)$, define
$ g_epsilon=-dd T^2+sum_i a_i^2 dd x_i^2, quad
 a_i=x^(s_i) ((1+epsilon x)/(1+epsilon))^(2/3-s_i). $
This finite-time normalization avoids comparing spatial coordinates whose normalization diverges in a dust-to-vacuum limit. The metric-side comparison is the anisotropic dust solution in @kt, Eqs. 46–55 and the discussion after Eq. 55. We check the Einstein constraints and evolution and construct the corresponding affine source fields here.

Set $A_0=1/T$, $B_0=epsilon/(T_(∗) (1+epsilon x))$, $H_i=dot(a)_i/a_i$, and $S=sum_i H_i$. A dot denotes $frac(dd,dd T)$. Direct differentiation gives
$ H_i=s_i A_0+(2/3-s_i)B_0, quad S=A_0+B_0, quad
 dot(A)_0=-A_0^2, quad dot(B)_0=-B_0^2. $
The determinant gives $V=x(1+epsilon x)/(1+epsilon)$. Put $u=partial_T$, $kappa rho=4A_0 B_0/3$. Each initial spatial slice is flat and homogeneous. Its extrinsic curvature in the future-normal convention is $-H_i g_(i i)$ on the diagonal. Its momentum constraint vanishes because spatial derivatives and spatial connection coefficients vanish and comoving dust has zero momentum flux. For the Hamiltonian constraint, $sum_i H_i^2=A_0^2-2 A_0 B_0/3+B_0^2$. Consequently
$ frac(S^2-sum_i H_i^2,2)=kappa rho, quad dot(rho)+S rho=0. $
The time and spatial diagonal Ricci components are $R_(0 0)=-sum_i (dot(H)_i+H_i^2)=2A_0B_0/3$ and $R_(i i)/a_i^2=dot(H)_i+S H_i=2A_0 B_0/3$. All mixed components vanish. These give $G_(0 0)=kappa rho$, $G_(i j)=0$ and geodesic, number-conserving dust throughout the slab. For $epsilon>0$ the density is strictly positive. Specifying arbitrary Ricci and arbitrary dust falloffs independently would not establish a family of admissible initial data.

The admissible positive-density initial data at $T=T_(∗)$ therefore include a Euclidean spatial metric, $-H_i lr((T_(∗)))$ as the diagonal extrinsic curvature, the displayed density, oscillator phase and current, and vanishing scalar and electromagnetic derivatives. Their shear follows from the chosen exponents and the expansion at the marked slice.

At $epsilon=0$ the powers $s_i$ give the Kasner solution. In the orthonormal frame, $R_(hat(0)hat(i)hat(0)hat(i))=frac(s_i lr((1-s_i)),T^2)$, with entries $(-4,2,2)/(9T^2)$. The spatial sectional components are $s_i s_j/T^2$. Thus $R_(a b)=0$ while $R_(a b c d)R^(a b c d)=64/(27T^4)>0$. The Riemann tensor is entirely Weyl curvature. The published project note on vacuum chronology supplied these exponents as a benchmark. The direct curvature calculation above establishes their tidal pattern throughout the slab.

#pagebreak()
= Lifting the clock and the affine fields <lift>
Let $Gamma$ be the Levi-Civita connection of $g_epsilon$, set $phi$ constant and $A=0$ in a fixed gauge. Choose a nonzero oscillator amplitude $Q_(∗)$ and phase origin $delta$. The following functions are the same for every $epsilon$.
$ alpha=omega T+delta, quad q=Q_(∗) sin alpha, quad p=Q_(∗) omega cos alpha, quad
 mu=m+Q_(∗)^2 omega^2/2. $
$ theta=m T-(Q_(∗)^2 omega/4) sin(2alpha)+theta_0, quad chi=mu dd T. $
Indeed $dot(theta)+p dot(q)=mu$. The positive-current branch has $J^i=0$ and constant coordinate density
$ J^0=rho V/mu=frac(4epsilon,3kappa mu T_(∗)^2(1+epsilon)), quad
 K=(rho/2) diag(1,a_1^2,a_2^2,a_3^2). $
These expressions satisfy every original equation. In the affine chart $D=rho^2 V/4$, $W=rho (J^0)^2/2$ and $s=rho V/2$, so $pi=V g^(-1)$ and $g_0=g_epsilon$. The incremental shift in $K$ is zero and its derivative with respect to $Y$ is the identity at $F=0$. With a positive $mu$ and nonzero density the inverse $Y$ above is regular. The scalar and electromagnetic field equations vanish identically, including the Bianchi identity. The independent connection equation is satisfied by metric-density compatibility. Using $-partial_J L_0=mu^2 K J/(2D)=mu dd T$ and $-partial_mu L_0=2s/mu=J^0=N$, the affine current and oscillator variations reduce to $dot(q)=p$ and $dot(p)=-omega^2q$. Number conservation follows from constant $J^0$.

Every denominator stays positive on the compact time slab. The functions with fractional powers are smooth jointly in $T,epsilon$ for sufficiently small nonnegative $epsilon$. By compactness their $T$ derivatives to any fixed finite order differ from their endpoint values by $O(epsilon)$. The metrics converge in $C^2$ (in fact $C^k$ for every finite $k$), connections in $C^1$, and curvatures uniformly. The connection, all of its jets of fixed order, the scalar and gauge classes, and the full oscillator and potential germs survive in the fixed identification. The limiting momentum and volume are finite, while $J$ and $K$ vanish everywhere. The inherited $u=partial_T$ records the direction chosen along the family. The original zero-current variational law supplies no such physical flow.

*Exact numerical check.* At $T_(∗)=kappa=m=Q_(∗)=1$, $omega=2$, $T=8$ and $epsilon=19/37$, the scale factors are $(27/16,4,4)$, $V=27$, $rho=19/1134$ and $J^0=19/126$. The separate rational certificate obtains zero for the constraint, evolution and affine constitutive residuals. At this event an oscillator phase with $(sin alpha,cos alpha)=(3/5,4/5)$ exercises both canonical variables. Eleven residual polynomials in $A_0,B_0$ have degree at most two in each variable. The calculation evaluates all of them at nine points on a Cartesian grid. The two successive univariate interpolation arguments certify the identities for all $A_0,B_0$, including the vacuum limit.

#pagebreak()
= Does the full endpoint determine the scale? <scale>
Take the class of smooth nondegenerate positive-density limits with convergent metrics, connections and contact forms as above, the same constants and marked events, and the same complete source germs up to the declared gauge. Every such limit satisfies $nabla^Gamma g=0$ and $g^(-1)(chi,chi)=-mu^2$. Both identities follow by continuity from the interior. Saying that $J=K=0$ discards these two restrictions on the admissible limits.

Let $H$ be another parallel Lorentz form for this particular Kasner connection. The integrability condition for parallel transport says $H(R(X,Y)v,w)+H(v,R(X,Y)w)=0$. In a Kasner orthonormal frame $R(e_0,e_i)$ is a nonzero multiple of the boost exchanging $e_0$ and $e_i$, for each $i$. The three skewness conditions force $H_(0 i)=0$, $H_(i j)=0$ for $i!=j$ and $H_(i i)=-H_(0 0)$. Thus $H=sigma g$ at one point, with $sigma>0$ from signature. Parallel transport on the connected patch extends this equality with a constant $sigma$. The norm of the same nonzero $chi$ equals $-mu^2$ in both metrics, so $sigma=1$. The script independently gives rank nine for the linear equations on the ten entries of $H$. On this patch, a single norm calibration at one marked event already fixes the remaining scale. The clock potential is meaningful as inherited data even when an exact zero-density measurement would require extra apparatus.

*Changed preparation.* Now let $ell_(∗) >0$ and keep the marked coordinates, units and $omega$ fixed. Set $g'_epsilon=ell_(∗)^2 g_epsilon$, $u'=ell_(∗)^(-1)partial_T$, $rho'=rho/ell_(∗)^2$ and $J'=ell_(∗) J$. Curvature of the unchanged connection, and therefore $K$, is identical in coordinates for every $epsilon$. The positive-density constitutive equation returns $g'_epsilon$. Evaluate $q,p,theta$ at $ell_(∗)T$ in their formulas on the preceding page. Then $chi'=mu ell_(∗) dd T$, and each current and oscillator equation is satisfied. The duration and phase differences between the marked events become $ell_(∗) T_(∗)$ and $omega ell_(∗) T_(∗)$, respectively. At the limit both preparations have $Gamma_(∗),K=J=0$, the same scalar and Maxwell gauge data and the same $mu$. Their contact covectors differ. This comparison establishes the scale ambiguity of the reduced connection data and tests the power of the full calibration. It supplies no equal-full-source counterexample. Constant phase-origin conventions preserve $chi$ and cannot remove this change.

For example, choosing $ell_(∗)=2$ doubles the same marked phase interval from $omega T_(∗)$ to $2omega T_(∗)$. Along a different off-shell approach, $(a,b)=(t,c t)$ in §3 gives finite momentum $c^2 pi_(∗)$ for every $c>0$ at the same zero jet. Such paths carry no general on-shell calibration.

On an unmarked Kasner domain the map $(T,x_i) mapsto (ell_(∗) T,ell_(∗)^(1-s_i)x_i)$ pulls $g_(∗)$ back to $ell_(∗)^2g_(∗)$. It moves the marked events and can move the slab. Treating it as a gauge transformation would change this experiment. If the potentials are discarded once the medium vanishes, the scale on the fixed marked slab remains a free boundary datum. If their calibrated norm is retained, the preceding argument identifies the unique limit in its declared class. Neither interpretation assigns an Euler–Lagrange equation to the original singular density.

#pagebreak()
= A smooth continuation with different vacuum data <continuation>
Consider an independent, nondegenerate Lorentz momentum density $pi$ with fixed future and signature, reconstructing $V,g$ from it as before. Keep $Gamma$, the scalar, gauge and oscillator potentials, and introduce a scalar multiplier $r$. Take arbitrary compactly supported variations, including independent signed variations in $r$ at zero. Select $r>=0$ as the physical subset after variation. The revised density is
$ cal(L)_1=V[frac(g^(a b) Ric_((a b))(Gamma),2kappa)-frac((dd phi)^2,2)-frac(lambda F^2,4)-frac(r,2)(g^(-1)(chi,chi)+mu^2)]. $
The sign and coefficient of the material term can be tested before taking the limit. For $r>0$, the parent density $g(J,J)/(2V r)-V r mu^2/2+J^a chi_a$ has two elimination orders. Its $r$ equation gives $r=N/(V mu)$ and returns $-mu N+J^a chi_a$. Its $J$ equation gives $J_e^a=-V r g^(a b)chi_b$ and returns the displayed contact density. Hence on the future timelike, positive-density invertible branch the models have the same regular action after elimination, with $r=rho/mu^2$ and the same clock readings. These stationary eliminations require nonzero $r$.

At $r=0$ the revised action still has independent variations in every field. Its equations are $g^(-1)(chi,chi)=-mu^2$, $Gamma="LC"(g)$, $G_(a b)=kappa(r chi_a chi_b+T^phi_(a b)+lambda T^M_(a b))$, the free scalar and Maxwell equations, together with
$ partial_a J_e^a=0, quad J_e^a partial_a q=V r mu p, quad J_e^a partial_a p=-V r mu omega^2 q. $
For an open vacuum region with $r=F=dd phi=0$ the metric is Ricci-flat, $J_e=0$ and the last three equations are identities. The normalization of $chi$ survives the $r$ variation. The unit field $-g^(-1)chi/mu$ may persist as a direction with exactly zero stress because its stress is multiplied by $r$. Prepared oscillator germs on the Kasner endpoint satisfy these equations. More generally, on a sufficiently small Gaussian-time neighborhood of a smooth time-oriented Ricci-flat metric, the clock and potential functions on page 5 evaluated at Gaussian proper time, and $r=0$, give a local lift. The independent momentum and constrained clock form supply new data; the argument does not select them from bare order.

The changed-scale preparation of page 6 has $r'=rho/(ell_(∗)^2 mu^2)$. Its revised current is $ell_(∗) J$ and $r'chi'chi'=rho dd T ⊗ dd T$, the unchanged coordinate stress required by the Einstein equation. At exact zero density the revised action also admits $q=Q_0!=0$ constant, $p=0$, $mu=m+omega^2 Q_0^2/2$, $theta=mu T$ on the Kasner metric. Its contact norm is correct and all its stresses vanish. A $C^1$ calibrated positive-density lift approaching these same germs would have $u(p)=-omega^2Q_0$ in the limit; here $u(p)=0$. This incompatible equation exhibits extra labelled vacuum solutions. Stability, global continuation, generic holonomy, finite-field equivalence of different actions and empirical identification of the potential lie outside the result.

#pagebreak()
#set text(size: 11.4pt)
= Interpretation and reproducibility <evidence>
One positive-current branch reaches a genuine curved GR vacuum as a smooth limit of full solutions. The limiting metric is fixed by the full, calibrated source germs on this Kasner patch. The action evaluated directly at those endpoint germs is undefined. Distinct off-shell paths obstruct its continuous extension, even though the on-shell family is regular. The revised action cures both the constitutive degeneracy and the dust variation at the current apex by introducing an independent momentum and a scalar multiplier. It accounts for the vacuum through new variational data and admits oscillator germs excluded by limits of regular solutions.

#head[What is supplied and what is derived]
#table(columns: (1.1fr, 1.55fr), align: left, inset: 5.5pt, stroke: (x: none,y: .45pt+luma(180)), table.header([*Input or result*],[*Physical status*]), [Manifold and intrinsic order],[Proposed substrate. Interpreting order by a directed current is an additional assumption.], [Connection, fields, constitutive action, parameters and calibration],[Assumptions added to the substrate. The metric-side target and finite-slab normalization are specified for comparison.], [Positive density, timelike current and regular chart],[Within this nonempty domain the affine variation induces the metric, its Levi-Civita connection, matter coupling and clock rate.], [Exact $K=J=0$, unrevised law],[The affine action has no continuous off-shell extension in the stated class. A compatible calibrated metric can be recovered from the full limiting data.], [Independent momentum and multiplier],[New variational assumptions. Vacuum Einstein equations and the norm constraint follow in this model. Physical scales still require either the full clock data or independent metric data.])

#head[Checking the calculation]

Run `python3 -B verify.py` beside this source. It needs only the Python standard library. It checks the symmetric off-diagonal derivative, exact rational family identities and a full pointwise lift, metric-density compatibility, the tidal invariant, rank of the curvature constraints, scale changes and the extra vacuum oscillator. The admissible jet construction, compact-slab convergence and geometric identification arguments are analytic proofs in the text. No numerical time integration, formal proof of the entire theory or physical measurement enters these results. The prior clock study supplies the regular constitutive branch, and the Kasner and dust benchmarks were disclosed before the calculation. The checks and the vacuum comparison here were completed independently of other candidates. Source version AFF-VAC/CAL-1. The local evidence manifest identifies the script, source inputs and current edition by their full digests.

#bibliography("references.yml",style:"apa",title:[References])
