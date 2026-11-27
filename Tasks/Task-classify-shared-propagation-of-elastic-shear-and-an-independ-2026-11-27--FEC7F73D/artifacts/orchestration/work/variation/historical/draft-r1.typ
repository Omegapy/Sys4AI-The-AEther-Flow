#set page(paper: "us-letter", margin: (x: 0.83in, y: 0.73in), numbering: "1")
#set text(font: "Libertinus Serif", size: 10.7pt)
#set par(justify: true, leading: 0.62em)
#set heading(numbering: "1.")
#show math.equation: set text(size: 10.3pt)

#align(center)[#text(size: 20pt, weight: "semibold")[When does an independent scalar share the elastic shear cone?]]
#align(center)[Second-variation research candidate · Æther-Flow · 27 November 2026]

*Abstract.* A compressible additive neo-Hookean solid has two shear polarizations with the same material wavefront cone. Adding a scalar creates a fourth physical mode and can mix its wavefront with the longitudinal displacement. On an open set of jointly realizable near-rest states with separated longitudinal propagation, the scalar-connected mode shares the shear cone in every direction and on both frequency sheets precisely when its two kinetic coefficients are constant over the tested volume interval and their ratio equals the squared material shear speed. A rest-matched, rotation- and shift-invariant perturbation splits the scalar cone on a small stretch and keeps the split on an explicit background with a scalar gradient. The common cone of the matched modes fixes a conformally flat propagation class in this model.

= Added dynamics and common events <model>

The bare Æther-Flow proposal supplies a smooth four-dimensional arena and leaves source evolution unresolved. The existing elastic control adds increasing material time $t$, Euclidean material coordinates $X$, a Euclidean placement $chi(t,X)$, and a constitutive law. We retain those inputs and add one independently dynamical scalar $phi(t,X)$. General relativity supplies a separate benchmark. We study wavefronts of the local classical equations at infinitesimal disturbance amplitude.

Let $F=D_X chi$, $J=det F>0$, $C="cof" F=J F^(-top)$, $v=partial_t chi$, $theta=partial_t phi$, and $Y=D_X phi$. A spatial material index is $A=1,2,3$ and a placement index is $i=1,2,3$. Both spatial coordinate systems use length units, $t$ uses time units, $F$ and $J$ are dimensionless, and the scalar has an arbitrary fixed unit $[phi]$. All energies below are densities per reference volume. The inertia $rho_0>0$ has mass per reference volume, and the moduli $K,mu>0$ have energy per reference volume. Define $c_0^2=mu/rho_0$ and
$ g(J)=-mu log J+frac(K-2mu/3,2)(J-1)^2, quad
  W(F)=frac(mu,2)("tr"(F^top F)-3)+g(J). $ <energy>
The action density is
$ cal(L)=frac(rho_0,2)|v|^2-W(F)+frac(a(J),2) theta^2
      -frac(b(J),2)|Y|^2-V(J,phi). $ <action>
Here $a,b$ are smooth and positive. Their units are $[W][t]^2/[phi]^2$ and $[W][X]^2/[phi]^2$. The potential $V$ is smooth and contains no field derivatives. Both controls below use $V=0$. For the general near-rest argument we choose a scalar value $phi_*$ with $V_phi(1,phi_*)=0$ and assume $kappa_*:=g''(1)+V_(J J)(1,phi_*)>0$. A uniform rest traction is allowed if $V_J(1,phi_*)$ is nonzero. An example with a genuine potential is $V=m^2(1+gamma_V(J-1)^2)(phi-phi_*)^2/2$ for $m^2>0$ and $gamma_V>=0$. This potential admits the constant scalar at nearby volumes and retains the positive rest gap.

= Balance, supports and compatible data <balance>

The determinant variation is $D J[H]=C:H$, with the colon denoting the Frobenius product. Varying placement and scalar independently with compact support gives
$ rho_0 partial_t v="Div"_X P, quad
  partial_t (a theta)="div"_X (bY)-V_phi, $
