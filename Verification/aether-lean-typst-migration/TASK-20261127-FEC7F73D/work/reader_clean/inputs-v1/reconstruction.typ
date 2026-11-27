#set document(title: "Independent reconstruction of shear and scalar wavefronts")
#set page(paper: "us-letter", margin: (x: 0.83in, y: 0.69in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(leading: 0.56em)
#set heading(numbering: none)
#show math.equation: set text(size: 10.4pt)
#let Det = math.op("det")
#let Div = math.op("Div")
#let diag = math.op("diag")
#let tr = math.op("tr")

#align(center)[
  #text(size: 19pt, weight: "semibold")[Independent reconstruction of shear and scalar wavefronts]
  #v(0.35em)
  #text(size: 10pt)[First reading by the assigned professional reader · 27 November 2026]
]

The reading package is the single-part edition *Shear and scalar wavefronts in a neo-Hookean solid*, release 2026-11-27-r1. Section and equation numbers below refer to that displayed edition. The PDF and exact Typst source were read with the released bibliography. The professional prerequisites were compatibility and material-coordinate methods, the cited symmetric-hyperbolic theorem, and standard characteristic and conformal geometry. The technical comparison follows this preserved account.

= Question and answer · Abstract and §1 <reader-question>

Can an independently prepared scalar share both signed wavefront sheets of the two elastic shears across an open neighborhood of local states? Matching the linear modes at rest compares one state. Testing neighboring states asks whether the common speed persists under independent changes in strain, scalar velocity and scalar gradient. I read the answer as an exact classification of the stipulated derivative law. The two elastic shears always have squared material speed $c_0^2=mu/rho_0$ in this class. On the tested volume interval an independent third polarization shares both shear sheets in all directions precisely when $a$ and $b$ are constant there with $b/a=c_0^2$. A supported stable example breaks the rest match and retains the split with scalar and longitudinal mixing. Even the common characteristic then supplies only a conformal propagation class when it exists. A principle imposing the matching law and a physical normalization are open. The paper gives these claims in the Abstract, §§5 and 7–8.

= 1. Material fields and the added law · Eqs. (1)–(3) <reader-model>

The paper assumes an orientable placement locally in material time $t$ and Euclidean material lengths $X$, with Euclidean placement $x=chi(t,X)$ and $F=D_X chi$, $J=Det F>0$, $C=J F^(-top)$, $v=partial_t chi$. The independent scalar supplies $theta=partial_t phi$ and $G=D_X phi$. The Æther-Flow proposal supplies a smooth four-dimensional arena and leaves evolution unspecified. Material clock and rulers, stress law and scalar law enter as premises of the open construction. General relativity enters as a separate comparison benchmark.

Equation (1) gives the trace-plus-volume energy with positive shear modulus $mu$, parameter $K$ and reference density $rho_0$. Equation (2) adds $a(J)theta^2/2-b(J)|G|^2/2-V(J,phi)$ with smooth positive $a,b$. The constant $c_0$ has units of length per time. $F,J$ are dimensionless and $W,V,mu,K$ have energy-density units. For fixed scalar units, $b/a$ has the same units as $c_0^2$. At the resting event $F=I$ and $theta=G=0$, the paper assumes $V_phi(1,phi_*)=0$ and $alpha_*=K+mu/3+V_(J J)(1,phi_*)>0$. Equation (3) follows on differentiating $g$ twice. At matched rest the latter inequality separates the longitudinal speed. General potentials can require holding traction because $P=V_J I$ there. The controls set $V=0$.

Finding at §1 between Eqs. (2) and (3). The description of $V$ as “derivative-free” applies to the scalar derivatives. $J$ contains the placement gradient. Equations (4), (6) and (9) resolve the intended meaning and show why $V_J$ and $V_(J J)$ contribute to placement stress and stiffness.

= 2. Original balance and realizable states · Eq. (4) <reader-balances>

