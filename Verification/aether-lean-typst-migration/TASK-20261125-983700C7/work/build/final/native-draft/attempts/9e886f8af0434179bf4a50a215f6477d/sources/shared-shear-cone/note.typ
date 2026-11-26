#set document(title: "What protects a shared shear cone?") // Æther-Flow research project
#set page(paper: "us-letter", margin: (left: 0.83in, right: 0.83in, top: 0.72in, bottom: 0.74in),
          numbering: "1", number-align: right)
#set text(font: "Libertinus Serif", size: 11.2pt, lang: "en")
#set par(leading: 0.62em, justify: false)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 16.5pt)
#show heading.where(level: 2): set text(size: 12.5pt)
#show math.equation: set text(font: "New Computer Modern Math")
#set math.equation(numbering: none)
#let Tr = math.op("tr")
#let Dev = math.op("dev")
#let Sym = math.op("sym")
#let Cof = math.op("cof")
#let Div = math.op("Div")
#let Diag = math.op("diag")

#text(size: 11pt, style: "italic")[Æther-Flow research notes]
#v(0.3em)
#text(size: 25pt, weight: "bold")[What protects a shared shear cone?]
#v(0.1em)
#text(size: 14pt)[Two rest-matched elastic materials and the geometric limit of their wavefronts]
#v(0.45em)

Two transverse elastic waves can have identical speeds in every direction, even after the material is deformed. In the additive compressible neo-Hookean law, the incremental stiffness consists of a scalar part and a correction along the current wavefront normal. Every transverse displacement therefore feels the same stiffness. A material with exactly the same stress, inertia and stiffness at rest can split the two shear speeds after a small stretch. A volume-only change within the additive family preserves them. The shared cone has a flat representative when the material clock, constant shear modulus and density, Euclidean reference space and a compatible placement are supplied. These conclusions concern two distinguishable preparations of one field. A third preparation propagates on a separate cone.

= One experiment and two materials <setup>

The Æther-Flow proposal supplies a smooth four-dimensional arena and an unresolved order of change. This local experiment adds a material clock $t$, an orientation of its future toward increasing $t$, Euclidean material coordinates $X$, Euclidean placement coordinates $x$, and a single placement field $x=chi(t,X)$. The clocks, rulers and elastic laws enter as assumptions. General relativity (GR) supplies a separate geometric benchmark. The question is how much of that geometry follows within the specified model.

Write $F=D_X chi$, $J=det F>0$, $B=F F^top$, $E=(F^top F-I)/2$ and $Dev E=E-(Tr E)I/3$. The two energies per unit reference volume are
$ W_"old"=K(Tr E)^2/2+mu norm(Dev E)^2, quad
  W_"add"=mu (Tr(F^top F)-3)/2+g(J). $ <energies>
All matrix norms in the energies are Frobenius norms. Let $ell=K-2mu/3$ and $a=K+mu/3=ell+mu$. We use $g(J)=-mu log J+ell(J-1)^2/2$. Each material has kinetic density $frac(1,2) rho_0 |partial_t chi|^2$ with fixed $rho_0,mu,K>0$. The coordinates have length units, $F,E,J$ are dimensionless, $rho_0$ is mass per reference volume, and $K,mu,W$ have pressure units.

The additive term uses $Tr(F^top F)$. Replacing it by $J^(-2/3) Tr(F^top F)$ would make its shear response depend on volume in a different way. The two forms appear together in Eqs. (2.1) and (2.2) @motta2025. We retain their conservative elastic part for the additive law. Pure modes in a two-dimensional simple-shear calculation provide a precedent @chen2017. Here the comparison covers all normals on an open set of three-dimensional gradients, at the same material event $(t,X)$ and its image $(t,x)$.

#pagebreak()
= Calibrating rest and holding a deformed patch <calibration>