$ P=mu F+d C, quad d=g'+V_J-frac(a',2)theta^2+frac(b',2)|Y|^2. $ <balance-eqs>
Thus the scalar contributes both derivative stress and potential stress. The nominal surface traction on reference normal $N$ is $P N$ and the scalar flux is $bY dot N$. The laboratory Cauchy stress is $P F^top/J$.

With $V=0$, every constant-gradient placement $chi=F X+v t$ and scalar $phi=phi_0+theta t+Y dot X$ is an exact affine bulk solution. The stress, momentum and spatial scalar flux are constant. No body force or scalar source is required. On a finite specimen the affine boundary values or their stated tractions and fluxes can supply the background. A uniform stationary scalar with $Y=theta=0$ persists whenever $V_phi(J,phi_0)=0$ at the selected $J$. For a general smooth potential and spatially uniform initial scalar, prescribing its instantaneous value and velocity gives a local second-order homogeneous scalar equation, $a(J) phi_(t t)=-V_phi(J,phi)$, on a prescribed constant $F$. This family supplies zero-derivative events at nearby $J$ even when a static scalar branch is unavailable. The stress is then spatially constant and the boundary traction can depend on time.

The open-state argument extends beyond exact affine solutions. In a coordinate ball about $X_0$, prescribe $chi_0=X+(F_0-I)(X-X_0)$ and $phi_0=phi_*+delta_phi+Y_0 dot (X-X_0)$ near its center. Multiply the deviations from the rest fields by a smooth cutoff equal to one there. Prescribe independent small placement and scalar velocities by the same cutoff procedure. These compatible data realize arbitrary small changes of $F_0$, including shears and stretches, and of $Y_0$ and $theta_0$. In the next section the data lie in an open Cauchy domain. The wavefront comparison is in its interior and for times before boundary or cutoff signals reach the observation region.

= Local evolution with a positive energy matrix <evolution>

Introduce momenta $pi_chi=rho_0 v$ and $pi_phi=a theta$. Both Legendre maps are invertible since their inertial factors are strictly positive. Set $ell_*=-g'(1)-V_J(1,phi_*)$ and add the null Lagrangian $ell_*(J-1)$ to the Hamiltonian density. The Piola identity $"Div"_X "cof"(D_X chi)=0$ makes the added term invisible to the compatible bulk dynamics. Boundary support continues to use $P$ from @balance-eqs. The energy used for the reduction is
$ cal(H)=frac(|pi_chi|^2,2rho_0)+frac(pi_phi^2,2a(J))+W(F)+ell_*(J-1)
          +frac(b(J),2)|Y|^2+V(J,phi). $ <energy-matrix>

Write $z=(pi_chi,pi_phi,F,Y)$. At rest, the Hessian $S=cal(H)_(z z)$ at fixed $phi$ is block diagonal. Its two momentum blocks are $rho_0^(-1) I$ and $a(1)^(-1)$, and its scalar-gradient block is $b(1)I$. In the placement-gradient block its quadratic form on any matrix $H$ is $mu |H|^2+kappa_*("tr" H)^2$. The coefficient of $D^2 J$ vanishes at rest by the choice of $ell_*$. All four blocks are positive. Continuity gives a connected near-rest ball where $S$ is uniformly positive definite, $J>0$, and $a,b>0$. Positivity uses all gradient increments, including those outside the rank-one characteristic test.

For each $A$ let $K^A$ exchange the four momentum slots with the four field-gradient slots for $partial_A$ and annihilate the other gradient slots. These constant matrices are symmetric. The Hamilton equations give $partial_t z=sum_A K^A partial_A cal(H)_z+R$, where $R$ has the scalar force $-V_phi$ in the scalar momentum slot and zero elsewhere. In that equation use $Y_A$ for $partial_A phi$ when differentiating coefficients. The replacement only changes the extended equation outside the gradient constraint. The principal matrices after left multiplication by $S$ are $S$ in time and $S K^A S$ in space. The additional equation $partial_t phi=cal(H)_(pi_phi)$ has no spatial derivative and can use a unit time block. Reconstruct $chi$ by integrating $partial_t chi=cal(H)_(pi_chi)$. The gradients stay compatible because $partial_t F=D_X cal(H)_(pi_chi)$ and $partial_t Y=D_X cal(H)_(pi_phi)$. The momentum derivatives themselves are independent of $phi$ at fixed $z$, so these two identities hold in the extended system too. Integrating them preserves the initial gradient identities.

For small $H^s$ data of the state relative to rest, with integer $s>=4$, use the localized data of @balance as periodic perturbations in a large material chart. The usual symmetric hyperbolic local theorem for a smooth, uniformly positive time matrix and smooth symmetric spatial matrices applies on this chart @taylor1991[Prop. 5.2.A]. It gives a unique solution continuous in $H^s$ and continuously differentiable in $H^(s-1)$ for a time interval about the initial slice, with continuous dependence. The coefficient domain can be restricted to a smaller ball initially and the interval shortened by continuity so the solution stays inside the positive ball. Uniform bounded characteristic speeds and the associated symmetric energy flux estimate exclude influence from the distant chart boundary on the comparison patch for sufficiently short time. This permits local wave experiments even though general loaded-body boundary value evolution is outside this study. The theorem controls the local Cauchy problem. Potential-driven long-time or low-frequency behavior needs separate hypotheses. The two zero-potential affine controls also have a positive frozen quadratic gradient-and-momentum energy on their comparison states.

= The rank-one second variation <symbol>

Freeze coefficients at a shared event. Take a phase $exp(i(X dot xi-omega t))$ with $xi!=0$, placement polarization $u$ and scalar amplitude $q$. Let $r=|xi|$, $w=C xi$, and $\zeta=u dot w$. The derivative variations, after removing the common factor $i$, are
$ delta F=u times.circle xi, quad delta v=-omega u, quad
  delta theta=-omega q, quad delta Y=xi q. $
Here $times.circle$ denotes the outer product. In the determinant of $F+lambda u times.circle xi$ any term of degree at least two in $lambda$ has two parallel placement columns. Thus $J(F+lambda u times.circle xi)=J+lambda zeta$ exactly. In the principal calculation $phi$ is held fixed when differentiating the derivative terms. Its independent field variation enters through at most one derivative in the mixed potential term $-2V_(J phi)zeta q$ and through no derivative in $-V_(phi phi)q^2$. The principal elastic coefficient nevertheless contains $V_(J J)$.

Set
$ kappa=g''+V_(J J)-frac(a'',2)theta^2+frac(b'',2)|Y|^2, quad
  m=omega a' theta + b' (Y dot xi). $
The negative Hessian of the action along the rank-one derivative variations is the real quadratic form of the principal pencil
$ P_(omega,xi)=mat(D I+kappa w w^top, m w; m w^top, B), quad
   D=mu r^2-rho_0 omega^2, quad B=b r^2-a omega^2. $ <pencil>
The time cross term comes from $a' theta delta J delta theta$ and the spatial cross term from $-b'(Y dot delta Y)delta J$. The signs in @pencil use the selected phase. One cannot remove these couplings by looking only at the diagonal speeds.

Since $F$ is invertible, $w!=0$. Use the Euclidean placement plane $w^perp$ and axis $e=w/|w|$. The transverse plane has two independent polarizations with factor $D$. The remaining pencil in $(u dot e,q)$ is
$ Q=mat(D+kappa |w|^2, m|w|; m|w|, B), quad
  det P_(omega,xi)=D^2[(D+kappa|w|^2)B-m^2 |w|^2]. $ <factor>
In particular both shear sheets are $omega=plus.minus c_0 r$. At an uncoupled zero-derivative state, the other speeds squared are $b/a$ and $c_0^2+kappa |w|^2/(rho_0 r^2)$. Near a matched rest state with $kappa_*>0$, the two positive and two negative roots of $det Q$ are simple at rest. The implicit-function theorem for real roots and compactness of the direction sphere give simultaneous scalar-connected and longitudinal-connected labels on a smaller state ball. The two transverse eigenvectors remain independent there, including at coincidence with the scalar-connected root. If the scalar and longitudinal roots touch outside this domain, labels or multiplicities need an additional analysis. With both derivative couplings active the individual sheets at fixed $xi$ need not be negatives of one another. The common condition is evaluated on each sheet explicitly.

= Sharing the third polarization <classification>

At either shear root the longitudinal entry in @factor is $kappa |w|^2$. Work on the near-rest ball where $kappa>0$. The remaining scalar condition, after eliminating the longitudinal amplitude, is
$ (b-c_0^2 a)r^2=frac((omega a' theta+b'Y dot xi)^2,kappa). $ <on-cone>
When this holds, the kernel contains an additional vector with $q!=0$ and $u dot e=-m q/(kappa |w|)$. This verifies an independent third polarization in addition to the double transverse factor.

At a zero-derivative event @on-cone requires $b=c_0^2 a$. The compatible data in @balance provide such an event at every $J$ in an interval about 1 by small diagonal stretches. At each of those volumes the same open ball also allows independent small variations of $theta$ and $Y$. For the ratio already fixed at that $J$, @on-cone then gives $m=0$ for every variation. Vary $theta$ with $Y=0$ to obtain $a'(J)=0$. Vary $Y$ along a nonzero $xi$ with $theta=0$ to obtain $b'(J)=0$. The inertia and moduli are fixed, so constancy of $a,b$ with $b=c_0^2 a$ on the tested volume interval is necessary. It is sufficient because it makes the off-diagonal identically zero, gives $B=a(c_0^2 r^2-omega^2)$, and leaves the fourth root separated by the positive longitudinal term. This statement concerns the realized interval and no extension of the law outside it.

At an isolated state with $kappa>0$, @on-cone has a more permissive interpretation. Set $xi=r n$ and vary the unit $n$. Then the square of $plus.minus c_0 a' theta+b'Y dot n$ can be direction independent only if $b'Y=0$. Matching in all directions at that state requires $kappa(b-c_0^2a)=c_0^2(a'theta)^2$ as well. For example, on the static scalar family the ratio alone suffices. With $V_phi(J,phi_*)=0$ throughout the realized interval, the background family $phi=phi_*$ is preserved under pure elastic preparations, but scalar preparations explore independent derivative data. The restricted equality makes no claim on their neighborhood.

