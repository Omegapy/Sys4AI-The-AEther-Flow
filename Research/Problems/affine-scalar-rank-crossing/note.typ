#set document(title: "Scalar waves through a change of Ricci rank in affine gravity")
#set page(paper: "us-letter", margin: (x: 0.88in, top: 0.76in, bottom: 0.78in), numbering: "1")
#set text(font: "Libertinus Serif", size: 10.9pt, lang: "en")
#set par(leading: 0.54em, justify: false)
#set heading(numbering: "1.")
#show heading.where(level: 1): set text(size: 15.6pt)
#let rr = math.cal("R")
#let ric = math.op("Ric")
#let tr = math.op("tr")
#let diag = math.op("diag")
#let rank = math.op("rank")
#let lc = math.op("LC")
#let extr = math.cal("K")

#text(size: 22pt, weight: "semibold")[Scalar waves through a change of Ricci rank in affine gravity]
#v(3pt)
#text(size: 10pt)[Æther-Flow research study · Revised edition · 30 November 2026]

*Abstract.* Can a scalar wave lose an independent initial datum when an eigenvalue of the Ricci tensor passes through zero? In a torsion-free affine theory with one real scalar and a positive constant potential, the entire matrix of second derivatives of the affine action density with respect to the scalar gradient vanishes at such an event on a particular expanding solution. We allow the connection to vary and solve the gravitational constraints. On the regular Lorentzian branch the reduced scalar retains a positive finite kinetic weight and propagates on the reconstructed metric cone. The canonical transfer has unit determinant through the crossing for every nonzero Fourier mode. For a wave number twice the crossing Hubble scale, the unit-amplitude, zero-velocity mode and the zero-amplitude, unit-velocity mode give accelerations $-7$ and $0$ in the specified units. The two perturbations also have distinct intrinsic curvatures and curvature velocities on scalar-defined slices. These conclusions concern the added affine law and its linear sector. The underlying proposal of intrinsic order still requires a dynamical law and a model of physical clocks and signals.

= A rank change as a test of the source law <question>

The Æther-Flow proposal starts with a smooth four-dimensional arena and hypothesizes an intrinsic ordering of change. It leaves the mathematical type of that ordering open. A first question for any proposed source law is whether it can produce spacetime geometry. A sharper test is whether the inferred geometry carries perturbations through an event where one of the source tensors becomes singular. We study this second question in a particular extension of the proposal.

Take a real scalar $phi$ and an independent smooth torsion-free connection $Gamma$ on the same event manifold. Define the covector $u_mu=partial_mu phi$, the symmetric curvature $S_(mu nu)=frac(ric_((mu nu)) lr((Gamma)),kappa)$, and $K=S-u u^T$. The superscript $T$ indicates the second slot in the outer product. Assume positive constants $kappa,V$ and restrict the action to an open patch where $K$ is invertible with signature $(-,+,+,+)$. The action and its weight-one density are
$ I[Gamma,phi]=integral L dif^4 x, quad L=frac(sqrt(abs(det K)),V). $
The coordinate volume and density together give a coordinate-invariant integral. The signature and normalization are inputs. With length-valued coordinates and $c=ℏ=1$, $phi$ has dimension inverse length, $kappa$ has dimension length squared and $V$ has dimension inverse length to the fourth power.

#cite(<kijowski>, form: "prose") give this scalar determinant in their equation (30) and its affine–metric Legendre correspondence in equations (26)–(30) and (39)–(43). #cite(<azri>, form: "prose") treat a related affine branch and identify a metric using prior vacuum stress in the discussion of their equation (11). Here the stipulated action and branch fix the scale of the metric. The question specific to this study is how the coupled scalar behaves at the rank-changing event. All sections use classical fields and smooth local solutions.

#pagebreak()
= A metric from curvature momentum <legendre>

