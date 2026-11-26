#set document(title: "Intrinsic geometry of a double elastic characteristic", date: none)
#set page(paper: "us-letter", margin: (x: 0.80in, top: 0.65in, bottom: 0.65in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11.6pt, lang: "en")
#set par(justify: false, leading: 0.58em)
#set heading(numbering: none)
#set math.equation(numbering: "(1)")
#let tr = math.op("tr")
#let dev = math.op("dev")
#let sym = math.op("sym")
#let skw = math.op("skew")
#let cof = math.op("cof")
#let Div = math.op("Div")
#let Riem = math.op("Riem")
#align(left)[
  #text(16pt, weight: "bold")[Intrinsic geometry of a double elastic characteristic]\
  #text(10pt)[Independent first assessment · Geometric audit · Shared shear cone study]
]

= Which part of the elastic symbol supplies the cone?

The two transverse preparations of the additive material have the same characteristic covectors. The cone admits a flat representative because its shear stiffness and inertia are constant in Euclidean material coordinates. Varying the placement changes the components measured with laboratory rulers. Independent normalization can introduce Ricci curvature while leaving the conformal class fixed. These conclusions use added material structure on the supplied four-dimensional arena. General relativity supplies the comparison target.

Let $x=chi(t,X)$ be the placement, $F=D_X chi$, $J=det F>0$ and $rho_0$ the constant reference mass density. The reference and placement spaces have length-valued coordinates and carry supplied Euclidean metrics and $t$ is the common material time. Put $b=K-2mu/3$ and $a=K+mu/3>0$, with $mu,K>0$. The moduli have pressure units. Per reference volume, the two laws and kinetic energy are
$ W_"add" = mu (tr(F^"T" F)-3)/2 + g(J), quad
   W_"old" = mu norm(E)^2 + b (tr E)^2/2, quad T = rho_0/2 abs(partial_t chi)^2, $
where $E=(F^"T" F-I)/2$, $g(J)=-mu ln J + b(J-1)^2/2$. The trace term in the additive law uses $F^"T"F$ directly. A volume-normalized trace $J^(-2/3) tr(F^"T"F)$ would also differentiate along a disturbance and would define another law.

A compatible wave perturbation has gradient $H=p ⊗ xi$, with polarization $p$ and nonzero material covector $xi$. Multilinearity of the determinant permits only one perturbed column in a nonzero term for rank-one $H$. Thus $det(F+s H)=J(1+s p dot u)$, $u=F^(-"T")xi$. Its second derivative vanishes. Differentiation of the two energy terms gives
$ p dot Q_(R) (xi)p = mu |xi|^2 |p|^2 + J^2 g''(J) (p dot u)^2. $ <material>
Polarization in $p$ determines every entry. For $g''(J)>0$, the plane $u^perp$ carries the repeated eigenvalue $mu|xi|^2$ and the line through $u$ gains $J^2g''|u|^2$. The characteristic determinant of $Q_R-rho_0 Omega^2 I$ is
$ (mu |xi|^2-rho_0 Omega^2)^2
  (mu |xi|^2+J^2g''|u|^2-rho_0 Omega^2). $
At rest $g''(1)=a$. The squared longitudinal speed exceeds the shear speed squared by $a/rho_0$. The third branch therefore already restricts a common-cone claim for the entire field at rest.

Compatible displacements $p psi(xi dot X-Omega t)$ can be prepared with a smooth scalar profile $psi$. At a single event two independent $p$ in $u^perp$ yield distinct displacement components and zero first volume change $delta J=J p dot u$. Both have positive kinetic inertia $rho_0$. The longitudinal eigenvector gives a nonzero volume signal. For covector $k=F^(-"T")xi$ in the placement, $Q_(E) (k)=frac(Q_(R) (F^"T" k),J)$ and $rho_"cur"=rho_0/J$. At unit $n=frac(k,abs(k))$ the entire transverse projector $P_T=I-n n^"T"$ obeys $Q_(E) (n)P_T=mu(n^"T"B n)P_T/J$, with $B=F F^"T"$. The two preparations probe the same displacement field and their orientations can be resolved within its two-dimensional shear plane. In the comoving laboratory the squared normal speeds are $c_T^2=mu(n^"T"B n)/rho_0$ and $c_L^2=c_T^2+J^2 g''(J)/rho_0$.

