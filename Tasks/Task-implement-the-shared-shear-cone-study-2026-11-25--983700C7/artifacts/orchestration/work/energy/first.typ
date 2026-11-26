#set document(title: "What a shear cone remembers about material geometry")
#set page(paper: "a4", margin: (x: 21mm, top: 18mm, bottom: 18mm), numbering: "1")
#set text(size: 10.5pt, lang: "en", font: "Libertinus Serif")
#set par(justify: false, leading: 0.62em)
#set heading(numbering: "1.")
#set math.equation(numbering: "(1)")
#let tr = math.op("tr")
#let dev = math.op("dev")
#let cof = math.op("cof")
#let sym = math.op("sym")
#let diag = math.op("diag")
#let Div = math.op("Div")
#let rank = math.op("rank")
#text(size: 20pt, weight: "bold")[What a shear cone remembers about material geometry]
#v(3pt)
#text(size: 10pt)[Independent energy derivation · Local research draft]
#v(7pt)

The two shear polarizations of a compressible additive neo-Hookean solid have the same phase speed in every direction throughout an open neighborhood of rest. The second variation of its energy on a wave disturbance gives the mechanism. The stretch term sees the squared displacement amplitude and the volume term sees only one component. Changing the stored volume energy leaves both transverse waves intact. Mixing in arbitrarily little of a second material law can split them, even when all resting linear measurements agree. The shared shear cone has a flat representative under compatible placement with constant material parameters and a Euclidean reference. Its scalar normalization leaves a curvature restriction relevant to the Æther-Flow proposal.

= What the comparison holds fixed <inputs>

The original Æther-Flow proposal supplies a smooth four-dimensional arena and an unresolved source order. The following local experiment adds one placement field $x=chi(t,X)$, material time $t$ and its increasing future, oriented Euclidean reference and placement spaces, their length standards, a material density $rho_0>0$, and elastic dynamics. Both pulses pass through the same event $(t,X)$ with lab coordinates $(t,chi(t,X))$. An oriented displacement sensor and a local volume-change sensor are supplied. The separately adopted general-relativistic benchmark sets the comparison target.

Write $F=D_X chi$, $J=det F>0$, $E=(F^T F-I)/2$, and $dev E=E-tr(E)I/3$. Strain, $F$ and $J$ are dimensionless. The moduli $K,mu>0$ have units of pressure. The kinetic density per reference volume is $(rho_0/2) norm(partial_t chi)^2$ in every comparison. Define $ell=K-2mu/3$ and $a=K+mu/3=ell+mu$. The stored energies per reference volume are
$
 W_o=mu norm(E)^2+ell/2 tr(E)^2,quad
 W_a=mu/2 (tr(F^T F)-3)+g(J),
$
$
 g(J)=-mu log J+ell/2 (J-1)^2 .
$
The norm is Frobenius. Splitting $E$ into its trace and deviator gives $W_o=K tr(E)^2/2+mu norm(dev E)^2$. The additive stretch invariant corresponds to Eq. (2.1) of @Motta2025. The volume-normalized $J^(-2/3) tr(F^T F)$ in Eq. (2.2) specifies a different energy. Only the conservative elastic part is used. A two-dimensional simple-shear study provides an earlier example of the sensitivity of wave modes to that choice. @Chen2017

For an arbitrary gradient increment $H$ at rest, $D J[H]=tr H$ and $D^2 J[H,H]=(tr H)^2-tr(H^2)$. Since $g(1)=0$, $g'(1)=-mu$ and $g''(1)=a$, both resting energies and stresses vanish. Their common second variation is
$
 mu(norm(H)^2+tr(H^2))+ell (tr H)^2
 =2mu norm(dev sym H)^2+K (tr H)^2 .
$ <rest>
This checks all symmetric, antisymmetric and mixed components. Half this Hessian is the quadratic energy for unit expansion parameter. The common stress and inertia complete the resting calibration.

#pagebreak()
= The full wave matrix from energy curvature <tensor>

