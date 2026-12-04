#set document(title: "Which affine matter laws admit a real magnetic compression?")
#set page(paper: "us-letter", margin: (x: 0.85in, top: 0.76in, bottom: 0.74in),
  footer: context [#set text(font: "Libertinus Serif", size: 9pt, fill: rgb("#465660"))
    Magnetic compression in affine gravity #h(1fr) #counter(page).display()])
#set text(font: "Libertinus Serif", size: 11pt)
#set par(justify: false, leading: 0.51em)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 17pt, fill: rgb("#183e4b"))
#show heading.where(level: 2): set text(size: 12.5pt, fill: rgb("#183e4b"))
#let diag = math.op("diag")
#let dd = math.dif
#let pageof(loc) = context counter(page).at(loc).first()
#text(size: 24pt, weight: "bold", fill: rgb("#183e4b"))[Which affine matter laws admit a real magnetic compression?]
#parbreak()
#text(size: 10pt)[Æther-Flow Research Project · 4 December 2026 · Internal research edition 2]
#parbreak()
A weak magnetic field gives a neutral material a preferred axis. Does an initially free compression along that axis propagate with a real characteristic speed? We compare two ways of coupling the same electromagnetic field to affine gravity, together with every constant mixture of their original actions. On a regular, positive-density branch, any positive fraction of the direct law makes the longitudinal stiffness negative throughout $0<b≤1/8$, where $b$ compares magnetic energy with rest density. The incremental law alone survives this test within the family. Its matter is pressureless and has a repeated zero root. Outside the family, another regular law gives the same compression and a different light-travel time.

= The source, clocks and two actions <source>
The Æther-Flow proposal supplies a smooth four-manifold and an unspecified intrinsic order. The following construction adds a torsion-free connection $Γ$, a massless scalar $φ$, an electromagnetic potential $A$, and a positive, neutral, single-stream current density $J^a$ with potential $θ$ and oscillator $(q,p)$. Orienting the current orders material histories. The comparison with GR uses signature $(-,+,+,+)$, zero cosmological constant, length coordinates and $c=ℏ=1$. Take $κ,λ,m,ω>0$. The two actions originated in an earlier comparison of gravitating clocks. Affine dust and independent variational descriptions of relativistic currents have established precedents. @prior @kw @brown

Let $F=dd A$, $χ=dd θ+p dd q$, $μ=m+(p^2+ω^2 q^2)/2$, and define
$ K_(a b)=frac(R_(lr((a b))) lr((Γ)),κ)-(partial_a φ)(partial_b φ), quad
 L_0=-frac(μ^2 K(J,J),4 sqrt(det K)). $
Here $K$ is positive definite, $J$ has density weight one, and $R_(lr((a b)))$ denotes the symmetric Ricci tensor. For symmetric momentum $cal(P)$ put $π=2cal(P)$, $V=sqrt(-det π)$, $g=V π^(-1)$ and $Q=-frac(V F_(a b) F^(a b),4)$, raising indices with $g$. Write $cal(P)_0=∂_K L_0$ and $g_0$ for its metric. The direct density is $L_D=L_0 lr((K))+λ Q(cal(P)_0 lr((K)),F)$. The incremental density uses the stationary seed $K=Y+λ T^M lr((g_0 lr((Y)),F))$, where $T^M_(a b)=F_(a c)F_b^c-frac(g_(a b) F_(c d) F^(c d),4)$. It is
$ L_I=L_0 lr((Y))+cal(P)_0 lr((Y)):(K-Y)+λ Q(cal(P)_0 lr((Y)),F). $
The colon contracts both symmetric indices. The action integrates $(1-η)L_I+η L_D+J^a χ_a$ at identical free $K,J,μ,F$, with constant $0≤η≤1$. Denote the first two terms by $L$. In these units $[κ]=L^2$, $[K]=[ρ]=L^(-4)$, $[F]=[dd φ]=L^(-2)$, $[J]=L^(-3)$ and $[μ]=[ω]=L^(-1)$. The coupling $λ$ is dimensionless.

#pagebreak()
= What the original fields are free to vary <afmc-01>
Vary the seven original fields with compact support. At fixed field strength the Maxwell density has variation $δ Q=-T^M_(a b) δ cal(P)^(a b)$. In $L_I$ the $δ Y$ pieces cancel because the coefficient of $δ cal(P)_0 lr((Y))$ is $K-Y-λ T^M lr((g_0 lr((Y)),F))=0$. Its curvature derivative is therefore $cal(P)_0 lr((Y))$. Its $J,μ$ derivatives are the derivatives of $L_0$ at fixed $Y$. For each $v=K,J,μ$ the direct law instead gives
$ frac(partial L_D, partial v)=frac(partial L_0,partial v)-
 λ T^M lr((g_0 lr((K)),F)):frac(partial cal(P)_0 lr((K)),partial v). $
At either endpoint the derivative with respect to $F$ is $λ Q_F$ at that endpoint’s seed. Holding the seed momentum fixed throughout the direct variation would erase a physical current response.

For the total momentum $π=2∂_K L$ let $U^a=∇_d π^(a d)$. After integration by parts the symmetric connection equation is
$ ∇_c π^(a b)=frac(δ_c^a U^b+δ_c^b U^a,2). $
Contract $c$ with $b$. The right side gives $5 U^a/2$ in four dimensions, so $U^a=0$. Thus $∇_c π^(a b)=0$ and the torsion-free connection is Levi-Civita on this Lorentzian branch. Variation of the scalar and electromagnetic potentials, the current potential, the current, and the oscillator gives
$ partial_a lr((π^(a b) partial_b φ))=0, quad dd F=0, quad
  partial_a lr([frac(partial L,partial F_(a b))])=0, quad partial_a J^a=0, $
$ χ_a=-frac(partial L,partial J^a), quad J^a partial_a q=-frac(partial L,partial μ) p,
 quad J^a partial_a p=frac(partial L,partial μ) ω^2 q. $
The curvature definition then gives the Einstein tensor of the reconstructed metric,
$ G_(a b)=κ lr([T^φ_(a b)+K_(a b)-frac(g_(a b) g^(c d) K_(c d),2)]), $
where $T^φ_(a b)=(partial_a φ)(partial_b φ)-frac(g_(a b) g^(c d) (partial_c φ)(partial_d φ),2)$. The scalar and Maxwell divergences act on the entire parenthesized momentum.

The number density times coordinate volume is $N_J=sqrt(-g(J,J))$. Write $u=J/N_J$, $ρ=μ N_J/V$, and take a comoving proper frame with a simple magnetic field along axis 1. At this unit-area event $F_(23)=B$. The dimensionless bias is $b=frac(λ B^2,ρ)$. The oscillator action $(μ-m)/ω$ is constant along a particle path. A nonzero oscillator supplies a clock with phase rate $ω r$ per unit metric proper time, where $r=-(∂_μ L)/N_J$. Both the metric used to measure $B$ and this clock rate come from the total momentum.

#pagebreak()
= How the free action reduces on the magnetic branch <branch>
First invert the incremental seed equation for all ten symmetric components. In normalized seed coordinates $Y=bold(1)$, $J^0=1$, $μ=2$, $F_(23)=1$, $λ=2t$. Set $e_0=(1,0,0,0)$ and $g_*=diag(-1,1,1,1)$. On a symmetric variation $U$ its differential is $U+2t δ T^M$, with
$ δ g_0=(U_(00)-tr U)g_*+U-2(e_0 lr((U e_0))^T+(U e_0)e_0^T-U_(00)e_0 e_0^T), $
$ δ g_0^(-1)=-g_* δ g_0 g_* . $
Applying this map to each of the ten basis matrices gives determinant $(1-2t)(1-t)^2(1+t)^7$. At $t=1/2$ its rank is nine with diagonal kernel $(-1,3,-1,-1)$. Use the lower branch $0≤t<1/2$ connected to zero field. A separate continuation of the purely direct law is outside this comparison.

Take the magnetic two-form with sole coordinate component $F_(23)$ and allow an axial current in its kernel. Before choosing diagonal curvature, let $K_∥$ be the 01 block. The complementary-minor identity for the remaining plane gives
$ z=frac(2λ F_(23)^2 det K_∥, μ^2 K(J,J)), quad frac(L_D,L_0 lr((K)))=1+z. $
Indeed the inverse seed metric consists of a multiple of $K^(-1)$ and a term in $J J^T$. The latter drops out of the magnetic contraction because $F_(a b)J^b=0$. The 23 determinant of $K^(-1)$ equals $frac(det K_∥,det K)$, giving the ratio above. This single-invariant reduction applies to the simple field and axial-current sector. The field equations were varied before imposing it.

In a proper rest frame put $t=frac(2λ B^2 Y_(11),ρ^2)$. The seed map multiplies its 0, 2 and 3 diagonal entries by $1+t$ and its axial entry by $1-t$. The seed variable gives $z=t(1-t)$ and $P=sqrt((1+t)/(1-t))$, with $1≤P<sqrt(3)$. The Maxwell stress has zero trace against its own metric, so $cal(P)_0 lr((Y)):(K-Y)=0$ and $L_I=L_D lr((Y))$. The four seed multipliers imply $frac(L_0 lr((Y)),L_0 lr((K)))=sqrt(1-t^2)$, while the direct density at the seed contributes $1+t$. Consequently $frac(L_I,L_0 lr((K)))=(1+t)sqrt(1-t^2)=frac(4P^3,(1+P^2)^2)$. Combining endpoints at the same independent fields gives $L=L_0 f(z)$ with
$ z=frac(2(P^2-1),(P^2+1)^2), quad f=(1-η)frac(4P^3,(P^2+1)^2)+η(1+z), $
$ f'=(1-η)P+η, quad f''=frac((1-η)(P^2+1)^3,4P(3-P^2)). $
Here and below a prime differentiates with respect to $z$ at fixed $η$.

#pagebreak()
= How total momentum fixes curvature, field and clock <afmc-02>
Define $X=frac(2K,ρ)$, $x_i=X_(i i)$ on the proper rest diagonal, and $σ=sqrt(det X)$. Hold the reference $ρ$ fixed while varying curvature. For $j=J/J^0_"ref"$ the reduced density is $frac(L,ρ)=-frac(X(j,j) f(z),2σ)$ and $z=frac(b det X_∥,X(j,j))$. At rest $j=(1,0,0,0)$, so $z=b x_1$. Differentiating all four diagonal curvature entries before setting the proper total momentum gives
$ π^(00)=-frac(f,σ), quad π^(11)=frac(x_0 D,σ x_1), quad
  π^(22)=frac(x_0 f,σ x_2), quad π^(33)=frac(x_0 f,σ x_3), $
where $D=f-2z f'$. In a unit proper frame these contravariant entries are $(-1,1,1,1)$. Thus $σ=f$, $x_2=x_3=x_0$ and $x_1=frac(x_0 D,f)$. Since $σ^2=x_0^3 x_1$, putting $M=f-z f'$ and $Z=(f D)^(1/4)$ yields
$ A=x_0=frac(f,Z), quad C=x_1=frac(D,Z), quad
 X=diag(A,C,A,A), quad b=frac(z,x_1)=z f^(1/4)D^(-3/4). $
The clock rate follows from a different derivative. At fixed $K,J,F$ we have $μ ∂_μ L_0=2L_0$ and $μ ∂_μ z=-2z$. Hence $μ ∂_μ L=2L_0 M$. In the proper rest frame $-frac(2L_0,μ N_J)=frac(x_0,σ)$, so $r=-frac(1,N_J)frac(partial L,partial μ)=frac(x_0 M,σ)=frac(M,Z)$. At the two endpoints $D$ equals $4P/(P^2+1)^2$ and $1-z$ respectively. Both are positive, as is their mixture.

The second inverse recovers the independent curvature from the total momentum. Put $a=z f'/f$, $l=z^2 f''/f$, $h=D/f=1-2a$ and $Ψ=2-2a-a^2+3l$. Normalize each independent curvature variation by the geometric mean of its diagonal entries. The six shear multipliers of the curvature Hessian divided by $L$ are $(h,1,1,1,1,1)$ for $01,02,03,12,13,23$. Four times its normalized diagonal block is
$ mat(-1,-h,-1,-1; -h,3-4a+4l,h,h; -1,h,3,1; -1,h,1,3). $
The determinant is $-16 Ψ$. Since $0≤a<1/2$ and $f''=(1-η)(P^2+1)^3/(4P(3-P^2))≥0$, every shear and the diagonal block are invertible. These checks include directions that break the background symmetry.

#pagebreak()
= Can a gravitating material actually be compressed? <afmc-03>
Take a diagonal Bianchi I universe with unit initial scales, positive resting density, constant scalar and conserved transverse flux. For $2K/ρ=diag(A,C,A,A)$ its rest energy and directional pressure responses obey
$ e=frac(ρ(3A+C),4), quad e_ρ=r, quad e+p_1=ρ r,
 quad p_2-p_1=p_3-p_1=B e_B=frac(ρ z f',Z). $
Varying proper volume at fixed particle count and flux gives $p_1=ρ e_ρ-e$. Let $H_1,H_2=H_3$ be the expansion rates and $Θ=H_1+2H_2$. Initially choose all three rates equal to $sqrt(κ e/3)$. The Hamiltonian residual $cal(C)=2H_1 H_2+H_2^2-κ e$ then vanishes. Particle conservation, magnetic closure and the spatial Einstein equations give
$ dot(ρ)=-Θ ρ, quad dot(B)=-2H_2 B, quad
 dot(e)=-sum_i H_i lr((e+p_i)), quad dot(cal(C))=-2Θ cal(C). $
The homogeneous momentum constraints vanish. The resulting smooth ordinary differential equations, together with the oscillator phase, provide local backgrounds through each bias in the tested range.

At that initial event give a nonzero axial Fourier mode arbitrary $δ ρ$ and longitudinal covariant velocity $δ v$, using zero shift. Perturb both transverse metric entries by $s$ and the mixed extrinsic curvature by $diag(d,-d/2,-d/2)$. The three-curvature changes by $2k^2s$, and $δ e=r δ ρ-B e_B s$. The Hamiltonian and all momentum constraints are solved by
$ s=frac(κ r δ ρ,k^2+κ B e_B), quad d=frac(κ ρ r δ v,i k). $
The comoving projected density gradient vanishes on the homogeneous background. Its axial perturbation is $i k δ ρ+dot(ρ) δ u_1$. Under a change of slicing the two variations cancel, so a density modulation prepared at rest gives a physical linear disturbance.

== What is held fixed in the principal equation? <afmc-04>
In the pure 23 sector, $dd F=0$ imposes $partial_1 δ F_(23)=0$, hence $δ F_(23)=0$ for this nonzero axial Fourier mode. Proper area responds. In particular $B=F_(23)/sqrt(det h_⊥)$ gives $δ B=-B s$. The excitation density can respond in its 23 entry while its divergence differentiates that entry only transversely. Both Gauss constraints hold. At the incremental endpoint $h_(22)=h_(33)=1+ε s$ gives $cal(H)^(23)=λ B_0/(1+ε s)$ for fixed coordinate $F_(23)=B_0$.

Since $s=O(k^(-2))$ and $d=O(k^(-1))$, the proper-field response drops out of the leading frozen symbol. At rest $-frac(partial L,partial J^0)=μ r$ by the same differentiation as for $μ$ because $L_0$ is quadratic in $J^0$ and $z$ is inversely quadratic. An axial boost preserves the simple magnetic two-form, and the current equation is a covector relation. Boosting $(χ_0,χ_1)=(μ r,0)$ along axis 1 therefore gives $χ_a=-μ r u_a$ in that plane. At first order $δ χ_1=-μ r δ v$ for covariant $δ v$. With uniform fixed action $δ μ=0$, so at principal fixed proper $B$ we have $δ χ_0=μ e_(ρ ρ)δ ρ$ since $r=e_ρ$. The one-form $p dd q$ is locally exact on the fixed-action oscillator circle. Thus $partial_τ δ χ_1-partial_1 δ χ_0=0$. Together with continuity this gives
$ partial_τ δ ρ+ρ partial_1 δ v=0, quad r partial_τ δ v+e_(ρ ρ)partial_1 δ ρ=0. $
Thus at fixed proper $B$ the principal root satisfies $c_∥^2=frac(ρ e_(ρ ρ),r)=-frac(dd log r,dd log b)$. This derivative and the exact fixed-coordinate-flux constraint describe different orders of the same disturbance.

#pagebreak()
= The inertia and stiffness of a moving material element <afmc-05>
A second calculation varies the action in particle coordinates, before eliminating the response of the curvature. Move a particle with axial label $X^1$ to $x=X^1+ξ$. Its stretch is $A_*=1+partial_(X^1)ξ$ and its velocity is $v=partial_τ ξ$. Count conservation gives $J^0=n_0/A_*$ and $J^1=n_0v/A_*$. With uniform fixed action the integrated contact term is a time endpoint, while the oscillator phase still advances at $ω r$.

Write $x_0=x_2=x_3=f/Z$, $x_1=D/Z$, $h=x_1/x_0$, and set $2K_(i j)/ρ_*=sqrt(x_i x_j) W_(i j)$ with $ρ_*=μ n_0$. At rest $W=bold(1)$. For $w=sqrt(h)v$ put $j=W_(00)+2w W_(01)+w^2 W_(11)$ and $m_2=W_(00)W_(11)-W_(01)^2$. The transverse complementary-minor identity for the simple two-form yields $m_2$. At fixed proper gravitational momentum the negative material Lagrangian per reference length, divided by $ρ_* x_0$, is
$ cal(U)=frac(A_*,4)lr((-W_(00)+h W_(11)+W_(22)+W_(33)))
  +frac(j,2A_* sqrt(det W)) frac(f lr((frac(z A_*^2 m_2,j))),f(z)). $
The first term contracts momentum and curvature. The determinant, longitudinal minor and $j$ in the other term retain the metric and current responses to particle motion.

Differentiate at rest. Scalar strain sources the variations of $W_(00),W_(11)$ and $W_(22)=W_(33)$. A velocity sources $W_(01)$. The transverse diagonal difference and other shears are unsourced and invertible. In these three scalar coordinates the stationary block $C_s$, its column $v_s$ coupling to stretch, and the unrelaxed stiffness $K_0$ are
$ 2C_s=mat(-1/4,(a-1/2)/2,-1/2; (a-1/2)/2,3/4-a+l,1/2-a; -1/2,1/2-a,2),
 quad v_s=vec((a-1)/2,(1-a)/2+l,1-a), $
$ K_0=1-a+2l, quad cal(K)=K_0-v_s^T C_s^(-1) v_s
 =-frac(a^2(1-a)-l(1-3a),Ψ). $
In the shear–velocity block $(W_(01),w)$, the upper-triangle entries are $h/2,1-a,1-a$. Relaxing the shear and restoring $v$ gives positive normalized inertia $1-a$. Consequently the proper inertia is $ρ_* x_0 lr((1-a))=ρ_*r$, and the speed squared is $cal(K)/(1-a)$. To compare the current and displacement routes, define
$ N=(f')^2 M-f f''(f-3z f'), quad S=z frac(dd log b,dd z), quad E=2f D S=f^2 Ψ. $
Both give $c_∥^2=-frac(z^2 N,M E)$. In particle coordinates the normalized strain numerator $-cal(K) Ψ$ is $z^2 N/f^3$. This normalization matters when extracting the direct fraction from $N$ below.

#pagebreak()
= Why every positive direct fraction fails the weak test <afmc-07>
Differentiating $b$ gives $S=1+frac(z f',4 f)+frac(3z(f'+2z f''),4D)>0$. Since $f≥1$ and $0<D≤1$, $b≥z$. The increasing branch coordinate $z$ reaches $936/7225>1/8$ at $P=7/6$. Thus every $0<b≤1/8$ is realized on the regular branch and has $1<P<7/6$, uniformly in $η$.

The sign near $η=0$ requires a uniform argument. Put $u_*=P^2-1$ and factor $N$ before dividing by $η$.
$ N=η H, quad H=(1-η)^2 B_0+2η(1-η)B_1+η^2, $
$ B_0=frac(4-2u_*-3u_*^2,2(2-u_*)), quad
 B_1=frac(16-12u_*^2-u_*^3,8P(2-u_*)). $
On $0≤u_*≤13/36$, the numerators decrease. Their endpoint values and the denominator upper bounds $4$ and $56/3$ give $B_0≥1247/1728$ and $B_1≥671291/870912$. Both exceed $7/10$. For the upper bounds, $2(2-u_*)(1-B_0)=3u_*^2$. With $v=P-1≥0$, the numerator $8P(3-P^2)(1-B_1)$ equals $v^2(24+48v+24v^2+6v^3+v^4)$. The coefficients are consequently at most one. The three mixing weights are nonnegative and sum to one, so $7/10<H≤1$.

It follows that $N>0$ for $η>0$. The other factors in $c_∥^2=-frac(z^2 N,M E)$ have fixed signs on this branch. For positive bias $z>0$ and the continuum axial characteristic is nonreal. At $η=0$ the exact rate $r=1$ gives zero stiffness. At $b=0$ all mixtures give zero stiffness. At $η=1$ the direct expression reduces to $-z^2/(2+2z-z^2)$.

The size of the effect also admits a uniform bound. For positive $η,b$, let $R=-c_∥^2/(η b^2)$. Substituting $b$ and $E$ gives
$ R=frac(sqrt(D) H,2M f^(3/2) S), quad frac(2688,15125)<R≤frac(24,47). $
Indeed $1≤f'≤7/6$, $0≤f''<21/10$ and $z≤1/8$ imply $1≤f≤55/48$, $5/6≤D≤1$, $47/48≤M≤1$ and $1≤S<5/4$. The formula $M'=-z f''$ supplies the upper bound for $M$. Substitution gives the displayed enclosure. An independent bound on $P≤6/5$ gives $1050/6877≤R≤5/7$, improved by a separate coefficient check to $28/169≤R≤5/7$. The tighter enclosure lies inside both and gives the proposed $1/8<R<3/4$. At zero bias $D,f,M,S,H$ tend to one, so $R→1/2$.

#pagebreak()
= Two preparations with opposite signs <afmc-06>
At $η=2/5$, $P=17/16$ the model gives $b=0.0604364279190…$ and $r=1.00032349658…$. The relaxed kinetic coefficient is $ρ_* r$. Dividing by $ρ_*x_0$ gives $741745/785569$. Multiplying the proper coefficient by $Z/ρ_*$ instead gives $2722/2725$. The two normalizations describe the same positive inertia. Both the displacement calculation and the fixed-proper-field density derivative yield
$ c_∥^2=-frac(3927487632462900,6469955933485379411)=-0.000607034680427… . $
A separate re-extremization of the original energy agreed within $2.5 times 10^(-22)$ at this preparation. That comparison tests a finite input and its normalization.

At $η=1/8$, $P=7/5$ the bias is $b=0.317475775651…$, beyond the weak interval on the same regular branch. Here $c_∥^2=1027860/3045792371>0$. This sign change shows why both the bias interval and the chosen polarization belong in the result. The other modes at this stronger preparation have not been classified.

== Wavelength, growth time and a finite cutoff <afmc-08>
For proper wave number $k$ the unstable frozen Fourier solution grows at rate $Γ=abs(k)b sqrt(η R)$ per unit proper time. A wave packet must fit inside the approximately homogeneous patch, and its growth must be fast relative to background change. Writing $L_"bg"$ for the background length scale and $Ω$ for its inverse evolution time gives the two comparisons
$ frac(2π,abs(k))≪ L_"bg", quad Γ ≫ Ω. $
The continuum has arbitrarily large $abs(k)$. If the material description admits wave numbers only up to $K_c$, an admitted mode with $Γ>Ω$ requires and, for the temporal inequality alone, is allowed by
$ K_c>frac(Ω,b sqrt(η R)). $
Using $2688/15125$ for $R$ gives a sufficient threshold. Using $24/47$ gives a necessary one. A large time separation requires a correspondingly larger margin, and the spatial inequality still applies. At $η=2/5$, $P=17/16$, $b=0.0604364279190…$, one frozen e-fold takes $1/(2π sqrt(-c_∥^2))≈6.46$ light-crossing times of its proper wavelength. The continuum sign establishes a local obstruction for the stipulated laws. Its influence on finite-resolution matter, an evolving background or a nonlinear solution requires additional physics.

#pagebreak()
= Recovering the incremental mixed action <incremental>
The stationary incremental seed gives $cal(P)=cal(P)_0 lr((Y))$, so the seed Legendre transform can be evaluated explicitly. Set $S_Y=Y(J,J)$ and $σ_Y=sqrt(det Y)$. Differentiation of $L_0 lr((Y))=-μ^2 S_Y/(4σ_Y)$ gives the contravariant seed momentum
$ π_0=2 cal(P)_0=frac(μ^2 S_Y,4σ_Y)lr((Y^(-1)-frac(2 J J^T,S_Y))). $
The bracket is a rank-one reflection relative to $Y$. Inverting it and using $g_0=V_0 π_0^(-1)$ yields
$ -g_0 lr((J,J))=frac(μ^2 S_Y^2,4 det Y). $
Under uniform rescaling of $Y$, its determinant square root is degree two while $S_Y$ is degree one. The seed density has degree minus one and Euler’s identity gives $cal(P)_0:Y=-L_0$. Its Legendre energy is therefore
$ H_0=cal(P)_0:Y-L_0=-2L_0=μ sqrt(-g_0 lr((J,J))). $
At fixed independent momentum the incremental mixed density before eliminating the connection is $cal(P):K-H_0+λ Q(cal(P),F)+J^a χ_a$. Inserting $π^(a b)=V g^(a b)$, the definition of $K$ and the compatible connection gives
$ V lr([frac(R,2κ)-frac(g^(a b)(partial_a φ)(partial_b φ),2)
       -frac(λ F_(a b) F^(a b),4)]) - μ N_J + J^a χ_a. $
Here $R$ is the scalar curvature of the reconstructed Lorentzian metric. The signs give the canonical scalar and Maxwell kinetic terms and the neutral current rest energy. The retained current contact term enforces particle conservation and advances the oscillator along each material history.

== Other waves and their Fourier signs <afmc-10>
In harmonic gauge four metric constraints and four residual coordinate amplitudes leave two transverse traceless tensor polarizations. Their kinetic density is $frac(sum_(i j)(partial_τ h_(i j))^2,8κ)$. The scalar has one wave of time-derivative energy $(partial_τ δ φ)^2/2$. The two Maxwell Gauss constraints leave two transverse polarizations, with positive quadratic energy $frac(λ(abs(δ bold(E))^2+abs(δ bold(B))^2),2)$.

Define the *real* cross-product matrix $C_k v=k times v$. Then $C_k^2=k k^T-abs(k)^2 bold(1)$. With $partial_j arrow.r.bar i k_j$ the differential curl has symbol $i C_k$, so $(i C_k)^2=abs(k)^2 bold(1)-k k^T$. On transverse vectors these two squares have eigenvalues $-abs(k)^2$ and $+abs(k)^2$, respectively. Maxwell evolution gives $partial_τ^2 δ bold(B)=-op("curl") op("curl") δ bold(B)$, hence its time-evolution operator has transverse eigenvalue $-abs(k)^2$. The two tensor, two Maxwell and single scalar polarizations have positive kinetic forms and unit principal speeds for every propagation direction.

#pagebreak()
= Which material velocities does the source admit? <afmc-09>
On the homogeneous synchronized resting background the original current equation reduces to $dd θ+p dd q=-μ u^♭$. Set $W=δ θ+p_0 δ q$ and $U_i=δ u_i$. Because $U_i$ is a covariant velocity, its perturbation includes the metric shift. In the initial unit frame $δ u_i=δ u^i+δ g_(0i)$. For every nonzero spatial Fourier covector the source therefore requires
$ -μ_0 U_i=frac(partial W,partial x^i)=i k_i W, quad k times bold(U)=0. $
Choosing $δ θ$ provides every longitudinal amplitude. The ambient current Hessian $(μ_0/J^0)bold(1)_3$ is positive, while its physical restriction has one longitudinal velocity for each $k$. For example $k=(3,4,0)$ and $U=(-4,3,0)$ have nonzero curl and cannot arise from these potentials. A change of slicing adds a gradient and preserves the curl restriction.

With density and the one allowed velocity amplitude $v_L$, the transport equations give
$ partial_τ v_L=0, quad δ ρ(τ,k)=δ ρ(0,k)-i ρ_0 abs(k) τ v_L lr((0,k)). $
For $k≠0$ this principal block has rank one, square zero, two algebraic zero roots and one eigenvector. In a Sobolev estimate for density in $H^s$ at positive time the initial velocity needs $H^(s+1)$. A single increasingly high frequency shows that one derivative is necessary. Pressureless transport with positive inertia thus survives the real-root test but does not give a diagonalizable dust block.

The oscillator has an independent phase offset and advances at proper rate $ω$ on this endpoint. If actions vary around the homogeneous synchronized state, their perturbations are advected. A background with independent spatial label gradients can change the curl of $p dd q$. Such preparations and evolution beyond a single-stream caustic need a separate analysis.

#pagebreak()
= Can the same material rule predict another light cone? <afmc-11>
Add $γ V Y_*^2$ to the incremental mixed law, where $Y_*=frac(F_(a b) (star F)^(a b),4)$ and $γ>0$ has dimension $L^4$. This parity-even square is independent of a sign choice for the Hodge dual. For fixed simple magnetic $F$, the form $F∧F$ vanishes for every nearby metric. Consequently the added term and its first two momentum derivatives vanish on that entire fixed-field slice. The original affine inverse remains regular there and gives a local inverse by the implicit function theorem. The first field variation also vanishes on the background. The unchanged current, clock and gravitational responses retain the pressureless material block, tensor and scalar principal waves and their kinetic signs.

The second field variation is different. About zero electric field the permittivity is $ε=λ bold(1)+2γ bold(B) bold(B)^T$, the inverse permeability is $λ bold(1)$ and their mixed block vanishes. Both quadratic forms are positive. The Gauss constraints make the displacement and magnetic flux transverse to $k$. With the field on axis 1 and $k=(k_1,k_2,0)$, project $λ ε^(-1)$ onto the transverse displacement plane. The directions $(0,0,1)$ and $(k_2,-k_1,0)$ give
$ c_o^2=1, quad c_e^2=cos^2 ϑ+frac(λ,λ+2γ B^2) sin^2 ϑ, $
where $ϑ$ is the angle to the field. The roots coincide along the field. This instance of birefringence follows from the stipulated action. General nonlinear electrodynamics gives the broader Fresnel context. @obukhov

== A local clock can distinguish the two laws <afmc-12>
Set $d_*=frac(2γ B^2,λ)$. For perpendicular propagation the extraordinary squared speed is $1/(1+d_*)$, and the group and phase directions coincide. Send both polarizations down the same comoving baseline of proper length $L_b$, with matched launches and reflection. Require wavelength $≪L_b≪L_"bg"$ and both travel times short compared with $Ω^(-1)$. One calibrated clock at the emitter reads the round trips. Their leading ratio $T_e/T_o=sqrt(1+d_*)$ cancels the common clock scale. The one-way delay per unit proper length is $sqrt(1+d_*)-1$.

#align(center)[#table(columns: (2fr,1fr,1fr,1fr), inset:(x:6pt,y:8pt), stroke:0.35pt,
  table.header([Preparation], [$d_*$], [$c_e^2$], [$T_e/T_o$]),
  [Original ratio only], [$1/4$], [$4/5$], [$sqrt(5)/2$],
  [$ρ=λ=1$, $B^2=1/16$, $γ=8/3$], [$1/3$], [$3/4$], [$2/sqrt(3)$],
  [$λ=γ=1$, $ρ=2$, $B=1/3$], [$2/9$], [$9/11$], [$sqrt(11)/3$],
  [$λ=ρ=1$, $γ=3/2$, $B=1/5$], [$3/25$], [$25/28$], [$sqrt(28)/5$],
)]
The first row fixes only the dimensionless ratio. The remaining rows use three different values of the coupling $γ$. They are members of the same functional family, with the ordinary and extraordinary pulses compared at fixed couplings within each row. To vary only the field in a single action, take $λ=γ=ρ=1$. At $B=1/4$ and $B=1/3$ the biases are respectively $1/16$ and $1/9$, and the extraordinary squared speeds are $8/9$ and $9/11$. The squared round-trip ratios differ by $7/72$. The material bias $b=frac(λ B^2,ρ)$ and the optical ratio $d_*$ play different roles. Compression selects the incremental endpoint only inside the nominated interpolation. The optical counterexample shows what a material test leaves undecided.