The paper starts from $D J[H]=C:H$. Varying the action gives $cal(L)_F=-P$, $cal(L)_v=rho_0 v$, $cal(L)_G=-b G$, $cal(L)_theta=a theta$, and $cal(L)_phi=-V_phi$. With compactly supported variations the spatial and temporal integrations by parts have vanishing boundary terms. This yields $rho_0 partial_t v=Div_X P$ and $partial_t(a theta)=Div_X(b G)-V_phi$. The stress is $P=mu F+q C$, with $q=g'+V_J-a' theta^2/2+b'|G|^2/2$. The material divergence theorem from the declared continuum preparation gives holding traction $P N$ and outward right-hand-side scalar flux $b G ⋅ N$. The Cauchy stress is the push-forward $P F^top/J$. Both derivative terms backreact on the placement. These signs and interpretations follow from Eqs. (2) and (4).

For $V=0$ the paper's affine placement and affine scalar have constant spatial fluxes, constant scalar momentum and zero placement acceleration. The original fluxes or affine boundary traces support them on a finite patch. With general $V$, a fixed affine placement and uniform $phi(t)$ leave the stress spatially uniform. The scalar then follows $a(J) partial_t^2 phi=-V_phi(J,phi)$. A zero initial scalar velocity gives a zero-derivative event. A stationary scalar requires a zero of the force at the selected volume.

The cutoff equals one in a neighborhood of the initial observation point. The resulting exact gradients attain the prescribed $F_0,G_0$ there, while the independently prescribed velocity data attain $v_0,theta_0$. Choosing sufficiently small increments keeps the global data close to rest. This compatibility calculation is supplied in the last two paragraphs of §2. It constructs initial jets. Section 3 is needed to place them in actual local solutions.

= 3. Compatibility and short-time evolution · Eqs. (5)–(7) <reader-evolution>

The obstacle is to control the full gradient variables, since rank-one acoustic positivity tests only one kind of increment. The paper subtracts $lambda(J-1)$ from the action with $lambda=mu-V_J(1,phi_*)$. The cofactor divergence vanishes for $F=D_X chi$ because the derivatives commute under an antisymmetric contraction. The resulting compatible bulk system is unchanged. Compact support or the periodic variations used here dispose of the null term's boundary variation. Holding loads still use the unshifted stress.

The spatial quadratic form is the negative spatial Hessian of the shifted action at fixed fields and velocities. At rest $q=-mu+V_J(1,phi_*)=-lambda$. The shift cancels the coefficient of $D^2 J$. Using $D J[H]=tr H$ at the identity gives Eq. (5), $mu |H|^2+alpha_* (tr H)^2+b(1)|Z|^2$. Inertia from the velocity Hessian is $M=diag(rho_0 I_3,a)$ and is positive. Smoothness preserves positive margins for the full spatial block $S$ and $M$ close to the rest state, with $J,a,b$ and the volume stiffness $alpha$ of Eq. (6) positive.

The paper takes $y=(chi-X,phi-phi_*)$, $U=partial_t y$ and $Z_j=partial_j y$. On expansion of the Euler equation the two mixed Hessians add in the coefficient of $partial_j U$ because $partial_t Z_j=partial_j U$. Appending $sum_k S_(j k)(partial_t Z_k-partial_k U)=0$ and $partial_t y=U$ produces time matrix $diag(M,S,I_4)$. The top-gradient block $-S_(j k)$ matches the transpose of the bottom-velocity block by Hessian symmetry. Smooth remaining terms use compatibility. The invertible $S$ then gives $partial_t(Z_j-partial_j y)=0$.