= Independent preparations on the comparison patch <readout>

The independently specified compatible position and velocity data in @balance allow a scalar preparation with independently varied $phi_0$ and $partial_t phi_0$ and an elastic preparation with independently varied $chi_0$ and $partial_t chi_0$. The local scalar observable is its amplitude $delta phi$. Track displacement with material markers at the same events. Project the marked displacement onto two independent axes in $w^perp$ and onto $e$ for the elastic readouts. Dilatation $delta J$ supplies an equivalent longitudinal-gradient readout for these oscillatory polarizations. These are model observables.

A localized high-frequency displacement or scalar packet uses the desired polarization as its leading amplitude and the matching initial time phase. Construct the packets from perturbations of the fields and their velocities so their gradients are exact. In an affine background the symbol is constant. At a mixed root with $m!=0$ both scalar and longitudinal amplitudes are present in the null vector of $Q$. A selective pulse can prepare this vector using both input channels. A pure scalar input excites the mixed sector in general, so the two mixed fronts are distinguished by their arrival directions or speeds and by the joint pair of readouts. For the matched law one can excite the scalar alone on the shear cone while a longitudinal elastic pulse arrives on its separate cone. These are leading wavefront statements. Lower-order couplings from a general potential can affect propagation of finite-frequency amplitudes.

