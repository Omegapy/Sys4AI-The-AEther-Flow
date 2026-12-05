#let dd = math.upright("d")
#set document(title: "Local evolution of the incremental affine source")
#set page(paper: "us-letter", margin: (x: 0.82in, top: 0.7in, bottom: 0.7in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11.05pt)
#set par(leading: 0.47em, justify: false)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 16pt)
#show heading.where(level: 2): set text(size: 12pt)
#text(size: 22pt, weight: "bold")[Local evolution of the incremental affine source]
#parbreak()
#text(size: 10pt)[Senior scientific assessment · Mathematical relativity · December 2026]

A torsion-free connection and a constitutive action can determine the metric used to evolve their own Cauchy data. For the incremental law studied here, a short-time solution map exists on a regular, positive-density sector. Its data satisfy the Einstein and Maxwell constraints, a full connection-jet compatibility test, and a material-clock preparation condition. In fixed gauges the lifted history is unique and depends continuously on the prepared data. A second, strong-field family reaches a fold of the constitutive inverse while its metric and clocks are smooth.

= The added law and the metric it selects <action>
Use signature $(-,+,+,+)$, $c=ℏ=1$, an oriented current, and $R^a_(b c d)=∂_c Γ^a_(d b)-∂_d Γ^a_(c b)+dots$. The constants $κ,λ,m,ω$ are positive, with zero cosmological constant. The independent fields are the torsion-free $Γ$, weight-one current $J$, potential $θ$, oscillator $(q,p)$, electromagnetic potential $A$, and real scalar $φ$. Put $F=dd A$, $χ=dd θ+p dd q$, $μ=m+(p^2+ω^2 q^2)/2$ and $K=κ^(-1) op("Ric")_("sym") lr((Γ))-dd φ⊗dd φ$. These fields and the following action are explicit additions to the underlying smooth manifold and unspecified intrinsic order. Affine Legendre formulations provide the mathematical setting. @kw

For $Y>0$, write $d_Y=sqrt(det Y)$, $W=Y(J,J)>0$, $s=μ^2 W/(4d_Y)$, $L_0=-s$ and $P_0=∂_Y L_0$. For a symmetric curvature momentum $P$, let $π=2P$, $V=sqrt(-det π)$, $g=V π^(-1)$, $Q=-V F_(a b)F^(a b)/4$ and $T^F_(a b)=F_(a c)F_b^c-g_(a b)F^2/4$. The original integrand is
$ L_0(Y)+P_0:(K-Y)+λ Q(P_0,F)+J^a χ_a, quad K=Y+λ T^F lr((g(Y),F)). $
The colon contracts both tensor indices. The first inverse solves the shift equation at fixed $J,μ,F_(a b)$. The seed-to-momentum map has an explicit inverse. Indeed $2P_0=s(Y^(-1)-2 J J^top/W)$ has one negative direction. For $u=J/sqrt(-g(J,J))$, $ell=u^♭$ and $ρ=μ sqrt(-g(J,J))/V$, direct substitution yields $Y=ρ(g/2+ell⊗ell)$.

At fixed covariant $F$, $δ_P Q=-T^F:δ P$. The seed equation cancels the coefficient of $δ P_0$ and the two explicit $δ Y$ terms cancel. Thus $∂_K L_I=P_0$. Variation of $Γ$ gives $nabla_c π^(a b)=(δ_c^a U^b+δ_c^b U^a)/2$ with $U^a=nabla_b π^(a b)$. Its trace in four dimensions sets $U=0$. Invertibility of the weight-one density gives metric compatibility, and torsion freedom fixes $Γ=op("LC")(g)$. In length coordinates $K,ρ$ have dimensions $L^(-4)$, $F,dd φ$ have $L^(-2)$, $κ$ has $L^2$, and $μ,ω$ have $L^(-1)$.

#pagebreak()
= Constrained matter and a rotating preparation <matter>
The $J,μ$ derivatives of $L_I$ are $μ ell,-sqrt(-g(J,J))$. Compactly supported variations give $χ=-μ ell$, $u(q)=p$, $u(p)=-ω^2 q$, $∂_a J^a=0$, $square_g φ=0$ and $nabla_a F^(a b)=0$. Closure $dd F=0$ follows from the definition of $F$. The oscillator has $u(μ)=0$. Contracting $dd χ=dd p∧dd q$ and $dd(-μ ell)$ with $u$ gives $iota_u dd ell=0$, hence $nabla_u u=0$. With $J=V ρ u/μ$, conservation is $nabla_a lr((ρ u^a))=0$. Taking the trace of the seed equation gives
$ G_(a b)=κ(ρ ell_a ell_b+λ T^F_(a b)+φ_a φ_b-g_(a b) φ_c φ^c/2). $
A running oscillator measures angular frequency $ω$ in the proper time of this metric.

