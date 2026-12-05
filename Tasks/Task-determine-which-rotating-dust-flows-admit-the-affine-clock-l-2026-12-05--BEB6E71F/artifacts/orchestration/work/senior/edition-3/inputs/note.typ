#let dd = math.upright("d")
#let ink = rgb("#263f4a")
#set document(title: "Which rotating dust flows can carry affine clocks?")
#set text(font: "Libertinus Serif", size: 11.4pt)
#set par(leading: 0.53em, spacing: 0.58em)
#set page(paper: "us-letter", margin: (x: 0.83in, top: 0.76in, bottom: 0.71in),
  header: [#text(size: 9pt, fill: ink)[Æther-Flow research programme · Local clock correspondence]],
  footer: context [#text(size: 9pt, fill: ink)[Scientific synthesis · Study 4 #h(1fr) #counter(page).display("1")]])
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 17pt, fill: ink)
#show heading.where(level: 2): set text(size: 13pt, fill: ink)
#let boxnote(body) = block(width: 100%, inset: (x: 9pt, y: 6pt), fill: rgb("#f1f4f4"), stroke: (left: 1.2pt + ink), body)

#text(size: 25pt, weight: "bold", fill: ink)[Which rotating dust flows can carry affine clocks?]
#parbreak()
#text(size: 10pt)[A local solution correspondence for mathematical relativity · 5 December 2026]

= Geometry and clocks from the action <maps>

A dust spacetime can solve Einstein's equations and still fail to carry the material clocks of a particular affine theory. The decisive test uses the rotation two-form on a slice transverse to the particles. With freely chosen oscillator data, this form must be the exterior product of two smooth differentials throughout a neighborhood. A signed family of constrained Einstein–dust solutions fails that test at a marked rotation zero. Allowing particles to carry one additional pair of transported scalars restores all local targets if a clock can be chosen. Two pairs are needed to preserve every externally prescribed clock.


The source adds a torsion-free connection $Γ$, a weight-one particle current $J$, scalars $θ,q,p,φ$, and a Maxwell potential $A$ to the original smooth four-manifold. Fix signature $(-,+,+,+)$, a future orientation, $Λ=0$, and positive $κ,λ,m,ω$. In units $c=ℏ=1$, set $F=dd A$, $χ=dd θ+p dd q$, $μ=m+(p^2+ω^2 q^2)/2$ and $K=κ^(-1) op("Ric")_("sym") lr((Γ))-dd φ⊗dd φ$. For a positive seed $Y$ let $d_Y=sqrt(det Y)$, $W=Y(J,J)$, $s=frac(μ^2 W,4d_Y)$, $L_0=-s$ and $P_0=∂_Y L_0$. The incremental action has density @cauchy
$ L_I=L_0 lr((Y))+P_0:(K-Y)+λ Q(P_0,F)+J^a χ_a, quad K=Y+λ T^F. $

Here $π=2P_0=s lr((Y^(-1)-frac(2J J^top,W)))$, $V=sqrt(-det π)$ and $g=V π^(-1)$. The Maxwell density is $Q=-frac(V F_(a b) F^(a b),4)$, and $T^F_(a b)=F_(a c) F_b^c-frac(g_(a b) F_(c d) F^(c d),4)$ uses $g$ to raise indices. At fixed covariant $F$, $δ_P Q=-T^F:δ P$. The shift cancels the implicit $δ P_0$ term, and the two explicit $δ Y$ terms cancel. Thus $∂_K L_I=P_0$. For compactly supported connection variations the divergence $D^a=∇_b π^(a b)$ obeys $D=5D/2$ by the traced connection equation. It follows that $∇π=0$, and torsion freedom gives the Levi-Civita connection.


Write $N=sqrt(-g(J,J))$, $u=J/N$, with velocity covector $U=u^♭$, and $ρ=frac(μ N,V)$. The explicit $J$ and $μ$ variations of $L_0$ are $μ U$ and $-N$. Together with the independent matter variations they give
$ χ=-μ U, quad u(q)=p, quad u(p)=-ω^2 q, quad ∂_a J^a=0. $

Then $u(μ)=0$, and contracting $dd χ=dd p∧dd q$ with $u$ gives $-dd μ$. Contracting $dd(-μ U)$ yields $-dd μ-μ iota_u dd U$, so the unit dust follows geodesics. Particle conservation gives $∇_a (ρ u^a)=0$. The other equations are $square_g φ=0$, $dd F=0$ and $∇_a F^(a b)=0$. The curvature shift becomes
$ op("Ric")=κ[ρ(g/2+U⊗U)+λ T^F+dd φ⊗dd φ]. $

#pagebreak()
= Reconstructing a source and choosing its clock <inverse>

Take a smooth solution of those metric and matter equations on a contractible tube of future, positive-density, single-stream dust before a caustic. Use the branch connected to $F=0$ with dust-frame $β=frac(2λ T^F lr((u,u)),ρ)≤β_*<1/16$. The predecessor study bounds the normalized derivative of the shift correction by $16β$ in this chart. Scaling $F$ by $sqrt(t)$ at fixed seed connects it to zero field for $0≤t≤1$ @cauchy. Take $Γ=op("LC")(g)$, keep $φ$, and choose a local primitive of $F$. For compatible clocks the inverse is
$ J=frac(V ρ u,μ), quad Y=ρ(g/2+U⊗U), quad V=sqrt(-det g). $
In the dust rest frame $Y$ is positive. Direct substitution gives $d_Y=frac(ρ^2 V,4)$, $W=frac(ρ N^2,2)$, $s=frac(V ρ,2)$ and $π=V g^(-1)$. The target Ricci equation recovers $K=Y+λ T^F$. These identities fix the scale of $g$. A running oscillator has phase $arg(p+i ω q)$ with derivative $ω$ in proper time, so its period establishes the time unit. At zero amplitude there is no phase reading. In length coordinates $[K]=[ρ]=L^(-4)$, $[F]=[dd φ]=L^(-2)$, $[J]=L^(-3)$, $[κ]=L^2$, $[m]=[μ]=[ω]=L^(-1)$ and $λ$ is dimensionless.


The earlier magnetic mixture weights the direct action by a fraction in $[0,1]$ denoted $η$ there. This study fixes that fraction to zero. Its signed $η$ on page 4 instead parametrizes extrinsic curvature in normalized initial coordinates. For a comoving pure magnetic field $β=frac(λ abs(B_("mag"))^2,ρ)$ equals the earlier magnetic bias $b$. The earlier $0<b≤1/8$ axial-compression result and the current $β_*<1/16$ sufficient inverse bound test different statements @magnetic. This source has no regular particle chart at exact zero current. A calibrated limit requires the extra information specified in the vacuum study @vacuum.

== A smooth oscillator chart at zero amplitude <disk>
Choose comoving labels $x$ and proper time $τ$ from the transverse slice. For a unit geodesic stream $cal(L)_u U=0$, whence $U=-dd τ+B(x)$. On oscillator state space introduce
$ z=p/sqrt(ω)+i sqrt(ω)q, quad T=frac(θ+frac(p q,2),m), quad
v+i w=z exp(-i ω T)/sqrt(μ), quad S=-T+frac(v w,2). $
Writing $dd θ+p dd q=m dd T+(p dd q-q dd p)/2$ and taking the alternating area form of the rotated, rescaled $z$ gives
#boxnote[$ -(dd θ+p dd q)/μ=-dd T-(v dd w-w dd v)/2=dd S-v dd w. $]
Indeed $μ=m+frac(ω abs(z)^2,2)$. The inverse on $v^2+w^2<2/ω$ is $μ=m/[1-ω(v^2+w^2)/2]$, $T=-S+frac(v w,2)$, $z=sqrt(μ)exp(i ω T)(v+i w)$ and $θ=m T-p q/2$. The disk coordinates stay smooth at their center. Along a solution $u(T)=1$ and $u(v)=u(w)=0$.


Taking $dd$ on the initial slice proves that an original lift requires $dd B=dd a∧dd b$. Conversely choose $v=-a+c_1$, $w=b+c_2$ and integrate the closed form $B+v dd w=dd S_0$. Choose the constants and shrink the neighborhood to lie inside the disk, off its center if running clocks are desired. Extend $S=S_0-τ$ at fixed $v,w$. The inverse chart supplies the full clock and current potential. On a nonzero rank-two patch, straightening the kernel of the closed form gives $j(x,y)dd x∧dd y$; integration in $x$ supplies potentials. An identically zero rotation also lifts. A zero where the rank changes requires the smooth neighborhood test.

#pagebreak()
= Prescribed clocks on a physical section <prescribed>

When the fields $q_0,p_0$ on the initial section are specified, their energy fixes $μ(x)$. The free current potential still absorbs an exact spatial form. Let
$ D=-μ B-p_0 dd q_0, quad dd D=-dd μ∧B-μ dd B-dd p_0∧dd q_0. $
The original action lifts precisely when $dd D=0$ on the small box. Necessity is the initial contact equation $D=dd θ_0$, and local exactness gives its converse. With one extra canonical pair the equation is $D=dd θ_0+ℓ dd σ$. Its necessary and sufficient condition is $dd D=dd a∧dd b$ throughout a neighborhood, since subtracting $a dd b$ leaves a closed one-form. A clock can pass through $p_0=q_0=0$ with independent spatial gradients. For instance, $B=0$, $q_0=x$, $p_0=y$ gives $dd D=dd x∧dd y$ even there. The bulk has a free original lift, whereas this prepared clock needs a label pair.

For a lifted initial section, the oscillator and contact along a worldline are
$ q_t=q_0 cos(ω t)+(p_0/ω)sin(ω t), quad
 p_t=p_0 cos(ω t)-ω q_0 sin(ω t), quad u(θ)=μ-p^2. $
Transport every added $ℓ,σ$. The full residual $C=dd θ+p dd q+sum_i ℓ_i dd σ_i+μ U$ annihilates $u$. Its Lie derivative is
$ cal(L)_u C=dd(μ-p^2)-ω^2q dd q+p dd p=0. $
Thus spatial contact on the initial section gives four-dimensional contact throughout the tube. The target mass conservation and $u(μ)=0$ yield $∂_a J^a=0$ with the reconstructed weight-one number current.

== Change of section and of preparation <section>
For $τ'=τ+f(x)$, the new origin has old proper time $t=-f(x)$ and $B'=B+dd f$. The same physical clock has fields $(q_t,p_t)$ there. To see how the fixed-clock test transforms, let $H=(p_0^2+ω^2 q_0^2)/2$ and $G=(p_t q_t-p_0 q_0)/2$. Harmonic rotation preserves $(p dd q-q dd p)/2$ at fixed $t$. Its time component is $H dd t$. Consequently
$ p_t dd q_t-p_0 dd q_0=dd G+H dd t, quad D'-D=-dd(m f+G). $
Both $dd D$ and $dd B$ survive physical transport to the new section. Holding numerical initial readings fixed while resetting a spatially varying time origin generally specifies new clocks. In that experiment $D'-D=-μ dd f$, whose derivative can be nonzero when the energy varies.

A coordinate change or passive relabeling transports all fields, clock identities and paths together. Electromagnetic potential gauge and constant shifts of $θ$ preserve measured contact. A gradient-only scalar probe permits constant shifts in $φ$. Different phase or amplitude at a fixed event can be read by a clock probe. For fixed $g,ρ,u$, changing $μ$ changes the counted particle flux $J=frac(V ρ u,μ)$. A projection to geometry alone therefore has physically distinguishable lifts.

#pagebreak()
= An Einstein–dust solution that has no original lift <torus>

On a flat $2π$-periodic three-torus take $κ=1$, constant scalar initial data with zero normal derivative, and zero electromagnetic field. With future unit normal $n$ and $k=-frac(1,2) cal(L)_n h$, prescribe $k=-I+L$ with the only nonzero extra components and their symmetric partners
$ L_(x z)=η sin(y) lr((1-cos(z))), quad L_(y z)=-η sin(x) lr((1-cos(z))), quad |η|≤1/8. $
The Hamiltonian constraint gives the normal energy $E=[(op("tr")k)^2-abs(k)^2]/2$. The momentum constraint gives $P_i=∂^j k_(j i)-∂_i op("tr")k$. Substitution gives
$ E=3-η^2 lr((1-cos(z)))^2 lr((sin^2(x)+sin^2(y))), quad
 P=η sin(z) lr((sin(y),-sin(x),0)). $
Since $E≥23/8$ and $abs(P)^2≤1/32$, the dust solution $v=P/E$, $ρ=E-abs(P)^2/E$ has $abs(v)^2≤2/529$, $ρ≥527/184$, and $u=(n+v)/sqrt(1-abs(v)^2)$. The constrained smooth compact data have a short-time Einstein–dust development by Theorem 2.1 and Corollary 2.2 of #cite(<cbf>, form: "prose"). The zero field and scalar gradient solve the remaining field equations. With $β=0$ the curvature shift is the identity.

Use the oriented volume $ν=dd x∧dd y∧dd z$ and define $iota_X ν=dd B$. Here $B=P^♭/f$ with $f=sqrt(E^2-abs(P)^2)$. The first nonzero term at the marked origin is $B=(η/3)(y z dd x-x z dd y)+O(abs(x)^4)$, using $abs(x)$ for coordinate distance. Therefore
#boxnote[$ X(0)=0, quad D X(0)=(η/3)op("diag")(1,1,-2), quad det D X(0)=-2η^3/27. $]
The determinants at $η=-1/8,0,+1/8$ are $+1/6912,0,-1/6912$. At $η=0$, $B=0$ and a constant nonzero disk point with $S=-τ$ gives a running original clock. For either nonzero sign the following obstruction applies at the marked event.

If $dd B=dd a∧dd b$, then $X(a)=X(b)=0$. At a zero, differentiation shows that $dd a$ and $dd b$ annihilate every column of $D X$. If either covector is nonzero, its kernel is a plane. If both vanish, differentiating their exterior product gives $D X=0$. Thus an invertible derivative excludes a one-pair representation through that zero. This necessary condition is due to #cite(<graham>, form: "prose"). #cite(<deng>, form: "prose") give the determinant test on p. 429. The gravitational constraints, oscillator correspondence and timed discrimination give its application here. A singular derivative alone leaves the factorization open.

The qualified finite target states precisely this product-rule implication in real triples. Write $a,b$ for the covector components, $w≠0$ for the volume weight, $d_i$ for its derivative and $A_i,B_i$ for arbitrary covector-derivative triples. If $w(a times b)=0$, then the determinant of the three columns $d_i lr((a times b))+w(A_i times b+a times B_i)$ vanishes. The columns need no Hessian symmetry in the finite statement. At a zero a relabeling conjugates the derivative and a volume change $ν↦h ν$ scales it by $1/h$. Their combination preserves rank. With the same congruence, changing proper-time section preserves $dd B$. The separate kernel proof has only this finite target.

#pagebreak()
= How many transported pairs must a particle carry? <pairs>

The regular gravitational inverse and the positive constrained example on page 4 locate the failure in a material postulate. Extend the current density by
$ J^a sum_i ℓ_i ∂_a σ_i. $
Variation in $ℓ_i$ gives $u(σ_i)=0$. Variation in $σ_i$ gives $∂_a (J^a ℓ_i)=0$, hence $u(ℓ_i)=0$. The contact becomes $dd θ+p dd q+sum_i ℓ_i dd σ_i=-μ U$. The additional term has no metric, connection or curvature dependence at fixed current and supplies no direct stress. Its exterior derivative has zero contraction with $u$ by transport. The geodesic force law, oscillator rate, mass stress, scalar equation and optical cone persist. These labels extend the assumed material action. Variational fluid labels and generalized-potential completeness have precedents in #cite(<brown>, form: "prose") and #cite(<yoshida>, form: "prose").

*If a clock may be chosen,* integrate $B_z$ in $z$ to write $B=dd S+a dd x+b dd y$. The arbitrary function of $x,y$ in $S$ adjusts $a$ at the central point. Set $v=-a$, $w=x+c$ and choose an interior disk point for the clock there. After shrinking the box one may keep the entire chart at nonzero amplitude. A single new pair $σ=y$, $ℓ=-μ b$ supplies the remaining term in $B=dd S-v dd w-(ℓ/μ)dd σ$. The nonzero signed family already rules out zero extra pairs. Thus the least number that works for every target with some freely chosen running preparation is one.

*If a clock is prescribed,* integrate $D_z$ to obtain $θ_0 lr((x,y,z))=integral_(z_0)^z D_z lr((x,y,t)) dd t$. Then take $σ_1=x$, $σ_2=y$, $ℓ_1=D_x-∂_x θ_0$, and $ℓ_2=D_y-∂_y θ_0$. These give two transported pairs for arbitrary $q_0,p_0$. To test necessity, prescribe on the same rotating target
$ q_0=frac(A sin(ψ),ω), quad p_0=A cos(ψ), quad A>0, $
with a spatially varying smooth phase, for example $ψ=x+y z$. The mass per particle $μ=m+A^2/2$ is constant and $p_0 dd q_0=dd h(ψ)$ with $h(ψ)=(A^2/ω)(ψ/2+sin(2ψ)/4)$. Therefore $dd D=-μ dd B$. A single added pair would factor this two-form at its nondegenerate zero, which the determinant excludes. There is also an explicit two-pair solution on this target. Since $B_z=0$, take $θ_0=-h(ψ)$, $σ_1=x$, $σ_2=y$, $ℓ_1=-μ B_x$ and $ℓ_2=-μ B_y$. This preserves the measured initial clocks, their subsequent oscillator histories and their number flux on the unchanged constrained geometry.

These sharp counts concern universality within this extension class. Particular preparations can need fewer pairs, as the original and one-pair tests on pages 2–3 show. Transport failure, additional force or stress, or a discrepancy in the prescribed readings or number flux would defeat the corresponding physical claim. A probe measuring the labels themselves would add an observable to the comparison.

#pagebreak()
= Comparing neighboring clocks on finite squares <timing>

Use the identified dust worldlines and clocks with known nonzero amplitudes, calibrated phases and period. In geometric optics the Maxwell symbol acting on polarization $a_b$ is $k^2 a_b-k_b lr((k dot a))$. Nonzero transverse polarizations modulo gauge require $g^(-1) lr((k,k))=0$. In comoving coordinates write $g=-(dd τ-B)^2+γ_(i j)dd x^i dd x^j$ with positive $γ$. Future light exchange between neighboring worldlines takes times $sqrt(γ(dd x,dd x))±B(dd x)$ to first order for the two orientations. Half their difference gives the infinitesimal midpoint offset. Transporting such comparisons around an oriented material loop gives $H=integral.cont B=integral_S dd B$ in the neighboring limit @minguzzi. Clock zero resets leave the closed integral invariant.


An actual finite array measures a sum of local exchanges. If the error on a link of length $l_k$ relative to its line integral is at most $C l_k^2+e_k$, then a square of perimeter $8r$ and maximum spacing $h$ incurs at most $8r C h+sum_k e_k$. Add orientation, position, phase, clock drift and geometry calibration errors to the total per-loop budget $δ$ as appropriate. The link bound requires independent calibration on the actual paths. Travel by one pulse around a finite moving loop also depends on the changing spatial metric.

Choose material squares normal to $e_i$ with side $2r$, $0<r≤1/4$, centered at $±r e_j$ and with a common positive orientation. The nine entries of
$ M_(i j)=[H_i lr((r e_j,r))-H_i lr((-r e_j,r))]/(8r^3) $
compare eighteen offsets. An off-diagonal square lies in the central plane of its normal, where the tangential pullback of $B$ vanishes. For the positive $x$ face only its two $y$ edges contribute. Reflection gives the opposite face, $x,y$ symmetry gives equal slopes, and closure of $dd B$ gives the $z$ slope. In the signed family
$ M=a_r op("diag")(1,1,-2), quad
a_r=η lr((frac(sin(r),r)))^2 frac(1,2r) integral_(-r)^r (dd t)/(f(r,t,r)). $
On these edges $3-E≤η^2r^6/2$, $abs(P)^2≤2η^2r^4$ and $2<f≤3$. These imply $0≤1/f-1/3≤η^2 r^4/6$. With $1-r^2/3≤(sin(r)/r)^2≤1$, they yield $abs(a_r-η/3)≤abs(η)r^2/9≤r^2/72$. An offset error $δ$ adds $δ/(4r^3)$ to any entry and at most $3δ/(4r^3)$ in Euclidean operator norm. At $η=r=1/8$, direct edge integration gives $H_x^+=0.000323829033246$ and $a_r=0.0414501162555$. Negative $η$ reverses the readings. All vanish at zero. These are calculated proper-time offsets in the specified normalized array.

The symmetry marker fixes the exact zero of the reference. On a general preparation the array needs the full derivative in the calibrated chart and a demonstrated zero. For example, on $1+x>0$ the field $X=(1+x,y,-2z)$ comes from the two potentials $a=y/(1+x)$, $b=z(1+x)^2$. Its derivative is invertible at the origin, where $X$ itself is nonzero.

#pagebreak()
= The same offsets can hide a different central flow <cutoff>

For any finite set of the stated positive radii choose $0<s<min(r_("min"),1/8)$. In the torus initial data replace $k=-I+L$ by $k'=-I+χ_s L$. A smooth radial cutoff is zero within radius $s/2$, equals one outside radius $s$, and satisfies $abs(∇χ_s)≤4/s$. One construction convolves a linear ramp rising on $[5/8,7/8]$ with a nonnegative smooth unit-mass kernel supported in $(-1/8,1/8)$ in the dimensionless radial variable. The constraints now give $E'=3-χ_s^2 lr((L_(x z)^2+L_(y z)^2))$ and $P'=χ_s P+L∇χ_s$. In the ball of radius $s$, $abs(P)≤abs(η)s^2/2$ and $norm(L)≤abs(η)s^3/2$ give $abs(P')≤5abs(η)s^2/2$. Outside, the original positivity and timelike bounds apply. Hence the new matter assignments give another constrained smooth development at $β=0$.