= Matched and splitting controls <controls>

Fix $a=A>0$, $b=A c_0^2$ and $V=0$ as the matched control. On the affine backgrounds $kappa=g''$ and $m=0$. The stable near-rest states have the two transverse and one independent scalar polarizations on the shear cone, plus the distinct pure longitudinal mode. The support and compatible preparations of @balance and @readout apply for nonzero $theta$ and $Y$ as well.

Keep the same $a,V$ and set $b=A c_0^2[1+epsilon(J-1)]$ with small nonzero $epsilon$. At rest and a constant scalar the quadratic action is unchanged. On a nearby affine stretch with constant scalar, the exact material splitting is
$ c_phi^2-c_0^2=epsilon c_0^2(J-1). $
For a concrete mixed example choose units in which $rho_0=mu=A=1$, set $K=2/3$, $epsilon=1/10$, $s=101/100$, and use $F="diag"(s,1,1)$, $theta=0$, $Y=gamma e_1$, $gamma=1/20$. Both controls admit this affine solution with their own nominal traction and scalar flux. For the splitting law its stress is $P=F+(-1/s+epsilon gamma^2/2) C$ and the boundary flux is $[1+epsilon(s-1)] gamma e_1 dot N$. The gradients are compatible and $J=s>0$.

Take $xi=e_1$ and set $x=omega^2$. Then $w=e_1$ and $Q=mat(L-x,delta; delta,S_phi-x)$ where $L=1+s^(-2)$, $S_phi=1+epsilon(s-1)$ and $delta=epsilon gamma=1/200$. Both eigenvalues
$ x_±=frac(L+S_phi plus.minus sqrt((L-S_phi)^2+4 delta^2),2) $
exceed the shear value $1$, since $(L-1)(S_phi-1)>delta^2$ and both diagonal shifts are positive. The lower eigenvalue tends to $S_phi$ and the upper one tends to $L$ as $gamma$ tends to zero. With $tan(2alpha)=2delta/(L-S_phi)$ and $0<alpha<pi/4$, the lower and upper readout vectors can be taken proportional to $(-sin alpha,cos alpha)$ and $(cos alpha,sin alpha)$. Both genuinely mix the scalar and longitudinal outputs.