Hold a static homogeneous placement $chi=F X$ fixed in the interior, and set $H=p ⊗ xi$ in the formulas below, where $p$ is a placement displacement vector and $xi$ a nonzero material wave covector. Here $p ⊗ xi$ denotes the outer product with entries $p_i xi_A$. Its quadratic stiffness $p^T Q_(R)(xi)p$ equals $D^2 W(F)[H,H]$. For the first variation at this general $F$, set $S=2mu E+ell tr(E) I$ and $C=cof F=J F^(-T)$. The two reference stresses are
$
 P_o=F S,quad P_a=mu F+g'(J) C .
$ <support>
Indeed $D E[H]=sym(F^T H)$ and $D J[H]=C:H$. Each $P$ is constant on the affine state. Bulk balance $rho_0 partial_t^2 chi=Div P$ holds. Clamping a body to the same affine boundary displacement gives reaction $P N$ on a face of reference normal $N$. Force control must apply the respective traction. A sample well inside these faces can be observed before any reflected signal arrives.

For the determinant, multilinearity of columns leaves at most one perturbed column. Two such columns are both multiples of $p$ and have zero determinant together. Thus
$
 det(F+s H)=J+s p⋅C xi=J(1+s p⋅F^(-T)xi).
$ <detlemma>
The rank-one path kills the $g' D^2 J$ term exactly. Along it $D^2 W_(a) [H,H]=mu |xi|^2 |p|^2+g''(J)(p⋅C xi)^2$. By polarization,
$
 Q_(R,a)(xi)=mu |xi|^2 I+g''(J) (C xi)(C xi)^T .
$ <add>

For the Green-strain law set $D=sym((F^T p)⊗ xi)$. The complete strain along the path is $E+s D+s^2 |p|^2 (xi ⊗ xi)/2$. Its curvature gives
$
 p^T Q_(R,o) p
 =2mu norm(D)^2+ell (tr D)^2+|p|^2 xi^T S xi .
$
The last term retains the prestress. Expanding $2 norm(sym(u ⊗ q))^2=|u|^2 |q|^2+(u⋅q)^2$ gives the entire symmetric matrix with $B=F F^T$,
$
 Q_(R,o)(xi)=(xi^T S xi) I+mu |xi|^2 B+a (F xi)(F xi)^T .
$ <old>
Recover an off-diagonal entry for either material by evaluating the curvature at $p=e_i+e_j$ and subtracting the two individual curvatures, then dividing by two. The calculator follows this operation directly on the energies.

At arbitrary admitted $F$, the old branches are the ordered real eigenvalues of @old divided by $rho_0$ for unit $xi$ (squared normal speeds). In a principal basis of $B$ put $b_i=B_(i i)$, $r=F xi$ and $d_i=xi^T S xi+mu |xi|^2 b_i$. Their exact characteristic polynomial in stiffness $q$ is
$
 product_i (q-d_i)-a sum_i r_i^2 product_(j!=i) (q-d_j).
$
Expanding the determinant of a diagonal matrix minus $a r r^T$ proves the polynomial even at coincident $d_i$. The polarization solves $(q-d_i)p_i=a r_(i) (r⋅p)$. The upper eigenvalue stays isolated near rest. Repeated lower eigenvalues define a subspace, so individual lower branches need no global label. The accepted old-law uniaxial control gives axial agreement and off-axis splitting for small nonzero strain. A generic deformed state need not retain its uniaxial symmetry.

#pagebreak()
= An open domain for waves and local evolution <domain>

Ranks of acoustic matrices alone do not prove an evolution result. A determinant term provides a common symmetrizer here. For each energy introduce
$
 tilde(W) = W+mu (J-1-tr(F-I)).
$
The affine term contributes no stress divergence, and $Div(cof D_X chi)=0$ by commutation of mixed derivatives in the determinant minors. Augmentation thus preserves the bulk equation on compatible fields and its rank-one acoustic tensors. Continue to use the physical stresses in @support at the boundary. At rest, by @rest, the augmented Hessian $C_*$ satisfies
$
 H:C_* H=mu norm(H)^2+a (tr H)^2 quad "for every" H .
$ <augmented>
It is positive on all nine matrix components, including the skew part.