The local symmetric-hyperbolic theorem is a declared prerequisite. Section 3 gives its application on the three-dimensional flat torus to periodic cutoff deviations with $y in H^(s+1)$, $U in H^s$ and $s>=4>1+3/2$. Smooth coefficients, symmetry and the uniformly positive time matrix give uniqueness, continuous data dependence, $C_t H^s$ for the first-order variables and $C_t H^(s-1)$ for their time derivatives. Embedding and time continuity preserve the margins over a shorter interval. A bound on the eigenvalues of the symmetrized spatial operator in unit directions supplies finite local propagation by the symmetric-energy estimate. The interior calculation therefore precedes any influence from the cutoff or distant supports. Periodic deviations from an affine $V=0$ control work in derivative variables. The paper confines this existence result to short-time interior evolution and positive principal energy. General loaded-boundary evolution and lower-order stability of arbitrary potentials remain outside its scope. The cited theorem is identified at the end of this argument. @taylor1991[§ 5.2, Proposition 5.2.A]

The proof needs a single realizable product of $theta,G$ choices at every tested $J$, including zero. The last paragraph of §3 selects $F=diag(J,1,1)$ with $phi=phi_*$ and a connected interval $cal(I)$ about 1. I supply the uniformity step from the stated openness. Shrink $cal(I)$ so its closure maps to a compact segment interior to the admitted state set, then choose a common small independent product in the $theta,G$ variables. Section 2's data and the short-time solution realize all these jets at initial events. The argument uses neither a stationarity assumption at each volume nor a perturbation limited to the constant-scalar sector.

= 4. The four-field wavefront symbol · Eqs. (8)–(10) <reader-symbol>

For the phase $xi ⋅ X-omega t$ with $xi!=0$, put $r=|xi|$, $n=xi/r$, $w=C xi$, $H=p ⊗ xi$ as a rank-one tensor, and $tau=-omega$. With the common Fourier factor removed, the volume, scalar velocity and scalar gradient variations are $w ⋅ p$, $tau psi$, and $xi psi$. Equation (8) differentiates the cofactor. At rank one $(C:H)F^(-top)xi$ cancels $J F^(-top)H^top F^(-top)xi$, since both are $J(p ⋅ F^(-top)xi)F^(-top)xi$. This removes $q D C[H]xi$ even at a supported prestrained background.

The principal variation of $q$ is $alpha(w ⋅ p)-a' theta tau psi+b'(G ⋅ xi)psi$. Contract the stress with $xi$. In the scalar balance sum the time contraction of $a tau psi+a' theta(w ⋅ p)$ and the negative spatial contraction of $b xi psi+b' G(w ⋅ p)$. With the common balance sign that makes the elastic stiffness positive, the off-diagonal entry becomes $m w$, with $m=a' theta omega+b' G ⋅ xi$. The elastic diagonal is $h I_3+alpha w w^top$, $h=mu r^2-rho_0 omega^2$, and the scalar diagonal is $d=b r^2-a omega^2$. This reproduces Eq. (9) with both signed mixing terms. As in the paper's second route, rank-one variation of the negative action Hessian eliminates $D^2 J$ because the determinant is affine along $F+zH$. Its cross terms are $-a' theta delta J delta theta$ and $b'(G ⋅ delta G)delta J$ with the overall negative action sign. $V_(J J)$ survives by carrying two disturbance derivatives through $J$. $V_(J phi)$ carries one and $V_(phi phi)$ zero. The characteristic result concerns the principal symbol. @barcelo2002[§ IV.2]

Invertibility of $C$ gives $w!=0$. With zero scalar amplitude every $p in w^perp$ carries factor $h$ and there are two such polarizations. The other two coordinates are $ell ⋅ p$ with $ell=w/|w|$ and $psi$. Equation (10) gives
$
  Q=mat(h+alpha|w|^2,m|w|;m|w|,d), quad
  Det cal(P)=h^2 ((h+alpha|w|^2)d-m^2|w|^2).
$
The shear covectors are $omega=±c_0 r$. At zero scalar derivatives the reduced squared speeds are $b/a$ and $c_0^2+alpha |C n|^2/rho_0$. At matched rest they differ by $alpha_*/rho_0$. The four reduced frequency roots are simple there. Simplicity and compactness of the unit sphere let the paper label the scalar-connected and longitudinal-connected roots on each sign sheet in a smaller neighborhood. Degeneracy can invalidate individual labels outside that sector. When both terms in $m$ are present its square has a term odd in $omega$ at fixed $xi$. Equal positive and negative frequency magnitudes then generally require additional conditions.