For this example Cauchy stability can also be verified at the stated amplitudes. Write $d_+=1-1/s+epsilon gamma^2/2$. By the column expansion of the determinant, $|D^2 J[H,H]|<=2s |H|^2$, and $|C|<2$. The elastic Hessian of the shifted energy is bounded below by $(1-2s d_+)|H|^2$, since $g''=s^(-2)>0$. The mixed gradient term is bounded in magnitude by $2epsilon |C| gamma |H| |k|$, where $k=delta Y$. The scalar-gradient diagonal is $S_phi |k|^2$. Combining these gives a lower bound greater than $0.96(|H|^2+|k|^2)$, and the momenta have unit coefficients. Thus the mixed affine state and a neighboring patch of perturbations obey the same positive-energy Cauchy argument. The bound also holds on the straight path in $(s,gamma)$ from rest to this example, using the endpoint upper bounds on $d_+$, $s$ and the mixed term. The force, spectral and energy calculations apply under the same support and readout assumptions.

Both laws respect ordinary proper rotations of spatial frames. The elastic invariants and $J$, $|Y|^2$ and $theta^2$ are invariant. With $V=0$ they also respect $phi↦phi+"constant"$. Those symmetries permit independent smooth volume dependences for $a$ and $b$, including the perturbation above. The trace-plus-volume elastic law enforces the two transverse characteristics within its specified class. The constant kinetic coefficients and their ratio are prescribed tunings for a third common polarization. The state and law comparison gives a counterexample to protection by the listed symmetries. A principle that independently enforces both tunings remains open.

= Propagation geometry and scope <geometry>

The two elastic shear modes share the material null cone of
$ h_T=-c_0^2 dif t^2+dif X^top dif X. $
The scalar joins them on the matched state and law domain. The longitudinal branch remains a separate wavefront, with mixed polarization on the splitting background. The local map $(t,X)↦(t,chi(t,X))$ is a diffeomorphism where $J>0$ and carries the same metric in laboratory coordinates. The material coefficients of $h_T$ are constant, so this representative has vanishing Riemann curvature. Every smooth positive conformal multiple has vanishing Weyl curvature in four dimensions. A GR benchmark on a patch with nonzero Weyl curvature cannot belong to this conformal class. The cone fixes no metric scale. Physical four-volume or calibrated proper-time data would be needed to select a scale. The adopted material clock and Euclidean rulers are premises. Other modes, equivalence-principle conditions and Einstein dynamics each require additional evidence @barcelo2002 @visser2001.

The companion #raw("verify.py") replays rational examples by expanding the input action as a second-order Taylor polynomial and comparing the resulting principal pencil to @pencil. It also tests the exact rest and deformation controls, the mixed roots and the energy bound. The computations cover the selected states in that checker. The determinant argument, local solution construction and all-direction necessity proof establish the broader result stated here. This native draft was prepared as an independent AI-assisted research candidate for exact-version project review.

#bibliography("references.bib", style: "apa", title: [References]) <references>