Fix any finite $Z≥0$ to cover $0≤zeta≤Z$ in $g_zeta=g+zeta mu(J-1)^4$. Use the row-sum matrix norm in the nine Cartesian matrix units and $epsilon=min(mu,a)/4$. One testable neighborhood consists of $J>0$ with $norm(F-I)<1/10$, $g''(J)>0$ and
$
 max_(W in {W_o,W_a,W_(a,Z)}) norm(D_F^2 tilde(W)(F)-C_*)_infinity < epsilon .
$ <domainineq>
The maximum involves the full Hessians, before choosing a wave normal. These functions are continuous for $J>0$ and their differences vanish at $I$. This strict open set contains a ball about $I$ and hence simple shear and unequal stretches. Convexity of the norm extends the bound to the full mixture and to $0≤zeta≤Z$ because their Hessians interpolate their endpoints. Increasing $Z$ can shrink the common certified domain. The volume-only perturbation adds $12zeta mu(J-1)^2$ to $g''$. The positivity test has content when $ell<0$. For example $K=1/12$, $mu=1$, $J=2$ gives $g''=-1/3$ outside the example's admitted range.

A real symmetric matrix has Euclidean operator norm at most its absolute row-sum norm. Thus @domainineq bounds each normalized rank-one stiffness perturbation by $epsilon$ for every unit $p,xi$. The three ordered eigenvalues shift by at most $epsilon$ from $mu,mu,mu+a$. Each stiffness exceeds $mu-epsilon>0$ and the separation between the top and second exceeds $a-2epsilon>0$. Jacobian and density conversion preserve separation at any common current normal. The complete augmented Hessian stays positive by @augmented.

For $v=partial_t chi$ and $F$, use $partial_t F_(i A)=partial_A v_i$ and $rho_0 partial_t v_i=D^2 tilde(W)_(i A,j B) partial_A F_(j B)$. Multiply the first equations by the augmented Hessian. The time matrix has diagonal blocks $rho_0 I,D^2 tilde(W)$, and the cross blocks in each spatial matrix are transposes by major symmetry. The coefficients are smooth on the open set. Take compatible compactly supported perturbations about a constant state strictly inside it on $RR^3$, with $v,F-F_0$ in $H^s$, integer $s≥4$, small enough in supremum norm to keep a positive margin. The local symmetric-hyperbolic Cauchy theorem then gives a unique solution continuous in $H^s$ with one time derivative in $H^(s-1)$. @Kato1975 The curl of each row of $F$ remains its initial zero since its time derivative is a gradient. Integration of $v$ reconstructs $chi$. Sobolev embedding and short-time continuity keep $J>0$ and preserve the domain margin. On this state set the material normal speeds are bounded above by $c_* = sqrt((mu+a+epsilon)/rho_0)$. If the observation region is distance $L$ from a boundary, restrict to the existence time and $t<L/c_*$. Finite propagation then excludes boundary influence. This is a local compatible nonlinear Cauchy statement and a linearized wavefront calculation.

#pagebreak()
= Which disturbances actually share a cone? <modes>

For nonzero current covector $k$, use $xi=F^T k$. Reference and current volume densities give $Q_(E)(k)=J^(-1) Q_(R)(F^T k)$ and $rho_c=rho_0/J$. The hypotheses about lab normals are tested by the resulting full matrices,
$
 Q_(E,a)(k)=mu/J (k^T B k) I+J g''(J) k k^T ,
$
$
 J Q_(E,o)(k)=(k^T F S F^T k) I+mu (k^T B k)B+a(B k)(B k)^T .
$
With unit current normal $n$ and $P_T=I-n n^T$, one has $P_T^2=P_T$, $rank P_T=2$ and $Q_(E,a)(n)P_T=q_T P_T$, where $q_T=mu n^T B n/J$. The material symbols in @add have the transverse plane $(C xi)^perp$ and the longitudinal line parallel to $C xi$. Explicitly, setting $omega_R$ for the material frequency,
$
 det(Q_(R,a)-rho_0 omega_R^2 I)
 = (mu |xi|^2-rho_0 omega_R^2)^2
 (mu |xi|^2+g''|C xi|^2-rho_0 omega_R^2).
$ <factors>
The relative squared phase speeds in the lab are $c_T^2=mu n^T B n/rho_0$ and $c_L^2=c_T^2+J^2g''/rho_0$. Their resting gap is $a/rho_0$. The third branch therefore travels on a different cone even in the same displacement field. The constant coefficient of the unnormalized stretch invariant makes its curvature scalar on all polarizations. Only the single linear volume readout survives in the volume-energy curvature, which leaves the transverse plane invariant.

