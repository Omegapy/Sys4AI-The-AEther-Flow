#set document(title: "Independent review of the shared elastic shear cone", date: none)
#set page(paper: "us-letter", margin: (x: 0.83in, top: 0.72in, bottom: 0.72in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11.2pt, lang: "en")
#set par(justify: false, leading: 0.56em)
#set heading(numbering: none)
#let tr = math.op("tr")
#let dev = math.op("dev")
#let sym = math.op("sym")
#let cof = math.op("cof")
#let Div = math.op("Div")
#let diag = math.op("diag")
#text(17pt, weight: "bold")[Independent review of the shared elastic shear cone]\
#text(10pt)[Geometric assessment of two specified editions · Round 1]
#v(3pt)

*Formal verdict on the energy candidate. Passed.* Its energy curvature, full acoustic matrices and open-domain argument establish the claimed local result. *Qualified primary article. Scientifically supported.* Its stress derivative leads to the same characteristic. The geometric conclusions of both editions agree with the derivation preserved before either edition was opened. The two calculations concern distinguishable preparations of a single placement field.

= Which conclusions depend on the constitutive law?

Both editions compare the same Euclidean reference and placement rulers, material time, density $rho_0$ and imposed gradient $F$. Write $J=det F>0$, $B=F F^top$, $C=cof F$ and $a=K+mu/3$. At rest the nominal stresses vanish. For every gradient increment $H$, both elastic Hessians give $2mu norm(dev sym H)^2+K(tr H)^2$ with the same kinetic coefficient. Away from rest the reaction on a reference face is the appropriate law's $P N$. Both papers use the original energy for boundary tractions when adding a determinant to symmetrize the bulk evolution.

For the additive law the determinant is affine along $F+s p ⊗xi$. The trace of $F^top F$ then supplies a scalar stiffness. The second derivative of the volume term adds one outer product. For the Green-strain law the stress $S=2mu E+(K-2mu/3)(tr E)I$ contributes the initial-stress term, giving
$ Q_R^"add" = mu |xi|^2 I+g''(J)(C xi)(C xi)^top , $
$ Q_R^"old" = (xi^top S xi)I+mu |xi|^2 B+a(F xi)(F xi)^top . $
Writing $q=mu|xi|^2$, the additive eigenvalues are $q,q,q+g''|C xi|^2$. The plane perpendicular to $C xi$ gives the repeated factor at *every* nonzero covector. The upper eigenvector has a nonzero first-order volume readout. Two orthogonal oriented displacement probes distinguish two shear preparations in that plane. The old secular equation describes the full deformed matrix even at coincident diagonal entries. Its uniaxial conclusions are bounded to the configurations proved.

For $F=diag(lambda,1,1)$ and $xi=e_2$, the shared fixed eigenvectors $e_1,e_3$ justify interpolating their squared speeds. The difference is $eta mu(lambda^2-1)/rho_0$, zero in the additive limit, the old result at $eta=1$, and opposite in compression and extension for every $eta>0$. At fixed $F$ the quartic volume correction changes only the longitudinal squared speed by $12zeta mu J^2(J-1)^2/rho_0$. The two shear readouts and speeds persist. These statements require the unnormalized stretch trace written in both sources. See energy §§1–5 and primary pp. 1–5.

#pagebreak()
= Can motion or a choice of volume change the curvature verdict?

Compare a single phase at the material event $(t,X)$ and its image $(t,x)$. For $x=chi(t,X)$ and $v=partial_t chi$, its covector obeys
$ -omega dif t+k dot dif x = -(omega-v dot k)dif t+(F^top k)dot dif X. $
Thus $xi=F^top k$ and $omega_R=omega-v dot k$. The current stiffness has the factor $1/J$, as does the mass density, so the ratio is invariant. The material speeds along a unit normal are $plus.minus c_0$ with $c_0=sqrt(mu/rho_0)$. In a current unit normal $n$ the signed shear phase speeds become $v dot n plus.minus c_0 sqrt(n^top B n)$. The two group velocities for covector $k$ are $v plus.minus c_0 B k/sqrt(k^top B k)$. In particular a static axial stretch $lambda$ has axial speed $lambda c_0$ and transverse speed $c_0$.

For a direct adverse check, take $F=I+e_1 e_2^top/1000$, $mu=1$, $rho_0=3$, $v=(1/5,-1/7,1/11)$ and current covector $k=(1,999/1000,1)$. Then $xi=(1,1,1)$, $omega_R=1$ and $omega=88411/77000$. The correct residual $-rho_0 omega_R^2+mu |xi|^2$ vanishes. Using $omega$ in its place gives $-5662514763/5929000000$. Using $F k$ for $xi$ gives $-1999/10^12$. Even with a direction-dependent lab speed, both charts assign the same phase to this event.