The nominal stress $P=frac(partial W,partial F)$ gives the force per unit reference area. Denote the cofactor by $C=J F^(-top)$ and the elastic second Piola stress of the old material by $S=ell(Tr E)I+2mu E$. Differentiation of the two energies gives
$ P_"old"=F S, quad P_"add"=mu F+g'(J)C. $ <stresses>
At rest the old stress vanishes. The additive material requires $g'(1)=-mu$ for the same result, and $g(1)=0$ fixes the energy zero. For an arbitrary gradient increment $H$, at $I$ one has $D J[H]=Tr H$ and $D C[H]=(Tr H)I-H^top$. Consequently
$ D P_"add" (I)[H]=mu(H+H^top)+(g''(1)-mu)(Tr H)I. $
For the old material $D E(I)[H]=(H+H^top)/2$ gives the same expression with $ell$ in place of $g''(1)-mu$. Our $g$ has $g''(1)=a$. Both quadratic stored energies are therefore $K(Tr H)^2/2+mu norm(Dev(Sym H))^2$, with $Sym H=(H+H^top)/2$. The equality holds on all nine gradient components, including rigid infinitesimal rotations, alongside the identical kinetic density.

For any admitted $F$, affine boundary clamps can hold $chi(t,X)=F X$. Its nominal stress is constant, so $Div_X P=0=rho_0 partial_t^2 chi$. The boundary traction on a reference normal $N$ is $P N$, and the Cauchy stress per unit current area is $P F^top/J$. As a concrete comparison, set $F=Diag(s,1,1)$, $s>0$, $d=s^2-1$. The diagonal entries of the two nominal stresses are
$ P_"old": quad (s(ell+2mu)d/2, ell d/2, ell d/2), $
$ P_"add": quad (mu s+g'(s), mu+s g'(s), mu+s g'(s)). $
Actual reaction forces follow the chosen law. A common deformation and common measuring apparatus suffice for this comparison. Use data supported in the interior and read the waves before a characteristic from the supports can arrive.

= Incremental traction in material coordinates <traction>

Linearize $rho_0 partial_t^2 chi=Div_X P$ about this constant gradient. A plane front with material covector $xi!=0$, frequency $omega_R$ and placement polarization $p$ inserts $H=p ⊗ xi$ into the stress derivative. Its acoustic matrix is determined by $Q_R (xi)p=D P(F)[p ⊗ xi]xi$. The squared-frequency eigenproblem is $Q_R p=rho_0 omega_R^2 p$. The matrix acts on placement vectors even when its covector argument is material. A unit normal yields stiffness in pressure units. A physical wave covector has inverse-length units, giving $Q_R$ the units of $rho_0 omega_R^2$.

For the old solid, $D P[H]=H S+F D S[H]$, where
$ D S[H]=ell Tr(F^top H) I+mu(F^top H+H^top F). $
Writing $w=F xi$, contraction gives the full three-by-three matrix
$ Q_R^"old"=(xi^top S xi) I+mu |xi|^2 B+a w w^top . $ <old-symbol>
The first term carries the prestress. At a general deformation the $B$ term can distinguish two displacement directions even if both were shear at rest.

#pagebreak()
= Why the additive law gives one shear cone <shear>

For the additive stress the same derivative is $D P[H]=mu H+g''(J)(C:H)C+g'(J)D C[H]$, where the colon denotes the Frobenius product. Set $u=F^(-top)xi$. The two terms in
$ D C[H]=(C:H)F^(-top)-J F^(-top)H^top F^(-top) $
give the same vector $J(p ⋅ u)u$ when $H=p ⊗ xi$ and the result is applied to $xi$. They cancel. This cancellation also follows from the affine determinant identity $det(F+s p ⊗ xi)=J(1+s p ⋅ u)$: terms with two replaced columns have parallel columns and vanish. The remaining stress derivative is
$ Q_R^"add"=mu |xi|^2 I+J^2 g''(J)u u^top . $ <add-symbol>
Here the constant coefficient of $Tr(F^top F)$ gives the identity term. The volume law senses the single component $p ⋅ u$ on a rank-one wave. On $u^perp$ the acoustic stiffness $q=mu |xi|^2$ has multiplicity two. On the line spanned by $u$ it is $q+J^2 g''(J)|u|^2$. Hence the exact material characteristic determinant in $y=rho_0 omega_R^2$ is
$ det(y I-Q_R^"add")=(y-q)^2(y-q-J^2g''(J)|u|^2). $ <factors>

The old matrix also determines all three branches without choosing polarization angles. In a principal basis of $B$ with eigenvalues $b_i$, put $d_i=xi^top S xi+mu |xi|^2 b_i$ and let $w_i$ be the components of $w$. Its secular polynomial is
$ det(y I-Q_R^"old")=product_i (y-d_i)-a sum_i w_i^2 product_(j != i)(y-d_j). $
Multilinearity in the columns of the rank-one update gives this polynomial, including repeated $d_i$. The polarization at any root is the kernel of the full matrix $Q_R^"old"-y I$. Order the three real stiffnesses by size. On the open set below the highest root is separated and connects to resting compression and the lower two branches connect to resting shear. The known uniaxial control has equal lower speeds on the loading axis and splitting away from it at small nonzero strain. Its meridional shear can have a volume signal at oblique incidence. For the strain interval and the all-angle comparison, see `../shear-prestrain/note.pdf`, pp. 2–3.

To read the waves with laboratory rulers, set $xi=F^top k$ for a current covector $k$. Per current volume $Q_E (k)=frac(1,J) Q_R (F^top k)$ and $rho_c=rho_0/J$ for either material. For a unit normal $n$, $u=n$ and
$ Q_E^"add" (n)=mu/J (n^top B n)I+J g''(J)n n^top , $
$ c_T^2=mu/rho_0 (n^top B n), quad c_L^2=c_T^2+frac(J^2 g''(J),rho_0) . $ <speeds>
These are wavefront-normal phase speeds in the material rest frame expressed with current rulers. In the static background the shear group velocity is $frac(sqrt(mu/rho_0) B k,sqrt(k^top B k))$, generally oblique to $k$. At rest the squared-speed gap is $a/rho_0$. A compression preparation thus samples a different cone even when the two shear channels agree exactly.

#pagebreak()
= An open set that admits the experiment <domain>

Acoustic positivity tests rank-one gradients. For the nonlinear Cauchy problem we exhibit a positive quadratic form on *all* increments. For each law set $W^+ = W+mu(J-1)$ and let $cal(A)(F)=D^2 W^+ (F)$ act as a symmetric matrix on the nine gradient components. The added determinant has zero bulk variation on compatible gradients since $Div_X Cof(D_X chi)=0$. The physical support forces above use $P$ from the original energy. Combining the common rest stress derivative with $mu D C(I)[H]$ gives
$ cal(A)_* H=mu H+a(Tr H)I, quad H:cal(A)_* H=mu norm(H)^2+a(Tr H)^2. $
Fix an endpoint $zeta_*>0$ for the volume variation $g_zeta=g+zeta mu(J-1)^4$. A directly testable common neighborhood for the old law, the additive law and the variant has $J>0$, $g''(J)>a/2$, and
$ max_(i in {1,2,3}) norm(cal(A)_i (F)-cal(A)_*)_"F" < delta, quad
  delta=min(mu,a)/4. $ <open-domain>
Here $i$ runs over $W_"old",W_"add",W_("add",zeta_*)$ and the Frobenius norm uses the nine Cartesian unit gradients. Each entry is obtained from $D P[H]+mu D C[H]$ above. These strict inequalities hold at $I$ for every fixed positive parameter triple and finite $zeta_*$. Smoothness at positive $J$ gives a full open ball there, including small simple shears and unequal stretches. One may take its connected component containing $I$. Convexity of the norm extends the estimate throughout each interpolation $0<=eta<=1$ and $0<=zeta<=zeta_*$. The quartic adds $12zeta mu(J-1)^2>=0$ to $g''$.

The operator norm is bounded by the Frobenius norm, so $cal(A)>= (mu-delta) I$ on the nine components. On unit $xi$ the determinant adjustment contributes zero to the rank-one symbol. Testing the difference against $p ⊗ xi$ bounds $norm(Q_R (F,xi)-Q_R (I,xi))_"op"<delta$. At $I$ the three material stiffnesses are $mu,mu,mu+a$. The minimum–maximum principle bounds each ordered eigenvalue shift by $delta$. Thus all three exceed or equal $mu-delta>0$ and the upper branch exceeds the next by at least $a-2delta>0$, uniformly in direction. Every nonzero covector scales these stiffnesses by $|xi|^2$ relative to its unit normal.

For compatible perturbations, use variables $(v,F)$ and equations $partial_t F=D_X v$ and $rho_0 partial_t v=Div_X D W^+ (F)$. Multiplying the first equation by $cal(A)$ gives a first-order symmetric hyperbolic system: its time matrix is $Diag(rho_0 I,cal(A))$ and its spatial off-diagonal blocks are mutual transposes by Hessian symmetry. On a smaller neighborhood of any admitted $F_0$ the time matrix stays uniformly positive and coefficients are smooth. Take $chi(0,X)=F_0 X+u_0$ and compactly supported $(D_X u_0,v_0)$ sufficiently small in $H^m (RR^3)$, integer $m>=3$. The local symmetric-hyperbolic theorem @kato1975 yields a unique $C_t H^m$ perturbation with $C_t^1 H^(m-1)$ regularity. The gradient constraint persists by integrating $partial_t F=D_X v$. Sobolev embedding and time continuity keep $J$ positive for a shorter interval. Finite propagation allows the same interior solution before boundary influence. This supplies short-time interior evolution.

#pagebreak()
= Distinguishing the two polarizations <readouts>

At the same $(t,X)$ and $(t,x)$, choose two orthonormal placement vectors $p_1,p_2$ perpendicular to $n$. Give each trial the local profile $p_i f(xi ⋅ X-omega_R t)$ and its time derivative, with $xi=F^top n$. Its gradient is compatible by construction. Such data can be cut off away from the observation region. Until signals arrive from the cutoff, the local plane solutions are unchanged. Both preparations have positive kinetic coefficient $rho_0 |p_i|^2$ and either oriented displacement component can be read separately. The local volume increment is $delta J=J(p_i ⋅ u) f'$. It vanishes for both shear trials. Preparing $p=n$ gives $delta J=J f'$ and excites the upper branch. Two polarizers distinguish prepared states in a plane for which the wave equation assigns the same eigenvalue to every direction.

With $P_T=I-n n^top$, $P_T^2=P_T$, $Tr P_T=2$, and the full matrix obeys
$ Q_E (n)P_T=q_T P_T, quad q_T=rho_c c_T^2 . $ <projector>
For instance $F=I+epsilon e_1 ⊗ e_2$, $n=frac(1,5)(3,4,0)$ and $xi=frac(1,5)(3,4+3epsilon,0)$ give a common-event check. The laboratory displacements $e_3$ and $frac(1,5)(-4,3,0)$ are transverse and each has $c_T^2=frac(mu,rho_0) frac(9+(4+3epsilon)^2,25)$. Density and stiffness must transform together for laboratory and material frequencies to agree. This example uses an oblique front in a sheared body.

= Two changes of the constitutive law <controls>

To test whether agreement at rest forces the shared cone, mix the two reference energies at fixed $F$: $W_eta=(1-eta) W_"add"+eta W_"old"$ for $0<=eta<=1$. Its stress and tangent inherit the common resting response at every $eta$. At $F=Diag(s,1,1)$ and $xi=e_2$, both full acoustic matrices are diagonal. In particular the additive law gives stiffness $mu$ to $e_1$ and $e_3$, while the old law gives $ell d/2+mu s^2$ and $ell d/2+mu$, respectively, where $d=s^2-1$. The common eigenvectors justify interpolating these two eigenvalues. Extending this interpolation to other directions requires a common eigenbasis there. The two squared phase speeds differ by
$ c_(e_1,eta)^2-c_(e_3,eta)^2=eta mu (s^2-1)/rho_0. $ <splitting>
For every arbitrarily small positive $eta$, the difference has opposite signs in admitted compression and extension. It vanishes at $eta=0$ and reproduces the old perpendicular-direction result at $eta=1$.

Changing only $g$ to $g_zeta$ preserves the resting calibration because the added term and its first two derivatives vanish at $J=1$. At any fixed admitted $F,n$ it leaves the whole shear plane and the value of $c_T^2$ intact. The current longitudinal squared speed changes by
$ Delta c_L^2 = 12 zeta mu J^2(J-1)^2/rho_0 . $ <volume-control>
This is positive when $zeta>0$ and $J!=1$. Changing the deformation within a fixed additive material generally changes its laboratory shear speed with direction while preserving equality of polarizations. A change of the volume law at fixed deformation even preserves that speed. The mixture demonstrates that resting measurements alone do not protect it.

#pagebreak()
= From distorted fronts to intrinsic curvature <geometry>

Set $c_0^2=mu/rho_0$. The shear characteristic in material covectors is $-omega_R^2+c_0^2 |xi|^2=0$. A covariant representative with this null cone is $h_T=-c_0^2 dif t^2+dif X^top dif X$. Its coefficients are constant. In a moving placement let $v=partial_t chi$. The spacetime map $(t,X) ↦ (t,chi(t,X))$ is locally invertible for $J>0$. Equating a phase covector and using $dif x=F dif X+v dif t$ gives
$ -omega dif t+k ⋅ dif x=-(omega-v ⋅ k)dif t+(F^top k) ⋅ dif X . $
Thus $omega_R=omega-v ⋅ k$ and $xi=F^top k$. In current variables the characteristic and the same representative become
$ -(omega-v ⋅ k)^2+c_0^2 k^top B k=0, $
$ h_T=-c_0^2 dif t^2+(dif x-v dif t)^top B^(-1)(dif x-v dif t). $ <moving>
A clock at fixed $X$ tracks the future along $partial_t+v ⋅ nabla_x$. Current rulers can see different normal speeds in different directions: a static axial extension, for example, yields $s c_0$ on the axis and $c_0$ across it. The entire metric is the pullback of the flat material representative by the inverse spacetime placement, so its Riemann tensor vanishes. All derivatives of a smooth compatible $F$ and $v$ respect that identity. The coordinate calculation needs a smooth invertible placement. Realizing waves also requires a solution of the background balance, constitutive stability, and a valid local small-disturbance regime. A translating supported affine background realizes the convective term with constant $v$.

At each event the shear cone, signature $(-+++)$ and a future determine a Lorentzian conformal class. In an orthonormal frame for one representative, a second quadratic form vanishes at $(1,n)$ for every unit $n$. Comparing $n$ and $-n$ kills its time–space cross terms. The spatial quadratic is then constant on the unit sphere, forcing a multiple of the Euclidean identity. The signature convention selects a positive factor. Applying the argument to inverse metrics or equivalently to tangent cones gives $g_"eff"=Omega^2 h_T$ for smooth $Omega>0$.

In four dimensions the volume density of this representative is multiplied by $Omega^4$. An independent positive density $nu$ on the same events would fix $Omega=(nu/"vol"_(h_T))^(1/4)$. The density of the representative is $"vol"_(h_T)=c_0 |dif t dif^3 X|$, or $(c_0/J)|dif t dif^3 x|$ in current coordinates. A physical protocol that counts calibrated four-volume or fixes an equivalent clock/ruler normalization remains necessary. Choosing a coordinate density without that protocol just chooses a scale.

A varying scale can create Ricci curvature. For example let $T=c_0 t>0$ and $Omega=L/T$ with $L>0$ a length. With $R^alpha_(beta mu nu)=partial_mu Gamma^alpha_(nu beta)-partial_nu Gamma^alpha_(mu beta)+dots$, the scalar curvature is $R=-6 Omega^(-3) □_(h_T) Omega=12/L^2$. But the Weyl tensor with one raised index is conformally invariant in dimension four. It vanishes for every positive scaling of the flat representative. No such metric can agree on a patch with a GR target whose Weyl tensor is nonzero there. The obstruction uses this material clock, constant coefficients, compatible placement and Euclidean reference space.

#pagebreak()
= Reproducing the controls <checks>

The nominal-stress calculation forms the three columns of $Q_R$ by applying $D P[e_i ⊗ xi]xi$ to the Cartesian basis. It computes the cofactor derivative directly from its minors. For the logarithmic law it evaluates $g'=-mu/J+ell(J-1)$ and $g''=mu/J^2+ell$ analytically before substituting rational data. This permits exact fractions even though $log J$ itself need not be rational. From the folder containing this note, run `python3 -B verify.py`. The neighboring `review.md` links the two derivations and the reviews of this edition.

Take units with $K=mu=rho_0=1$, $epsilon=1/256$ and $zeta_*=1$. Test $I$, the two axial gradients $Diag(1 ± epsilon,1,1)$, the simple shear in the polarization example, and the unequal stretch $Diag(1+epsilon,1-epsilon,1)$. For all five gradients and all three endpoint laws the greatest squared Frobenius defect in the open-set test is $72352169/38654705664 < 1/16=delta^2$. The straight paths to these controls lie in the same open component. The path bounds below verify this for the specified amplitude. The block gap, positive inertia and comparable support forces therefore apply to these pointwise tests.

#table(columns: (1.6fr, 2.2fr), inset: (x: 6pt, y: 4pt), stroke: (x: none, y: 0.35pt + rgb("#c3cdd3")),
  table.header([*Exact control*],[*Squared-speed result*]),
  [Axial $s=257/256$, $eta=1/1024$], [Shear difference $513/67108864$],
  [Axial $s=255/256$, $eta=1/1024$], [Shear difference $-511/67108864$],
  [Same extension, $zeta=1$], [Longitudinal shift $198147/1073741824$, zero shear shift],
  [Simple shear, $n=frac(1,5)(3,4,0)$], [Both shear polarizations give $1644553/1638400$],
)
#v(0.25em)
The rational checks also recover both mixture endpoints, the full resting tangent, both matrix formulas at oblique normals, the projector and density conversions, and the Doppler shift $v ⋅ n=-11/280$ at $v=(1/8,-1/7,1/9)$. An adverse old-law test at $F=I/2$ gives shear stiffness $-7/8$ in these units. For $K=mu/3$, $mu=1$ and $J=2$, the additive $g''=-1/12$ also fails the sufficient positivity test. The local restrictions have observable mathematical consequences. These finite checks exercise the evaluator. The all-direction identities are analytic, exact in the admitted prestretch, and first-order in the disturbance. Physical realization beyond those assumptions requires measurement.