On a spacelike slice let $h$ be the spatial metric, $k=-frac(1,2) cal(L)_n h$ its second form, and $Π=n(φ)$. Let $e,j$ denote normal energy and spatial momentum of the scalar and Maxwell fields, including the multiplier $λ$. The Einstein constraints supply dust residuals
$ D=(R_h+(op("tr")k)^2-abs(k)^2)/(2κ)-e, quad
P_i=(nabla^j k_(j i)-∂_i op("tr")k)/κ-j_i. $
If $D>abs(P)_h$, they fix $v=P^sharp/D$ and $ρ=D-abs(P)^2/D$. The two Maxwell divergences also vanish. For a global periodic $A$ the spatial magnetic two-form is exact. Small harmonic fluxes in other cohomology classes are outside this periodic-potential data space.

The evolution-first construction gives a concrete neighborhood. On the unit-coordinate flat three-torus take $κ=λ=1$, $ε=1/16$, $k=-I$ with $k_(x z)=k_(z x)=ε cos z$, and choose
$ E=ε(1,1,1), quad B=ε(0,cos z,0), quad φ=ε sin x, quad Π=ε. $
Both fluxes are divergence free and $A_x=ε sin z$ is periodic. At $x=z=0$, $E times B=frac(1,256) lr((−1,0,1))$, $-Π dd_Σ φ=frac(1,256) lr((−1,0,0))$, and $P=(1/128,0,-1/256)$. Throughout the slice $D≥191/64$, $abs(v)≤19/764$, and the dust-frame field bias $β=frac(2 λ T^F lr((u,u)),ρ)$ is at most $3056/555025<1/16$. With $S=D^2-abs(P)^2$, the pulled-back velocity one-form is $B_u=P/sqrt(S)$. At this event $S^(3/2) lr((dd B_u))_(z x)=-ε(D^2-P_z^2)<0$. Strictness gives a relatively open smooth neighborhood of mixed, rotating constrained data. The action-first construction supplies a different periodic example with $ε=1/10$ and all three marked effects.

For prescribed smooth $(q_0,p_0,θ_0)$ the spatial compatibility condition is $dd_Σ θ_0+p_0 dd_Σ q_0=-μ B_u$. Set $u(θ)=μ-p^2$. Then $cal(L)_u lr((χ+μ ell))=0$ and $(χ+μ ell)(u)=0$, so the full contact identity propagates. Free labels exist on a contractible rotating patch. The closed rank-two form $dd B_u$ has local coordinates $dd v∧dd W$, so $B_u=dd U+v dd W$. Shift and rescale this pair so $0<v<1/m$. Set $I=(1/v-m)/ω$, $α=-ω U$, $q_0=sqrt(2I/ω)sin α$, $p_0=sqrt(2I ω)cos α$, and $θ_0=-m U-W-p_0q_0/2$. The identity $p_0 dd q_0=I dd α+dd(p_0q_0)/2$ proves compatibility. These choices need only be local. Projection forgets them when retaining the mass density alone.

#pagebreak()
= Which connection jets can be evolved? <jets>
Fix the reference wave gauge for the metric, its initial lapse one and shift zero, and a reference divergence gauge for $A$. Fix its initial $A_0$. At the slice the chosen $h,k$ give $g_(i j)=h_(i j)$ and $∂_t g_(i j)=-2k_(i j)$. The four wave-gauge equations determine $∂_t g_(0a)$. With $A_0=0$, $E_i=F_(i a)n^a$ yields $∂_t A_i=-E_i$ and the divergence gauge fixes $∂_t A_0=h^(i j)∂_i A_j$. One also has $∂_t φ=Π$. The reduced wave equations determine $∂_t^2g_(a b)$ because $g^(00)<0$. Hence the complete first jet of $Γ=op("LC")(g)$ is available from finite spatial derivatives of the initial data.

Conversely, $Γ$, its full normal first derivative, the spatial derivatives along the slice, and the matter data determine $K$ there. The selected regular inverse yields $g$, its volume, $u$ and $ρ$. With lapse $N_ell$, read $k_(i j)=-N_ell Γ^0_(i j)$. To test an offered full connection jet, reconstruct its metric data, test the constraints and contact equation, lift the data by the preceding construction, and compare *every* connection entry and derivative in the same gauge. A solution necessarily passes. Equality, together with the local evolution and propagated conditions below, furnishes a history realizing that jet. This gives a two-way map on a constrained graph.

