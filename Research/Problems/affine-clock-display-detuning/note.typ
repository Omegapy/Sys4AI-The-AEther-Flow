#set document(title: "Two material clocks at one light arrival", author: (), date: datetime(year: 2026, month: 12, day: 1))
#set page(paper: "us-letter", margin: (x: 0.90in, top: 0.74in, bottom: 0.75in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11.4pt, lang: "en", fallback: false)
#show math.equation: set text(font: "New Computer Modern Math")
#set par(justify: false, leading: 0.62em, spacing: 0.72em)
#set heading(numbering: "1.")
#show heading.where(level: 1): set text(size: 17pt)
#let ink = rgb("#304b60")
#let takeaway(body) = block(inset: (left: 10pt, rest: 6pt), stroke: (left: 1.35pt + ink), body)

#text(size: 24pt, weight: "bold")[Two material clocks at one light arrival]
#v(2pt)
#text(size: 13pt, fill: ink)[Spring detuning and the distinction between proper time and a displayed tick]
#v(2pt)
#text(size: 9.5pt)[Æther-Flow research program · Classical gravitation and mechanics · 1 December 2026]

*Abstract.* A single receiver carries two spring-driven displays, arms both counters on the same scalar-field slice, and reads them when the leading edge of a light pulse arrives. We construct two affine matter theories with the same expanding spacetime, particle current, stored mechanical energy and linear light front. Both displays count 128 upward crossings in the minimally coupled theory. A scalar-dependent change to the equations of motion gives 125 on the first display and 131 on the second. These integers hold for every allowed independent choice of spring detuning, starting phase, fixed mark and stop error. The count follows from a uniform bound on the positions and directions of the crossings. Even a minimally coupled detuned display can tick at unequal intervals of proper time. The construction tests what one gravitational and optical history determines once the dynamics of the measuring matter are specified.

= What the receiver measures <experiment>
A spacetime metric assigns a proper time to a timelike worldline. To read that time from an apparatus, one needs an equation of motion and a prescription for recognizing a tick. Here two devices ride on each particle of an ideal homogeneous dust. Each has a spring-driven carrier with displacement $q$ and a moving display with displacement $Q$. An ideal counter records one tick whenever $Q$ crosses its own fixed mark upwards. One comoving receiver reads displays A and B on the same particle. Its two channels may register slightly early or late relative to a single optical arrival.

The original Æther-Flow proposal postulates a smooth four-dimensional arena and an intrinsic order of change whose mathematical type remains open. Earlier studies found that local symmetries of a regular flow can prevent it from selecting a unique light cone, and that a nondegenerate perfect fluid can select an observer which Minkowski vacuum alone cannot select invariantly. A third study kept a propagating scalar mode through a Ricci rank change in a chosen affine theory. A fourth obtained different polarized arrivals on a common expanding magnetic background. Here the optical law is held fixed. We ask whether the *clock readings* still depend on the law assigned to the material.

#takeaway[The ordered pair of readings is $(128,128)$ or $(125,131)$, according to the law, across the complete stated tolerance range. Section 6 locates every possible upward crossing. Section 7 shows how a larger timing allowance can move the stop past one of them.]

#pagebreak()
= Reconstructing the metric on a regular branch <metric>
To give the source a physical model we introduce an orientation, a torsion-free affine connection $Gamma$, a real scalar $phi$, and a future-directed vector density $J^a$ of weight one. The fields also include a potential $ell$ for particle conservation, an electromagnetic potential $cal(A)_a$, and canonical coordinates and momenta $(q_j,p_j,Q_j,P_j)$ for each species $j=A,B$. The indices run over four spacetime coordinates. Use $c=8pi G=1$, signature $(-,+,+,+)$ and a positive constant vacuum energy density $V$. Let $s_a=partial_a phi$, $K_(a b)=R_((a b))(Gamma)-s_a s_b$, and $F=d cal(A)$. The source law uses two specific internal energies $E_A,E_B$, defined by the springs in section 5. Set $mu=m+E_A+E_B$ and $Delta=E_B-E_A$, where $m$ is the bare mass per particle.