= What must the physical source explain? <next-question>

The shared cone follows from the scalar-plus-normal-projector form $Q_E (n)=a_T (F,n)I+b(F)n n^top$. Which physical principle forces this restriction, and does it also govern a genuinely separate field with its own state, preparation, readout and independently derived equation on these same events? Prescribing the shear metric in that field's kinetic term would assume the common coupling. The multiple-mode issue is central to effective geometry @barcelo2002. Reaching a target with nonzero Weyl curvature would further require source structure that changes the conformal class, for example a dynamical reference geometry with independent degrees of freedom. What laws, initial constraints and admissible solutions could supply that structure while retaining shared propagation?

#pagebreak()
= Bounds along the example paths <path-bounds>

Here are sufficient estimates for reproducing the open-set check for the five example gradients. On each straight segment from $I$ to a listed gradient, put $e=3 epsilon/2$. Directly on these diagonal or simple-shear matrices,
$ norm(F-I)_"F"<=e, quad norm(C-I)_"F"<=e, quad |J-1|<=epsilon. $
Use $K=mu=1$, $a=4/3$, and $zeta in [0,1]$. The tangent of the cofactor is a sum of two cross products in each row. The triangle and Cauchy–Schwarz inequalities give $norm(D C_F-D C_I)_"op"<=2e$ and $norm(D C_F)_"op"<=2(sqrt(3)+e)$. The operator norm here uses the Frobenius inner product for increments.