Section 4 also counts modes before assuming separation. On the compatible first-order principal subspace the gradients are $Z_j=xi_j z$, the undifferentiated variables are zero and the fields $(U,z)$ give eight dimensions. The time matrix induces a positive inner product and the spatial symbol is self-adjoint for it. As a check of the paper's zero-root step, the gradient equation at $omega=0$ forces $U=0$. The Euler equation then forces $S(xi) z=0$, with $S(xi)=sum_(j,k) xi_j S_(j k) xi_k$ positive for $xi!=0$. Scaling the symmetric velocity mixing away leaves that argument and self-adjointness intact. At zero mixing $omega^2$ is an eigenvalue of the positive stiffness-inertia problem. Four positive and four negative frequencies counted with multiplicity persist through the homotopy because the spectrum is real and cannot cross zero. The compatibility and field reconstruction variables supply the rest of the first-order description. This uses the paper's argument and the declared characteristic method.

= 5. Sharing a third polarization · Eq. (11) <reader-classification>

At $omega=±c_0 r$ the reduced longitudinal diagonal is $alpha|w|^2>0$. Eliminating that component divides by a nonzero stiffness. Dividing the remaining balance by $r^2>0$ gives
$
  alpha(b-c_0^2 a)=(±c_0 a' theta+b'G ⋅ n)^2 .
$
When equality holds, the reduced block has rank one with $psi!=0$ and $ell ⋅ p=-m psi/(alpha|w|)$. Together with the two transverse directions this gives three independent polarizations. Those steps are supplied in §5 and Eq. (11).

At each fixed realized $J$, the zero-derivative state forces $b=c_0^2 a$ since $alpha>0$. At the same volume, $G=0$ and $theta!=0$ force $a'=0$ since $c_0^2>0$. Then $theta=0$ and a choice with $G ⋅ n!=0$ force $b'=0$. The left side remains zero because the constitutive values depend only on $J$, even when $alpha$ changes. Their derivatives vanish at every point of the connected interval, so both coefficients are constant there. Conversely, matched constants give $m=0$ throughout and $d=0$ on both shear sheets. The third vector is pure scalar, and the longitudinal branch remains separate by $alpha>0$. This establishes necessity and sufficiency in the stated open model class, with the admitted potential affecting the longitudinal and lower-order equations.

At a single state, constancy in direction of the square of an affine function of $G ⋅ n$ requires $b'G=0$. For nonzero $b'G$ its range contains a genuine interval, on which that quadratic is nonconstant. With $b'G=0$, equality on both sheets reduces to $alpha(b-c_0^2 a)=c_0^2(a' theta)^2$. Setting both scalar derivatives to zero gives the ratio condition alone. If $V_phi(J,phi_*)=0$ for all volumes reached, the constant scalar solves its equation and uniqueness preserves that restriction for pure elastic preparations. This is the paper's fixed-state and invariant-sector qualification at the end of §5.

= 6. What to prepare and measure <reader-preparations>

Section 6 prescribes separate compatible initial displacements, scalar fields and velocities. A localized plane-phase packet places the leading amplitudes in the kernel for the selected direction and signed frequency. Apply $-i omega$ to the complex spatial amplitudes for the leading time derivatives and take real initial data. The declared characteristic method interprets this as a leading local wavefront construction. Affine $V=0$ controls give a constant principal symbol. A nonuniform background calls for evaluation at the event.

The two transverse projections onto $w^perp$ identify the separate shears. The longitudinal projection onto $ell$, or the leading volume increment $i w ⋅ p$, reads the elastic component of the reduced sector. Read $delta phi$ or its rate independently. At a mixed root the first row of Eq. (10) gives $ell ⋅ p=-m |w| psi/(h+alpha |w|^2)$ when the denominator is nonzero. The other row or the pure axes handle the remaining cases. Nonzero coupling forces both components, so a scalar-only input can excite both reduced branches. Preparing the mixed eigenvector and measuring both outputs resolves the branch and signed characteristic. This is a classical, infinitesimal, high-frequency comparison.