We import a generator from Einstein gravity, a minimally coupled scalar and massive dust. At fixed $K,J,mu$ take the stationary value of the following density over a Lorentzian metric $g$ on which $J$ is timelike,
$ cal(B)(g) = sqrt(-det g) (g^(a b) K_(a b)/2-V) - mu sqrt(-g_(a b)J^a J^b). $
The stationary metric will be denoted by $h$. To find it, set $D=sqrt(-g_(a b)J^a J^b)$, $u^a=J^a/D$, and $rho=mu D/sqrt(-det g)$. At fixed current, $delta D=D u_a u_b delta g^(a b)/2$. Stationarity under inverse-metric variation therefore gives
$ K_(a b)=(g^(c d)K_(c d)/2-V)g_(a b)+rho u_a u_b. $
Taking the trace and using $u^a u_a=-1$ yields $g^(a b)K_(a b)=4V+rho$. Thus $K_(a b)=A g_(a b)+rho u_a u_b$, where $A=V+rho/2$ and $B=V-rho/2$.

In the rest frame of $u$, the four entries of $K$ are $(-B,A,A,A)$. Define the source quantities $M=-K_(a b)J^a J^b$ and $v_a=K_(a b)J^b$. Then $M=B D^2$, $v_a=B D u_a$ and $det K=A^3 B det g$. These relations turn the stationary equation into a scalar inversion followed by a rank-one subtraction,
$ mu sqrt(frac(M,-det K))=frac(rho,A^(3/2)), quad D=sqrt(M/B), quad
 h_(a b)=frac(1,A)(K_(a b)-frac(rho v_a v_b,M B)). $
Choose $K$ Lorentzian, $M>0$, $mu>0$, and the image of $0<rho<2V$ in this scalar equation. The derivative of $rho/A^(3/2)$ is $(V-rho/4)/A^(5/2)>0$ there, so the inverse is unique. Both $M$ and $-det K$ have density weight two, $D$ has weight one, and $rho$ is a scalar. Substituting gives the stationary density $Phi=sqrt(-det h) B$. At $rho=2V$ the time eigenvalue of $K$ vanishes and this inverse ceases to apply. The affine fluid action in Eq. (33) of #cite(<affine>, form: "prose") supplies a precedent for combining Ricci curvature with a matter current. The two clocks and their couplings here are additional choices.