In the inner ball $B'=0$, so a spatially constant running clock and a constant initial current potential give a lift there. Of the 72 edge traversals in the eighteen offset squares, twelve run along coordinate axes, on which $L=P=P'=0$. The other sixty remain at distance at least $r$. Thus the ideal offsets of the two constrained preparations agree edge by edge at every sampled radius. The three centered squares, if included, also avoid the changed ball on their boundaries. This proves that these finite readings alone cannot distinguish original liftability near the marked event. Liftability of the changed data across the cutoff annulus or on a single region containing the entire clock network remains an open, separate question.

== An independently bounded derivative can separate the preparations <threshold>
Let $K_2,K_3$ bound *individual* second and third spatial partial derivatives of $X$ throughout the regions swept by all averaged squares, contained in the cube of half-width $2r$ about the proposed center $c$. Each difference is an average of $∂_j X_i$ over three centered intervals, including repeated directions. One symmetric average costs no more than $K_3 r^2/6$ by Taylor's theorem. A central square averages twice. For the measured derivative $A$ and central estimate $Z_i=frac(H_i lr((c,r)),4r^2)$ this gives
$ norm(A-D X(c))≤ε_J=3K_3r^2/2+3δ/(4r^3), $
$ norm(X(c)-Z)≤ε_X=sqrt(3)(K_2r^2/3+δ/(4r^2)). $
If a known zero is within distance $d$ and $D X$ varies there by at most $V_d$, a sufficient threshold is $s_A>ε_J+V_d$, where $s_A$ is the smallest singular value of $A$. Without a previously located zero use a closed ball of radius $R$, an independent bound $V_R$ on variation of $D X$ from its central value, $e=norm(Z)+ε_X$ and $E_*=ε_J+V_R$. If $s_A>E_*$ and $e≤(s_A-E_*)R$, the map $x↦x-A^(-1) X(x)$ takes the ball into itself with Lipschitz constant at most $E_* /s_A<1$. Its unique fixed point is a zero at distance at most $e/(s_A-E_*)$, with smallest derivative singular value at least $s_A-E_*$. This argument locates a zero and tests its rank on the same neighborhood.