The material representative is $h=-c_0^2 dif t^2+dif X^top dif X$. Since $dif X=F^(-1)(dif x-v dif t)$, the inverse spacetime placement pulls it back to the laboratory metric printed by both editions. Naturality gives zero Riemann curvature, including for a spatially varying compatible $F$. Kinematics alone allows $x^1=X^1+gamma t X^2+sigma (X^2)^2$, $x^2=X^2$, $x^3=X^3$. Here $J=1$ and the additive stress has $P_(12)=mu(gamma t+2sigma X^2)$. Thus $Div P=2mu sigma e_1$ while $partial_t^2 chi=0$. A sufficiently small patch lies near rest. For $sigma!=0$ it requires a body force for realization. Both editions correctly require the source balance as well as compatibility.

A positive scale $Omega$ gives $g=Omega^2 h$ and multiplies its volume density by $Omega^4$. The reference density of $h$ is $c_0$ in $(t,X)$ and $c_0/J$ in $(t,x)$. An independently calibrated density $nu$ fixes $Omega=(nu/"vol"_h)^(1/4)$. Every representative still has zero Weyl tensor. With $T=c_0 t$, energy §6 takes $Omega=exp(b X^1)$, so $R=-6 b^2 exp(-2b X^1)$. Primary p. 6 takes $Omega=L/T$ on $T>0$, giving $R=12/L^2$. These follow from $R=-6Omega^(-3) □_h Omega$ with the stated sign convention. Each shows that Riemann curvature can survive the Weyl obstruction. The source-only derivation supplies a further check through its nonzero time–space Riemann component.

#pagebreak()
= Which claims survive the source and implementation checks?

The obstruction is intrinsic. For an explicit comparison spacetime take the Lorentzian product of a flat time–space plane and a round two-sphere of radius $L$. In an orthonormal frame adapted to the product, the plane component $R_(0101)$ and the plane Ricci components vanish, while the four-dimensional scalar curvature is $2/L^2$. Subtracting Ricci traces gives $C_(0101)=-1/(3L^2)$ for the sign convention on the previous page. No smooth rescaling in the shear-cone class can agree locally with this target. This curvature comparison makes no assertion that the target solves the adopted material dynamics.

*Existence and support.* Both sources add a null Lagrangian whose Hessian lifts the common resting quadratic form to $mu norm(H)^2+a(tr H)^2$ on all nine components. Energy §3 uses the maximum absolute row sum and primary p. 4 uses the Frobenius norm. Each bounds the operator norm of a symmetric matrix. Endpoint bounds extend by convexity to the whole mixture and every bounded interval of quartic coefficients. Strict inequalities give an open set around rest for any positive $K,mu,rho_0$. Min–max bounds then give positive acoustic stiffness and an isolated upper branch, uniformly over unit normals. The compatible, regular, small-data symmetric-hyperbolic Cauchy argument preserves the gradient constraint for short times. Finite propagation justifies the interior preparation before influence from the support. The finite matrix tests have a different role from these neighborhood and evolution arguments.

*Independent exact replay.* Both supplied calculators passed their own controls. I then tested five gradients, including a nonsymmetric combination of two shears and a stretch, two laboratory unit normals, and four constitutive choices. Energy polarization and nominal traction agreed in all 40 full matrices. Both pointwise domain tests held, and every density-scaled current matrix agreed with the material result. The covered panel had largest row-sum defect $7603/600000<1/4$ and largest squared Frobenius defect $1501364341/9000000000000<1/16$. The moving case on p. 2 also gave the same laboratory frequency when paired with the transformed future group velocity. The companion code and exact output preserve inputs and arithmetic.

*Target-specific disposition.* The energy paper's §7 table uses $mu=1$, $rho_0=3$. Its final computational paragraph also describes a separate rational moving example, whose program explicitly sets $c_0=1$. Adding that unit choice to the sentence would make the switch immediately visible. The example is internally correct and the independent moving test on p. 2 uses the table's calibration. This editorial point applies only to the energy edition. The primary's calibration, Doppler term, curvature example and stated physical limits are consistent. I found no technical objection requiring a primary-edition change.

The elastic experiment assumes a material clock, a Euclidean reference, constant moduli and density, compatibility, and the constitutive structure. A further model must force the scalar-plus-normal-projector action on each physical shear plane and derive common propagation for a separate field with its own data and readouts. To address a nonzero-Weyl target it must also furnish admissible dynamics that change the conformal class. Both editions state that distinction. Neither a shared polarization plane nor independent volume normalization supplies the missing source dynamics.