= 7. A supported comparison on one specimen · Eqs. (12)–(14) <reader-controls>

The paper fixes $V=0$ and $a=A>0$. With $b=A c_0^2$ the classification gives the matched control. With $b=A c_0^2[1+epsilon(J-1)]$, the difference in the scalar gradient action starts at cubic order in perturbations of undeformed constant-scalar rest, since $J-1$ is first order and $|G|^2$ second. Hence both laws agree there to linear order. At a supported stretch with $J!=1$ and scalar derivatives zero, the scalar speed is $b/a$. Its exact squared-speed difference from shear is Eq. (12), $epsilon c_0^2(J-1)$.

In the units of §7, $rho_0=mu=A=c_0^2=1$, $K=2/3$, $epsilon=1/10$, $s=101/100$, $F=diag(s,1,1)$, $theta=0$ and $G=gamma e_1$ with $gamma=1/20$. Equation (4) gives $C=diag(1,s,s)$ and $q=-1/s+1/8000$ because $g'=-1/s$ and $b'=epsilon$. Then $P_11=s-1/s+1/8000=16181/808000$, $P_22=P_33=s/8000=101/800000$, and $b G=(1001/20000)e_1$, as in Eq. (13). On the matched law $q=-1/s$ and $b G=e_1/20$. On the zero-gradient splitting control $q=-1/s$, $b G=0$ and the squared-speed difference is $1/1000$. Each exact affine state is held with its original traction and scalar flux. Their constancy makes the bulk sources vanish. The two laws are compared at the same reference parameters and preparation, with supports appropriate to each law.

The paper's full shifted spatial form along the witness path can be reconstructed from Eqs. (2), (5) and (6). It is
$
  |H|^2+alpha(C:H)^2+q_+ D^2 J[H,H]+b|Z|^2
  +2 epsilon(C:H)(G ⋅ Z),
$
where $q_+=1-1/s+epsilon gamma^2/2$, $alpha=s^(-2)$ and $b>=1$. Expansion of the three diagonal minors along this diagonal placement bounds $|D^2 J[H,H]|$ by $2s|H|^2$ using $2|x y|<=x^2+y^2$. The Frobenius norm of $C$ is $sqrt(1+2s^2)<2$. The mixed magnitude is at most $2 epsilon gamma(|H|^2+|Z|^2)$ by the same inequality. Inserting the endpoint upper bounds gives $1-2s q_+-2 epsilon gamma=387899/400000$ as a uniform lower bound for the coefficient of $|H|^2+|Z|^2$. The velocity matrix is the identity. The ordinary shifted stretch term remains in the matched control and the additional derivative stress and cross term disappear, so the same lower bound applies. Because $|C n|>=1$, the uncoupled diagonal gap is at least $s^(-2)-1/1000>0$. At $theta=0$ the reduced squared-speed block is symmetric and its eigenvalue gap is at least the diagonal gap. The paper gives the bound on the closed path. Smoothness and compactness enlarge it to a stable open neighborhood with separated reduced branches.

For $n=e_1$ at the mixed endpoint, $|C n|=1$ and $theta=0$, so Eq. (10) takes the form $E-omega^2 I_2/r^2$ after factoring out $r^2$. The diagonal entries of $E$ are $1+s^(-2)=20201/10201$ and $b=1001/1000$. The off-diagonal entry is $epsilon gamma=1/200$. The first leading minor and determinant of $E-I_2$ are positive, with determinant $(10000/10201)(1/1000)-(1/200)^2=389799/408040000$. Thus both eigenvalues exceed the shear value one. The two values are approximately $1.00097447$ and $1.98032158$ and the nonzero off-diagonal entries force both components in both vectors. Since time mixing vanishes here, each eigenvalue gives a positive and a negative frequency. Sending the gradient to zero at fixed stretch switches off the mixing, with the lower eigenvalue tending to $1001/1000$ and the upper to $20201/10201$. For a direction perpendicular to $G$, mixing vanishes already at the endpoint and the scalar split persists.