#pagebreak()
= Varying the loaded source before preparing the clocks <variation>
Construct the two full source densities using $h,D,u$ as the algebraic functions just obtained. The scalar response uses a fixed normalization $s_c>0$, $x=(u^a s_a/s_c)^2$ and $f(x)=x(x-1)^2/(1+x)^3$. With $gamma=0$ or $1/2$, the densities are
$ cal(L)_gamma = Phi + J^a (partial_a ell + sum_(j=A,B) (p_j partial_a q_j+P_j partial_a Q_j)) + C, $
$ C=-gamma Delta D f(x) - frac(sqrt(-det h),4) F_(a b)F^(a b). $
Indices on $F$ are raised with $h$. Every term has weight one. The stationary generator has partial derivatives $Phi_K^(a b)=frac(sqrt(-det h) h^(a b),2)$, $Phi_(J^a)=mu u_a$ and $Phi_mu=-D$. Its stationarity removes variations of its auxiliary metric in $Phi$. The extra term $C$ has its own dependence on that metric. In particular its deformation contributes
$ -gamma (D f delta Delta+Delta f delta D+Delta D f' delta x), $
where $delta x=2(u^a s_a)(s_b delta u^b+u^b delta s_b)/s_c^2$. The Maxwell term supplies its usual stress multiplying $delta h_(a b)$ and its field equation from $delta F$. Its metric derivative is quadratic in $F$.

Use subscripts on $C$ for derivatives in the independent slots $(K,J,s,mu,Delta,F)$. Write $Pi^(a b)=Phi_K^(a b)+C_(K_(a b))$ for the *full* curvature momentum. Compactly supported variation of the torsion-free connection in the symmetric Ricci tensor gives
$ nabla_c Pi^(a b) - (delta_c^a nabla_d Pi^(b d)+delta_c^b nabla_d Pi^(a d))/2 =0 . $
Contracting $c$ with $a$ in four dimensions gives $nabla_d Pi^(b d)=0$ and hence $nabla_c Pi^(a b)=0$. The scalar equation is $partial_(a) lr((-2Pi^(a b)s_b+C_(s_a)))=0$, with $C_(s_a)=-2gamma Delta D f' (u^b s_b)u^a/s_c^2$. Current potential and current variations give $partial_a J^a=0$ and $mu u_a+C_(J^a)+partial_a ell+sum_(j) lr((p_j partial_a q_j+P_j partial_a Q_j))=0$. The current derivative is a covector. These signs agree with the current-density fluid variation of #cite(<fluid>, form: "prose"), Eqs. (2.5)–(2.8).

Let $sigma_A=-1$ and $sigma_B=1$. Either canonical pair $(z,k)=(q_j,p_j)$ or $(Q_j,P_j)$ obeys
$ u^a partial_a z=b_j partial_k E_j, quad u^a partial_a k=-b_j partial_z E_j,
 quad b_j=1-C_mu/D+sigma_j gamma f. $
Indeed $partial_(E_j)(Phi+C)=-D+C_mu-sigma_j gamma D f$, and integrating the canonical term by parts uses current conservation. Contraction with the two energy gradients cancels pairwise, so each $E_j$ is conserved. When both have the same value and $F=0$, the corrections $C_K,C_J,C_s,C_mu$ vanish. The derivative $C_Delta=-gamma D f$ still acts with opposite signs on the two clocks. Imposing $Delta=0$ before varying would erase precisely the effect being tested.

#pagebreak()
= The shared solution and its first light arrival <arrival>
Prepare each device from $(q,Q,p,P)=(0,0,1,1/2)$ in the chosen momentum unit. The energy is $5/8$ for every allowed spring. Advancing the complete seed with its own Hamiltonian to its chosen start phase preserves that energy. Thus $m=3/4$ gives $mu=2$, including $5/4$ stored in the pair. Apply this preparation homogeneously and set the background $F=0$. The connection preserves the weight-one density $sqrt(-det h) h^(a b)$. Let $N^a_(c d)$ be its difference from the Levi-Civita connection of $h$, and put $T_c=N^d_(c d)$. Subtract their density derivatives and cancel the positive volume density to obtain
$ N^a_(c d) h^(d b)+N^b_(c d) h^(a d)-T_c h^(a b)=0 . $
Contraction with $h_(a b)$ gives $(2-4)T_c=0$. The trace term drops out, leaving ordinary metric compatibility. Torsion-free uniqueness now gives the Levi-Civita connection. The scalar is massless. Trace reversal of the stationary relation gives
$ G_(a b)(h)+V h_(a b)=s_a s_b-h_(a b) s^2/2+rho u_a u_b, quad s^2=h^(a b)s_a s_b. $
The stored energy enters the dust stress. A change of the energy difference can restore $C_K,C_J,C_s$ even at fixed total energy. The elimination on the equal-energy solution does not establish common gravity for such preparations.

Take the spatially flat three-torus of coordinate side four with $dif s^2=-dif t^2+a(t)^2 dif bold(x)^2$, $V=3$, $J^0=3/2$ and $J^i=0$. The numerical example measures time in units of $(V/3)^(-1/2)$ and distance in the corresponding light-travel unit. Now $D=3/2$, $u=partial_t$, and $t$ is the material observer's proper time. With $y=a^3$ and $y(0)=1$, the dust density is $rho=3/y$. The scalar equation gives $y dot(phi)=s_c=sqrt(3/2)$, so increasing $phi$ defines a physical order on this solution. For $H=dot(a)/a$ the positive root of $3H^2=3+rho+dot(phi)^2/2$ and its integral are
$ H=1+frac(1,2y), quad dot(y)=3(y+1/2), quad y(t)=frac(3 exp(3t)-1,2). $
Differentiation gives $dot(H)=-(rho+dot(phi)^2)/2$. The remaining current equation is the quadrature $dot(ell)=mu-sum_(j) lr((p_j dot(q)_j+P_j dot(Q)_j))$, since $u_0=-1$. Its solution and the internal trajectories can differ between laws. The metric, connection, current, scalar, stored energies and stress coincide.

A linear electromagnetic disturbance about $F=0$ has zero first-order stress, so a pure transverse probe preserves this background. The source gives $d F=0$ and $partial_(a) lr((sqrt(-det h) F^(a b)))=0$. In conformal time $dif eta=frac(dif t,a)$, the powers of $a$ cancel in the four-dimensional Maxwell action. A right-moving transverse potential $cal(A)_2=g(x^1-eta)$ solves the wave equation. Take a smooth profile supported in $[-1/20,0]$, with nonzero field arbitrarily near its front, and repeat it every four units. It carries positive quadratic energy wherever its field is nonzero. Place the receiver at comoving distance
$ chi=integral_1^2 frac(2a,2a^3+1) dif a approx 0.40918939, quad t_r = frac(1,3) ln(17/3). $
Indeed $chi=integral_0^(t_r) frac(dif t,a)$ gives $a=2$, $y=8$. Since $0<chi<t_r<1$, the front from zero reaches the receiver before any periodic copy. The boundary of support can have zero amplitude at the event itself. The detector model assigns a finite timing tolerance to that ideal arrival.

#pagebreak()
= The two modes of a measured displacement <dial>
Each dial both moves and exerts a force on its carrier. In seed momentum units the physical Hamiltonian is
$ E_j=frac(p_j^2+P_j^2,2)+frac(omega^(2) (q_j^2+Q_j^2),2)
       +frac((r_j^2-1)omega^(2) (q_j-Q_j)^2,4), quad r_j=2+delta_j. $
The positive fundamental angular frequency $omega$ is the same for both devices. The independent spring offsets obey $abs(delta_j)<=1/256$, so $r_j>1$ and the coupling stores positive energy. The quantities $omega q,omega Q,p,P$ have the same units, and $r_j$, the phase, and the scalar response $f$ are dimensionless. Denote by $U_j$ the internal time in which this Hamiltonian generates the motion. Set $U_(j) (0)=0$ at arming. On the prepared solution $x=1/y^2$ and
$ frac(dif U_j,dif t)=b_j=1+sigma_j gamma f(1/y^2). $
For $0<=x<=1$, $f'(x)=(1-x)(1-5x)/(1+x)^4$ puts the maximum $2/27$ at $x=1/5$. Both rates are positive. At arming $f(1)=f'(1)=0$, so both laws agree in instantaneous rate and first rate derivative. With a constant scalar gradient equal to zero, $f(0)=0$ also recovers the minimal rate.

Put $c_1=(q+Q)/2$ and $c_2=(q-Q)/2$ for one device. The additional spring exerts $-frac((r^2-1)omega^(2) (q-Q),2)$ on the carrier and the opposite force on its display. Adding and subtracting the accelerations in $U$ gives frequencies $omega$ and $r omega$. At the seed their modal velocities are $3/4$ and $1/4$. A preparation advances *both* modes by the same internal time, equivalently by $alpha$ fundamental cycles. Write $theta=2pi alpha+omega U$ for the slow phase. The solution is
$ omega q=frac(3sin theta+sin(r theta)/r,4), quad omega Q=frac(3sin theta-sin(r theta)/r,4), $
$ p=frac(3cos theta+cos(r theta),4), quad P=frac(3cos theta-cos(r theta),4). $
The fast phase already equals $2pi r alpha$ when the counter is armed. Each preparation uses its actual detuning in both modes. It is held fixed when comparing the two laws.

The mark $h_j$ is a *physical displacement* and stays fixed during a run. Write $e_j=omega h_j$ in the seed momentum unit. For each species choose
$ alpha_j in [3/20,7/20], quad abs(e_j)<=1/20, quad abs(t_j/t_r-1)<=1/2500. $
The three errors and the two detunings may be chosen independently. Here $t_j$ is that channel's actual stop on the receiver worldline. A tick is an increasing zero of $X(theta)-e_j$, where $X=omega Q$. Since $b_j>0$, counting its rising crossings in $theta$ or in proper time gives the same result. At resonance $r=2$ the dial becomes $X=sin(theta)(3-cos(theta))/4$. For every allowed detuning and fixed mark, section 6 places one rising crossing in the narrow window around each integer value of the slow phase in cycles. The threshold can move that crossing to either side of the integer.

#pagebreak()
= Counting every upward crossing <counts>
Let $z=theta/(2pi)$ be the slow phase in cycles. A zero of $X-e$ requires
$ abs(sin theta) <= frac(4 abs(e)+1/r,3) <= frac(597,2555). $
Take windows of half-width $w=1/26$ cycles about each integer and half-integer. At an edge $abs(sin theta)=sin(pi/13)>597/2555$, as follows from $sin v>=v-v^3/6$ and $3.14<pi<22/7$. Between windows the slow sine dominates both the fast term and the mark, so the two edges of each window have opposite signs. Throughout an integer window $cos theta>1/2$, and throughout a half-integer window $cos theta< -1/2$. The derivative $X'=(3cos theta-cos(r theta))/4$ has the corresponding strict sign. Continuity and monotonicity therefore give exactly one transverse root in each window. Only integer windows give upward events. Thus each cell from $n-1/2$ to $n+1/2$ contains exactly one rising event, in the window about $n$. The proof allows any accumulated fast-phase slip. A one-turn interval with other endpoints can contain zero or two rising events, as section 8 demonstrates.

Arming at $z=alpha in [3/20,7/20]$ leaves the zeroth rising window behind. The fundamental frequency is calibrated by $frac(omega t_r,2pi)=513/4$. Writing $W=integral_0^(t_r) f(1/y^2) dif t$, the scalar-dependent law gains or loses $S=(513/8)W/t_r$ cycles relative to the minimal one. Substitution of $dif t=frac(2 dif y,3(2y+1))$ gives
$ W=integral_1^8 frac(2(y^2-1)^2,3(2y+1)(y^2+1)^3) dif y
=frac(6,125)ln frac(578,585)+frac(73,375)(arctan frac(1,2)+arctan frac(1,5))-frac(1309,12675). $
For example, a primitive has logarithmic part $12 ln(y+1/2)/125-6 ln(1+y^2)/125$, angular part $73 arctan(y)/375$, and rational part $(11y^3-8y^2+21y+12)/(75(1+y^2)^2)$. Clearing the denominator of its derivative leaves a polynomial of degree at most six to test against zero. Seven exact zeros at $y=1$ through $7$ prove the derivative identity. For $ln x$, set $u=(x-1)/(x+1)$ and sum $2u^(2k+1)/(2k+1)$ for $k=0$ through $95$. The geometric tail bound $2 abs(u)^193/(193(1-u^2))$ is below $3 dot 10^(-32)$ for both $u=-7/1163$ and $7/10$. For each inverse tangent use its argument in place of $u$, alternate the signs and omit the factor two. The first omitted magnitude is at most $(1/2)^193/193<5 dot 10^(-61)$. Dividing the positive bounds for $W$ and $t_r$ gives $2.753878223195834<S<2.753878223195835$, with enclosure width below $5 dot 10^(-32)$ cycle. #link("arithmetic/programs/timing.py")[Original timing certificate.]

Near reception the rate is at most $99/98$, as section 7 shows. Adding an independent stop displacement of at most $(513/4)(99/98)/2500$ cycles to the initial phase and the ideal advance gives the following outward bounds. A stop between $N+w$ and $N+1-w$ has passed exactly the upward windows $1$ through $N$.

#align(center)[#table(columns: (auto,auto,auto), stroke: none, inset: (x: 8pt,y: 3pt),
table.hline(), [*Law and display*], [*Stop phase in cycles*], [*Ticks*], table.hline(),
[Minimal, A or B], [$[128.3481765,128.6518235]$], [128],
[Scalar-dependent, A], [$[125.5942983,125.8979453]$], [125],
[Scalar-dependent, B], [$[131.1020547,131.4057017]$], [131], table.hline())]

