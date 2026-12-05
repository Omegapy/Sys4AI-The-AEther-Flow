#let dd = math.upright("d")
#let ink = rgb("#254452")
#set document(title: "Local Cauchy evolution and a curvature fold in an incremental affine gravity model")
#set page(paper: "us-letter", margin: (x: 0.84in, top: 0.71in, bottom: 0.67in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11.1pt)
#set par(leading: 0.47em, spacing: 0.61em)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 17pt, fill: ink)
#show heading.where(level: 2): set text(size: 12.5pt)
#let statement(body) = block(width: 100%, inset: (x: 9pt, y: 6pt), fill: rgb("#f2f5f5"), stroke: (left: 1.4pt + ink), body)

#text(size: 23pt, weight: "bold")[Local Cauchy evolution and a curvature fold in an incremental affine gravity model]
#parbreak()
#text(size: 10.4pt, fill: ink)[Æther-Flow research programme · Mathematical relativity · December 2026]

#parbreak()
*Abstract.* Can initial data for an independent connection and matter determine their own spacetime metric and its evolution? For an explicit affine action with neutral oscillator-carrying dust, a Maxwell field and a massless scalar, we obtain a local solution map on a regular, positive-density branch. Its initial data form a graph of compatible connection jets, constrained metric and matter data, and chosen material labels. In fixed gauges the periodic metric, fields and dust evolve uniquely for a common short time. Prepared clock labels on an initial patch give a unique affine lift along its material worldlines. Both developments vary continuously with their respective data in a graded Sobolev topology. A density gradient that enters the differentiated Einstein equations is retained in the hyperbolic reduction. Its coupled wave block satisfies a finite polynomial identity independently checked in Lean. A second family of smooth solutions reaches a rank-nine fold of the map that reconstructs the metric from curvature. The dust proper time to the fold is finite. The original geometric ontology leaves the constitutive action open, so this is a result for the specified model.

= What the reconstruction has to predict <overview>
An affine connection specifies parallel transport. It does not, by itself, give the duration of a clock tick or the energy of a field. Here a symmetric curvature momentum supplies a Lorentz metric, and a material oscillator reads its proper time. An algebraic metric evaluated on one configuration would leave two questions unanswered. Which initial connections actually extend to solutions? Can the algebraic inverse cease to exist while those metric and matter fields stay smooth?

#statement[*Local result.* Choose an invertible constitutive branch, fixed coordinate and potential gauges, and compatible clock labels. Near the data constructed below, smooth constrained periodic metric and matter data with a positive single-stream density and timelike current have a unique short-time development on the three-torus. Chosen compatible clock labels on a patch determine a unique affine lift on a smaller material tube. Both solution maps are continuous in the topology specified in @dependence. This neighborhood contains overlapping electromagnetic flux, scalar momentum and dust vorticity.]

A distinct exact solution answers the second question. Its null electromagnetic field drives a loss of invertibility at the dust-frame bias $β=1+sqrt(2)$ (@fold, @crossing). The comparison concerns a finite boundary of this choice of curvature variables. The two examples answer different questions. A dynamical connection between their initial states remains open.

#pagebreak()
= A metric from an affine constitutive law <action>
Begin with an oriented smooth four-manifold. The underlying Æther-Flow proposal leaves its intrinsic order unspecified. The following fields, action and material preparation are additional postulates. The fields varied independently are a torsion-free $Γ^a_(b c)$, a vector density $J^a$ of weight one, scalars $θ,q,p,φ$, and an electromagnetic potential $A_a$. Use curvature $R^a_(b c d)=∂_c Γ^a_(d b)-∂_d Γ^a_(c b)+Γ^a_(c e)Γ^e_(d b)-Γ^a_(d e)Γ^e_(c b)$. We choose $κ,λ,m,ω>0$, zero cosmological constant and $c=ℏ=1$. Define
$ F=dd A, quad χ=dd θ+p dd q, quad μ=m+frac(p^2+ω^2 q^2,2), $
$ K=κ^(-1) op("Ric")_("sym") lr((Γ))-dd φ⊗dd φ. $
The geometry resembles the affine variational programme of #cite(<kw>,form:"prose"). The oscillator and its coupling to the current specify the particular material system here.