Finding at §7 between the stable-path paragraph and the limit after Eq. (14). The stated stability argument is attached to the straight path from rest to the witness. The branch-label continuation at fixed endpoint stretch uses a second segment. I supplied its admissibility using the printed formulas. For $s=101/100$ and $0<=gamma<=1/20$, $q_+$ and $2 epsilon gamma$ are bounded by their endpoint values and remain nonnegative, while $b$ and the diagonal gap are fixed. The same positive bound and noncrossing therefore apply on that segment. The text contains the needed coefficients and endpoint bounds. An explicit link would support the branch identification in the stable state sector without this extra step.

Proper rotations preserve the volume ratio and the Euclidean invariants, and scalar shifts preserve the action for $V=0$. The splitting law respects both. Equations (9) and (12) show why those symmetries permit two shear wavefronts and a distinct scalar one. The shared third mode over the full neighborhood requires the constitutive tuning of §5. The paper leaves a source principle enforcing it open.

= 8. The propagation geometry · Eq. (15) <reader-geometry>

The paper writes $h_T=-c_0^2 dif t^2+dif X^top dif X$ with signature $(-+++)$. As a characteristic prerequisite, its inverse annihilates the shear covectors since $-omega^2/c_0^2+|xi|^2=0$. In placement coordinates compare the phase covectors using $dif x=F dif X+v dif t$. This gives $xi=F^top k$ and $omega=omega_"lab"-v ⋅ k$. With $J>0$ the placement is locally invertible. Pulling back the constant material representative by the inverse placement changes its components and preserves zero Riemann curvature.

For another representative with the same null cone, in a Lorentz-orthonormal frame evaluate it on $(1,n)$ and $(1,-n)$ for every unit $n$. Their difference forces all time-space components to vanish. The remaining spatial quadratic form is constant on the unit sphere, so by polarization it is proportional to the identity. Its time component is then the negative of that constant, and the chosen signature makes the multiplier positive. The paper gives the cone-uniqueness argument. The declared conformal geometry gives zero Weyl tensor throughout the smooth four-dimensional conformal class. Ricci and Riemann curvature may change under a varying conformal factor. Any benchmark patch with nonzero Weyl curvature falls outside this common-null-cone class under the stated assumptions.

The material clock and Euclidean reference ruler are stipulated structures. A physical conformal scale needs a separate normalization, such as calibrated proper time or a volume rule. The longitudinal branch remains distinct and the scalar belongs to the common class only in matching states. Universal propagation, an operational equivalence principle and Einstein dynamics require further results. These limits are set out in §8. @visser2002[§ 6]

= 9. Proof scope and independent checks <reader-scope>

Section 9 separates the analytic argument from finite checks. The balance and rank-one variation supply independent paths to the symbol. The compatibility and fixed-volume arguments are needed for the open-state result. The paper reports finite exact checks including signed oblique mixing, 45 Taylor-expansion comparisons, nine potential stress-component comparisons, and independent replay of the mixed witness. The second balance case is reported to split by $1/2048$ at $J=65/64$ and to have $0<=q+1<1/32$ on its closed path. The first witness above can be recomputed from the delivered data.

Finding at §9, p. 6. The second balance case and the finite replay counts refer to #raw("verification.md"). The released source and PDF display the result summary, with case inputs and execution evidence outside this reading package. Their support here is the paper's report. The separate analytic classification and explicit first witness can be reconstructed from the admitted package. The displayed references give source identifiers. Both the package inventory and the read order contain only this one part, so there is no inter-part dependency or figure transition.

#bibliography("references.bib", style: "apa", title: [Cited prerequisites and context])