For a symmetric matrix variation use the full contraction, summing both entries of an off-diagonal pair. Write $A=K^(-1)$. Differentiating the determinant gives a contravariant curvature momentum density $P=2 frac(partial L,partial S)=L A$. In four dimensions $abs(det P)=L^4/abs(det K)=(L/V)^2$. Hence
$ p=sqrt(abs(det P))=L/V, quad g=p P^(-1)=K/V, quad P=sqrt(abs(det g))g^(-1). $
The algebra takes inverses of $K$ and $P$. It therefore still defines a metric at a singular $S$ if $K$ remains on the chosen branch.

An auxiliary action with independent $P$ makes the solution correspondence explicit. Its integrand is
$ L_1=1/2 P^(mu nu)(S_(mu nu)-u_mu u_nu)-V p. $
The variation of $p$ is $frac(p,2) tr(P^(-1)delta P)$. Thus the $P$ equation gives $K=V p P^(-1)$. Substitution gives back $L$, since $P^(mu nu)K_(mu nu)=4L$ and $V p=L$. In the opposite elimination, write $P=p g^(-1)$ in $L_1$. This gives the Einstein–Palatini gravitational term with coefficient $1/(2kappa)$, the canonical scalar term $-frac(p,2) g^(mu nu)u_mu u_nu$ and potential term $-p V$.

For a torsion-free connection variation $C^lambda_(mu nu)$, $delta R_(mu nu)=nabla_lambda C^lambda_(mu nu)-nabla_nu C^lambda_(mu lambda)$. Integrate the weight-one divergence by parts. Compact support removes its boundary contribution, and arbitrary symmetric $C$ then gives a local equation,
$ nabla_lambda P^(mu nu)=frac(delta_lambda^mu J^nu+delta_lambda^nu J^mu,2), quad J^mu=nabla_nu P^(mu nu). $
Contracting $lambda$ with $mu$ yields $J^nu=5J^nu/2$, so $nabla P=0$. The determinant trace fixes the connection trace to $partial_lambda log p$, whence the inverse metric is parallel. Torsion freedom fixes $Gamma=lc(g)$. The independent $P$ variation gave $K=V g$. Inserting the Levi-Civita connection and $S=K+u u^T$ in that relation gives the first equation below. Independently, varying $phi$ at constant $V$ and integrating the derivative of $delta phi$ by parts gives the second, because $P=p g^(-1)$.
$ ric_(mu nu)(g)=kappa(u_mu u_nu + V g_(mu nu)), quad
 partial_mu (p g^(mu nu) u_nu)=0. $
These are the trace-reversed Einstein equations and the massless scalar equation with constant potential. We use the curvature sign for which $R_(0 0)=-3(dot(H)+H^2)$ on a spatially flat expanding metric.

Starting with a smooth affine solution gives these metric fields. Starting with any smooth metric–scalar solution of these equations in the specified branch, choosing its Levi-Civita connection gives $K=V g$ and solves both affine equations above. At first order the forward map is $delta g=(delta S-u delta u^T-delta u u^T)/V$. In the reverse direction $delta Gamma=delta lc(g)$, fixed uniquely by linearized compatibility and zero torsion. Linearizing the trace-reversed metric equation gives back the same $delta g$. Coordinate changes act on both sides, so this correspondence descends to smooth on-shell perturbations modulo coordinate gauge. Boundary conditions for the bulk calculation are compactly supported variations or matched endpoints with the appropriate boundary term. A general nonlinear initial-value theory for arbitrary connection data is a separate question.

#pagebreak()
= Why a frozen scalar block can vanish <hessian>

Consider at one event all ten symmetric components of $S$ and all four components of $u$. Write $F$ for the derivative of $P$ when the curvature varies by a symmetric $T$ at fixed $u$,
$ F(T)=L [frac(1,2)tr(A T) A-A T A]. $
Multiplying by $K/L$ on the right changes this to $tr(X)I/2-X$ with $X=A T$. The trace of this expression is again $tr(X)$ in four dimensions. Applying trace reversal a second time gives $X$. Equivalently, solving $F(T)=B$ gives $T=L^(-1)[frac(1,2)tr(K B)K-K B K]$ for any symmetric $B$. The curvature block of the Hessian is $H_(S S)=F/2$, so it has rank ten even when $S$ is singular.

