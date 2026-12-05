#let dd = math.upright("d")
#let ink = rgb("#213b48")
#let muted = rgb("#425c66")
#set document(title: "Which rotating Einstein dust flows can carry an affine clock?")
#set text(font: "Libertinus Serif", size: 11.6pt, lang: "en")
#set par(leading: 0.61em, spacing: 0.77em)
#set page(paper: "us-letter", margin: (x: 0.88in, top: 0.77in, bottom: 0.73in),
  header: [#text(size: 9pt, fill: muted)[Æther-Flow Research Programme #h(1fr) Mathematical relativity]],
  footer: context [#line(length: 100%, stroke: 0.4pt + luma(198)) #v(-0.12em)
    #text(size: 8.8pt, fill: muted)[Affine clocks and rotating dust #h(1fr) #counter(page).display("1")]])
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 17pt, fill: ink)
#show heading.where(level: 2): set text(size: 13pt, fill: ink)
#let highlight(body) = block(width: 100%, inset: (x: 9pt, y: 6pt), fill: rgb("#f0f4f5"), stroke: (left: 1.3pt + muted), body)

#text(size: 26pt, fill: ink, weight: "bold")[Which rotating Einstein dust flows can carry an affine clock?]
#parbreak()
#text(size: 11pt, fill: muted)[Æther-Flow Research Programme · 5 December 2026]

*Abstract.* A metric and a geodesic dust velocity determine proper time along each particle. Can the particles carry harmonic clocks that also satisfy an affine matter action across neighboring worldlines? On a smooth, positive-density tube in the regular weak-field branch, a freely prepared clock exists precisely when the rotation two-form is the wedge of two smooth exact one-forms near the event. For a prescribed clock a different compatibility condition retains its initial position and momentum. We construct periodic Einstein–dust data that fail the free test at an isolated rotation zero for either sign of the curvature perturbation. Adding one transported canonical pair suffices locally when a running clock may be chosen. Two pairs are necessary and sufficient to accommodate every prescribed preparation. A finite array of neighboring clocks can give identical closed synchronization offsets on two constrained flows with different local liftability. Independent bounds on spatial derivatives and clock errors can locate a zero and discriminate the two cases.

= A selection rule for matter <question>
A clock can keep the correct time along every worldline while failing an equation that relates clocks *across* the stream. In the model studied here the cross-worldline equation equates the velocity covector, multiplied by the effective mass of one particle, to a one-form built from the material fields. A *lift* is a smooth choice of all affine fields which solves that action and projects to the identified metric, dust, Maxwell field and scalar. Prescribed clock readings, when given, must also be recovered on the same material bodies.

Consider a small contractible tube before dust worldlines cross. Use proper time $τ$ from a transverse section and comoving spatial coordinates. The velocity covector is $u^♭=-dd τ+B$ and its spatial rotation is $dd B$. A free preparation allows both initial oscillator fields to vary. A fixed preparation specifies the displacement $q_0$ and momentum $p_0$ at every point of the section. The current potential $θ_0$ can vary in either case. With effective mass $μ=m+(p_0^2+ω^2 q_0^2)/2$, write $D=-μ B-p_0 dd q_0$.
#highlight[*Original action.* A free lift exists exactly when $dd B=dd a∧dd b$ for smooth functions on a neighborhood. A fixed lift exists exactly when $dd D=0$ there.]
Both statements concern local smooth fields. Pointwise decomposition of an alternating form in three dimensions leaves their neighborhood compatibility undecided. @free and @fixed construct the fields, @torus gives an admissible excluded target, and @precision gives the conditions for testing exclusion with clocks.

#pagebreak()
= The forward map from affine fields <forward>
The original Æther-Flow ontology supplies a smooth four-manifold and an as-yet unspecified intrinsic order. The following fields, action, future orientation and identification of source and spacetime events are additional physical assumptions. The comparison spacetime is four-dimensional general relativity with signature $(-,+,+,+)$ and $Λ=0$. Fix $κ,λ,m,ω>0$ and units $c=ℏ=1$. Use the Ricci convention $R^a_(b c d)=∂_c Γ^a_(d b)-∂_d Γ^a_(c b)+Γ^a_(c e) Γ^e_(d b)-Γ^a_(d e) Γ^e_(c b)$.

The independent fields are a torsion-free connection $Γ$, a future weight-one number current $J^a$, material scalars $θ,q,p$, a massless scalar $φ$ and an electromagnetic potential $A$. Set $F=dd A$, $χ=dd θ+p dd q$, $μ=m+(p^2+ω^2 q^2)/2$ and $K=κ^(-1) op("Ric")_("sym") lr((Γ))-dd φ⊗dd φ$. For a positive definite symmetric seed $Y$, let $d_Y=sqrt(det Y)$, $W=Y(J,J)$, $s=frac(μ^2 W,4d_Y)$ and $L_0=-s$. Its seed momentum is $P_0=∂_Y L_0$. Define the metric associated to a trial momentum $P$ by $π=2P$, $V=sqrt(-det π)$, $g=V π^(-1)$. This metric raises indices in the Maxwell density and stress.
$ Q(P,F)=-frac(V F_(a b) F^(a b),4), quad T^F_(a b)=F_(a c) F_b^c-frac(g_(a b) F_(c d) F^(c d),4). $
The incremental source action integrates the following density, with $Y$ solved locally from its stated shift @cauchy.
$ L_I=L_0 lr((Y))+P_0:(K-Y)+λ Q(P_0,F)+J^a χ_a, quad K=Y+λ T^F. $
The colon contracts both indices. At fixed covariant $F$, $δ_P Q=-T^F:δ P$. The coefficient of $δ P_0$ therefore vanishes by the shift, while $δ_Y L_0=P_0:δ Y$ cancels the explicit seed variation. Thus $∂_K L_I=P_0$. Direct differentiation gives $π=s lr((Y^(-1)-frac(2J J^top,W)))$. In a seed-orthonormal basis this reflection reverses the current direction alone and yields a Lorentzian inverse metric density.

For compactly supported connection variations, integration by parts gives $∇_c π^(a b)=(δ_c^a S^b+δ_c^b S^a)/2$, where $S^a=∇_b π^(a b)$. The four-dimensional trace gives $S^a=frac(5 S^a,2)$, hence $∇π=0$. Taking its determinant fixes the volume derivative and yields $∇g=0$. Torsion freedom then makes $Γ$ the Levi-Civita connection of $g$.

Write $N=sqrt(-g(J,J))$, $u=J/N$, $U=u^♭$ and $ρ=frac(μ N,V)$. The explicit derivatives of $L_0$ at fixed seed are $∂_J L_0=μ U$ and $∂_μ L_0=-N$. The current equation is $χ=-μ U$. Varying $θ,p,q$ gives $∂_a J^a=0$, $u(q)=p$ and $u(p)=-ω^2 q$. These imply $u(μ)=0$. Contracting $dd χ=dd p∧dd q$ with $u$ gives $-dd μ$. Contracting $dd(-μ U)$ gives $-dd μ-μ iota_u dd U$. Since $μ>0$ and $g(u,u)=-1$, $iota_u dd U=0$ gives $∇_u u=0$. The source thus supplies a neutral freely falling dust and $∇_a lr((ρ u^a))=0$.

#pagebreak()
= Reversing the gravitational map <inverse>
The scalar and potential equations are $square_g φ=0$ and $∇_a F^(a b)=0$, together with the identity $dd F=0$. Substituting the inverse seed into the curvature shift gives the trace-reversed Einstein equation
$ op("Ric")_(a b)=κ[ρ(U_a U_b+g_(a b)/2)+λ T^F_(a b)+(∂_a φ)(∂_b φ)]. $
Its trace produces the usual massless-scalar stress, and the electromagnetic term is trace-free. This identifies the complete target fields $(g,u,ρ,F,φ)$. None of its geometric equations imposes the spatial material contact in @question.

Take a smooth target solution with future unit $u$, $ρ>0$, a single stream and a local Maxwell potential. Choose the constitutive branch connected to $F=0$. A sufficient condition on the whole tube is the dust-frame bound $β=frac(2 λ T^F lr((u,u)),ρ)≤β_*<1/16$. In the normalized rest frame the derivative of the shift correction has norm at most $16β$, so the inverse function theorem applies. Scaling the field by $sqrt(t)$ at fixed seed, $0≤t≤1$, connects this branch to zero field. The previous Cauchy study derives this sufficient curvature-inverse bound @cauchy.

In a purely magnetic dust rest frame $2 T^F lr((u,u))=abs(B_("mag"))^2$, so $β=b=frac(λ abs(B_("mag"))^2,ρ)$ in the notation of the magnetic study. That study called the fraction of direct action $η$. Over $0<b≤1/8$, every positive direct fraction gave a nonreal axial-compression characteristic, while the incremental endpoint $η=0$ had zero stiffness @magnetic. Here the action is that incremental endpoint. The signed $η$ in @torus independently labels an extrinsic-curvature perturbation. The axial propagation test and the bound $β≤β_*<1/16$ for curvature inversion address separate properties.

Take $Γ=op("LC")(g)$, keep $φ$ and choose a primitive $A$ of $F$. For any compatible material solution reconstruct the weight-one current and the seed by
#highlight[$ V=sqrt(-det g), quad J=frac(V ρ u,μ), quad Y=ρ(g/2+U⊗U). $]
In the dust rest frame $Y$ is positive definite. Its volume is $d_Y=frac(ρ^2 V,4)$ and $W=frac(ρ N^2,2)$ with $N=frac(V ρ,μ)$. Hence $s=frac(V ρ,2)$. Inserting these into the reflection gives exactly $π=V g^(-1)$ and $K=Y+λ T^F$. The normalization of the curvature momentum fixes the metric scale on the regular branch. These algebraic identities and the propagated contact of @fixed return every source equation. Contractibility suffices for the primitives used here.

A running oscillator has $u(p+i ω q)=i ω(p+i ω q)$, so its phase advances by $ω$ per unit proper time. A calibrated period $frac(2π,ω)$ fixes the clock unit. At zero amplitude the state is defined but its phase has no reading. Holding positions and clock origins fixed, amplitude and phase can distinguish two lifts of the same geometry. A number-flux measurement across a material section also distinguishes different $μ$ at fixed $ρ,u$, since $J$ scales as $1/μ$. Passive material relabelings transport the bodies, fields and observers together. Changing $A$ by a gradient or $θ$ by a constant preserves the stated readings. A gradient-only scalar probe is insensitive to a constant in $φ$.

In length coordinates $[ρ]=[K]=L^(-4)$, $[F]=[dd φ]=L^(-2)$, $[J]=L^(-3)$, $[κ]=L^2$, and $[m]=[μ]=[ω]=L^(-1)$ with dimensionless $λ$. Critical values and array sizes below use calibrated dimensionless torus coordinates. At exact zero current the positive-density chart ceases to apply. Recovering the scale of a limiting vacuum metric requires additional limiting clock data @vacuum.

#pagebreak()
= A free clock through zero amplitude <free>
The geodesic identity $iota_u dd U=0$ and $U(u)=-1$ give $cal(L)_u U=0$ by Cartan's formula. In proper-time material coordinates $u=∂_τ$ this says $U=-dd τ+B(x)$, with $B$ independent of $τ$. The free lift problem is to write this form as $-(dd θ+p dd q)/μ$. A phase angle would discard oscillator zeros. The following coordinates cover the three-dimensional space of values $(θ,p,q)$.
$ z=p/sqrt(ω)+i sqrt(ω)q, quad T=(θ+frac(p q,2))/m, $
$ v+i w=frac(z exp(-i ω T),sqrt(μ)), quad S=-T+frac(v w,2). $
Here $μ=m+frac(ω abs(z)^2,2)$. The unrotated area expression is $p dd q-q dd p$. Rotation by the variable angle $-ω T$ subtracts $ω abs(z)^2 dd T$ from it, and rescaling divides by $μ$. Together with $dd θ+p dd q=m dd T+(p dd q-q dd p)/2$ this yields the one-form identity
#highlight[$ -(dd θ+p dd q)/μ=-dd T-(v dd w-w dd v)/2=dd S-v dd w. $]
For $v^2+w^2<2/ω$ the inverse is smooth. Use $μ=frac(m,1-frac(ω(v^2+w^2),2))$, $T=-S+frac(v w,2)$, $z=sqrt(μ) exp(i ω T)(v+i w)$ and $θ=m T-frac(p q,2)$. The disk center $v=w=0$ represents $p=q=0$ without any division by amplitude.

*Necessity.* On the section $B=dd S_0-v dd w$, so $dd B=-dd v∧dd w$. This is a smooth two-potential representation through every point including an oscillator zero.

*Sufficiency.* Given smooth $a,b$ with $dd B=dd a∧dd b$, set $v=-a+c_1$ and $w=b+c_2$. The one-form $B+v dd w$ is closed. On a smaller coordinate ball integrate it to $dd S_0$. Choose the constants to place the marked value strictly inside the disk and away from the center, then shrink the ball to preserve both conditions. Extend $v,w$ unchanged along each particle and set $S=S_0-τ$. The inverse above gives $u(T)=1$, harmonic motion, and $dd S-v dd w=-dd τ+B$ on the tube. Thus a lift exists with a running clock if the preparation is free. A constant nonzero disk point gives such a lift when $B=0$.

On a constant rank-two patch, straighten the line field in the kernel of $dd B$. Since the form is closed, its Lie derivative along that kernel vanishes and its transverse form is $j(x,y)dd x∧dd y$. Taking $b=y$ and integrating $j$ in $x$ constructs $a$. An identically zero form also factors. At a point where the rank changes, the same two smooth functions must work throughout a neighborhood. The next constrained example makes that requirement consequential.

#pagebreak()
= Prescribed clock readings and changes of section <fixed>
For prescribed $q_0,p_0$ the oscillator energy, $μ$ and the canonical term $p_0 dd q_0$ are already fixed. The section equation for the remaining potential is $dd θ_0=D$, where
$ D=-μ B-p_0 dd q_0, quad dd D=-dd μ∧B-μ dd B-dd p_0∧dd q_0. $
Consequently $dd D=0$ is necessary and, by local exactness, sufficient for the original action. At a common zero of $p_0$ and $q_0$ their *gradients* can be independent. On a box with $B=0$, prescribing $q_0=x$ and $p_0=y$ gives $dd D=dd x∧dd y$ even at $x=y=0$. The stream admits a freely chosen original clock, yet that particular preparation fails.

To see why a section equation decides the full spacetime problem, evolve each oscillator from its prescribed values.
$ q_t=q_0 cos(ω t)+(p_0/ω) sin(ω t), quad
p_t=p_0 cos(ω t)-ω q_0 sin(ω t). $
Integrate $u(θ)=μ-p^2$. Allow also transported scalars $ℓ_i,σ_i$ for the extension in @pairs, with an empty sum for the original action. The residual $C=dd θ+p dd q+sum_i ℓ_i dd σ_i+μ U$ has $C(u)=0$. Because $U$, $μ$ and the added scalars are Lie-transported,
$ cal(L)_u C=dd(μ-p^2)-ω^2 q dd q+p dd p=0. $
Initial spatial contact therefore gives $C=0$ everywhere on the pre-caustic tube. Mass conservation and $u(μ)=0$ in the inverse current give $∂_a J^a=0$. Clock data or labels cannot be chosen afresh at successive times.

*Physical reslicing.* If $τ'=τ+f(x)$ then $B'=B+dd f$ and the new zero section lies at old time $t=-f(x)$. Read the same physical oscillators there to obtain $q_t,p_t$. Let $H_0=(p_0^2+ω^2 q_0^2)/2$ and $G=(p_t q_t-p_0 q_0)/2$. At fixed $t$ harmonic rotation preserves the one-form $α=frac(p dd q-q dd p,2)$. Evaluating $α$ on the oscillator velocity $(u(q),u(p))=(p,-ω^2 q)$ gives $H_0$. When the section time varies, the added component is therefore $H_0 dd t$. Hence
$ p_t dd q_t-p_0 dd q_0=dd G+H_0 dd t, quad D'-D=-dd(m f+G). $
Both $dd B$ and $dd D$ are invariant under this physical change of section. If an apparatus instead imposes the old numerical $q_0,p_0$ on the new section, it prepares different clocks. Its residual changes by $-μ dd f$, with derivative $-dd μ∧dd f$ in addition to the old value. A spatially varying energy can distinguish those two experiments.

#pagebreak()
= A constrained rotating flow with no original clock lift <torus>
Take a flat three-torus with $2π$-periodic normalized coordinates, $κ=1$, $F=0$, and a constant scalar with zero normal derivative. For future unit normal $n$ use $k=-frac(1,2) cal(L)_n h$. In $k=-I+L$ the nonzero perturbations and their symmetric partners are
$ L_(x z)=η sin(y)(1-cos(z)), quad L_(y z)=-η sin(x)(1-cos(z)), quad abs(η)≤1/8. $
The Hamiltonian constraint gives $E=((op("tr")k)^2-abs(k)^2)/2$ and the momentum constraint $P_i=∂^j k_(j i)-∂_i op("tr")k$. Thus
$ E=3-η^2(1-cos(z))^2(sin^2(x)+sin^2(y)), quad P=η sin(z)(sin(y),-sin(x),0). $
Here $P=P_i dd x^i$ is the dust momentum one-form on the slice. The displayed tuple lists its Euclidean components. The bounds $E≥23/8$ and $abs(P)^2≤1/32$ give $v=frac(P^sharp,E)$, $abs(v)^2≤2/529$, and $ρ=E-abs(P)^2/E≥527/184$. The velocity $u=(n+v)/sqrt(1-abs(v)^2)$ reproduces $E=ρ γ^2$, $P_i=ρ γ^2 v_i$ with $γ=(1-abs(v)^2)^(-1/2)$. These smooth, future-timelike constrained data therefore possess a short-time Einstein–dust development by Theorem 2.1 and Corollary 2.2 of #cite(<cbf>,form:"prose"). The zero Maxwell field and constant scalar solve their equations, and $β=0$ makes the gravitational shift the identity.

In the orientation $ν=dd x∧dd y∧dd z$, define rotation $X$ by $iota_X ν=dd B$. On the initial slice $B=frac(P,f)$ where $f=sqrt(E^2-abs(P)^2)$. With $h$ the displacement vector from the origin, the leading term is $B=(η/3)(y z dd x-x z dd y)+O(abs(h)^4)$. Taking the curl gives
#highlight[$ X(0)=0, quad D X(0)=(η/3)op("diag")(1,1,-2), quad det D X(0)=-2η^3/27. $]
The determinants at $η=-1/8,0,+1/8$ are $+1/6912,0,-1/6912$. When $η=0$, $B=0$ and @free supplies a running lift. Either nonzero sign gives a nondegenerate rotation zero.

Why does this exclude every free original clock on that neighborhood? If $dd B=dd a∧dd b$, then $X(a)=X(b)=0$. At a zero of $X$, differentiation shows that both $dd a$ and $dd b$ annihilate the image of $D X$. If either covector is nonzero, its kernel has dimension two. If both vanish, differentiating their wedge gives $D X=0$. Thus a nondegenerate zero is incompatible with such potentials. This obstruction is due to #cite(<graham>,form:"prose"). #cite(<deng>,form:"prose") state the determinant test on p. 429. For either nonzero $η$, the constrained data give an Einstein–dust solution with a regular gravitational inverse. Every original oscillator preparation on a neighborhood of the marked event fails the affine material contact equation. A singular derivative by itself leaves the neighborhood factorization undecided.

At a zero, a smooth reparametrization of material coordinates conjugates the derivative, and rescaling $ν$ to $b ν$ with a smooth nowhere-zero scalar $b$ multiplies it by $1/b$ at the zero. Physical reslicing preserves $dd B$ by @fixed. Hence the rank test does not depend on these choices.

#pagebreak()
= The least number of transported pairs <pairs>
The nonzero signed data of @torus already have a regular inverse gravitational map. To change the material selection rule alone, add $J^a sum_i ℓ_i ∂_a σ_i$ to the density. Each $ℓ_i$ variation gives $u(σ_i)=0$. Each $σ_i$ variation gives $∂_a lr((J^a ℓ_i))=0$, hence $u(ℓ_i)=0$ by number conservation. The contact is now $dd θ+p dd q+sum_i ℓ_i dd σ_i=-μ U$. At fixed current the added term is independent of metric, connection and curvature, and contributes no direct stress. Its exterior derivative contracts to zero with $u$ by transport. The oscillator rate, geodesic force law, number conservation, field equations and Maxwell cone therefore persist. #cite(<brown>,form:"prose") derives variational fluid labels. #cite(<yoshida>,form:"prose") treats completeness of generalized Clebsch potentials. The following local constructions retain the oscillator contribution.

*One additional pair suffices for freely prepared clocks.* On a coordinate box integrate $B_z$ in $z$ to obtain $S_0$ and write $B=dd S_0+a dd x+b dd y$. The integration function of $x,y$ allows adjustment of $a$ at the central point. Take $v=-a$, $w=x+c$ and choose their marked values strictly inside the disk of @free at nonzero radius. They stay there on a smaller box. The disk inverse determines $μ$ from this pair. Choose $σ=y$, $ℓ=-μ b$. Then $B=dd S_0-v dd w-(ℓ/μ)dd σ$. Transport the labels and the disk point and use $S=S_0-τ$. This works on every local target in scope. Zero additional pairs fail on the signed data, so one is the universal minimum.

*Two pairs suffice for every fixed preparation.* With one added pair the residual must satisfy $D=dd θ_0+ℓ dd σ$. This holds precisely when $dd D=dd a∧dd b$ on the neighborhood. Differentiating proves necessity. For sufficiency set $ℓ=a$, $σ=b$ and integrate the closed form $D-a dd b$. With two pairs integrate $D_z$ in $z$ to obtain $θ_0$. Taking $σ_1=x$, $σ_2=y$, $ℓ_1=D_x-∂_x θ_0$, $ℓ_2=D_y-∂_y θ_0$ gives $D=dd θ_0+ℓ_1 dd x+ℓ_2 dd y$ for every smooth $D$.

To prove sharpness on the *same* nonzero signed dust, prescribe $p_0=A cos(ψ)$, $ω q_0=A sin(ψ)$ with $A>0$ and a nonconstant smooth local phase, for example $ψ=x+y z$. Now $μ=m+A^2/2$ is spatially constant and $p_0 dd q_0=dd h(ψ)$, with $h(ψ)=(A^2/ω)(ψ/2+sin(2ψ)/4)$. It follows that $dd D=-μ dd B$. The same nondegenerate zero excludes one extra pair. Since $B_z=0$ here, one can take $θ_0=-h(ψ)$ and $ℓ_1=-μ B_x$, $ℓ_2=-μ B_y$ with the labels $x,y$. These clocks keep the prescribed histories and the identical current $frac(V ρ u,μ)$.

The universal counts refer to this specified metric-independent extension. Individual data can need fewer pairs. A direct extra stress, a measurable nongeodesic acceleration, failure of label transport, or a discrepancy in the prescribed clocks or measured number flux would contradict the corresponding proposed equivalence.

#pagebreak()
= What light exchanged by dust clocks measures <array>
A weak, high-frequency Maxwell signal has principal symbol $k^2 a_b-k_b lr((k dot a))$ on the polarization $a_b$. Nonzero transverse polarization modulo gauge requires $g^(-1) lr((k,k))=0$. Take negligible test clocks comoving with the identified dust, with a calibrated running phase and frequency. This specifies an observable of the metric target, including targets whose original affine material lift is under test. In proper-time coordinates $g=-(dd τ-B)^2+γ_(i j) dd x^i dd x^j$ with positive spatial $γ$. To first order, light sent between neighboring material bodies in the two orientations takes times $sqrt(γ(dd x,dd x))±B(dd x)$. Their half-difference gives the signed synchronization offset. Taking the limit of successive local midpoint comparisons around an oriented material loop gives
$ H=integral.cont B=integral_S dd B. $
Offsets around a closed loop survive clock resets since the added $dd f$ integrates to zero. Frame-relative Einstein synchronization is treated by #cite(<minguzzi>,form:"prose"). A single pulse traveling around a finite moving ring samples the evolving spatial metric and measures a different quantity.

An actual array approximates each edge by short exchanges. If the error on a link of length $l_k$ is bounded by $C l_k^2+e_k$, a square of perimeter $8r$ sampled at maximum spacing $h$ has error at most $8r C h+sum_k e_k$. Include calibration of orientation, location, material separation, phase, drift and time unit in the per-loop budget $δ$. This budget and the link bound must be established for the apparatus.

Take squares of side $2r$, $0<r≤1/4$, with normals $e_i$ and common positive orientation. Let $H_i lr((c,r))$ be the loop reading centered at $c$. Opposite centers about the origin give eighteen offsets and all nine entries of
$ M_(i j)=(H_i lr((r e_j,r))-H_i lr((-r e_j,r)))/(8r^3). $
For $i≠j$ the central coordinate plane of the normal has zero tangential $B$. For the positive $x$ square only the two $y$ edges contribute. Their reflection supplies the negative face. The $x,y$ symmetry equates their diagonal slopes. The six oriented faces bound a cube, so $dd(dd B)=0$ fixes the $z$ slope. On the signed torus,
$ M=a_r op("diag")(1,1,-2), quad a_r=η (sin(r)/r)^2 frac(1,2r) integral_(-r)^r (dd t)/(f(r,t,r)). $
On those edges $3-E≤η^2r^6/2$, $abs(P)^2≤2η^2r^4$ and $2<f≤3$. They give $0≤1/f-1/3≤η^2r^4/6$. With $1-r^2/3≤(sin(r)/r)^2≤1$, this bounds $abs(a_r-η/3)≤abs(η)r^2/9≤r^2/72$. Bounded timing noise contributes at most $δ/(4r^3)$ to each matrix entry. For $η=r=1/8$, numerical integration predicts $H_x lr((r e_x,r))≈0.000323829033246$ and $a_r≈0.0414501162555$. Flipping $η$ reverses these readings. They vanish for $η=0$.

#pagebreak()
= Two constrained preparations with identical offsets <cutoff>
A full matrix of ideal readings still need not determine the original lift at the central event. Take any finite set of the positive radii in @array. Choose $0<s<min(r_("min"),1/8)$ and replace $k=-I+L$ by $tilde(k)=-I+χ_s L$. Use a smooth radial cutoff with $χ_s=0$ inside radius $s/2$, $χ_s=1$ outside radius $s$, and $abs(∇χ_s)≤4/s$. For example, smooth the linear ramp rising on $[5/8,7/8]$ with a nonnegative unit-integral kernel supported on $(-1/8,1/8)$ in the dimensionless radius. The cutoff is constant near the center and continues smoothly outside the torus chart.

The constraint equations now give $tilde(E)=3-χ_s^2 lr((L_(x z)^2+L_(y z)^2))$ and $tilde(P)=χ_s P+L∇χ_s$. For distance $R≤s$, $abs(P)≤abs(η)R^2/2$ and $norm(L)≤abs(η)R^3/2$, hence $abs(tilde(P))≤5 abs(η)s^2/2$. Together with $tilde(E)≥23/8$ and the unchanged exterior, this gives strictly positive timelike dust, the same zero-field regular inverse and another local development. In the inner ball $tilde(B)=0$. Constant nonzero initial oscillator data and constant $θ_0$ therefore give an original lift in a neighborhood of the same marked event.

Why are the readings identical? Of the 72 edge traversals for the eighteen squares at one radius, twelve lie along coordinate axes where $L=P=0$ and hence $tilde(P)=0$. Each of the other sixty stays at least distance $r$ from the marked point. There $χ_s=1$ and the two covectors coincide. The central squares used to estimate $X(0)$ also have boundaries outside the changed ball. Thus every one of these oriented line integrals agrees at every sampled radius. Both preparations have a zero at the marker. One has an invertible derivative of rotation there, whereas the other has an original lift on the inner patch. Whether one original lift covers the cutoff annulus or the *entire* network remains open.

== An independent check on what is varying <derivative-gap>
The two fields agree on the measured loops but differ in how quickly their rotation changes between loops. Write $K_3$ for a uniform bound on every third coordinate partial of every component of the modified rotation on the sampling cube of half-width $2r$. The $z z$ estimator is $-2a_r$, although $∂_z tilde(X)_z lr((0))=0$. The scalar averaging error derived in @precision is at most $frac(K_3 r^2,2)$ for ideal readings. Since $f≤3$, this requires
$ K_3≥frac(4 abs(η),3r^2)(sin(r)/r)^2≥146689/13824>10.61 quad (abs(η)=r=1/8). $
The rational bound uses $sin(r)/r≥1-r^2/6$. On exactly the same cube the original field has the independent upper bound $K_3≤208922833/2500000000<0.084$. The matched row of @certificate reproduces this bound from the torus fields. It is the #raw("K3") entry at #raw("eta = r = 1/8") in #raw("calculations/expected.json"). A separately supported derivative bound can exclude this matched competitor. A conclusion about *every* compatible preparation requires the full derivative at a located zero.

#pagebreak()
= Locating a rotation zero with controlled error <precision>
Let $c$ be the proposed center. Estimate $D X(c)$ by the translated nine-entry matrix $A$ of @array and $X_i lr((c))$ by $Z_i=frac(H_i lr((c,r)),4r^2)$. Require uniform, independently supported componentwise bounds $K_2,K_3$ on every second and third spatial partial of $X$ across the sampling cube of half-width $2r$. A square flux divided by area is the average of $X_i$ over two intervals. Taking the difference of opposite squares adds a third average of $∂_j X_i$, by the fundamental theorem of calculus. This also holds if the translation and one face direction coincide. For a symmetric interval of half-width $r$, Taylor's formula costs at most $r^2/6$ times the bound on the second derivative of the averaged function. Summing these errors, using the Euclidean norm and $norm(E)_2≤3 max_(i j) abs(E_(i j))$ for three-by-three errors, gives
$ norm(A-D X(c))≤ε_J=frac(3 K_3 r^2,2)+frac(3δ,4r^3), $
$ norm(X(c)-Z)≤ε_X=sqrt(3) lr((frac(K_2 r^2,3)+δ/(4r^2))). $
An invertible derivative away from a zero gives no exclusion. For instance, $X=(1+x,y,-2z)$ has derivative $op("diag")(1,1,-2)$, but on $1+x>0$ it has potentials $a=y/(1+x)$ and $b=z(1+x)^2$. The required zero is absent there.

If a zero lies within known distance $d$ of $c$, and the change of $D X$ there is bounded by $V_d$, an observed smallest singular value $s_A>ε_J+V_d$ proves invertibility at that zero. Otherwise choose a closed ball of radius $R$ in the calibrated chart, bound the variation of $D X$ from $D X(c)$ there by $V_R$, and put $E_*=ε_J+V_R$, $e=norm(Z)+ε_X$. If $s_A>E_*$ and $e≤(s_A-E_*) R$, the map $x↦x-A^(-1)X(x)$ maps the ball into itself and contracts by at most $E_* /s_A$. Its fixed point is a unique zero in that ball, displaced by at most $e/(s_A-E_*)$. There the least singular value of the true derivative is at least $s_A-E_*$.

For the original signed reference with $abs(η)=1/8$, take $δ=10^(-8)$ per loop and $R=1/32$. The table gives conservative bounds in normalized length and timing units. The zero is exactly at the marker by symmetry in the model. The distance column gives the uncertainty when the same zero-finding test must allow every timing error within the budget.
#align(center)[#table(columns:(auto,auto,auto,auto,auto), inset:(x:7pt,y:4pt), align:(left,right,right,right,right),stroke:(x:none,y:0.35pt+luma(175)),
[$r$], [$K_2$ upper], [$K_3$ upper], [Distance upper], [Rank margin lower],
[$1/16$], [0.010421], [0.083369], [0.001232], [0.04038],
[$1/8$], [0.020870], [0.083570], [0.010161], [0.03749])]
The exact certificate in @certificate follows this table. In the portable files, select #raw("rational_certificates") by #raw("eta") and #raw("r") in #raw("calculations/expected.json"). Run #raw("python3 -I -B reproduce.py --certificate") for the displayed bounds and the signed controls at both radii. The full output is #raw("calculations/interval-certificate.json"). At the matched radius $ε_J≤0.001962492$, $ε_X≤0.000190500$ and $V_R≤0.000244084$. For an unknown flow, the measured errors, zero location and bounds on spatial variation need independent support. These are theoretical predictions.