#pagebreak()
= What survives a change of material?

For general $H$, the additive first Piola stress is $P_"add"=mu F+ g'(J) cof F$, and $P_"old"=F S$, $S=2mu E+b(tr E)I$. Both vanish at $I$ since $g'(1)=-mu$. At rest $D^2 J[H,H]=(tr H)^2-tr(H^2)$. With $g''(1)=mu+b$ the additive Hessian becomes
$ mu (norm(H)^2+tr(H^2))+b(tr H)^2
  =2mu norm(sym H)^2+b(tr H)^2, $
also the full resting Hessian of $W_"old"$. Both have the same inertia and energy zero. At fixed homogeneous $F$, each stress is constant. On a resting affine patch $rho_0 partial_t^2 chi=Div P=0$. The prescribed face traction is $P N$ per reference area for its own law. Measure a compact interior disturbance before any boundary influence arrives.

Twice differentiating the Green strain along $p ⊗ xi$ yields a linear strain $sym((F^"T"p) ⊗ xi)$ and second strain $|p|^2 xi xi^"T"$. The latter retains the initial stress. The material matrix is
$ Q_("old") (xi)=(xi^"T"S xi)I+mu|xi|^2 B+a(F xi)(F xi)^"T". $ <old>
The general branches are the ordered eigenvalues of this real symmetric matrix divided by $rho_0$ for a unit material normal. On the neighborhood described below its largest eigenvalue stays simple and connected to compression. The lower two can split. An ordered eigenvector basis inside an exactly repeated eigenspace is a preparation choice.

For $F="diag"(lambda,1,1)$, $xi=e_2$, both matrices are diagonal. On $e_1,e_3$ the additive eigenvalues are equal. Their old-law eigenvalues have a common $S_(22)$ term and differ by $mu(lambda^2-1)$. Taking the Hessian of $W_eta=(1-eta)W_"add"+eta W_"old"$, $0<=eta<=1$, therefore gives
$ c_(1,eta)^2-c_(3,eta)^2 = eta mu(lambda^2-1)/rho_0. $
Interpolation of eigenvalues here uses this common eigenbasis. It has no general analogue for matrices with different eigenvectors. The difference reverses under compression, vanishes at $eta=0$ and agrees with the old control at $eta=1$. Every positive admixture splits these two speeds at a nonunit admitted $lambda$. At oblique normals the old eigenmodes need not have pure transverse or longitudinal displacement.

A volume-only change $g_zeta=g+zeta mu(J-1)^4$ retains all resting data. At fixed $F$ the two transverse speeds and the projector stay fixed for all directions. The compression speed squared gains $12 zeta mu J^2(J-1)^2/rho_0$ at a unit current normal. For $K=2mu/3$, $rho_0=mu=1$ in consistent units, $eta=1/100$, $lambda=1 plus.minus 1/1000$, the extension and compression differences are $2001/10^8$ and $-1999/10^8$. For $zeta=1$ and the extension the longitudinal increase is $3006003/250000000000$. The analytic stability test on the last page includes these points. The controls separate a change of state from a change in the law that couples strain to direction.

#pagebreak()
= The same moving wavefront in two charts

Write a lab phase covector as $-omega dif t+k dot dif x$ and a material phase covector as $-Omega dif t+xi dot dif X$. Differentiating $x=chi(t,X)$ gives $dif x=v dif t+F dif X$, $v=partial_t chi$. Substitution into the *same phase one-form* fixes $xi=F^"T"k$, $Omega=omega-v dot k$. With $c_0^2=mu/rho_0$, the two descriptions of the shear characteristic are
$ -Omega^2+c_0^2|xi|^2=0, quad
  -(omega-v dot k)^2+c_0^2 k^"T" B k=0. $ <phase>