For a positive definite symmetric seed $Y$, set $d_Y=sqrt(det Y)$, $W=Y_(a b)J^a J^b$, $s=μ^2 W/(4d_Y)$, $L_0=-s$, and $P_0=∂_Y L_0$. For a trial conjugate momentum $P$ let $π=2P$, $V=sqrt(-det π)$ and $g=V π^(-1)$. In the following expressions $Q$ and the Maxwell stress $T^F$ use this $g$ to raise indices:
$ Q(P,F)=-frac(V,4)F_(a b)F^(a b), quad
T^F_(a b)=F_(a c)F_b^c-frac(g_(a b),4)F_(c d)F^(c d). $
At fixed $J,μ,F_(a b)$ choose a smooth local solution $Y$ of $K=Y+λ T^F (g(Y),F)$. Integrate the weight-one density
$ L_I=L_0 (Y)+P_0:(K-Y)+λ Q(P_0,F)+J^a χ_a . $
The colon contracts both indices. The choice of a regular inverse of the shift is part of the branch. The other change of variables, from $Y$ to momentum, has an explicit inverse. In matrix notation
$ π=s lr((Y^(-1)-frac(2J J^top,W))), quad V=frac(s^2,d_Y), quad
g=frac(s,d_Y)lr((Y-frac(2(Y J)(Y J)^top,W))). $
The rank-one reflection reverses the current direction and gives signature $(-,+,+,+)$. With $N_J=sqrt(-g(J,J))$, $u=J/N_J$, $ell=u^♭$ and $ρ=μ N_J/V$, substitution gives $Y=ρ(g/2+ell⊗ell)$. This tensor is positive in a rest frame. It recovers the scale and metric for every admitted timelike current, independently of whether the curvature shift remains regular. In length coordinates $K,ρ$ have dimension $L^(-4)$, $F,dd φ$ have $L^(-2)$, $κ$ has $L^2$, and $μ,ω$ have $L^(-1)$.

#pagebreak()
= The equations selected by the action <variation>
At fixed covariant $F$, $δ_P Q=-T^F:δ P$. In varying $L_I$ the coefficient of $δ P_0$ is the defining shift $K-Y-λ T^F$, and the two explicit $δ Y$ terms cancel. Consequently $∂_K L_I=P_0$. The explicit $J$ and $μ$ derivatives in the seed term give $μ ell$ and $-N_J$. These cancellations matter because holding the reconstructed metric fixed during the original independent variation would give a different calculation.

For compactly supported variations of the symmetric connection, integration by parts in its Ricci variation gives
$ nabla_c π^(a b)=frac(δ_c^a U^b+δ_c^b U^a,2), quad U^a=nabla_b π^(a b). $
In four dimensions the trace reads $U^a=5 U^a/2$, hence $U=0$. Compatibility with the invertible inverse metric density fixes its volume derivative and then $nabla g=0$. Torsion freedom now gives $Γ=op("LC")(g)$. Varying the scalar, electromagnetic potential and current potential gives $square_g φ=0$, $nabla_a F^(a b)=0$ and $∂_a J^a=0$. The other Maxwell equation $dd F=0$ is the exterior-derivative identity for $F=dd A$.

The current and oscillator variations give $χ=-μ ell$, $u(q)=p$ and $u(p)=-ω^2 q$. Thus $u(μ)=0$. Contracting $dd p∧dd q$ with $u$ gives $-dd μ$, whereas contracting $dd(-μ ell)$ gives $-dd μ-μ iota_u dd ell$. This proves $iota_u dd ell=0$. Since $u$ is unit timelike this is the geodesic equation $nabla_u u=0$. Writing $J=V ρ u/μ$ turns particle conservation into $nabla_a (ρ u^a)=0$. A prepared oscillator with nonzero amplitude completes one cycle of phase in proper time $2π/ω$.

The inverse seed and the defining curvature shift give the Ricci tensor directly. Tracing with $g^(-1)$ and using the trace-free Maxwell stress yields
$ op("Ric")_(a b)=κ[ρ(ell_a ell_b+g_(a b)/2)+λ T^F_(a b)+φ_a φ_b], $
$ G_(a b)=κ[ρ ell_a ell_b+λ T^F_(a b)+φ_a φ_b-frac(g_(a b),2) φ_c φ^c], $
where $φ_a=∂_a φ$. The coupling $λ$ appears in the electromagnetic stress. Neutral dust follows geodesics even where that stress carries momentum. To check the normalization, the degree $-1$ seed obeys $P_0:Y-L_0=μ N_J$. Its mixed density is $P:K-μ N_J+λ Q+J^a χ_a$. Eliminating the connection gives $V R/(2κ)$ for the gravitational kinetic term.

A solution of these metric equations lifts to the original affine equations when the algebraic inverse is regular, its connection is Levi-Civita, $J=V ρ u/μ$, and the material labels satisfy the contact equation above. This converse specifies precisely which further data a metric Cauchy theorem must carry.