#pagebreak()
== Reproducing the two timing bounds <certificate>
The table below gives exact rational bounds for the nonzero signed reference. The radius $r$ determines the sampling cube of half-width $2r$. Both rows use a search ball of radius $R=1/32$ and per-loop clock error $δ=10^(-8)$. In the public certificate the rows are selected by #raw("eta") and #raw("r"). The fields for the input bounds are #raw("K2"), #raw("K3") and #raw("ball_variation"). The two timing errors are #raw("central_derivative_error") and #raw("center_error"). The final fields are #raw("singular_value_floor") and #raw("zero_displacement_upper").

#align(center)[#table(columns: (auto,auto,auto), inset: (x: 11pt, y: 3pt), align:(left,right,right), stroke:(x:none,y:0.35pt+luma(175)),
[*Bound*], [*$r=1/16$*], [*$r=1/8$*],
[$K_2$], [26050873 / 2500000000], [104349067 / 5000000000],
[$K_3$], [833683299 / 10000000000], [208922833 / 2500000000],
[$V_R$], [610209 / 2500000000], [610209 / 2500000000],
[$ε_J$], [40563 / 78125000], [4906229 / 2500000000],
[$ε_X$], [248643 / 10000000000], [1904997 / 10000000000],
[Rank margin lower], [302881277 / 7500000000], [281231999 / 7500000000],
[Zero distance upper], [2462777 / 2000000000], [12700793 / 1250000000])]

