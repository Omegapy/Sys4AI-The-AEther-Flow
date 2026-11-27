#set text(font: "Libertinus Serif", size: 11pt)
#set page(paper: "a4", margin: (x: 24mm, y: 22mm), numbering: "1")
#set par(justify: true)
#set math.equation(numbering: "(1)")
#set heading(numbering: "1.")
#let tr = math.op("tr")
#let cof = math.op("cof")
#let Div = math.op("Div")
#let diag = math.op("diag")
#let Det = math.op("det")

#align(center)[
  #text(size: 19pt, weight: "semibold")[When an independent scalar shares the elastic shear cone]
  #v(0.25em)
  #text(size: 10pt)[Local research candidate · PLAN-20261127-6E1D15BC · Balance derivation]
]

Two transverse polarizations of an additive neo-Hookean solid share one wavefront cone. We ask what it takes for an independently dynamical scalar to join them. On an open set of compatible, locally well-posed states that varies both scalar derivatives independently, agreement on both frequency sheets in every direction requires constant scalar kinetic coefficients with a prescribed speed ratio. A rest-matched change of the scalar gradient coefficient respects spatial rotations and scalar shifts but separates the scalar cone after a small volume change. The longitudinal elastic branch survives. The shared shear geometry determines a conformal class with zero Weyl curvature and leaves physical scale calibration open.

= Material law and measured events <material-law>

The source proposal supplies a smooth four-dimensional arena and leaves source evolution unspecified. This local construction supplies material time $t$, increasing to the future, Euclidean reference coordinates $X$, and placement $x=chi(t,X)$ in Euclidean spatial coordinates. General relativity provides a separate comparison target. Let $F=D_X chi$, $J=Det F>0$, and $C=cof F=J F^(-top)$. Add one scalar $phi$ with independent material velocity $theta=partial_t phi$ and reference gradient $G=D_X phi$. The density per reference volume is
$
cal(L) = frac(rho_0,2) abs(partial_t chi)^2-W(F)
       +frac(a(J),2) theta^2-frac(b(J),2) abs(G)^2-V(J,phi), \
W(F)=mu (tr(F^top F)-3)/2+g(J), quad
g(J)=-mu ln J+(K-2 mu/3)(J-1)^2/2 .
$ <law>
Here $rho_0,mu,K>0$ are fixed, $a,b>0$ and $V$ are smooth, and $V$ has no scalar derivatives. $X$ and $chi$ have units of length. $F$ and $J$ are dimensionless, $rho_0$ is mass per reference volume, and $K,mu,W,V$ have pressure units. With scalar unit $[phi]$, the units of $a$ and $b$ are pressure times $T^2/[phi]^2$ and $L^2/[phi]^2$, respectively. Define $c_0^2=mu/rho_0$.

The comparison is local and classical. Frequencies and directions refer to the principal, infinitesimal wavefronts on these same material events. In particular, equality of characteristic sets alone leaves lower-order interactions and transport to be compared separately. This distinction also arises in multifield normal-mode analysis @barcelo2002.

= Coupled balance and admissible backgrounds <backgrounds>