#pagebreak()
= Resolution at the matched radius <numbers>

At $abs(η)=r=1/8$, the cutoff field has $∂_z X'_z lr((0))=0$ but the common measured ideal slope is $-2a_r$. The scalar averaging bound then forces any upper bound on its third partial derivatives to satisfy
$ K_3≥(4abs(η)/(3r^2))(sin(r)/r)^2≥146689/13824>10.61. $
The last inequality uses $sin(r)/r≥1-r^2/6$. The unmodified reference on the complete sampling cube has $K_3≤208922833/2500000000<0.084$. A justified upper bound below the cutoff's lower bound rules out this competitor. Excluding all possible lifts in an actual observation requires the full zero and derivative conditions on page 7.

The following are conservative bounds for the unmodified reference with $abs(η)=1/8$, $δ=10^(-8)$, and search radius $R=1/32$. The interval calculation uses exact rational enclosures for sines and cosines on each sampling cube and fourth-order Taylor coefficients at every possible center. It obtains $f$ and $B$ recursively from $f^2=E^2-abs(P)^2$ and $f B=P$. An independent evaluation using a binomial series for the inverse square root gives the same displayed bounds. Both methods apply to the specified preparation. For physical data, derivative bounds need independent evidence.

#align(center)[#table(columns: (auto,auto,auto,auto,auto), align: (left,right,right,right,right), inset: (x: 8pt, y: 4pt), stroke: (x: none,y: 0.4pt+luma(185)),
[Half-side $r$], [$K_2$ upper], [$K_3$ upper], [Zero distance upper], [Singular value lower],
[$1/16$], [0.010421], [0.083369], [0.001232], [0.04038],
[$1/8$], [0.020870], [0.083570], [0.010161], [0.03749])]
On the search ball $V_R≤0.000244084$. At the matched radius $ε_J≤0.001962492$ and $ε_X≤0.000190500$. Symmetry gives $X(c)=0$ in the reference, so even the worst allowed central readings satisfy $norm(Z)≤ε_X$, and $s_A≥1/24-ε_J$. The zero-finding inequality holds with the tabulated margin. The zero-rotation control correctly yields no positive singular-value bound. These are synthetic enclosures. An unknown experimental flow supplies neither its placement and orientation nor its derivative bounds merely by matching these offsets.