At one event take two orthonormal placement vectors $p_1,p_2$ perpendicular to $n$. The infinitesimal displacements $p_j f(xi⋅X-omega_R t)$ are compatible gradients of placement increments and have positive kinetic density when their velocities are nonzero. Two oriented displacement channels distinguish the amplitudes in this full plane. By @detlemma the volume channel reads $delta J=(p⋅C xi) f'$, zero for either shear and nonzero for a longitudinal pulse at a point with $f'!=0$. For compact initial data one can cut off outside a neighborhood of the pulse and observe before that cutoff influences the probe. Normal phase speeds govern wavefront normals. At rest of a strained placement the shear group velocity at a covector $k$ is $sqrt(mu/rho_0) B k / sqrt(k^T B k)$ and generally points away from the normal.

= Breaking and preserving the double shear factor <controls>

The mixture $W_eta=(1-eta)W_a+eta W_o$ has the same complete resting response for all $0≤eta≤1$. At $F=diag(lambda,1,1)$ and $xi=e_2$ both matrices are diagonal in the same Cartesian basis. In @old the only $e_1,e_3$ difference comes from $mu B$; the $S_(2 2)$ term acts equally and the $a$ term acts on $e_2$. In @add the two vectors have the identical eigenvalue $mu$. Their eigenvalues therefore interpolate on these fixed physical eigenvectors, with
$
 c_(e_1,eta)^2-c_(e_3,eta)^2=eta mu (lambda^2-1)/rho_0 .
$
For every positive admixture, arbitrarily small axial extensions and compressions in the admitted neighborhood split the shear pair with opposite signs. At $eta=1$ this gives the old perpendicular-direction result. At zero admixture equality holds on the entire domain.

At fixed $F$, replacing $g$ by $g_zeta$ leaves the transverse plane and its normal speed intact for every direction. The change in longitudinal squared speed is $12 zeta mu J^2(J-1)^2/rho_0$, nonzero at admitted $J!=1$ for $zeta>0$. Across a change in placement the shared lab speed can vary with $B$. Across a change of volume energy at fixed placement it keeps its value. The mixture establishes failure of protection outside this particular sufficient constitutive family, without giving a classification of elastic energies.

#pagebreak()
= Where the geometric restriction enters <geometry>

Put $c_0^2=mu/rho_0$. By the repeated factor in @factors the material shear characteristic is $-omega_R^2+c_0^2 |xi|^2=0$. Its covariant flat representative is $h=-c_0^2 (dif t)^2+(dif X)^T dif X$ in material coordinates. Allow now any smooth compatible local placement $chi(t,X)$ with positive $J$. At its image write $v=partial_t chi$. Then $dif X=F^(-1)(dif x-v dif t)$ and
$
 h=-c_0^2 (dif t)^2+(dif x-v dif t)^T B^(-1)(dif x-v dif t).
$ <labmetric>
In phase covectors $k⋅dif x-omega dif t=xi⋅dif X-omega_R dif t$ implies $xi=F^T k$ and $omega_R=omega-v⋅k$. The lab characteristic is
$
 -(omega-v⋅k)^2+c_0^2 k^T B k=0 .
$
A moving medium shifts lab frequencies. The time-space cross term in @labmetric carries this shift. The entire metric is the pullback of the flat material metric by the inverse spacetime placement. Naturality of the Riemann tensor gives zero intrinsic curvature throughout its coordinate patch, even when $F,v$ vary. Laboratory Euclidean rulers can still resolve direction-dependent wave speeds. This coordinate identity requires a genuine spatial gradient and a common material clock. A physical time-dependent background must also solve the source balance with its initial data and actual support. An arbitrary matrix field prescribed as $F$ need not meet either condition.