*Uniformity over the cube.* At every possible center with coordinate magnitude at most $a$, enclose each sine in $[-a,a]$ and each cosine in $[1-a^2/2,1]$. Their derivatives cycle through these intervals and their negatives. Dividing by the derivative factorials gives interval Taylor coefficients through degree four. Substitute these coefficients into the explicit $E,P$ of @torus and set $Q=E^2-abs(P)^2>0$. In #raw("calculations/clock_controls.py"), function #raw("response") first solves $f^2=Q$ degree by degree. For any nonzero multi-index $α$, subtract the products of lower nonconstant coefficients from $Q_α$ and divide by $2 f_0$. Then solve $f B=P$ by subtracting its lower products and dividing by $f_0$. This gives the covector through degree four on the whole cube. The independent #raw("run") in #raw("calculations/timing_enclosure.py") instead expands $Q^(-1/2)$ through the same degree before multiplying by $P$. Both propagate rational intervals with outward square-root bounds.

Taking the coordinate curl and restoring derivative factorials gives componentwise intervals for $X$ through degree three. For $a=2r$ the largest magnitudes at orders two and three give $K_2,K_3$. For $a=R$ subtract the exact central matrix $(η/3)op("diag")(1,1,-2)$ from the first derivative intervals. Three times the largest entry magnitude bounds its operator-norm variation over the ball.