These intervals exclude an upward endpoint or a grazing event. A downward event is admissible. With exact resonance, zero mark, $alpha=1/4$ and no stop shift, the minimal clock ends precisely at the downward crossing $z=128.5$. Its 128 upward crossings are unaffected. The same nominal settings give $(125,131)$ under the scalar-dependent law. Thus both singleton predictions are attained, and even independent uncertainty about the preparations across theories cannot make them overlap.

#pagebreak()
= How large a timing error can the count tolerate? <sensitivity>
Let $epsilon$ be a common upper bound on the independent relative stop errors, leaving the physical light arrival, detunings, phases and marks unchanged. If $abs(t/t_r-1)<=1/1080$, then $y+1/2=(17/2)(17/3)^(t/t_r-1)$ gives $7<y<9$. Indeed $(17/15)^1080$ and $(19/17)^1080$ both exceed $17/3$ by Bernoulli's inequality. Hence $0<x<1/49$ and $0<=f(x)<=x$ in this time interval. It follows that $97/98<=b_j<=99/98$ there. From arming through either extended stop $1<=y<9$ and $0<rho<=3<2V$, so the regular source branch covers the comparison.

At $epsilon=1/1125$ enlarge the two ends of each ideal phase interval by $(513/4)(99/98)epsilon$. This puts the minimal display in $[128.2848367,128.7151633]$, A in $[125.5309585,125.9612851]$, and B in $[131.0387149,131.4690415]$. The smallest clearance from a rising window exceeds $0.0002534$ cycle. The same two singleton predictions survive for every spring and mark.