The gradient derivative of the full affine action density is $frac(partial L,partial u)=-P u$. Vary $u$ by $w$ with $S$ fixed. The induced change in $K$ is $-(u w^T+w u^T)$. Inserting it into $F$ cancels the two terms proportional to $(u^T A w) A u$ and leaves
$ H_(u u)=-L (1+u^T A u)A, quad 1+u^T A u=frac(det S,det K). $
The last equality is the matrix determinant lemma applied to $S=K+u u^T$. It makes no division by $det S$. If $det S=0$, all four eigenvalues of the frozen-gradient Hessian vanish simultaneously.

The mixed block acts by $H_(u S)T=-F(T)u$. Because $F$ is onto and a symmetric matrix can send any fixed nonzero covector to an arbitrary vector, this block has rank four when $u!=0$. If the curvature momentum is held fixed, $delta P=0$ sets $delta K=0$ by invertibility of $F$. Then $delta S=u w^T+w u^T$ changes with the gradient, and differentiating $-P u$ now gives $-P w$. In block notation this reads
$ H_(u u)-H_(u S) H_(S S)^(-1) H_(S u)=-P. $
It is the same coefficient as in the auxiliary action $L_1$. The partial Legendre elimination has restored a regular scalar-gradient block. Lapse and shift still impose gravitational constraints, which must be eliminated to identify the physical wave.

For completeness, in an orthonormal frame the curvature quadratic form divided by $L$ is $tr(X)^2/4-tr(X^2)/2$. Of the four diagonal directions, its trace direction is positive and the three orthogonal diagonal directions are negative. The three time–space symmetric directions are positive and the three spatial off-diagonal directions are negative. Thus $H_(S S)$ has inertia $(4,6,0)$, with entries ordered as positive, negative and zero. The fixed-momentum block $-P$ has inertia $(1,3,0)$. Completing the square using the invertible curvature block gives full Hessian inertia $(5,9,0)$. A sign count of this 14-variable density is an algebraic test. The physical scalar's kinetic sign will follow from its reduced time evolution.

#pagebreak()
= A rolling solution and a curvature measurement <background>

On the reconstructed metric put $dif s^2=-(dif t)^2+a(t)^2delta_(i j)dif x^i dif x^j$. Here $t$ is cosmic proper time along the homogeneous worldlines, $H=dot(a)/a>0$, and $f=dot(phi)>0$. Choose the future orientation by increasing $phi$. Write $r=a^3$ for the relative comoving volume. Use the problem's units and homogeneous normalization $kappa=2$, $V=1$, $a_*=H_*=f_*=1$ at the crossing, denoted by a star. The background equations become
$ r f=1, quad 3H^2=2+f^2, quad dot(H)=-f^2. $
An explicit expanding solution on $t>t_B$ is $r=sinh(sqrt(6)(t-t_B))/sqrt(2)$. Its derivative satisfies $dot(r)^2=3(1+2r^2)$, and integrating $f=1/r$ supplies a smooth scalar. Substitution gives $S_(0 0)=f^2-1$, $S_(i j)=a^2delta_(i j)$, $K=g$, and $partial_t(r f)=0$. Thus the spatially homogeneous ansatz solves the unreduced field equations obtained in the previous sections.