The Director supplied a missing diagnostic for this converse. At the initial slice a torsion-free change $W^α_(b c)=δ(∂_t Γ^α_(b c))$ leaves the lower connection and its spatial derivatives fixed. With the curvature convention of page 1,
$ δ R_(b d)=W^0_(d b)-δ_d^0 W^α_(α b). $
The domain has 40 coordinates. My exact component calculation gives rank 13 for full Ricci and rank 10 for its symmetric part. In an orthonormal frame $W^1_(22)=η$ alone leaves the full Ricci unchanged. The curvature variations have $δ R_(1202)=η$ and $δ R_(2102)=0$. A metric curvature must be antisymmetric in its first pair. Adding $η t$ to $Γ^1_(22)$ realizes this change smoothly. On a regular, flat spatial Einstein-dust solution in harmonic time it preserves the reconstructed metric and all six target constraints at the slice.

There is an additional dimension check. Fixing the metric, its one-jet and its spatial and mixed second derivatives leaves only ten possible metric accelerations $X_(a b)=δ(∂_t^2g_(a b))$. The linearized Levi-Civita map sends them injectively into the 40 connection directions. On this ten-space, Ricci has rank six. Its four invisible directions are the second time derivatives of the time-index metric components, which the fixed gauge and its evolution also determine. This count explains why symmetric Ricci alone cannot select admissible connection jets.

The topology on this graph is given by the reconstructed metric, matter and prepared-label norms below. A raw curvature jet controls fewer derivatives of its algebraically reconstructed metric. No continuity estimate in an unweighted norm on forty independent connection accelerations follows from the argument. Fixed-gauge and fixed-preparation uniqueness has this restricted initial-data meaning.

#pagebreak()
= Local evolution with a shared density <evolution>
Let $f$ comprise ten metric components, four potential components and $φ$. Use $H^a=g^(b c)(Γ^a_(b c)-hat(Γ)^a_(b c))$ for a flat reference and $C=g^(a b)hat(nabla)_a A_b$. Subtract $(nabla_a H_b+nabla_b H_a)/2$ from Ricci and use $nabla^a F_(a b)+∂_b C=0$. The mixed second derivatives of $A$ cancel, leaving a wave equation for each of the fifteen components with first metric and matter jets in lower-order terms. Only differentiated metric forcing contains a density gradient.

Write $b^i=u^i/u^0$, $D_t=∂_t+b^i∂_i$, $N=V ρ u^0$, $p_f=∂_t f$ and $s_j=∂_j f$. Evolve $D_t f=p_f+b^j s_j$, $D_t s_j=∂_j p_f+b^k∂_j s_k$, and solve each wave for $∂_t p_f$. Geodesic motion transports $b$ with a smooth Christoffel source. The vector $z=(f,p_f,s,b)$ has 78 components and obeys $∂_t z=A^j lr((z))∂_j z+G(z,N)$. Adjoin $w_i=∂_i z$ to the state. Then
$ ∂_t w_i=A^j∂_j w_i+(D_z A^j lr([w_i])) w_j+G_z w_i+G_N ∂_i N, quad
D_t N=-N sum_i (w_i)^(b^i). $
Here the notation $(w_i)^(b^i)$ selects the derivative of the corresponding velocity component. The density gradient remains in the differentiated wave equation, while velocity divergence is now a state. The three material labels add passive transport equations. There are 316 unknowns in total.

For spatial covector $ξ≠0$, set $a=b dot ξ$, $h_0=-2g^(0i)ξ_i/g^(00)$, $L^j=-g^(i j)ξ_i/g^(00)$ and $l=L dot ξ$. On a wave block and its shared density column, the right-hand-side matrix is
$ A(p,s,d)=(h_0p+L dot s+c d, ξ(p+b dot s)-a s,-a d). $
The image of $A+a I$ has zero density and spatial part $k ξ$. On that subspace $A(P,k ξ,0)=(h_0P+l k,P ξ,0)$. Thus $(A^2-h_0A-l I)(A+a I)=0$. Copying the single physical density into all sixty wave blocks is an injective intertwining map. These blocks and the remaining transported coordinates satisfy the same cubic in the complete system.