#pagebreak()
= Constrained data with rotation and two matter fluxes <data>
On a spacelike initial surface $Σ$, write $h$ for the spatial metric, $k=-cal(L)_n h/2$ for its second fundamental form and $Π=n(φ)$ for the normal scalar derivative. The normal is future unit timelike. In an oriented orthonormal frame the scalar and electromagnetic fields contribute energy and momentum
$ e=frac(Π^2+abs(dd_Σ φ)^2_h,2)+frac(λ,2)(abs(E)^2_h+abs(B)^2_h), quad
j=-Π dd_Σ φ+λ(E×B)^♭ . $
Fix the two Maxwell Gauss constraints, $op("div")_h E=op("div")_h B=0$. The Hamiltonian and momentum constraints then leave two dust residuals,
$ D=frac(R_h+(op("tr") k)^2-abs(k)^2,2κ)-e, quad P_i=frac(nabla^j k_(j i)-∂_i op("tr")k,κ)-j_i. $
If $D>abs(P)_h$, the unique future dust completion has spatial velocity $v=P^sharp/D$, Lorentz factor $γ=(1-abs(v)^2_h)^(-1/2)$, and rest density $ρ=D-abs(P)^2_h/D$. In fact $ρ γ^2=D$ and $ρ γ^2 v_i=P_i$. Here $P_i$ is a spatial residual, separate from the affine momentum $P^(a b)$.

Take a flat torus with $2π$-periodic coordinates, $κ=λ=1$, and $ε=1/16$. Set $k=-I$ with extra symmetric entries $k_(x z)=k_(z x)=ε cos z$, and take
$ E=ε(1,1,1), quad B=ε(0,cos z,0), quad φ=ε sin x, quad Π=ε. $
The periodic potential $A_x=ε sin z$, $A_y=A_z=0$, gives this magnetic field. Both Maxwell divergences vanish. Fix the initial spatial potential as part of the data, including its flat harmonic component. A periodic gradient changes the potential by gauge, and adding a harmonic one-form also leaves its curl fixed. At $x=z=0$ the electromagnetic momentum is $(-1,0,1)/256$, the scalar momentum is $(-1,0,0)/256$, and the dust residual is $(1/128,0,-1/256)$. On the whole torus, substitution gives $D=3-ε^2 lr((2+frac(cos^2 x,2)+frac(3 cos^2 z,2)))≥191/64$, $P_x=-ε sin z+ε^2 (cos x+cos z)$, $P_y=0$ and $P_z=-ε^2 cos z$. Hence $abs(P)≤19/256$ and $abs(v)≤19/764$.

To apply @weak the relevant energy is measured by the dust. Let $e_F=(abs(E)^2+abs(B)^2)/2$ in the normal frame and $u=γ(n+v)$. Since $abs(E×B)≤e_F$ and $abs(T^F lr((v,v)))≤e_F abs(v)^2$, the quadratic expansion gives $T^F lr((u,u))≤γ^2 e_F (1+abs(v))^2$. With $ρ=D/γ^2$ and $β=frac(2λ T^F lr((u,u)),ρ)$ this implies $β≤frac(1/64,(191/64)(1-19/764)^2)=3056/555025<1/16$. Here $λ=1$ and $2e_F≤1/64$. Let $S=D^2-abs(P)^2_h$ and call the spatial dust one-form $σ=ell|_Σ=P/sqrt(S)$. At the marked event $S^(3/2) (dd σ)_(z x)=-ε(D^2-P_z^2)<0$. The dust therefore has rotation while both matter fluxes are present. Nonvanishing persists on a smaller patch under sufficiently small smooth changes of the constrained data. A periodic potential restricts this neighborhood to the exact magnetic two-forms on the torus. A closed harmonic flux can be arbitrarily small and lie in another cohomology class.

== What the clocks add <clock>
Prescribed smooth initial labels must obey $dd_Σ θ_0+p_0 dd_Σ q_0=-μ σ$. Set $u(θ)=μ-p^2$. The oscillator laws imply $cal(L)_u lr((χ+μ ell))=0$ and $(χ+μ ell)(u)=0$, so the initial spatial condition propagates. Freely choosing compatible labels is possible on a contractible rank-two patch. Straighten a nonvanishing vector in the kernel of $dd σ$. Cartan’s identity makes this closed two-form constant along the kernel flow. In two transverse coordinates it is $j(x,y) dd x∧dd y$ with $j≠0$. Taking $W_0=y$ and $v_0=integral j(x,y) dd x$ with a fixed lower limit gives $dd σ=dd v_0∧dd W_0$. The closed one-form $σ-v_0 dd W_0$ therefore has a local primitive $U$ on the patch. Reciprocal rescaling and a constant shift, absorbed in $U$, give $0<v_0<1/m$. Set $I=(1/v_0-m)/ω$, $α=-ω U$, $q_0=sqrt(2I/ω)sin α$, $p_0=sqrt(2I ω)cos α$, $θ_0=-m U-W_0-p_0 q_0/2$. Since $p_0 dd q_0=I dd α+dd(p_0 q_0)/2$, these choices give the required contact. Projecting to unlabelled dust forgets this freedom.