In the material chart choose $h_R=-c_0^2 dif t^2+dif X^"T"dif X$, with signature $(-,+,+,+)$ and future increasing $t$. Its inverse on a phase covector is $-Omega^2/c_0^2+|xi|^2$. Under the inverse placement, $dif X=F^(-1)(dif x-v dif t)$, so that
$ h_E=-c_0^2 dif t^2 + (dif x-v dif t)^"T" B^(-1)(dif x-v dif t). $ <metric>
The two representatives describe one tensor in locally related coordinates. Here $B$ and $v$ at $(t,x)$ are evaluated at its inverse material event. The transformation has spacetime Jacobian $J>0$ and acts on all four coordinates. Hence $Riem(h_E)=(Phi^(-1))^* Riem(h_R)=0$ for $Phi(t,X)=(t,chi(t,X))$. This proves flatness even for spatially or temporally varying compatible $F$. Arbitrary independent matrices $B(t,x)$ and velocities $v(t,x)$ need not come from such a placement.

For a unit current normal $n$ the signed lab phase speeds are $v dot n plus.minus c_0 sqrt(n^"T"B n)$. The two signed group velocities at a nonzero $k$ are $v plus.minus c_0 B k/sqrt(k^"T"B k)$. Thus a laboratory observes direction-dependent normal speeds and, generally, a ray oblique to its normal. In a nonuniform smooth background these formulas describe the local principal characteristic. Transport, reflections and finite-amplitude packets require further dynamics.

In consistent units let $c_0=1$, $chi=(X_1+s X_2+V t,X_2,X_3)$ with $s=1/1000$, $V=2/5$. The moving background solves the unforced bulk balance with constant stress and velocity. For $xi=(3,4,0)$, $Omega=5$, the lab quantities are $k=(3,4-3s,0)$, $omega=31/5$, $k^"T"B k=25$. The shifted cone has exactly zero residual. Without the shift $omega^2-k^"T"B k=336/25$. Two volume-free displacements are $e_3$ and $(4-3s,-3,0)$. Setting $V=0$ gives the stationary distorted wavefront. A smooth variable placement always defines the coordinate identity @metric locally. To identify that tensor with the cone of an actual material state, the placement must also satisfy the nonlinear background equation, support conditions and the admissibility test. A varying coefficient written in lab coordinates must be traced back to the material geometry before one can infer intrinsic curvature.

#pagebreak()
= Independent scale and the Weyl obstruction

Take material coordinates $y^0=c_0 t$ and $y^i=X^i$. Here $h_R$ has components $m="diag"(-1,1,1,1)$. A second Lorentz form with the same null directions vanishes on $(1,n)$ for all unit $n$. Comparing $n$ with $-n$ sets all time-space components to zero. The spatial quadratic is constant on the unit sphere, so polarization makes its spatial block a scalar identity with the opposite time component. With the given signature this scalar is positive. Smooth forms give a smooth positive factor. The same argument applies on covectors and then to the inverse forms.

Thus $g_* = A^2 h_E$ with $A>0$. In lab coordinates the density of $h_E$ is $c_0/J$ relative to $dif t dif^3 x$. This follows by transforming the material four-volume with the spacetime Jacobian $J$. A positive, independently measured four-volume density $D$ would give
$ D=A^4 c_0/J, quad A=(D J/c_0)^(1/4). $
The density must be expressed in the same coordinates and units. A lab Euclidean cell times the supplied $t$ already chooses rulers and a clock. Such a convention requires a separate operational law before it qualifies as an independently calibrated $D$.

To see what the scalar can change, set $f=ln A$ in the material chart. Differentiating $g_*=e^(2f)m$ gives the Levi-Civita coefficients $Gamma^a_(b c)=delta^a_b f_c+delta^a_c f_b-m_(b c) f^a$ with $f_b=partial_b f$. Substitution in the Riemann tensor yields
$ R_(a b c d) = g_(a c) P_(b d)-g_(a d)P_(b c)-g_(b c) P_(a d)+g_(b d)P_(a c), $
$ P_(a b)=-partial_a partial_b f+f_a f_b-1/2 m_(a b) m^(c d) f_c f_d. $
Here $g=g_*$, and the convention is $R^a_(b c d)=partial_c Gamma^a_(d b)-partial_d Gamma^a_(c b)+Gamma^a_(c e)Gamma^e_(d b)-Gamma^a_(d e)Gamma^e_(c b)$. The displayed tensor consists entirely of metric traces. In four dimensions its trace-free Weyl part vanishes. Pullback preserves this statement.