At $epsilon=1/1080$ choose the following two springs. Stop A late and B early. All these settings are the same in both theories.
#align(center)[#table(columns:(auto,auto,auto,auto),stroke:none,inset:(x:8pt,y:6pt),
table.hline(),[*Display*],[*Detuning* $delta$],[*Arming* $alpha$],[*Mark* $e$],table.hline(),
[A],[−1/716],[7/20],[−1/20],
[B],[19/14152],[3/20],[1/20],table.hline())]
Test the displacements at $z_A=126-1/27$ and $z_B=131+1/27$. Both phases are in rising windows. The fast phases are $r_A z_A=1007/4$ and $r_B z_B=1049/4$ cycles, where the fast sine equals $-1$ and $+1$, respectively. Using $sin(((2pi)/27))<2(22/7)/27$ and $r_j<=513/256$ gives
$ -X_(A) (2pi z_A), thin X_(B) (2pi z_B) < frac(179,3591) < frac(1,20). $
Thus A lies above its negative mark at its test point, and B below its positive one. Over the extra late interval A advances at a rate between $97/98$ and $1$. Over the omitted early interval B advances between $1$ and $99/98$. Adding the first advance to A's ideal phase and subtracting the second from B's yields
$ 125.9636600<z_(A,"stop")<125.9648718, quad
 131.0339164<z_(B,"stop")<131.0351283. $