For the old law, bound the four contributions from $H S$, the $ell$ term in $F D S$, its two $mu$ terms together, and the determinant adjustment. The resulting upper bound on $norm(cal(A)_"old"-cal(A)_*)_"op"$ is
$ (2+sqrt(3)/3)(e+e^2/2)+(2sqrt(3)+e)e/3+2(2+e)e+2e <15epsilon. $
For example, $norm(E)_"F"<= e+e^2/2$ bounds the prestress term and expanding the two outer factors of $F$ gives the next two bounds. For the additive variants the adjusted modulus consists of the constant identity term, $g'' C ⊗ C$ on matrix space, and $(g'+1)D C_F$. The analytic derivatives of the logarithm and quartic yield $|g''-a|<2.1epsilon$ and $|g'+1|<1.35epsilon$ on this interval. Therefore $norm(cal(A)_"add"-cal(A)_*)_"op"$ is below
$ 2.1epsilon(sqrt(3)+e)^2+a(2sqrt(3)+e)e+2.7epsilon(sqrt(3)+e)<19epsilon. $
For a nine-dimensional operator the Frobenius norm is at most three times the operator norm. Both estimates give $norm(cal(A)-cal(A)_*)_"F"<57epsilon=57/256<delta$. The lower bound $g''>a/2$ also holds throughout. This argument applies to the connected deformation paths, while the smaller exact squared defect reported for the five examples describes their specified endpoints.

#bibliography("references.bib", style: "apa", title: [References]) <references>