For an explicit curved example let $tau=y^0$, $A=(1-H tau)^(-1)$, $H>0$ constant of inverse length, $1-H tau>0$. Then $A'=H A^2$, $A''=2H^2A^3$. The formula gives $R_(0 i 0 j)=-H^2 A^4 delta_(i j)$ and scalar curvature $12H^2$. The null directions still coincide with flat null directions. Consequently no target with nonzero Weyl tensor at an event is locally isometric to a representative in this reconstructed class there. The result restricts the chosen constitutive and geometric inputs. A conformally flat target still needs independently supported normalization, matter coupling and dynamics.

What underlying symmetry or dynamics would enforce the restriction $Q_(E) (n)=q(F,n)I+r(F)n n^"T"$ for the first field? Could it also yield the identical cone for a genuinely separate field with its own state, equation, preparation and readout? A source model that aims at nonzero Weyl curvature must also generate admissible conformal degrees of freedom beyond a compatible rewriting of one flat reference cone. Imposing a universal metric in the second kinetic term would assume the common coupling that this experiment is meant to test.

#pagebreak()
= Appendix. Admissibility of the controls

Rank-one positivity suffices for the frozen plane-wave calculation. For a local nonlinear experiment one can give a stronger sufficient condition. Add the null Lagrangian $mu J$ to each potential for its *bulk* dynamics. For compatible $F$ its stress has vanishing material divergence by the Piola identity. Keep the tractions of the original physical law on the supporting faces. At $I$ the common augmented Hessian $A_0$ has quadratic form
$ mu norm(dev sym H)^2 + (K+2mu/3)(tr H)^2 + mu norm(skw H)^2. $
It is at least $mu norm(H)^2$. Let $m_0=min(mu,a)$ and take the open set of $F$ with $J>0$, $g''(J)>0$ and with the operator distance of each selected augmented Hessian from $A_0$ less than $m_0/4$. This is a parameter-dependent, directly evaluable strict inequality on full three-dimensional gradients. For each fixed $zeta$ all the laws are smooth on $J>0$ and satisfy it at $I$. It contains a ball about $I$. Convex mixtures of the two initial Hessians retain the bound. On a unit material normal the determinant term vanishes for rank-one curvature. The acoustic perturbation is bounded by the full Hessian perturbation. The min-max principle gives shear-connected stiffnesses at least $mu-m_0/4$ and a high-to-low gap at least $a-m_0/2$.

The numerical examples use $mu=rho_0=1$, $K=2/3$, $zeta=1$. For operator strain $d=norm(F-I)_"op"<=1/1000$, set $L=(1+d)^3-1$. For each unit Frobenius increment $H$, the change of the determinant Hessian from rest is at most $2d$ by column multilinearity. For the old elastic energy, $norm(2E)_"op"<=2d+d^2$ and $norm(sym(F^"T"H)-sym H)<=d$. The old augmented Hessian change is at most $3(2d+d^2)+2d$. For the additive law the Hessian of $-ln J$ is $tr((F^(-1)H)^2)$, so its augmented Hessian change is at most $d(2-d)/(1-d)^2+2d$. The quartic volume supplement contributes at most $36L^2(1+d)^4+8L^3(1+d)$, using $|D J[H]|<=sqrt(3)(1+d)^2$ and $|D^2 J[H,H]|<=2(1+d)$. Each resulting bound is below $9/1000$, hence below $m_0/4=1/4$. The same ball contains simple shears, the stated axial examples and unequal stretches. Beyond such a region the longitudinal gap can close if $g''$ vanishes.

The bulk equations for $(v,F)$ have $partial_t F=D_X v$, $rho_0 partial_t v_i=tilde(A)_(i A j B) partial_A F_(j B)$, where $tilde(A)$ is the augmented Hessian. Multiplying the first equation by $tilde(A)$ gives symmetric flux blocks by Hessian symmetry and a uniformly positive time block $"diag"(rho_0 I,tilde(A))$ on a small closed neighborhood within the open set. For smooth compatible small initial perturbations with compact support in the interior, the symmetric-hyperbolic initial-value theorem supplies a unique short-time solution @Geroch1996. The identity $partial_t F=D_X v$ preserves compatibility, and continuity keeps $J>0$. The experiment uses the interior domain of dependence before returning boundary signals. This Cauchy argument establishes local existence of such disturbances without solving a global traction-boundary problem.

#bibliography("references.bib", style: "apa", title: none)