The A stop follows its test point by more than $0.0006970$ cycle, before the next upward window. The B stop precedes its test point by more than $0.0019088$ cycle, after the preceding upward window. The scalar-dependent readings are therefore $(126,130)$. The minimal readings for precisely those settings are still $(128,128)$. Zero stop error remains allowed, so $(125,131)$ is also attainable under the scalar-dependent law in the enlarged box. These two bounds bracket a loss of the original guarantee. The sharp transition and overlap at larger errors remain open.

#pagebreak()
= Calibration and what counts as the same clock <calibration>
In the minimal law, $U=t$ for each mechanism. At exact resonance the dial has one upward passage at its fixed mark every $frac(2pi,omega)$ of internal time. Thus this readout is periodic in proper time. For a detuned device even $U=t$ can yield unequal tick intervals. Both modes enter the moving dial, and their relative phases can differ at successive upward passages.

== Unequal proper-time tick intervals <spacing>
One explicit example takes $r=513/256$, $e=0$ and the minimal law. Write an upward phase as $theta=2pi n+s_n$. Its offset is the zero of
$ F_(n) (s)=3sin s-sin(2pi n/256+r s)/r . $
For $n=1,64,127$, $F_(n) (0)<0$. At the test offset $s=1/16$ radians the fast phases at $s=0$ for the two outer indices are $pi/128$ and $pi-pi/128$. Hence $F_(n) (s)>=3(s-s^3/6)-(pi/128+r s)/r>0$ there. For $n=64$ the fast phase at zero is $pi/2$, giving $F_(64) (s)<=3s-(1-(r s)^2/2)/r<0$. Uniqueness and monotonicity on the rising window put $s_1,s_(127)$ below $1/16$ and $s_(64)$ above it. If the intervening proper-time intervals were all equal, the offsets would be affine in $n$, so the midpoint would equal the average of the endpoints. All three events occur before reception. The independent reader first found two rising crossings in an open one-turn interval. A subsequent check uses this same minimal clock, mark $e=-1/256$, arming phase $1/4$ and ideal reception. At integer $n$ the signed dial is
$ X(2pi n)-e=frac(1,256)-frac(sin(2pi n/256),4r). $
At $n=1,127$ the sine is $sin(pi/128)<r/64$. At $n=2,126$ it is $sin(pi/64)>r/64$ by $s-s^3/6<=sin s<=s$. A positive sign puts the rising root to the left of its integer, a negative sign to the right. Thus $(1,2)$ contains zero rising ticks and $(126,127)$ contains two on one trajectory. The full run counts 128.