#pagebreak()
= Which connection jets represent initial data? <jets>
An independent torsion-free connection has forty coefficients per point in four dimensions. Even if its symmetric Ricci tensor reconstructs an admissible metric at a point, its full normal derivative can fail the differential conditions imposed by metric compatibility. The way to test a complete proposed jet is a round trip in one fixed gauge.

*From metric to connection.* Fix a flat reference wave gauge, initial lapse one and shift zero. Take $g_(i j)=h_(i j)$, $g_(0i)=0$, $g_(00)=-1$ and $∂_t g_(i j)=-2k_(i j)$. The initial wave conditions determine the four remaining time derivatives. In this gauge
$ ∂_t g_(00)=2 op("tr")_h k, quad
∂_t g_(0i)=-frac(h_(i j) ∂_k lr((sqrt(det h) h^(k j))),sqrt(det h)). $
Use the chosen periodic $A_i$ of @data, set $A_0=0$ initially, take $E_i=F_(i a)n^a$, and impose the reference divergence gauge on $A$. Then $∂_t A_i=-E_i$, $∂_t A_0=h^(i j)∂_i A_j$ and $∂_t φ=Π$. The reduced Einstein waves determine the ten pure second normal metric derivatives because $g^(00)<0$. Mixed and spatial derivatives follow from the slice data. This determines $Γ=op("LC")(g)$ and its complete first jet.

*From connection to metric.* The offered $Γ$, its spatial derivatives and $∂_t Γ$ give $K$ after subtracting the scalar term. The two regular algebraic maps then supply $g,V,ρ,u$ from $K,J,μ,F$. For lapse $N_ell$ one reads $k_(i j)=-N_ell Γ^0_(i j)$. Form the metric and matter data, test all four Einstein constraints, both Gauss laws and the clock contact condition, and reconstruct the connection jet by the preceding prescription. Equality entry by entry is necessary. The development below is sufficient for data passing that test. This is the graph of compatible jets to which the Cauchy assertion applies.

To see why even full Ricci is insufficient, fix the lower connection and spatial derivatives and write $W^α_(b c)=δ(∂_t Γ^α_(b c))$. Then
$ δ R_(b d)=W^0_(d b)-δ_d^0 W^α_(α b). $
The map from the forty symmetric-lower-index components has rank thirteen for full Ricci and ten for symmetric Ricci. For spatial $d$, six symmetric spatial pairs and three mixed entries give nine outputs. The four outputs with $d=0$ are independently varied by spatial traces, giving thirteen in all. Symmetrization retains six spatial, three mixed and one temporal component. In an orthonormal frame set only $W^1_(22)=η≠0$. All Ricci entries stay fixed, but $δ R_(1202)=η$, $δ R_(2102)=0$. A Levi-Civita curvature is antisymmetric in its first index pair. On a spatially flat positive-density harmonic-time dust solution, adding $η t$ to $Γ^1_(22)$ realizes this smooth perturbation at $t=0$. It leaves the reconstructed data and all six target constraints unchanged on the slice and violates the curvature symmetry at the marked point.

Holding the metric one-jet and mixed and spatial second derivatives fixed leaves a ten-dimensional space of pure normal metric accelerations. Its induced derivative of $Γ$ has rank ten. The Ricci map restricted to that space has rank six, and the four normal wave-gauge conditions give rank ten jointly. The missing four directions before gauge fixing are the time-index metric accelerations. The normal-jet calculation distinguishes the topology of the compatible graph from an unrestricted norm on forty independent connection derivatives.

#pagebreak()
= A first-order system that retains the density gradient <reduction>
Write $f=(g_(a b),A_b,φ)$ for the fifteen wave fields. With flat reference connection $hat(Γ)$ set $H^a=g^(b c) (Γ^a_(b c)-hat(Γ)^a_(b c))$ and $C_A=g^(a b)hat(nabla)_a A_b$. Use the reduced Ricci tensor $op("Ric")_(a b)-(nabla_a H_b+nabla_b H_a)/2$, Maxwell's reduced equation $nabla^a F_(a b)+∂_b C_A=0$, and the scalar wave. The two mixed second derivatives of $A$ cancel. Each component obeys $g^(a b)∂_a∂_b f=G_f$ with lower-order dependence on the metric, first wave derivatives and dust variables. Only the ten metric sources contain the density.