With spatial metric $h$, lapse $N_ell$ and shift $B$, the gap between the material and null factors satisfies
$ Δ=l-a(h_0+a)=N_ell^2 abs(ξ)^2_(h^(-1))-((b+B) dot ξ)^2
≥ (N_ell^2-abs(b+B)^2_h) abs(ξ)^2_(h^(-1))>0. $
Timelikeness gives the last inequality. The three roots are distinct. The null multiplicities are 60 each and the material multiplicity is 196. Their smooth spectral projectors $P_i$ give a uniformly positive symmetrizer $sum_i P_i^top P_i$ on a compact unit cosphere with strict state margins. A fresh anisotropic three-block test gave $Δ=26779/2880$, material eigenspace dimension seven, and a failed cubic on introducing transverse density forcing.

#pagebreak()
= From a reduced solution to a material history <dependence>
The argument requires variable-coefficient control. For integer $r≥4$ on the three-torus, apply Theorems 2.4–2.6 of #cite(<ds>, form: "prose") to the augmented equations. The coefficient matrices and source are smooth with all needed derivatives bounded on a compactly contained state range. These give A1 and A2. For each nonzero frequency the square-free polynomial and compactly separated, smooth roots give A3 and A4. Negating all roots when switching sides of the evolution equation has no effect on those tests.

A datum whose image has positive distance from the edge of the state range has a unique $C_t H^r$ solution on a common short interval for nearby data. Convergent initial sequences give convergence in $C_t H^r$ on that interval. The continuation criterion uses this distance and the $C^1$ bound. Applying it at successive orders gives persistence of smoothness there. The graded initial and solution norms have $f$ in $H^(r+2)$, $∂_t f$ and $b$ in $H^(r+1)$, and $N,q,p,θ$ in $H^r$. On compatible jets these are equivalent to the augmented norm. To generate the residuals of page 2 from independently chosen geometric data at finite regularity one can take $h$ in $H^(r+3)$ and $k$ in $H^(r+2)$. This accounts for the curvature and divergence in the constraints.

The derivative errors $∂_j f-s_j$ are transported homogeneously. Differentiating the equation for $z$ and subtracting the equation for $w_i$ cancels the two density gradients. The resulting error system has the same strongly hyperbolic principal block and zero initial data. It keeps $w_i=∂_i z$. Maxwell antisymmetry gives $square_g C=0$. The initial electric Gauss constraint and $C=0$ set its normal derivative to zero. Closure holds because $F=dd A$. With Maxwell, the scalar wave, geodesic motion and continuity restored, the stress has zero covariant divergence. The contracted Bianchi identity yields a homogeneous wave equation for $H$. The normal Einstein constraints and $H=0$ give its two zero initial jets. Thus the unreduced equations hold.

The material flow has positive volume Jacobian for a shorter time while $b$ is spatially Lipschitz. Advecting the compatible oscillator data gives the full source on a material patch inside that slab. A local label extension suffices along flow lines originating inside a smaller patch. Smooth changes of the prepared data give controlled changes of the source. A choice of free Darboux labels adds admissible lifts; the theorem does not supply a unique continuous rule selecting those labels from unlabeled dust.

For comparison, Theorem 3.1 and Corollary 3.2 of #cite(<cbf>,form:"prose") cover charged pressure-free matter with fixed charge-to-mass ratio and a Maxwell potential. Their reduced uniqueness uses $s>3/2+2$. Taking charge zero gives the constant-scalar comparison. Their stronger maximal geometric uniqueness result has different hypotheses. The fifteen-wave system here treats a moving scalar directly and establishes the local fixed-gauge result just stated.

#pagebreak()
= A finite boundary of the curvature chart <fold>
Keep $J,μ$ and the covariant $F$ fixed while varying the ten metric or seed entries. In a rest tetrad let $G=op("diag")(-1,1,1,1)$ and normalize $Z=2Y/ρ_*$, $cal(K)=2K/ρ_*$ at the reference density. The seed metric derivative has Frobenius norm $1+sqrt(3)$ at $Z=I$. Differentiating the Maxwell stress there gives
$ norm(D_Z cal(K)-I) ≤ 2(1+sqrt(3))(3/2+sqrt(2))β <16β quad (β>0). $
At zero field its perturbation vanishes. Thus $β<1/16$ guarantees an inverse connected locally to the zero-field branch. Its derivative is bounded by $1/(1-16β)$. Stronger fields can still lie on a regular chart.

For a nonzero null field, the evolution-first computation factors the Maxwell derivative as a rank-three update. The action-first computation uses all ten columns directly. My independently differentiated fixed-current metric map gives the same determinant ratio
$ det(D_g cal(K))/det(D_g Z)=(1+2β)(1+2β-β^2). $
The determinant vanishes at $β_c=1+sqrt(2)$. The full matrix has rank nine. With the right and left null vectors used in the evolution-first normalization, the contracted Hessian is $-6-3sqrt(2)$. Its nonvanishing is invariant under nonsingular coordinate changes and nonzero null-vector rescaling. Straightening the nine regular coordinates gives the fold normal form. Two nearby constitutive preimages on one side do not establish two complete histories with identical Cauchy data.