The rates $b_A=1-gamma f, b_B=1+gamma f$ both equal one at minimal coupling. An adjacent-front comparison gives a second, differential diagnostic. For a fixed comoving distance, differentiating $integral_(t_e)^(t_r) frac(dif t,a)=chi$ gives $frac(dif t_r,dif t_e)=a_r/a_e$. Here $e,r$ on times and scale factors denote emission and reception. In the ratio of two species' transfers the common optical redshift cancels. Taking the species rate ratio at reception divided by its emission value also cancels any constant calibration of either internal time,
$ frac((b_B/b_A)_r,(b_B/b_A)_e)=
cases(1 & "for the minimal law", 553219/545281 & "for the scalar-dependent law"). $
Indeed $f_e=0$ and $f_r=f(1/64)=3969/274625$. This compares internal rates. The observable integers come from the finite threshold histories in section 6.

The ordering of crossings along the receiver is invariant under an increasing common coordinate-time change. A canonical change of variables $z'=C_(t) (z)$ carries the original mark to the test $Q(C_(t)^(-1) (z'))-h$. Its successive values along the transformed trajectory equal the original ones, including their crossing directions. Units changes that carry the threshold and calibration with them preserve the same events. #cite(<clock>,form:"prose") relate a derivative of the clock-dependent mass to its proper-time rate in Eqs. (3.4)–(3.6). Their equivalence of reparametrized clock momenta after Eq. (3.5) changes the conjugate reading as well. Replacing the measured coordinate while holding only its name fixed would change the apparatus.

#pagebreak()
= The finite theorem and a physical witness <formal>
The exact Lean theorem uses seven arbitrary real inputs $omega,delta,q,Q,p,P,h$. On this page $h$ is the scalar dial mark. Define $r=2+delta$, $k=(r^2-1)omega^2/4$, the unnormalized modes $x=q+Q$, $y=q-Q$ and momentum combinations $u=p+P$, $v=p-P$. These letters here denote mechanical coordinates. The formal carrier and display forces are $F_q=-omega^2q-2k(q-Q)$ and $F_Q=-omega^2Q+2k(q-Q)$. Differentiating the potential in the physical Hamiltonian identifies them with the actual forces. The checked statement consists of five identities,
$ 4 E=u^2+v^2+omega^2 x^2+(r omega)^2 y^2, $
$ F_q+F_Q=-omega^2 x, quad F_q-F_Q=-(r omega)^2 y, $
$ 2(Q-h)=x-y-2h, quad 2P=u-v. $
The parallelogram identity separates the two quadratic energies. Adding the forces removes the spring coupling, while subtraction uses $omega^2+4k=(r omega)^2$. Subtracting the modes recovers the signed distance from the actual mark and the display momentum. The canonical momenta for $x,y$ are $u/2,v/2$ because $p dif q+P dif Q=(u dif x+v dif y)/2$.