At a point use an $h$-orthonormal frame. A second Lorentzian metric with the same tangent null cone evaluates to zero on $(1,n)$ for every unit $n$. Comparing $n$ and $-n$ removes its time-space terms. A spatial quadratic form constant on the sphere is proportional to the Euclidean one, so the two metrics differ by a positive scalar for the chosen signature. The equivalent statement holds for characteristic cotangent cones by applying this reasoning to the inverse metrics. Write $g_"eff"=Omega^2 h$ with $Omega>0$. An independent positive physical four-volume density $nu$ would set $Omega=(nu/nu_h)^(1/4)$ in four dimensions. The supplied clock, rulers and mass density have already entered the construction and supply no independent physical four-volume calibration for its source.

The Weyl tensor with one index raised is invariant under smooth positive conformal rescaling in four dimensions. Since $h$ is flat, each such metric has vanishing Weyl tensor. Riemann curvature can be nonzero. For example set $x^0=c_0t$ and $Omega=exp(b X^1)$, $b!=0$. With the convention $R(Omega^2 h)=-6 Omega^(-3) □_h Omega$, the scalar curvature is $-6b^2 exp(-2b X^1)$. Consequently no metric in this cone-plus-scale class is locally isometric to a target with nonzero Weyl tensor at the matched event. This obstruction assumes constant material parameters, Euclidean material geometry and compatible placement, and concerns only the shared shear characteristic.

What source principle forces an isotropic action on the physical transverse plane, of the form $Q_(E)(n)=a_(0)(F,n) I+b_(0)(F) n n^T$, over its allowed states? An independent sector would need its own dynamical field, admissible states, preparations and readouts on the same events. Its propagation law must yield the same cone. Inserting that cone in a new field's kinetic energy leaves common coupling an input. A nonzero-Weyl target would further require source dynamics for geometry beyond this flat conformal class, for example an independently evolving material structure with a justified metric, compatibility law and admissible solutions. Multimode effective geometries motivate keeping these questions separate. @Barcelo2001

#pagebreak()
= What the exact checks establish <checks>

The accompanying Python program evaluates energy curvatures in rational arithmetic. Its arbitrary-increment expression expands $E(F+s H)$ to second order and computes the linear and quadratic coefficients of $det(F+s H)$ directly by column multilinearity. It differentiates $log J$ analytically before evaluating the rational derivatives at the input $J$. It never samples logarithmic energies to approximate their curvature. The complete acoustic matrix is then assembled by polarization. A separate five-point second-derivative identity checks the old energy, which is quartic along an affine line in $F$. That polynomial check does not apply to the logarithmic energy.

Set $K=2$, $mu=1$, $rho_0=3$, $Z=1$ in consistent units and $d=1/1000$. For the five states in the table, the largest absolute row-sum deviation in @domainineq is strictly less than $epsilon=1/4$. Thus the controls actually lie inside the analytic neighborhood. The table contains exact numbers.

#table(
  columns: (1fr, 1.4fr, 0.85fr),
  align: (left,left,right),
  inset: 5pt,
  stroke: (x: none, y: 0.35pt + luma(178)),
  table.header([State], [Deformation], [Row-sum bound]),
  [Rest], [$I$], [$0$],
  [Compression], [$diag(1-d,1,1)$], [$7597/600000$],
  [Extension], [$diag(1+d,1,1)$], [$7603/600000$],
  [Simple shear], [$I+d e_1 e_2^T$], [$1601/200000$],
  [Unequal stretches], [$diag(1+d,1-d,1)$], [$9007/1000000$]
)

The full resting augmented Hessian agrees in all 81 entries. At the oblique unit normal $(2,-2,1)/3$ the code checks the determinant path, density transformation, both full additive matrices, rank-two projector and longitudinal readout. With $eta=10^(-6)$ the squared-speed differences in compression and extension are respectively $-1999/(3 ⋅ 10^12)$ and $667/10^12$. With $zeta=1$ in extension the longitudinal squared speed increases by $1002001/(250000000000)$, while every transverse stiffness is preserved. A moving simple-shear example evaluates a rational null covector, and deliberately dropping convection produces a nonzero residual. The code also checks an explicit outside-domain loss of $g''>0$.

These are finite exact controls on the implementation. The arbitrary-state and all-direction results follow from the analytic identities and inequalities in §§2–6. The method supplies an independent mathematical assessment for local review. Formal kernel checking, physical experiments and source-to-GR reconstruction are separate obligations.

#bibliography("references.bib", style: "apa", title: [References])