Set $b^i=u^i/u^0$, $D_t=∂_t+b^i∂_i$ and $N=V ρ u^0$. Timelikeness fixes $u^0=(-g((1,b),(1,b)))^(-1/2)$. Conservation is $D_t N=-N∂_i b^i$, while the geodesic equation transports $b$ with a smooth connection source. For each wave component write $p_f=∂_t f$ and $s_j=∂_j f$. Take
$ D_t f=p_f+b^j s_j, quad D_t s_j=∂_j p_f+b^k∂_j s_k, $
$ ∂_t p_f=frac(G_f-2g^(0i)∂_i p_f-g^(i j)∂_i s_j,g^(00)). $
These equations transport $∂_j f-s_j$ homogeneously when it vanishes initially. The variables $z=(f,p_f,s,b)$ have 78 components. Write their equations as $∂_t z=A^j (z)∂_j z+G(z,N)$. Density would lose a derivative if $∂_i b^i$ were estimated at the same regularity as $N$. Introduce $w_i=∂_i z$ and evolve
$ ∂_t w_i=A^j∂_j w_i+(D_z A^j lr([w_i]))w_j+G_z w_i+G_N ∂_i N, $
$ D_t N=-N sum_i (w_i)^(b^i). $
The last sum selects the three velocity derivatives already present in $w_i$. The density gradient in the differentiated metric forcing remains a principal term. Subtracting the $w_i$ equation from the spatial derivative of the $z$ equation cancels both copies of $G_N∂_i N$. The resulting homogeneous error system preserves $w_i=∂_i z$ from zero initial error. The subsystem for $z,w,N$ closes on the torus. Its coefficients and sources are independent of all three labels. Along its material flow the labels obey
$ D_t (q,p,θ)=(u^0)^(-1) lr((p,-ω^2 q,μ-p^2)). $
The augmented system has $78+3·78+1+3=316$ coordinates. Its extra coordinates implement derivative and gauge constraints and do not count independent physical degrees of freedom.

#pagebreak()
= Why the shared density leaves three characteristic speeds <symbol>
Fix a nonzero spatial covector $ξ$. Set $a=b dot ξ$, $h_0=-2g^(0i)ξ_i/g^(00)$, $L^j=-g^(i j)ξ_i/g^(00)$ and $l=L dot ξ$. A normal wave momentum, its spatial covector and a density perturbation give a five-coordinate state $(p,s,d)$. For a possibly nonzero density coupling $c$, its right-hand-side principal map is
$ A(p,s,d)=(h_0 p+L dot s+c d, ξ(p+b dot s)-a s,-a d). $
Adding $a$ times the identity removes the density output and puts the spatial output along $ξ$. Write $W(x,y)=(x,y ξ,0)$. Then
$ (A+a I)(p,s,d)=W((h_0+a)p+L dot s+c d,p+b dot s), $
$ A W(x,y)=W(h_0 x+l y,x). $
On these two coefficients the second iterate equals $h_0$ times the first plus $l$ times the identity. Consequently the full block obeys the following identity.

== The cubic polynomial <cubic>
#statement[$ (A^2-h_0 A-l I)(A+a I)=0. $]
The Lean 4 companion checks this exact polynomial on one five-coordinate block for *all* real triples $ξ,b,L$, real scalars $h_0,c$ and real input states. The proof uses the image identity above. It also covers $ξ=0$ and repeated roots. The exact exported theorem was compared with its independently fixed mathematical type, then checked by a fresh kernel replay using the foundational axioms #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound").

There is one physical density in the augmented system. Embed that coordinate diagonally into sixty copies of the wave block, and carry the remaining 75 pure transport variables unchanged. This map is injective and intertwines the two principal matrices, because each copied density obeys the same $-a d$ law. The cubic therefore annihilates the complete system. Timelike separation requires additional geometry. With spatial metric $h$, lapse $N_ell$ and shift $B_s$, the value controlling separation of the material and null factors is
$ Δ=l-a(h_0+a)=N_ell^2 abs(ξ)^2_(h^(-1))-((b+B_s) dot ξ)^2
≥(N_ell^2-abs(b+B_s)^2_h)abs(ξ)^2_(h^(-1))>0. $
The covector $(-a,ξ)$ annihilates the timelike material tangent. Equivalently, the quadratic $X^2-h_0 X-l$ is strictly negative at the material root $-a$. Thus $-a$ lies between two distinct real null speeds. At either null speed the density and pure-transport components vanish. The two-coordinate recurrence gives one longitudinal eigenvector per wave, and the fifteen waves together with their three differentiated copies give sixty such vectors per null root. The square-free polynomial makes the symbol diagonalizable. Thus the other $316-2·60=196$ coordinates carry the material eigenvalue. The spectral projectors depend smoothly on the principal matrix while the roots are separated. Their squared norms give the positive symmetrizer $sum_i P_i^top P_i$, uniformly bounded and coercive on a compact unit cosphere with strict margins. This supplies the principal-part hypothesis used for local evolution.