The study gives a local conditional correspondence for the specified strengthened action and a counterexample to its unrestricted local converse. The cutoff, which is the Director's construction, limits the converse inference from finite timing data. The two independently derived candidates and their separate first scientific reviews are indexed with the exact source versions in the accompanying synthesis record. The executable check independently tests the inverse seed, disk, reslicing, signed rotation jet, face integrals and interval estimates. The finite formal proof, its kernel and independent scientific review, the integrated article and its readers, and local source and knowledge registration each have a separate owner. The argument supplies no global potentials, continuation through caustics or strong-field folds, empirical timing measurements, or derivation from the bare ontology.

#pagebreak()
= Sources and reproducibility <sources>

The original affine action, positive-density chart and vacuum boundary are project results. The classical Clebsch determinant obstruction, variational fluid labels, Einstein–dust Cauchy theorem and frame-relative synchronization are cited at their points of use. For the mathematical test, the chronology runs from the previously known singular-zero condition to the gravitational initial data, the two different clock preparations, the minimal label counts and the clock-resolution test.

The companion files `check_synthesis.py` and `calculation.json` sit beside the edition directory in the senior assignment. With Python 3.12 the command `python -I -B check_synthesis.py` regenerates the JSON. The finite quadrature is floating-point. Exact rational recurrences supply the displayed derivative enclosures, determinant values and sharp comparison lower bound. The source and decision index records the signed candidates, first reports, qualified finite statement, Director cutoff, exact versions, collaboration snapshot and native PDF review.

#show bibliography: set text(size: 9.7pt)
#bibliography("references.bib", style: "apa", title: [References])