An independent finite-time realization uses the locally rotationally symmetric metric with scale factors $A,A,C$, covariant dust momentum $u_z=-w$, and
$ F=a_0(dd z-C^(-1)dd t)∧dd x, quad γ=sqrt(1+w^2/C^2), quad
ρ=M/(A^2 C γ), quad dot(φ)=L/(A^2 C), quad M w=λ a_0^2 . $
The raised Maxwell density $A^2 C F^(t x)=a_0$ is constant and both electromagnetic invariants vanish. Opposite matter and radiation momenta cancel. Put $H=dot(A)/A$, $Z_c=dot(C)/C$, and $v=w/(C γ)$. The normal energy is $e=ρ/(1-v)+dot(φ)^2/2$, with pressures $p_z=v ρ/(1-v)+dot(φ)^2/2$ and $p_x=p_y=dot(φ)^2/2$. The two spatial Einstein equations give smooth ODEs for $H,Z_c$, and the Hamiltonian residual satisfies $dot(cal(H))=-(2H+Z_c)cal(H)$.

At the encounter choose $κ=λ=ρ=1$, $A=1$, $C=2$, $v=sqrt(2)-1$, $M=2γ$, $w=2γ v$, $a_0^2=2$, $dot(φ)=2/3$, $H=-1$ and $Z_c=-1/9-sqrt(2)/4$. The constraint holds. Since $β=2v/(1-v)^2$ and $dot(β)=-Z_c lr((1+v))^2 β$, the crossing slope is $frac(11,9)+frac(13sqrt(2),18)>0$. Starting just before it gives finite proper time $dd τ=γ^(-1)dd t$ along each worldline. The metric, density, scalar and a nonzero oscillator amplitude remain smooth. The well-posed rotating torus family and this strong-field existence example serve different purposes. The result supplies no dynamical route from that weak-field family to the fold.

#pagebreak()
= Scientific disposition <disposition>
*Affine variation and constitutive algebra.* Retain the action-first argument for varying the independent connection before passing to a metric. Its explicit seed inverse and moving-scalar crossing complement the evolution-first rank-three reduction of the ten-component Jacobian. The differing cokernel numbers concern different axes and normalizations. Direct replays reproduce both submissions, and the independent fixed-current Hessian check confirms a genuine fold.

*Admissible data and time evolution.* Retain the evolution-first first-order reduction, its one-density cubic, its Sobolev grades and the material contact transport. Use the stronger initial-jet comparison from the Director and the explicit gap estimate on page 4. The earlier mixed-data examples and prospective controls were disclosed to both investigators. Their independent periodic preparations, sign checks, fold parameterizations, and the checks in this assessment establish nonvacuity beyond a common preliminary ansatz.

*Referee objections.* The action referee's two clarifications govern the statement on pages 1–2. Maxwell closure follows from a potential, and the torus neighborhood uses the exact magnetic cohomology sector. The original evolution-first referee found that two displayed differentials could be read as $dd(t/C)$ and $dd(t/γ)$. Only the revised edition is used for this field and proper-time calculation. Its page 8 displays $C^(-1)dd t$ and $γ^(-1)dd t$ explicitly. The original referee independently rechecked the current PDF and closed RC-01, and the negative tests distinguish the two readings.

*Evidence boundary.* The finite independent Lean target concerns the five-coordinate polynomial on page 4. The target is approved. Native proof and its independent formal-scientific review form a separate record in this study. The journal-ready article, its independent reader, fidelity assessment, and local knowledge-publication receipts belong to later gates. These checks are not premises of the local analytic argument. No empirical validation or selection of this action by the original manifold and unspecified order has been established.

*Recommendation.* Accept the conditional mathematical result on the stated prepared, regular data and the obstruction to extending its curvature inverse smoothly through the demonstrated null-field fold. Fixed-gauge source histories project to Einstein–Maxwell–massless-scalar histories with neutral oscillator-carrying dust. Global evolution through caustics, arbitrary independent affine jets, vacuum boundaries and global clock choices remain separate questions.

The companion exact-check program is #raw("verify_synthesis.py"). Its output records the jet ranks, a three-wave test and the independent nonconstant-scalar crossing. The source-linked synthesis record identifies both current manuscripts, both assigned reviews, their preserved predecessor and the independent evidence versions.

#bibliography("references.bib",style:"apa",title:[Primary references])