#pagebreak()
= Local time, topology and the return to the full equations <dependence>
Consider integer $r≥4$ on the three-torus. Take an open bounded state domain whose closure lies in the Lorentzian, spacelike-slice, future-timelike, positive-density sector and the selected regular chart. Choose compatible initial data whose images stay a positive distance from its boundary. Smoothness and bounded derivatives of coefficients and lower-order sources on this set give assumptions A1–A2 of #cite(<ds>,form:"prose"). For every nonzero frequency the square-free cubic, the smooth separated speeds and constant multiplicities give A3–A4. With the opposite sign convention for the evolution matrix all three speeds reverse together.

Theorems 2.4–2.6 of that work give a unique $C_t H^r$ solution on a common short interval for sufficiently close initial data. If augmented periodic data converge in $H^r$, their solutions converge on that interval in $C_t H^r$. The continuation criterion uses the state margin and the $C^1$ bound. Applying higher-order estimates on the common lower-order interval yields smooth persistence. On compatible jets the augmented norm is equivalent to the graded norms
$ f in H^(r+2), quad ∂_t f,b in H^(r+1), quad N,q,p,θ in H^r . $
For the free geometric construction of the dust residuals in @data one sufficient choice is $h$ in $H^(r+3)$ and $k$ in $H^(r+2)$, owing to curvature and divergence. These are regularity conditions for that method of generating data. The affine graph in @jets carries the topology induced by the reconstructed metric, prepared labels and matter variables. The estimate is fixed-gauge and compares data in this topology.

The reduced solution has to satisfy the original differential equations. The homogeneous evolution for the derivative errors preserves the auxiliary identities described in @reduction. Maxwell antisymmetry gives a homogeneous wave for $C_A$. Its initial value and the electric Gauss constraint supply zero Cauchy data, so Maxwell's full equation holds. With the scalar wave, mass conservation and geodesic dust, the total stress has zero covariant divergence. Contracted Bianchi then gives a homogeneous wave for $H$, of the form $square_g H_b+R_b^a H_a=0$. The chosen wave gauge and the four Einstein constraints give its zero value and normal derivative on the slice. This proves the full Einstein equations.