*Propagation to a zero.* The reference has $X(c)=0$, so $norm(Z)≤ε_X$ and $s_A≥1/24-ε_J$. Use $7/4≥sqrt(3)$ in the central-error formula and round each upper bound upward at ten decimal places. The conservative rank margin is $m_*=1/24-2 ε_J-V_R$ and $frac(2 ε_X,m_*)$ bounds the zero displacement. At each radius the positive margin and a distance bound below $R$ meet the contraction conditions in @precision. For example, at $r=1/8$ the margin exceeds $0.03749$ and the distance is below $0.010161<R$.

The original #raw("calculations/expected.json") stores three cases at $r=1/16$ ($η=-1/8,0,+1/8$) and the positive case at $r=1/8$. The new certificate reruns both programs at both signs and at zero for *each* radius. The nonzero signs have equal magnitude bounds. Neither zero control has a positive rank margin.

#pagebreak()
= Formal scope, interpretation and sources <formal>
#set par(leading: 0.50em, spacing: 0.61em)
#set text(size:11.15pt)
The finite algebra used at the marked zero has a standalone formulation. Take real covector triples $a,b$, a nonzero weight $w$, three real numbers $d_i$ representing derivatives of that weight, and arbitrary triples $A_i,B_i$ for the increments of the covectors, $i=1,2,3$. If $w(a times b)=0$, the determinant of the three columns
$ d_i lr((a times b))+w(A_i times b+a times B_i) $
vanishes. No Hessian symmetry is assumed. Here $times$ is the oriented coordinate alternating product and $w$ converts the specified volume density. The proof removes the nonzero weight, then pairs each column with $a$ and $b$. Both scalar products vanish. A nonzero one of these covectors annihilates all three columns. If both vanish then every column is zero. This is the finite product rule underlying @torus. It supplies no smooth potentials when the determinant vanishes.