#align(center)[#table(columns: (auto,auto,auto,auto,auto,auto), align: center, inset: 4.7pt,
table.header([$r$], [$f$], [$H^2$], [$S_(0 0)$], [$rank(S)$], [$H_(u u)$ inertia]),
[$3/4$], [$4/3$], [$34/27$], [$7/9$], [4], [(3, 1, 0)],
[$1$], [$1$], [$1$], [$0$], [3], [(0, 0, 4)],
[$4/3$], [$3/4$], [$41/48$], [$-7/16$], [4], [(1, 3, 0)])]
The first and last rows are control events on opposite sides of the crossing. In an orthonormal frame the spatial entries of $S$ are all $+1$. In the comoving coordinates $det K=-r^2$ and $det S=r^2(f^2-1)$, giving $det S=7/16,0,-7/9$ in row order. The simple zero of $r^(-2)-1$ changes the signature of $S$ while the metric retains its Lorentzian signature throughout the open interval.

== The scalar's spatial slices <slices>

The monotone scalar labels nearby spatial hypersurfaces. Let $h_(i j)=a^2[(1+2C)delta_(i j)+2 partial_i partial_j E]$ to first order in a general scalar gauge. Under a small time displacement $T$, $C$ changes by $-H T$ and $delta phi$ by $-f T$. Therefore $rr=C-frac(H delta phi,f)$ equals the scalar metric curvature perturbation on the uniform-$phi$ slice. In the linear spatial Ricci scalar the double divergence of $h_(i j)$ and the Laplacian of its trace cancel the terms from $E$. This gives the intrinsic scalar curvature perturbation
$ U=delta R^((3))|_(phi)=-4 a^(-2) Delta rr, quad Delta=delta^(i j) partial_i partial_j. $
The background slices have zero curvature, so a tangential relabeling contributes zero to this first variation. For a Fourier component with $Delta=-k^2$, $U=4k^2 rr/a^2$. This quantity and its rate of change between scalar slices will identify what each initial datum does. A real field has conjugate coefficients at opposite wavevectors. Each choice of a real sine or cosine component with $k>0$ carries the two data tested below.

#pagebreak()
= Eliminating the lapse and shift <constraints>

Take $delta phi=0$ and remove the spatial shear by setting $E=0$. Write $h_(i j)=a^2 exp(2rr)delta_(i j)$, $N=1+alpha$ for the lapse and $N_i=partial_i beta$ for the shift. The future unit normal has components $n^0=1/N$, $n^i=-frac(N^i,N)$. It obeys $n^mu n_mu=-1$ and acceleration $b^mu=n^nu nabla_nu n^mu$. With $D$ the spatial Levi-Civita derivative, put
$ E_(i j)=frac(dot(h)_(i j)-D_i N_j-D_j N_i,2), quad E_"tr"=h^(i j)E_(i j),
  quad extr_(i j)=frac(E_(i j),N), quad Theta=frac(E_"tr",N). $
Here $extr_(i j)$ is the extrinsic curvature with positive trace $Theta$ on an expanding slice. The scalar shear $E$ and the affine tensor $K_(mu nu)$ retain their earlier meanings. In this sign convention the contracted Gauss–Codazzi identity is
$ R^((4))=R^((3))+extr_(i j)extr^(i j)-Theta^2+2nabla_mu lr((n^mu Theta-b^mu)). $
For flat homogeneous slices $extr_(i j)=H h_(i j)$, $Theta=3H$ and $b^mu=0$. The two bulk curvature terms give $-6H^2$ and the divergence gives $6dot(H)+18H^2$, recovering $R^((4))=6dot(H)+12H^2$. With the opposite sign for extrinsic curvature, #cite(<gourgoulhon>, form: "prose") obtains the same bulk action in equations (4.97)–(4.103).

Since $sqrt(abs(det g))=N sqrt(det h)$, the divergence contributes $kappa^(-1)integral_(partial M)(n^mu Theta-b^mu)dif Sigma_mu$ to the gravitational action. Here $dif Sigma_mu$ is the outward-directed surface element in the divergence theorem. Its variation vanishes for compact support. On a finite slab with fixed induced metric on the end slices and zero spatial boundary flux, subtract this signed endpoint term when passing to the bulk action. The remaining gravitational and scalar densities are
$ frac(sqrt(det h),2kappa)[N R^((3))+frac(E_(i j)E^(i j)-E_"tr"^2,N)], quad
 sqrt(det h) [frac(f^2,2N)-N V]. $