The periodic bulk solution of @reduction supplies a Lipschitz material flow on the torus. To use labels given only on a patch $U$, choose $U_0$ compactly contained in $U$ and a fixed smooth cutoff supported in $U$ and equal to one near the closure of $U_0$. Multiply each of $q_0,p_0,θ_0$ by this cutoff and extend by zero. This defines a bounded map from $H^r lr((U))$ to periodic $H^r$. Transport these extensions by the bulk flow. Any two extensions agreeing on $U_0$ solve the same ordinary differential equations there along the same worldlines, so the labels, $μ$ and lifted $J$ agree on the material tube from $U_0$. The vanishing contraction and Lie transport in @clock preserve contact on this tube. Shorten the common interval to preserve the chart, positivity and the flow Jacobian. For nearby prepared data use the same bounded extension and identify curves by their initial points in a common smaller patch. The periodic estimate and restriction give continuous dependence of the affine lift there for the chosen labels. Different choices of compatible labels can lift the same unlabelled dust. The argument assumes no continuous rule that chooses them from dust alone. Charged Einstein–Maxwell dust has a related Cauchy theorem (#cite(<cbf>,form:"prose"), theorem 3.1 and corollary 3.2). Its constant charge-to-mass ratio and matter hypotheses give the neutral constant-scalar comparison. The derivative-augmented argument above supplies the present moving-scalar case.

#pagebreak()
= Ten curvature directions and the loss of a regular inverse <weak>
At a dust rest event keep the coordinate density $J$, $μ$ and the *covariant* two-form fixed as the metric varies. In a rest frame let $G=op("diag")(-1,1,1,1)$ and normalize $Z=2Y/ρ_*$ and $cal(K)=2K/ρ_*$ by the original density. Then $Z=I$ at the base point. The inverse seed derivative on the temporal and normalized spatial-trace coordinates sends $(x,y)$ to $(-x+sqrt(3)y,-2y)$. Trace-free and mixed components have unit norm, so $norm(D_Z g)=1+sqrt(3)$ in the Frobenius norm.

With $S_F=abs(E_u)^2+abs(B_u)^2$, the three terms in the fixed-form Maxwell stress variation are bounded by $S_F$, $S_F/2$ and $sqrt(2)S_F$ times the metric-increment norm. These follow from $norm(F)_"op"^2≤S_F$, $norm(F)_"F"^2=2S_F$ and the two identical inverse-metric variations in the scalar trace. At the rest event $β=λ S_F/ρ_*$. Thus
$ norm(D_Z cal(K)-I) ≤2(1+sqrt(3))(3/2+sqrt(2))β<16β quad (β>0). $
At zero field this perturbation vanishes. The Neumann bound gives $norm((D_Z cal(K))^(-1))≤1/(1-16β)$ for $β<1/16$. Scaling $F$ by $sqrt(t)$ at fixed seed connects the local inverse to zero field. The curvature varies along this comparison path; the bound is sufficient and leaves room for stronger regular fields.

== A rank-nine fold for null electromagnetic data <fold>
Put $F_1=l∧s$ and $F=f F_1$, where $l=(-1,0,0,1)$ and $s=(0,1,0,0)$ are covectors, and set $β=2λ f^2/ρ_*$. In metric coordinates $ρ/ρ_*=sqrt(-g_(00))/sqrt(-det g)$, so the seed differential includes the change of density at fixed $J$. Define $B,C$ using the unit form $F_1$. The map $C$ evaluates a metric increment on $(G l,G l)$, $(G l,G s)$ and $(G s,G s)$. The columns of $B$ are $G/2-s s^top$, $l s^top+s l^top$ and $-l l^top$. Since Maxwell stress is quadratic in the fixed covariant field, the physical and normalized differentials at $G$ are respectively $D_g T(g,F)=f^2 B C$ and $D_g cal(K)=D_g Z+β B C$. For instance, varying only $g_(11)=1+t$ gives $T(g,F)=frac(f^2,1+t) l⊗l$, so $f=3$ gives $δ T_(00)=-9$. After factoring the invertible $D_g Z$, the identity $det(I+X Y)=det(I+Y X)$ reduces the determinant to three coordinates.
$ C(D_g Z)^(-1)B=mat(1,0,-2;0,2,0;-1,0,1), quad
frac(det(D_g cal(K)),det(D_g Z))=(1+2β)(1+2β-β^2). $
This identity still gives the determinant in all ten symmetric coordinates. At $β_c=1+sqrt(2)$ the minor obtained by deleting the $00$ row and column is $-(β-1)(1+2β)^2/2≠0$ and the full rank is nine. A determinant zero alone would leave the singularity type open. Write $r_2=sqrt(2)$. One metric kernel has nonzero entries $(H_(00),H_(03),H_(11),H_(22))=(r_2,-1,1-r_2,1)$. A left null covector has $(w_(00),w_(03),w_(22),w_(33))=(1+r_2,2+2r_2,2+r_2,1)$. It acts on the ten independent symmetric coordinates, counting each off-diagonal entry once. Along $g(t)=G+t H$ the two second derivatives paired with $w$ are $6-5r_2$ for the fixed-current $Z$ and $16-14r_2$ for $T(g,F_1)$. At $β_c$ their weighted sum is $w dot D_g^2 cal(K)[H,H]=(6-5r_2)+β_c (16-14r_2)=-6-3r_2≠0$. The inverse function theorem straightens nine output coordinates. The remaining scalar has a nondegenerate critical point, which establishes a local fold and two nearby constitutive preimages on one side.

#pagebreak()
= A smooth history reaches the fold in finite proper time <crossing>
Take the locally rotationally symmetric Bianchi I metric $dd s^2=-dd t^2+A(t)^2 lr((dd x^2+dd y^2))+C(t)^2 dd z^2$ with $A,C>0$. In this section $A$ denotes a scale factor. With conserved covariant dust momentum $u_z=-w<0$ set
$ γ=sqrt(1+w^2/C^2), quad v=w/(C γ), quad u=γ ∂_t-w C^(-2)∂_z. $
Oppositely directed null radiation, dust of rest density $ρ$ and a homogeneous moving scalar solve the matter equations with
$ F=a_0 (dd z-C^(-1) dd t)∧dd x, quad
ρ=frac(M,A^2 C γ), quad dot(φ)=frac(L_s,A^2 C), quad M w=λ a_0^2 . $
The field is closed, $F_(t x)=-a_0/C$, $A^2C F^(t x)=a_0$, and both electromagnetic invariants vanish. The cyclic spatial momentum gives a geodesic and the mass law is $A^2 C ρ u^0=M$. Cancellation of electromagnetic and dust momentum imposes the last equality above. With $e_0=ρ/(1-v)$ and $e_s=dot(φ)^2/2$ the total normal-frame energy and pressures are $e=e_0+e_s$, $p_z=v e_0+e_s$, $p_x=p_y=e_s$.

Write $H=dot(A)/A$ and $Z_c=dot(C)/C$. The spatial Einstein equations and Hamiltonian residual are
$ dot(H)=-frac(3H^2+κ p_z,2), quad
dot(Z)_c=-dot(H)-H^2-Z_c^2-H Z_c-κ p_x, $
$ cal(H)=H^2+2H Z_c-κ e, quad dot(cal(H))=-(2H+Z_c) cal(H). $
Together with the two scale-factor equations these form a smooth ordinary differential system wherever $A,C$ stay positive. Its solutions propagate the constraint from one time slice. Dust-frame radiation gives $β=2v/(1-v)^2$, $dot(v)=-Z_c v(1-v^2)$ and $dot(β)=-Z_c (1+v)^2 β$.

In normalized units at $t=0$ choose $κ=λ=ρ=1$, $A=1$, $C=2$, $v=sqrt(2)-1$, $M=2γ$, $w=2γ v$, $a_0^2=2$, $dot(φ)=2/3$, $H=-1$ and $Z_c=-1/9-sqrt(2)/4$. The momentum cancellation and Hamiltonian constraint both hold. At this event $β=1+sqrt(2)$ and $dot(β)=11/9+13sqrt(2)/18>0$. Smooth ODE evolution therefore gives earlier regular states arbitrarily close to the fold. Along each material worldline,
$ dd τ=γ^(-1) dd t. $
Proper time to the encounter is finite. Locally $ell=-γ dd t-w dd z$ is closed, and a phase with $dd τ_"phase"=-ell$ satisfies $u(τ_"phase")=1$. Any nonzero oscillator amplitude can be transported with this phase, giving finite material variables and current at the encounter.

At that event a smooth open inverse of the chosen curvature map fails. The metric and matter extend through it in the displayed description. This distinction locates the obstruction in the constitutive variables. The two algebraic preimages on one side do not by themselves determine the number of complete histories with the same initial jets.

#pagebreak()
= Consequences and reproducibility <scope>
A geometric initial-value question has two parts in this model. Algebraic reconstruction first associates a metric with the symmetric Ricci input. The affine equations then require the *entire* initial connection jet to agree with the corresponding Levi-Civita evolution. The Ricci-invisible curvature perturbation in @jets shows an example in which the same constrained metric can be read from a jet that cannot carry it. In the compatible class, retaining the shared density gradient closes the evolution equations. Proper time gains a material interpretation only after a compatible oscillator preparation has been chosen.

The weak rotating example has periodic metric and matter evolution in the exact magnetic class on a torus. Its affine current and clock are reconstructed on the smaller material tube where contact was prepared. Their uniqueness and continuity are relative to the chosen initial labels and gauges. The strong-field fold uses a separate local potential chart and a smooth anisotropic history. Together they give an admissible sector and a precise boundary for this affine completion. They leave global evolution past dust caustics, the vacuum boundary, global material labels, selection of this action from the bare ontology and empirical tests open.

*What can be reproduced.* The editable Lean source in #raw("lean/AEtherFlow/Finite/CauchyEvolution.lean") contains the checked theorem #raw("augmented_cubic") and its auxiliary lemmas. It establishes the real polynomial in @cubic. The companion #raw("reproduce.py") runs exact arithmetic tests of the Ricci ranks, the common-density symbol, the full rank-nine determinant and the constrained crossing. It also checks the displayed Maxwell field and pulls back proper time on the moving dust. Source versions, commands, supported scope and the independent kernel evidence are listed in #raw("sources.md"). The quasilinear theorem and physical constraint propagation require the mathematical arguments in @dependence.

*Attribution.* The Æther-Flow programme supplied the model and the question. The article presents a locally reviewed synthesis of two independently constructed solutions. Separate project reviewers checked the submitted arguments, parameters and examples, and an independent proof author and reviewer checked the finite Lean result. The formal and arithmetic checks test stated deductions under the declared source assumptions.

#bibliography("references.bib",style:"apa",title:[References])