The packaged module #raw("AEtherFlow.Finite.ClockLiftCorrespondence") proves #raw("weighted_clebsch_singular_at_zero"). The exported declaration matched its independently specified type. The export and dependency audit identified the foundational axioms #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). A separate fresh Lean 4.34.0 kernel replay rechecked the compiled module. The portable module and its central project copy are byte-identical. In #raw("lean/proof-evidence.json"), #raw("target_match"), #raw("axiom_audit") and #raw("kernel_recheck") identify these distinct checks. The approved source and formal record have SHA-256 prefixes #raw("2e2a712cd8b1") and #raw("e6a048bad6b3"). The affine variation, Einstein evolution, neighborhood factorizations and timing estimates have their separate analytic arguments.

The physical qualification is local. A regularly reconstructed metric with calibrated dust clocks obeys the stated Einstein–matter equations. The full affine matter action also constrains how those clocks fit together in space. The signed example tests the latter requirement while keeping the field strength at zero and the density strictly positive. Its competitor explains what an array would need to resolve a failure of the law. A global representation, a continuation through a caustic and a measurement on physical clocks each require evidence beyond these constructions.

*Research and reproduction.* The Æther-Flow project supplied the inquiry and the earlier constitutive studies. Its AI research team produced independent scientific derivations and checks. The project director supplied the cutoff challenge. This article was composed by the assigned AI scientific editor from the accepted research. No observational data were used. Run #raw("python3 -I -B reproduce.py") beside this article for the signed, zero and error controls. Exact proof and claim references, bibliographic provenance, the optional symbolic calculation and the detached kernel replay are described in #raw("sources.md") and #raw("README.md").

#show bibliography: set text(size: 9.15pt)
#bibliography("references.bib", style: "apa", title: [References])