Here and below use decaying spatial wave packets or periodic zero-mean modes to integrate spatial divergences and invert $Delta$ at $k>0$.

#pagebreak()
== The reduced scalar action <reduced>

Expanding to second order gives $I_2=integral (a^3/kappa) B_2 dif t dif^3 x$ with
$ B_2 &= -3 dot(rr)^2+frac((nabla rr)^2,a^2)-2alpha frac(Delta rr,a^2)+6H alpha dot(rr) \
     & quad + (frac(kappa f^2,2)-3H^2)alpha^2
               +2(dot(rr)-H alpha)frac(Delta beta,a^2). $
Two cancellations explain this form. Before a time integration by parts there are terms $-18H rr dot(rr)-9 kappa V rr^2$. The first contributes $9(3H^2+dot(H))rr^2=9kappa V rr^2$ in the bulk. The integrated difference $(partial_i partial_j beta)^2-(Delta beta)^2$ vanishes under the spatial boundary condition. The displayed expression retains all terms needed for the two constraints.

Varying $beta$ gives $Delta(dot(rr)-H alpha)=0$. Varying $alpha$ in $B_2$ and using that equation gives
$ alpha=frac(dot(rr),H), quad frac(Delta beta,a^2)=epsilon dot(rr)-frac(Delta rr,a^2 H),
  quad epsilon=frac(-dot(H),H^2)=frac(kappa f^2,2H^2). $
The scalar slicing uses $f!=0$. Solving for the lapse requires $H!=0$, and the inverse Laplacian requires a nonzero wave number. All three conditions hold at $r=1$. Inserting $alpha$ leaves kinetic coefficient $a^3epsilon/kappa$. Spatial integration of the mixed gradient term gives $(a/(kappa H))partial_t[(nabla rr)^2]$. Since $partial_t(a/H)=a(1+epsilon)$, the gradient coefficient after time integration is $-a epsilon/kappa$.