#pagebreak()
= What the reduced proof establishes <afmc-13>
For real $1≤P≤7/6$ and $0<η≤1$, the explicit rational functions $f,f_1,f_2$ of the common branch give a strictly positive $N=f_1^2(f-z f_1)-f f_2(f-3z f_1)$. The Lean source #raw("MagneticNumerator.lean") defines those functions, substitutes $u_*=P^2-1$, proves the rational identity $N=η H$ and applies the lower bound $H>7/10$. Its supporting coefficient theorem admits independent variables $1≤P≤7/6$, $0≤u_*≤13/36$ and $0≤η≤1$. Only the numerator theorem fixes $u_*=P^2-1$. The real proofs use propositional extensionality, classical choice and quotient soundness.

The declaration checks arithmetic from the stipulated rational definitions. The identification of $f_1,f_2$ as $z$ derivatives, coverage of the actual bias interval, positive $M,E$, constrained perturbations, physical inertia and detector interpretation each require the preceding arguments. At the formal endpoint $P=1$ the numerator is positive for $η>0$ but $z=0$, so the physical squared speed is zero. The separate #raw("MaterialPoint.lean") calculation uses signed integer pairs with positive denominators and no axioms to check positive inertia, positive scalar determinant factors and the exact negative speed fraction at $P=17/16$, $η=2/5$ alone.