== Positive velocity at the timing test phases <velocity>
The identities hold for all real inputs, including $omega=0$. Physical motion requires more. The Hamilton equation gives $frac(dif Q,dif t)=b_j P$ for a fixed mark. A positive $b_j$ carries the internal-time direction into proper time. At the two timing test phases in section 7, the fast cosine is zero, so $P=frac(3 cos((2pi)/27),4)$. Together $cos s>=1-s^2/2$, $pi<22/7$ and $b_j>=97/98$ give $b_j P>18/25$ in seed velocity units.

== A detuned physical witness <witness>
An explicitly calibrated example realizes the assumptions for an upward passage without presupposing either final count. Take $delta_A=1/512$, $delta_B=-1/512$, $alpha_j=1/(2r_j)$ and $omega h_j=-sin(2pi r_j)/(4r_j)$. The arming phases are $256/1025$ and $256/1023$ cycles. Both satisfy the prescribed bounds. Since $abs(sin(2pi r_j))<=2pi/512$ and $r_j>=511/256$, both marks obey $abs(omega h_j)<1/256$. At $theta=2pi$ both displays meet their respective marks and $P=(3-cos(2pi r_j))/4>=1/2$. This first-cycle phase lies between arming and the earliest stop. The independent domain review checked the physical witness separately from correspondence with the algebraic theorem.

Lean 4.34.0 checked the module AEtherFlow.GRBenchmark.AffineClockDisplay and its declaration #text(size: 10pt)[detuned\_energy\_forces\_and\_readout]. Fresh kernel replay and a structural export covered the declaration, seven owned helpers and 6,052 imported declarations matching the references. The foundational axioms in its closure are Classical.choice, Quot.sound and propext. The reviewed translation and the existence witness give these identities their intended application. The gravitational equations, optical solution and global count have separate analytic and computational evidence.

#pagebreak()
= What the comparison establishes <interpretation>
A single specified expanding spacetime and linear optical history are compatible with two different sets of material readouts. The physical distinction lies in a derivative of the source density with respect to the internal energies. Its contribution to curvature and stress vanishes on the chosen equal-energy sector while its contribution to the canonical rates survives. On the minimal law proper time generates each clock's internal evolution. To identify a *fixed tick period* with a proper-time interval also requires appropriate mechanics, preparation and a specified periodic readout. The finite experiment determines which of the two stipulated laws is compatible with its measured pair within the admitted tolerances.

This comparison is a conditional construction. It introduces an orientation, affine dynamics taken from an Einstein–matter generator, a rolling scalar, a timelike material current and specific optical and mechanical laws. The starting four-manifold and untyped order supply none of these choices. Whether that source entails general relativity and whether general relativity entails a particular underlying order remain open. No atomic transition, localized gravitating clock or finite-amplitude photon detector is modeled here. A feedback-coupled counter or a generic energy imbalance requires its own dynamics.

*How the evidence was obtained.* The Director supplied the affine laws, shared solution, light protocol, calibration and whole-trajectory preparation at resonance. An independent recommender applied that preparation to each clock's own detuned Hamiltonian. Two separate first derivations used these shared inputs. One varied the source directly, integrated in reciprocal volume, and sampled 405 *upward* crossing histories. The other bounded the phase in volume and integrated the four original canonical coordinates. Assigned independent reviews tested the curvature and current variations, a monotone phase description, the unequal-energy case, canonical relabelings, and the endpoint convention. The Director's previously sealed detuned bound was released after the first reviews. The reconciled timing bound and the larger-error example in section 7 were derived and checked separately. The first reader saw the guide's headline before reconstructing the paper, identified the phase-window qualification and independently certified the decimal bounds. The final finite theorem was kernel-replayed and given an independent domain review. These separate analyses used the same model family. Human steering selected and resumed the program.

The complete reading edition is one paper. Its accompanying guide identifies the exact source programs, original observations, typed research records and optional proof environment. The claim map locates each result in the paper and its supporting calculation. From the article directory the standard-library command #text(size: 10pt)[python3 -I -B verify.py] replays the principal physical and timing checks.

#bibliography("references.bib", style: "apa", title: [References])