Define conformal time $eta$ and the background normalization $z$ by
$ dif eta=frac(dif t,a), quad z=frac(a f,H), quad
 I_2=frac(1,2) integral z^2[(rr')^2-(nabla rr)^2] dif eta dif^3 x. $
A prime denotes $dif/(dif eta)$ and the spatial derivatives use the comoving coordinates. On this interval $z^2>0$ is finite. The kinetic and gradient terms have the same positive weight in magnitude. The principal symbol of the scalar equation is proportional to $-xi_eta^2+abs(bold(xi))^2$, so its characteristics coincide with the null cone of the reconstructed metric.

#pagebreak()
= Two data and an independently calculated acceleration <modes>

Let $v=z rr$. Substitution in $I_2$ and integration of the term linear in $v v'$ leave the effective mass term $(z''/z)v^2/2$ in the bulk. The mode equation is
$ v''+(k^2-z''/z)v=0. $
#cite(<garriga>, form: "prose") derive this canonical equation for a flat background in equations (25)–(28), with unit sound speed for a canonical scalar. Here it follows from the constrained affine–metric model. Differentiating $z$, using $dot(f)=-3H f$ and $dot(epsilon)=2H epsilon(epsilon-3)$, gives
$ frac(dot(z),z)=H(epsilon-2), quad frac(z'',z)=(a H)^2(2epsilon^2-7epsilon+2). $
At the crossing $z=1$, $z'=-1$ and $z''/z=-3$ in the selected units. The two real fundamental solutions $X,Y$ are normalized there by $(X,X')=(1,0)$ and $(Y,Y')=(0,1)$. The smooth coefficient of their second-order equation gives unique continuations on the open interval containing both control events. Their canonical Wronskian satisfies
$ W=X Y'-X'Y, quad W'=X Y''-X''Y=0, quad W_*=1. $
It follows that the transfer matrix has determinant one everywhere on that interval for each $k>0$. This result does not use a short-wavelength approximation.

For the example $k/(a_* H_*)=2$, the mode equation gives $v''/(a_*H_*)^2=-7v$ at the event. The dimensionless quotient $v''/[(a_*H_*)^2 v]$ is $-7$ whenever $v!=0$ there. The crossing accelerations of $X$ and $Y$ are $-7$ and $0$ respectively. The second remains well defined at its zero amplitude. Multiplying either normalized solution by a sufficiently small real number gives an arbitrarily small perturbation.

A different gauge checks this acceleration from the affine scalar current. On flat spatial slices write $Q=delta phi$, $N_i=partial_i B$ and $b=kappa f/(2H)$. The gauge relation above gives $v=-a Q$. The momentum constraint gives $alpha=b Q$. The linear Hamiltonian constraint equates $4H(-3H alpha-frac(Delta B,a^2))$ to $2kappa(f dot(Q)-f^2 alpha)$, hence $frac(Delta B,a^2)=-b dot(Q)+H(epsilon-3)alpha$. For $J^mu=P^(mu nu)u_nu$ the perturbed current is $delta J^0=a^3(f alpha-dot(Q))$ and $delta J^i=a partial^i lr((Q+f B))$. Its divergence gives
$ dot.double(Q)+3H dot(Q)+frac(k^2,a^2)Q=f(dot(alpha)+frac(Delta B,a^2)). $
Substituting the two constraints and $dot(b)=b H(epsilon-3)$ adds the mass $kappa f^2(3-epsilon)$ to $k^2/a^2$ on the left. The canonical single-field limit of the affine fluctuation equations (28)–(33) gives the same field mass @multiaffine. At the crossing the triples $(Q,dot(Q),dot.double(Q))$ are $(-1,1,5)$ and $(0,-1,3)$. Using $dif/(dif eta)=a dif/(dif t)$ twice on $v=-a Q$ yields $v''=-a^3[dot.double(Q)+3H dot(Q)+(2H^2+dot(H))Q]$, again giving $-7$ and $0$.

#pagebreak()
= What the second datum changes <transfer>

The intrinsic slice curvature has a particularly simple expression in this background. Substituting $rr=v/z$ and $a^3 f=1$ gives $U=4k^2 H v$. Its change per unit increment of the scalar label is
$ frac(dif U,dif phi)=frac(4 k^2,f) [dot(H)v+frac(H v',a)]. $
For $k=2$ the pairs $(U,frac(dif U,dif phi))$ of the two normalized solutions are therefore $(16,-16)$ and $(0,16)$ at the crossing. The second solution begins with a flat perturbed slice in this Fourier component and has nonzero initial change between slices. This gives a geometric meaning to the velocity datum. A device that measures this curvature, or a periodic clock calibrated to the scalar, requires its own matter model.

The equation for $rr$ in cosmic time has friction $3H+dot(epsilon)/epsilon$. Putting $rr=a^2U/(4k^2)$ in it gives an independent way to compute the transfer,
$ dot.double(U)+(1+2epsilon)H dot(U)+[frac(k^2,a^2)+2(epsilon-1)H^2]U=0. $
With $x=ln a$, $D=1+2e^(6x)$, and subscripts $x$ denoting derivatives, the regular equation and inverse conversion read
$ D U_(x x)+(4+2e^(6x))U_x+(3k^2 e^(4x)+4-4e^(6x))U=0, $
$ v=frac(U,4k^2 H), quad v'=frac(a(U_x+epsilon U),4k^2). $
These formulas allow the two columns to be computed without integrating the canonical mode equation itself.

#align(center)[#table(columns: (auto,auto,auto,auto,auto), align: center, inset: 5pt,
table.header([$r=a^3$], [$X$], [$X'$], [$Y$], [$Y'$]),
[$3/4$], [0.96674616], [0.71050705], [−0.09420095], [0.96516500],
[$1$], [1], [0], [0], [1],
[$4/3$], [0.97011150], [−0.60510429], [0.09441675], [0.97191717])]
The entries, rounded to eight decimal places, are the two crossing-normalized columns at $k=2$. A rational Taylor recurrence for the $U$ equation through degree 48 agrees at both controls with direct integration of the canonical equation to within $1.4 times 10^(-15)$ per unrounded entry. Increasing the truncation from degree 32 to 48 changed each entry by less than $1.7 times 10^(-26)$. Those differences compare calculations at two events. Constancy of $W$ in the preceding section proves invertibility throughout the interval. The two independent review calculations also use a different spacetime slicing. The following equations allow that comparison to be repeated.

#pagebreak()
== An independent longitudinal-gauge calculation <longitudinal>

Put $g_(0 0)=-(1+2Phi)$, $g_(0 i)=0$ and $g_(i j)=a^2(1-2Phi)delta_(i j)$. The two metric potentials coincide because the scalar has zero anisotropic stress on this background. For a nonzero mode let $q=k^2$ and write $delta rho$ and $delta p$ for the perturbed density and pressure. Constant $V$ gives $delta p=delta rho$. The longitudinal energy constraint and spatial trace of the Einstein equation give
$ frac(kappa delta rho,2)=-frac(q Phi,a^2)-3H(dot(Phi)+H Phi), $
$ frac(kappa delta p,2)=dot.double(Phi)+4H dot(Phi)+(2 dot(H)+3H^2)Phi. $
Equating the right-hand sides and using $2dot(H)+6H^2=4$ in the specified units yields the potential equation. The momentum constraint supplies the field fluctuation,
$ dot.double(Phi)+7H dot(Phi)+(frac(q,a^2)+4)Phi=0, quad
  dot(Phi)+H Phi=frac(kappa f delta phi,2). $
The spatial-curvature sign in this gauge is $C=-Phi$. Substitute the momentum constraint into $rr=-Phi-frac(H delta phi,f)$, and then differentiate using the potential and background equations. This gives
$ rr=-(1+epsilon^(-1))Phi-frac(dot(Phi),epsilon H), quad
  dot(rr)=frac(q Phi,a^2 epsilon H). $
Thus $v=z rr$ and $v'=a(dot(z)rr+z dot(rr))$ give both canonical data starting from the potential and its cosmic-time derivative. At $r=1$, $k=2$, $epsilon=H=z=1$ and $dot(z)=-1$. The event map is
$ (v,v')=(-2Phi-dot(Phi),6Phi+dot(Phi)). $
Its determinant is four. The inverse gives $(Phi,dot(Phi))=(1/4,-3/2)$ for $X$ and $(1/4,-1/2)$ for $Y$. At this event the logarithmic derivative of $q/(a^2 epsilon H)$ is $3$, so $dot.double(rr)=4(dot(Phi)+3Phi)$ equals $-3$ and $1$, respectively. As $z''=-3$, differentiating $v=z rr$ twice gives $v''=-3rr-dot(rr)+dot.double(rr)$ at the event. With $dot(rr)=1$ for both columns this independently returns $-7$ and $0$.

The released programs #raw("arithmetic/review-affine.py") and #raw("arithmetic/review-cosmology.py") implement this longitudinal check. An opposite sign convention for the spatial curvature variable changes the signs of both $rr$ and $v$ for the same perturbation. Converting back to the intrinsic scalar curvature $U$ restores the same geometric reading.

#pagebreak()
= Scope of the finite proof <formal>

One part of the rank argument has a separately checked finite proof. At the chosen event $K=diag(-1,1,1,1)$ and $V=1$ in a fixed orthonormal frame. Hold the scalar gradient fixed and order a symmetric curvature variation by $00,11,22,33,01,02,03,12,13,23$. Read the contravariant output of $F$ in the same order. If the ten input entries are $(a,b,c,d,e,f,g,h,i,j)$, put $s=(-a+b+c+d)/2$. The component map is
$ (a,b,c,d,e,f,g,h,i,j) mapsto (-s-a, s-b, s-c, s-d, e,f,g,-h,-i,-j). $
The signed half-trace of the output is $[4s-(-a+b+c+d)]/2=s$. Applying the same map again consequently restores each diagonal entry. It leaves the three time–space entries fixed and changes the three spatial off-diagonal signs twice. This proves an involution after the indicated identification of the input and output component spaces. The letter $a$ in this tuple is a real component, distinct from the background scale factor.

The Lean declaration #raw("curvatureResponse_involutive") states exactly that two applications of this real ten-component function give the original tuple, for every tuple. The derivative of $P$ in Section 3 supplies the identification with curvature momentum. An independent reviewer assessed that identification and the existence of the specified model. The proof matched an independently frozen elaborated statement, four other local declarations and all 6,025 imported declarations reached in its proof tree. Fresh kernel replay reports propositional extensionality, classical choice and quotient soundness. The variational equivalence, cosmological equations and evolution of $U$ and $v$ are supported by the analytic derivations and calculations in the preceding sections.

== What the crossing establishes <limits>

The rank of Ricci and the rank of the scalar-gradient Hessian at fixed connection change together in the stated example. The curvature momentum, the mixed response and the constrained kinetic term remain regular. The constant Wronskian and the two independent scalar-slice readings explain how the physical degree of freedom survives the crossing. The allowed gauge transformations, boundary conditions, nonzero mode and timelike rolling background are essential to that conclusion.

The original Æther-Flow proposal supplies the arena and a hypothesis about order. This model adds the connection, scalar, action, couplings, event identification and a Lorentzian branch. It recovers the Einstein–scalar dynamics conditionally and identifies the characteristic cone of its linear scalar. A derivation of these additions from intrinsic order, a separate electromagnetic law, operational rods and clocks, and nonlinear well-posedness for general affine initial data remain open. The calculation makes no inference about every possible extension of the source ontology.

#pagebreak()
= Reproducing the result <reproduction>

The accompanying #raw("README.md") and #raw("claim-map.json") travel beside the article. The guide links to local programs, stored outputs and the editable proof. The claim map identifies the corresponding PDF sections and source passages for A1–A5 and F1. From the paper folder, run
#block(inset: (left: 8pt), raw("python3 -I -B verify.py"))
to repeat the five standard-library calculations. With the pinned Lean and Mathlib installation available, run
#block(inset: (left: 8pt), raw("python3 -I -B verify_lean.py --project-root /path/to/prepared/checkout"))
to compile the included proof in a fresh directory and check it with the kernel. Appending #raw("--records") also opens the original declaration, dependency and model-review records. That operation, and paths identified as archive references in the claim map and guide, require the matching full project checkout. The portable package contains the article, guide, claim map, Python inputs and baseline outputs, and the Lean source and launcher.

The human selected the research mandate and resumed the run. The project director supplied both AI solvers the same literature, proposed crossing and preliminary Hessian calculation. They worked with the same model and settings, using different derivations. Two assigned first reviewers produced separate assessments. A senior integrated their results and evolved the intrinsic curvature directly. The director also compared precommitted Hessian and longitudinal-gauge computations. The initial solver proof builds both needed a noncomputability correction. The first three versions of the separate ten-component proof illustrate a difference between two checks. Fresh kernel runs accepted the respective proofs, but their complete exports exposed additional dependencies outside the independently frozen environment. The fourth proof matched the frozen imports and statement. The reproducibility guide identifies the exact sources and explains how to distinguish a fresh theorem compilation from the archived full-environment check.

#bibliography("references.bib", style: "apa", title: [References])