The independent kernel calculation fixes a separate declaration, #raw("AEtherFlow.Finite.MagneticCompression.numerator_pos"). Its inputs are real $P,η$ with the same four bounds $1≤P$, $P≤7/6$, $0<η$ and $η≤1$. It uses the five explicit rational functions $z,f,f_1,f_2,N$ given above and proves $0<N(P,η)$. This proof expands the numerator as a cubic in two independent variables $x,y$ and then sets $x=1-η$, $y=η$. Clearing positive denominators eliminates the pure incremental term and identifies the two mixed coefficients. On $0≤P^2-1≤1/2$ they are nonnegative. The remaining $η^2$ is strictly positive inside $H$, so multiplying by positive $η$ establishes the target. A fresh kernel check recovers the same three ordinary logical foundations. The argument proves positivity without using the earlier numerical lower bound $7/10$ for $H$.

The case $P=17/16$, $η=2/5$ satisfies the four hypotheses. The positive numerator at $P=1$ and the zero physical speed there illustrate the difference between this theorem and an assertion about waves. Neither reduced positivity proof encodes the affine field equations, the map from proper bias to $P$, or the factor $z^2/(M E)$ connecting the sign to a characteristic.

#pagebreak()
= What the compression test selects <afmc-14>
The paper is a single reading part. Its editable source is #raw("note.typ"). The companion #raw("README.md") identifies the calculation programs and Lean files, and #raw("claim-map.json") links the fourteen results to the argument and technical evidence. Two calculations start from different variables. One varies the original affine seed and momentum, the other displaces particles before eliminating curvature. Both compute the interior speed. The independent energy re-extremization is a numerical control. The interval argument on page #pageof(<afmc-07>) supplies the sign over a continuum. Earlier drafts overcounted transverse dust velocities and obscured the distinction between fixed flux and fixed proper field. The source potential and the constrained metric perturbation on pages #pageof(<afmc-09>) and #pageof(<afmc-03>) resolve those issues. In the field equations the trace contracts both indices of $K$ with $g^(c d)$. In each constraint the entire source product is the numerator.

Requiring a real axial characteristic excludes every positive direct fraction on the stated weak-bias branch of the continuum model. A separate optical measurement can distinguish models whose homogeneous matter response agrees. The original manifold and its unspecified intrinsic order select neither action. Finite-resolution growth, nonlinear evolution and comparison with data remain open.

#bibliography("references.yml", style: "american-psychological-association", title: [References])