For compactly supported variations the spatial and temporal fluxes yield
$
rho_0 partial_t^2 chi = Div_X P, quad
partial_t (a theta)=Div_X (b G)-V_phi, \
P=mu F+q C, quad
q=g'+V_J-frac(a',2) theta^2+frac(b',2) abs(G)^2 .
$ <balance>
Primes are $J$ derivatives. $P$ is nominal placement stress in the reference configuration. In the scalar equation, $b G$ is the spatial flux written on the right-hand side. For reference unit normal $N$, traction and scalar normal flux are $P N$ and $b G ⋅ N$. The Cauchy stress is $P F^top/J$. These use the original density in @law, including the scalar terms in $q$.

For an exact affine placement $chi=F_0 X$ and constant scalar $phi_"r"$, both equations hold if $V_phi (J_0,phi_"r")=0$. The loads are the constant-stress tractions above, and the scalar boundary flux vanishes. With general $V$ another exact comparison uses spatially uniform $phi(t)$ satisfying $a(J_0) partial_t^2 phi=-V_phi (J_0,phi)$. It can start with $theta=G=0$ even where $V_phi$ is nonzero. The time-dependent nominal stress is still spatially uniform. For the two controls below, $V=0$ also allows the exact affine scalar $phi=phi_"r"+G_0 ⋅ X+theta_0 t$ at each constant $F_0$. Both flux divergences vanish, and the imposed traction and scalar flux are the constant expressions in @balance. The controls therefore have solutions with a true volume change and with each scalar derivative varied independently.

For general admissible $V$, the existence argument below realizes an open set of local state values without assuming arbitrary affine spacetime fields solve @balance. In a reference-coordinate patch centered at $X_0$, take an interior cutoff $eta$ equal to one near $X_0$. Use the initial placement increment $eta (F_0-I_3)(X-X_0)$ over the identity, initial velocity $eta v_0$, scalar increment $eta [phi_0-phi_"r"+G_0 ⋅ (X-X_0)]$, and scalar velocity $eta theta_0$. These smooth data have the prescribed values at $X_0$. The allowed $F_0$ vary through all nine directions near $I_3$, including shears and stretches. The same cutoff construction varies $G_0$ and $theta_0$ independently. Shrinking the prescribed variations keeps the entire initial state inside the local stability domain. The equations determine accelerations, with the full stress and potential source in @balance. The bulk is unforced. Work in an interior observation patch, or restrict an extended local solution to a patch with the corresponding boundary traces. The comparison is made before characteristics from a separate boundary preparation can arrive.

= Positive principal energy and short-time evolution <evolution>

Choose a rest scalar value $phi_"r"$ with $V_phi (1,phi_"r")=0$. A traction-free rest also has $V_J (1,phi_"r")=0$. A uniform reference traction is sufficient when the latter derivative is nonzero. Use the separated-sector condition
$
alpha_"r" = g''(1)+V_(J J)(1,phi_"r") = K+mu/3+V_(J J)(1,phi_"r")>0 .
$ <rest-gap>
Let $lambda=mu-V_J (1,phi_"r")$ and put $tilde(cal(L))=cal(L)-lambda(J-1)$. The added variation is a constant times $Div_X C$, which vanishes on compatible placement gradients by the Piola identity. In components the cofactor contracts two placement gradients against antisymmetric symbols, so derivatives on the same placement factor cancel by symmetry of second derivatives. This modification tests positivity without changing bulk equations, wavefronts or the physical boundary traction in @balance.

Write $y=(chi-X,phi-phi_"r")$, $v=partial_t y$, and $Y_j=partial_j y$. The placement columns are $F_j=e_j+(Y_j)_chi$. Define the velocity and spatial Hessian blocks at fixed $y$ by
$
M=tilde(cal(L))_(v v)=diag(rho_0 I_3,a), quad
S_(i j)=-tilde(cal(L))_(Y_i Y_j).
$
At rest, $M$ is positive and the spatial quadratic form on a placement gradient increment $H$ and scalar gradient increment $Z$ is
$
mu |H|_F^2+alpha_"r" (tr H)^2+b(1)|Z|^2 .
$ <energy-rest>
The null term cancels the coefficient of the determinant's second variation at rest. The scalar derivative cross terms vanish there. Smoothness gives a nonempty neighborhood of $(F,v,G,phi)=(I_3,0,0,phi_"r")$ on which $M,S$ are uniformly positive in fixed units, $J,a,b$ stay positive, and the following coefficient satisfies $alpha>alpha_"r"/2$:
$
alpha = partial_J q = g''+V_(J J)-frac(a'',2) theta^2+frac(b'',2) abs(G)^2 .
$ <alpha>
Use a smaller open product neighborhood with compact closure in that region.

In the Euler equation for $y$, substitute $partial_t Y_j=partial_j v$. Its first-order principal part is
$
M partial_t v
  + sum_j [tilde(cal(L))_(v Y_j)+tilde(cal(L))_(Y_j v)] partial_j v
  - sum_(j,k) S_(j k) partial_j Y_k .
$
The remaining source is smooth in $(y,v,Y)$ because any $partial_j y$ there is $Y_j$. Complete the equations by $sum_k S_(i k)(partial_t Y_k-partial_k v)=0$ and $partial_t y=v$. The time matrix is $diag(M,S,I_4)$. The spatial matrices are symmetric because the coefficient multiplying $partial_j v$ in the first row is symmetric and the off-diagonal blocks are $-S_(j k)$ and their transposes. Hence the system meets the positive-time-matrix form of the quasilinear local theorem @taylor1991, §5.2, Proposition 5.2.A.

Extend the smooth cutoff data periodically to a larger flat reference torus in the variables $(y,v,Y)$, used here only for the local existence argument. Take $y(0)$ in $H^(s+1)$, $v(0)$ in $H^s$, and $s>5/2$. The smooth coefficients and uniform positive time matrix give a unique short-time first-order solution, continuous in $H^s$, with continuous dependence on the data. The identity $partial_t (Y_j-partial_j y)=0$ preserves compatibility. Sobolev embedding and time continuity keep $J>0$ and the state inside the chosen neighborhood over a possibly shorter interval. A bound on the symmetric principal matrices relative to the time matrix bounds domain of dependence by the usual energy flux on a sufficiently wide cone. This local stability statement uses a positive principal energy and short-time continuous dependence. Long-time and arbitrary finite-wavelength stability for a general $V$ require separate analysis. The $V=0$ constant-gradient controls have no potential-driven lower-order instability in the frozen linearization.

= Linearized wavefront matrix <symbol>

At one event use phase $xi ⋅ X-omega t$ with real material covector $xi != 0$, displacement amplitude $p$ and scalar amplitude $psi$. In the highest-derivative terms, set $H=p ⊗ xi$, $tau=-omega$, and $w=C xi$. The amplitude shifts of $theta$ and $G$ without the common factor $i$ are $tau psi$ and $xi psi$. Write $C \: H=w ⋅ p$. The determinant cofactor satisfies
$
D C[H]=(C \: H)F^(-top)-J F^(-top)H^top F^(-top), quad
D C[p ⊗ xi]xi=0 .
$
The cancellation uses precisely a rank-one placement increment, and holds for every invertible $F$. Differentiating @balance before freezing coefficients gives the principal stress increment
$
delta P = mu H + q D C[H]
  + C [alpha (w ⋅ p)-a' theta tau psi+b' (G ⋅ xi)psi] .
$
In the two scalar fluxes, the incremental momentum is $a tau psi+a' theta(w ⋅ p)$ and the spatial flux increment is $b xi psi+b' G (w ⋅ p)$. The Euler equations therefore yield the symmetric four-by-four symbol
$
cal(P)(omega,xi)=
  mat(h I_3+alpha w w^top, m w; m w^top,d), \
h=mu |xi|^2-rho_0 omega^2, quad
d=b|xi|^2-a omega^2, quad
m=a' theta omega+b'(G ⋅ xi) .
$ <full-symbol>
The elastic tangent includes $V_(J J)$ in $alpha$. The stress variation $V_(J phi) psi C$ has one outer divergence, and the scalar force variations $V_(phi J) delta J$ and $V_(phi phi) psi$ have at most one disturbance derivative. They affect evolution beyond this principal symbol. Removing the scalar contributions recovers the additive elastic operator of the predecessor. At $theta=G=0$, the incremental scalar coefficient is its decoupled wave symbol $d$.

The transverse polarization plane is $w^perp$ since $C$ is invertible. Each $p$ in that plane with $psi=0$ solves the wavefront equation on $r=0$, where $r=-omega^2+c_0^2|xi|^2$. On the longitudinal unit vector $ell=frac(w,abs(w))$ and the scalar, the reduced matrix and full characteristic determinant are
$
cal(R)=mat(h+alpha |w|^2,m |w|;m |w|,d), \
Det cal(P)=h^2 [(h+alpha |w|^2)d-m^2 |w|^2] .
$ <factor>
Each transverse sheet always supplies two independent polarizations. A reduced null vector adds one polarization when $cal(R)$ has rank one. If both its diagonals and the coupling vanish at another admissible degeneracy, the separate reduced labels can fail there. When one reduced diagonal is nonzero, back-substitution gives the modal amplitude ratio. For example near the rest-matched branch on the shear scale, $p ⋅ ell=-frac(m abs(w),h+alpha abs(w)^2) psi$. At a generic mixed root with $m != 0$, both components are nonzero. Track the two reduced modes from the decoupled scalar and longitudinal roots on the connected near-rest domain with their gaps open. Near rest matching, @rest-gap and compactness of the unit direction sphere allow the domain to be shrunk so those reduced roots stay separately identifiable on both sheets.

The first-order system also supplies a check on reality and completeness. At nonzero $xi$, the compatibility part of the first-order principal system restricts its gradient amplitudes to the form $xi_j$ times a common four-vector. The velocity and compatible gradient variables form an invariant eight-dimensional real space at fixed real spatial covector. The symmetric principal system restricts with a positive inner product, so the speeds are real and it has a complete eigenbasis there. The spatial quadratic form is positive, which excludes a zero frequency on this physical subspace. The undifferentiated fields and the extra compatibility variables introduce no propagating physical mode. Scaling the time-space mixed block continuously to zero with the positive time and spatial Hessians fixed cannot pass a root through zero. At zero mixed block the positive elastic–scalar stiffness and inertia give four positive and four negative signed speeds. The full system therefore has those same signed counts, including polarization multiplicity. In a mixed time-space background the signed sheets can have different speed magnitudes at fixed $xi$.

= What agreement across states requires <classification>

At a zero-scalar-derivative event, $m=0$. The longitudinal diagonal on the shear shell is $alpha |w|^2>0$, and the third independent polarization requires $b(J)=c_0^2 a(J)$. The admissible zero-derivative events realize every $J$ in some connected interval about one. For example $F=diag(J,1,1)$ lies in the admitted placement neighborhood for all such $J$. For a common stationary scalar this uses $V_phi (J,phi_"r")=0$. The homogeneous scalar evolution above also supplies the relevant instantaneous zero-derivative states for general admitted $V$. The reported open domain may be restricted to this connected interval of realized volume ratios.

Now impose the speed ratio on that realized interval and retain one fixed $J$ while varying $theta$ and $G$. On either shear sheet $d=0$ and the reduced determinant is $-m^2|w|^2$. A third eigenvector requires $m=0$. An admitted small nonzero $theta$ at $G=0$ forces $a'(J)=0$. An admitted small $G$ with $G ⋅ xi != 0$ at $theta=0$ forces $b'(J)=0$. This reasoning gives necessity on the realized $J$ interval with independent scalar variations. Conversely, if $a,b$ are positive constants on that interval and $b=c_0^2a$, then $m=0$ and $d=0$ on both shear sheets for all $xi != 0$. The reduced block there has rank one by $alpha>0$, giving exactly three independent polarizations, two transverse and one scalar. The fourth travels on the separate sheet given by $h+alpha |w|^2=0$. Compatible derivative-free $V$ is allowed under @rest-gap and the local principal energy conditions.

A pointwise or restricted-state match is a weaker result. At fixed state on the shear shell, @factor requires
$
alpha(b-c_0^2 a)=[± c_0 a' theta+b' G ⋅ n]^2, quad n=frac(xi,abs(xi)) .
$ <restricted>
A single-direction mixed match can satisfy this relation even without the prescribed ratio. Agreement for both signs and every $n$ at one fixed state requires $b'G=0$, as is seen by comparing directions perpendicular and parallel to $b'G$ and both signs. It then requires $alpha(b-c_0^2 a)=c_0^2(a' theta)^2$. These are pointwise possibilities. Open-neighborhood agreement still requires the constant-coefficient conditions. Where the ratio is imposed and the coefficients vary, vanishing scalar derivatives can recover the shared shell on a restricted family. A constant scalar family is preserved if its potential force vanishes along the evolving placement, by uniqueness of the coupled Cauchy solution. An independently prepared scalar disturbance leaves that family, so it cannot supply the robustness test.

= Preparations and readout <preparations>

The Cauchy data permit independent changes in displacement and scalar configurations and their velocities. To prepare and distinguish the two elastic shear modes, place a localized, weak high-frequency packet in either of two orthogonal directions in $w^perp$. Set its scalar component to zero and choose its initial time derivative to select one frequency sheet. For example, use a real part of a complex packet with leading derivative $-i omega$ times its initial plane amplitude and a smooth envelope near the observation event. The placement data then satisfy gradient compatibility automatically. Prepare a scalar packet by the independent scalar field and its velocity. At a decoupled state, prepare the longitudinal packet along $ell$. All frequencies and wave covectors are read on the same material clock and patch.

A scalar channel reads $delta phi$ or its material rate. Independent placement markers read the two transverse displacements and the component along $ell$. The volume perturbation has leading amplitude $i(w ⋅ p)$, giving a volumetric check on the longitudinal channel. A pure scalar preparation can excite both reduced modes when they mix. To launch a resolved mixed branch, set both initial field amplitudes and velocities to the eigenvector and its signed phase derivative. Read its characteristic and check the predicted ratio in the scalar and longitudinal channels. The shears still have zero leading volume and scalar amplitudes. These are in-model preparations and readouts. They use a separate scalar observable alongside the placement readout.

= Matched and splitting controls <controls>

Take $V=0$, $a=A>0$ and $b=A c_0^2$. The domain constructed above applies, and @factor reduces to the three shared modes and one separated longitudinal mode. Affine control supports follow @balance. Independent scalar and transverse pulses read the same material characteristic in all directions.

For the permitted negative control keep $V=0$ and $a=A$, but choose
$
b=A c_0^2[1+epsilon(J-1)]
$
with small dimensionless $epsilon != 0$. At undeformed rest and constant scalar, the densities agree through quadratic order in the disturbances. The derivative correction to $b$ first multiplies the second-order scalar gradient term, so it contributes at cubic order there. On a nearby exact constant-scalar affine state with $J != 1$, $m=0$ and the squared material speed difference is
$
c_phi^2-c_0^2 = epsilon c_0^2(J-1).
$ <constant-split>
The longitudinal branch remains separated for sufficiently small changes. In particular the shear covectors $omega=± c_0|xi|$ and the scalar covectors $omega=± |xi| sqrt(b/A)$ distinguish two independently preparable responses in the same frame.

One explicit stable mixed case uses consistent units with $rho_0=mu=K=A=1$, $s=65/64$, $epsilon=1/32$, $F=diag(s,1,1)$, $G=e_1/64$ and $theta=0$. This local affine solution has $J=s$ and traction $P N$ and scalar flux $b G ⋅ N$ with $q=g'(s)+frac(b',2) abs(G)^2$. It satisfies both balances without bulk forces. For a unit normal $n=e_1$ the cofactor gives $C n=e_1$. After division by $|xi|^2$ and kinetic normalization, the two reduced squared speeds are the eigenvalues of
$
mat(1+alpha, gamma;gamma,1+1/2048), quad
alpha=g''(65/64)>1/3, quad gamma=1/2048 .
$ <mixed-control>
Both are above $1$ because the matrix minus $I_2$ has positive first diagonal and determinant $alpha/2048-1/2048^2>0$. The eigenspaces have two nonzero components because $gamma != 0$. Reducing the gradient to zero takes $gamma$ continuously to zero while the diagonal speed gap stays positive. The lower branch connects to the scalar, the upper to longitudinal displacement. If a normal is perpendicular to $G$, the mixed coefficient vanishes, while the scalar splitting due to $J != 1$ remains.

For this finite sample the spatial positivity check is explicit even away from rest. In the null-modified density the coefficient of $D^2 J$ is $q+1$, with $0<q+1<1/32$. At this diagonal $F$, $|D^2J[H,H]| <= (s+1)|H|_F^2<3 |H|_F^2$, by expanding the three diagonal minors and bounding their cross products by sums of squares. The term $alpha (C \: H)^2$ is nonnegative. The elastic–scalar cross term satisfies
$
|2 b' (C \: H)(G ⋅ Z)| <= (1/1024)(|H|_F^2+|Z|^2)
$
because $|C|_F<2$ and $b'|G|=1/2048$. Thus the spatial energy stays positive on all increments, and the velocity Hessian is the identity in these units. The same strict bounds hold along the path that takes $s$ from one to $65/64$ and the gradient magnitude from zero to $1/64$. This connects the finite sample to rest within a common open component of admissible states. The two small affine probe backgrounds and admissible perturbations can be compared over an interior interval. In this example a scalar-only pulse excites reduced responses whose support and amplitudes can be read both in $delta phi$ and in the placement volume signal. Both reduced modes propagate at distinct squared speeds above the shear value in this direction.

These two controls use one admitted potential and the same elastic model. Proper rotations of material or placement axes preserve $J$ and the corresponding Euclidean quadratic forms, and the negative control uses no explicit $phi$, so scalar shifts also preserve it. Both symmetries therefore permit the splitting term. They allow volume-dependent coefficients and ratios that separate the scalar and shear modes in this class. The additive elastic law itself fixes the transverse operator, and matched constant scalar coefficients preserve its cone on the supported state domain. A source principle prescribing the equal scalar speed and volume-independent coefficients would require justification beyond these symmetries.

= Retained geometry and scope <geometry>

The two transverse modes always see the material shear cone $-omega^2+c_0^2|xi|^2=0$. Its flat representative has signature $(-+++)$ and is
$
h_T=-c_0^2 dif t^2 + dif X^top dif X .
$ <flat>
When the scalar matches, its principal wavefront uses the same cone, alongside a separate longitudinal sheet. In the moving placement, phase covariance gives $xi=F^top k$ and material frequency $omega=omega_"lab"-k ⋅ partial_t chi$. Local invertibility for $J>0$ maps @flat as a tensor, so the representative remains flat in those coordinates. Smooth positive conformal factors preserve the vanishing of the four-dimensional Weyl tensor, although they can change Ricci curvature. A general-relativity benchmark patch with nonzero Weyl curvature therefore lies outside this conformal class under the supplied clock, reference geometry and placement assumptions. The cone leaves a conformal factor undetermined. A calibrated clock or independent four-volume rule is needed to choose physical scale. The separated longitudinal mode rules out a universal cone within the signal set studied here. An operational equivalence principle and Einstein dynamics remain separate targets beyond this local propagation result @visser2001.

= Exact checks and review scope <verification>

The accompanying #raw("verify.py") uses standard-library rational arithmetic to differentiate the material balance on basis amplitudes and independently assemble the block symbol. It checks the determinant and shear eigenspace at exact test data, including an oblique covector with nonzero scalar velocity and gradient, the matched and rest-matched cases, the mixed witness, and the positive spatial Hessian of the stated finite controls. Eigenvalue decimals in the replay are descriptive approximations. The all-direction and open-state results are analytic arguments in @evolution, @symbol and @classification. Independent scientific assessment, context-sufficient PDF build and page review are separate gates for this current source candidate.

#bibliography("references-v6.bib", style: "apa")

