#set document(title: "When an independent scalar shares the elastic shear cone")
#set page(paper: "us-letter", margin: (x: 0.83in, y: 0.72in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(justify: true, leading: 0.57em)
#set heading(numbering: "1.")
#set math.equation(numbering: "(1)")
#show math.equation: set text(size: 10.7pt)
#let tr = math.op("tr")
#let cof = math.op("cof")
#let Div = math.op("Div")
#let diag = math.op("diag")
#let Det = math.op("det")

#align(center)[
  #text(size: 19pt, weight: "semibold")[When an independent scalar shares the elastic shear cone]
  #v(0.2em)
  #text(size: 10pt)[Æther-Flow research synthesis · Round 1]
]

The additive neo-Hookean solid has two transverse polarizations on one
material wavefront cone. Add one independent scalar whose kinetic
coefficients depend on the local volume ratio. On an open neighborhood
of compatible, locally stable states with a separated longitudinal
branch, the scalar shares the shear cone in every direction and on both
frequency sheets exactly when its two kinetic coefficients are constant
on the tested volume interval and their ratio is the squared material
shear speed. A rest-matched, rotation- and shift-invariant law splits
the scalar cone on a stable stretch. The split persists in a supported
example with a nonzero scalar gradient and mixed scalar and longitudinal
signals. The common shear cone determines a conformally flat propagation
class and leaves physical scale open.

= Material fields and the added law <model>

The Æther-Flow proposal supplies a smooth four-dimensional arena and
leaves source evolution unspecified. The elastic predecessor supplies
increasing material time $t$, Euclidean reference coordinates $X$ and
Euclidean placement $x=chi(t,X)$. The material clock, reference rulers,
elastic law and scalar law are premises of this open construction.
General relativity supplies a separate comparison benchmark. All
propagation statements concern local classical infinitesimal wavefronts
evaluated at the same material events.

Let $F=D_X chi$, $J=Det F>0$, $C=cof F=J F^(-top)$, $v=partial_t chi$,
$theta=partial_t phi$, and $G=D_X phi$ for the independent scalar $phi$.
The placement index and the material spatial index each run from 1 to 3.
The colon between matrices denotes Frobenius contraction. Reference and
placement coordinates are lengths, $t$ is a time, and $F,J$ are
dimensionless. Reference density $rho_0>0$ has units of mass per volume.
The fixed $K,mu>0$ and $W,V$ have units of energy per reference volume.
With an arbitrary fixed scalar unit, $a$ has units $[W] T^2/[phi]^2$
and $b$ has units $[W] L^2/[phi]^2$. Define $c_0^2=mu/rho_0$.
$
  W(F)=frac(mu,2)(tr(F^top F)-3)+g(J), quad
  g(J)=-mu ln J+frac(K-2mu/3,2)(J-1)^2 .
$ <stored-energy>
$
  cal(L)=frac(rho_0,2)|v|^2-W(F)+frac(a(J),2)theta^2
   -frac(b(J),2)|G|^2-V(J,phi) .
$ <action>
The coefficient functions $a,b$ are smooth and positive. The potential
$V$ is smooth and derivative-free. At the resting value $phi_*$ impose
$V_phi(1,phi_*)=0$ and the separated-sector condition
$
  alpha_* = g''(1)+V_(J J)(1,phi_*) = K+mu/3+V_(J J)(1,phi_*)>0 .
$ <rest-gap>
A uniform traction can hold this reference rest. Traction-free rest has
the additional condition $V_J(1,phi_*)=0$. Both comparison controls
use $V=0$.

= Original balance and realizable states <backgrounds>

The variation is $D J[H]=C : H$. Compactly supported placement and scalar
variations give the two material balances. Primes denote $J$ derivatives.
$
  rho_0 partial_t v=Div_X P, quad
  partial_t(a theta)=Div_X(bG)-V_phi, \
  P=mu F+q C, quad q=g'+V_J-frac(a',2)theta^2+frac(b',2)|G|^2 .
$ <balance>
The stress is nominal. With reference unit normal $N$, the holding
traction and outward scalar flux on the right-hand side are $P N$ and
$bG dot N$. The Cauchy stress is $P F^top/J$. In particular both scalar
derivative terms and the potential contribute to backreaction.

For $V=0$, the fields $chi=F_0 X+v_0 t$ and
$phi=phi_0+theta_0 t+G_0 dot X$ solve the bulk equations exactly. All
fluxes are spatially constant, the scalar momentum is time-independent,
and the placement acceleration vanishes. Affine boundary data or the
corresponding loads hold this background on a finite comparison patch.
With a general $V$, fix the placement gradient and take $phi$ spatially
uniform, with $a(J) partial_t^2 phi=-V_phi(J,phi)$. The nominal stress
is spatially uniform and can supply a time-dependent boundary trace.
A scalar initialized with zero velocity supplies an event with
$theta=G=0$ at that $J$. A stationary uniform scalar requires a zero
of the scalar force at the same $J$.

To realize independently variable jets, choose a smooth cutoff equal
to one near $X_0$. Multiply the displacement increment
$(F_0-I)(X-X_0)$ and scalar increment
$phi_0-phi_*+G_0 dot (X-X_0)$ by that cutoff. Prescribe the placement and
scalar velocities independently with the same cutoff. The resulting
gradients are exact. At $X_0$ this realizes every sufficiently small
choice of $F_0-I$, $v_0$, $phi_0-phi_*$, $theta_0$ and $G_0$,
including shears and diagonal stretches. The subsequent accelerations
and backreaction come from @balance.

= Compatibility and short-time evolution <evolution>

A positive acoustic symbol alone would test only rank-one increments.
To control the Cauchy problem use the positive energy matrix on all
gradient and velocity increments. Put
$lambda=mu-V_J(1,phi_*)$ and $tilde(cal(L))=cal(L)-lambda(J-1)$.
The cofactor identity $Div_X cof(D_X chi)=0$ follows by
antisymmetric contraction of compatible spatial second derivatives.
Thus the null term changes a variational boundary contribution and
leaves the compatible bulk equations unchanged. Physical support uses
the original $P$ in @balance.

Write $y=(chi-X,phi-phi_*)$, $U=partial_t y$ and $Z_j=partial_j y$.
At fixed $y$ let $M=tilde(cal(L))_(U U)=diag(rho_0 I_3,a)$
and $S_(j k)=-tilde(cal(L))_(Z_j Z_k)$.
The null term cancels the coefficient of $D^2J$ at rest. On an arbitrary
placement increment $H$ and scalar gradient increment $Z$, the resting
spatial Hessian is
$
  mu |H|^2+alpha_* (tr H)^2+b(1)|Z|^2 .
$ <rest-energy>
Both the spatial and velocity forms are positive at rest. Smoothness
gives uniform positive margins on a smaller state domain, in fixed
units, with $J,a,b>0$ and
$
  alpha=g''+V_(J J)-frac(a'',2)theta^2+frac(b'',2)|G|^2>0 .
$ <alpha>

The Euler equation for $y$, with $partial_t Z_j=partial_j U$, has
principal part
$
  M partial_t U
  +sum_j (tilde(cal(L))_(U Z_j)+tilde(cal(L))_(Z_j U)) partial_j U
  -sum_(j,k) S_(j k) partial_j Z_k .
$ <first-order>
The source is smooth in $(y,U,Z_j)$ after replacing spatial derivatives
of the undifferentiated fields with their compatible gradients.
Complete the system with
$sum_k S_(j k)(partial_t Z_k-partial_k U)=0$ and $partial_t y=U$.
The time matrix is $diag(M,S,I_4)$. The principal spatial blocks
are symmetric by Hessian symmetry. Invertibility of $S$ gives
$partial_t(Z_j-partial_j y)=0$, which preserves the initial constraints.

On a flat material torus extend the cutoff deviations periodically.
Take initial $y$ in $H^(s+1)$ and $U$ in $H^s$, for example integer
$s>=4$ so $s>1+3/2$. The smooth coefficients and uniform positive
time matrix meet the hypotheses of the local quasilinear
symmetric-hyperbolic theorem. It gives a unique first-order solution in
$C_t H^s$ with time derivative in $C_t H^(s-1)$ and continuous data
dependence. For a shorter interval Sobolev embedding and time
continuity preserve all positive margins and the chosen state domain.
A uniform symmetric-energy propagation-speed bound keeps a smaller
interior observation patch outside the influence of the cutoff or
distant supports for short times. The same argument about an affine
control applies to periodic deviations from that solution, in the
derivative variables when $V=0$. This establishes short-time interior
evolution and positive principal energy. General loaded-body boundary
evolution and the lower-order stability of arbitrary potentials lie
outside this result. @taylor1991[§ 5.2, Proposition 5.2.A]

For a precise coverage statement choose a connected open interval
$cal(I)$ about 1 small enough that $F=diag(J,1,1)$ lies in the
admitted open set for each $J in cal(I)$. For each fixed $J$ keep
those placements, the reference scalar value, and one common small
independent product of scalar velocities and gradients about zero.
The cutoff construction realizes all these jets. One can restrict
the full open comparison neighborhood to $Det F in cal(I)$ while
retaining small shear and stretch choices. Every state used in the
necessity argument below is realized at an initial event of an actual
local solution. <j-coverage>

= The four-field wavefront symbol <symbol>

Use phase $xi dot X-omega t$ with real nonzero material covector
$xi$. Write $r=|xi|$, $w=C xi$, and take placement and scalar amplitudes
$(p,psi)$. Put $H=p ⊗ xi$ and $tau=-omega$. Removing a common Fourier
factor, the variations of volume, scalar velocity and scalar gradient
are $w dot p$, $tau psi$ and $xi psi$. The cofactor derivative obeys
$
  D C[H]=(C : H)F^(-top)-J F^(-top)H^top F^(-top), quad
  D C[p ⊗ xi]xi=0 .
$ <rank-one>
The last cancellation is exact at every invertible $F$.
The principal stress increment is
$mu H+q D C[H]+C[alpha(w dot p)-a' theta tau psi+b'(G dot xi)psi]$.
The momentum increment is $a tau psi+a' theta(w dot p)$ and the scalar
spatial flux increment is $b xi psi+b'G(w dot p)$. Contracting each
entry in @balance yields the symmetric pencil
$
  cal(P)=mat(h I_3+alpha w w^top, m w; m w^top, d), \
  h=mu r^2-rho_0 omega^2, quad d=b r^2-a omega^2, quad
  m=a' theta omega+b' G dot xi .
$ <pencil>

A second route takes the negative rank-one second variation of
@action. The determinant is affine along $F+z(p ⊗ xi)$ since any
term with two changed columns has parallel columns. Its second
derivative vanishes. The kinetic action cross term
$a' theta delta J delta theta$ and the spatial action cross term
$-b'(G dot delta G)delta J$ give the two written signs in @pencil.
The term $V_(J J)$ survives in $alpha$. The terms from $V_(J phi)$
carry at most one disturbance derivative and $V_(phi phi)$ carries
zero. This distinguishes a common principal cone from equality of
lower-order propagation and amplitude transport. @barcelo2002[§ IV.2]

Because $C$ is invertible, $w!=0$. The plane $w^perp$ has two
independent elastic polarizations with zero scalar amplitude, and
each has the factor $h$. On the axis $ell=w/|w|$ and the scalar,
the block and full determinant are
$
  Q=mat(h+alpha|w|^2,m|w|;m|w|,d), quad
  Det cal(P)=h^2 Det Q, \
  Det Q=(h+alpha|w|^2)d-m^2|w|^2 .
$ <factor>
Both shear sheets are $omega=±c_0 r$. At a decoupled
zero-derivative state the two remaining squared speeds are
$b/a$ and $c_0^2+alpha|C n|^2/rho_0$, where $n=xi/r$.
Follow scalar-connected and longitudinal-connected roots from
distinct decoupled roots on each signed sheet. At matched rest
$alpha_*>0$ gives that separation. Simplicity, the implicit-function
theorem and compactness of the unit direction sphere give uniform
labels on a smaller state neighborhood. Outside a separated sector,
coincident reduced roots can invalidate the individual labels.
When both contributions to $m$ are present, the signed frequencies
at fixed $xi$ can have different magnitudes.

The first-order physical subspace at fixed $xi!=0$ has the four
velocities and gradients of the form $Z_j=xi_j z$ for one four-vector
$z$. The gradient evolution preserves this eight-dimensional
subspace of the principal part, with undifferentiated fields set
to zero there. The restricted principal operator has a positive
inner product from its time matrix, so its frequencies are real
and its eigenvectors complete. A zero frequency forces zero velocity
and then zero $z$ by positive spatial stiffness. Scaling the
symmetric velocity mixing block in @first-order to zero preserves
these properties. At zero mixing the positive spatial stiffness
and inertia give four positive and four negative roots counted
with multiplicity. The signed count is unchanged on restoring the
mixing. The auxiliary variables impose compatibility or reconstruct
the fields and add no propagating polarization. <mode-count>

= Sharing a third polarization <classification>

Evaluate @factor on either shear sheet. The longitudinal entry is
$alpha|w|^2>0$, so eliminating longitudinal displacement yields
$
  alpha (b-c_0^2 a)=[±c_0 a' theta+b'G dot n]^2 .
$ <on-cone>
At equality the reduced block has rank one and a null vector with
nonzero scalar component $psi$ and longitudinal component
$ell dot p=-m psi/(alpha |w|)$. This supplies a third independent
polarization in addition to the two shear responses.

At each $J in cal(I)$ choose a realized zero-derivative state.
Equation @on-cone forces $b=c_0^2 a$ there. Keep that volume fixed
and choose $G=0$ with a nonzero $theta$. The right-hand side then
forces $a'=0$. Next choose $theta=0$ and $G$ with $G dot n!=0$ to
force $b'=0$. The interval is connected and the argument applies
at every one of its volumes. Conversely, positive constant $a,b$
with $b=c_0^2 a$ make $m=0$ everywhere and $d=0$ on both shear
sheets. The reduced kernel is the pure scalar axis and the fourth
mode has $h+alpha|w|^2=0$, separated by $alpha>0$. General admitted
$V$ can affect this fourth mode and the lower-order equations.

A fixed-state comparison has more possibilities. The square in
@on-cone is constant over directions at a fixed state only if
$b'G=0$, because otherwise $G dot n$ varies over an interval.
Agreement for both sheets and all directions at that state is
equivalent to $b'G=0$ and
$alpha(b-c_0^2 a)=c_0^2(a' theta)^2$. In particular, on the
constant-scalar restriction the ratio alone suffices. If
$V_phi(J,phi_*)=0$ across the realized interval, uniqueness preserves
the restriction under pure elastic preparations with that constant
scalar. An independently prepared scalar disturbance probes the
independent derivative states used in the open-state argument.
<restricted>

= What to prepare and measure <preparations>

Specify placement and scalar configurations and velocities as
separate compatible Cauchy data. Near the event, take a localized
high-frequency packet with leading amplitude in the kernel for
the chosen signed frequency. Choose its leading initial time
derivative by multiplication by $-i omega$ in the complex phase
convention and take real data. Prescribing the fields makes their
spatial increments compatible. The affine $V=0$ controls have a
constant principal symbol because $F$, $theta$ and $G$ are constant
and the other coefficients depend on $J$ alone. For general $V$
the symbol is frozen at the event and the preparation describes
the leading wavefront.

Read $delta phi$ or its scalar rate separately from the placement
markers. Project displacement onto two orthonormal axes in
$w^perp$ for the two shear preparations and onto $ell$ for the
longitudinal readout. The leading volume amplitude is
$i w dot p$, a second longitudinal readout. In the decoupled
case one can prepare and read each mode separately. At a mixed
root with $m!=0$, its reduced eigenvector has both components.
Prepare both inputs in that ratio and measure both outputs and
the signed characteristic. A pure scalar pulse can feed both
reduced branches, so the pair of readouts distinguishes the
two responses. For a reduced root with nonzero longitudinal
diagonal, the amplitude ratio follows directly from the first
row of @factor. Use the other row or the diagonal axes where
appropriate.

= A supported comparison on one specimen <controls>

Use $V=0$, $a=A>0$ and $b=A c_0^2$ for the matched control.
The two shears and the scalar share one cone in the stable region,
and the longitudinal branch remains separate. Hold $a,V$ fixed
and change $b$ to $A c_0^2[1+epsilon(J-1)]$ for small nonzero
dimensionless $epsilon$. At undeformed rest with constant scalar
the change to the action first contributes at cubic order,
since $J-1$ is first order and $|G|^2$ second order. On an affine
constant-scalar stretch with $J!=1$, the scalar is decoupled and
the exact split in squared material speed is
$
  c_phi^2-c_0^2=epsilon c_0^2(J-1) .
$ <constant-split>

For a finite witness, choose units with $rho_0=mu=A=1$ and set
$K=2/3$, $epsilon=1/10$, $s=101/100$ and
$F=diag(s,1,1)$. Compare zero scalar gradient to $G=gamma e_1$
with $gamma=1/20$ and $theta=0$. At the mixed state $J=s$,
$C=diag(1,s,s)$, and $q=-1/s+epsilon gamma^2/2$.
The exact splitting-law stress and scalar flux vector are
$
  P=diag(16181/808000,101/800000,101/800000), quad
  bG=(1001/20000)e_1 .
$ <support>
Use $P N$ and $bG dot N$ on the finite boundary, with no bulk
force or scalar source. For the matched law at the same state
$q=-1/s$ and $bG=e_1/20$. At zero gradient on the splitting law,
$q=-1/s$, $bG=0$ and @constant-split is $1/1000$.

The full gradient Hessian stays positive along the closed straight
path from $(s,gamma)=(1,0)$ to this witness. Let
$q_+=1-1/s+epsilon gamma^2/2$. It is nonnegative on the path,
equals zero at rest, and is bounded above by its endpoint value.
For arbitrary $H$, expanding the diagonal minors and using
$2|x y|<=x^2+y^2$ gives $|D^2 J[H,H]|<=2s|H|^2$.
The cofactor norm is below 2. The cross term between $H$ and
a scalar gradient increment $Z$ is therefore bounded in magnitude
by $2epsilon gamma(|H|^2+|Z|^2)$. Since $b>=1$ and
$alpha=s^(-2)>0$, the spatial form has uniform lower bound
$387899/400000$ times $|H|^2+|Z|^2$, using the endpoint values
as bounds. The velocity matrix is the identity in these units.
The matched control obeys the same lower bound because the
derivative stress and mixed term vanish. Continuity and compactness
give an open neighborhood of the path for compatible perturbations.
The reduced diagonal gap on the closed path is uniform in $n$,
since $|C n|>=1$ and $s^(-2)>1/1000$ throughout.
<stable-path>

For $n=e_1$ at the mixed witness, $|C n|=1$. At $theta=0$
the reduced squared-speed matrix is
$
  E=mat(20201/10201,1/200;1/200,1001/1000) .
$ <mixed-witness>
The leading principal minor and determinant of $E-I_2$
are positive. The determinant is $389799/408040000$.
Both reduced eigenvalues exceed one, and the nonzero coupling
gives both eigenvectors a scalar and a longitudinal component.
The approximate squared speeds are $1.00097447$ and $1.98032158$,
each with its two signed frequency sheets. Decreasing the
gradient to zero at fixed stretch takes the lower eigenvalue
to $1001/1000$ and the upper one to $20201/10201$. This identifies
the scalar-connected and longitudinal-connected responses.
For $n$ perpendicular to $G$ the mixing vanishes and the scalar
split persists. The packet and joint readout in @preparations
probe these reduced modes while the two transverse packets
continue at squared speed one.

Proper rotations of material or placement axes preserve $J$ and
the respective Euclidean quadratic forms. Both controls also
preserve constant scalar shifts because $V=0$. These symmetries
therefore permit the splitting law. The trace-plus-volume form
fixes the two transverse characteristics within the tested class.
A third common polarization across the joint neighborhood is
constitutive tuning in this class. A source principle that
enforces both coefficient constancy and the ratio remains open.
<symmetry>

= The propagation geometry <geometry>

The material shear cone and the scalar cone where matched have
the flat Lorentzian representative of signature $(-+++)$
$
  h_T=-c_0^2 dif t^2+dif X^top dif X .
$ <flat>
In current coordinates $dif x=F dif X+v dif t$ identifies
$xi=F^top k$ and $omega=omega_"lab"-v dot k$ at the same event.
The inverse placement gives this same tensor in those coordinates,
with $dif X=F^(-1)(dif x-v dif t)$. Since $J>0$ the change is locally
invertible, and the Riemann tensor of this representative is zero.
In a Lorentz-orthonormal frame, evaluating any second representative
on $(1,n)$ and $(1,-n)$ removes its time-space cross terms.
Its spatial quadratic form must then be constant on the unit sphere,
so the cone and chosen signature select a positive conformal factor.
All such smooth conformal representatives have zero Weyl curvature
in four dimensions, though Riemann and Ricci curvature may change.
A GR benchmark patch with nonzero Weyl tensor lies outside this
class under the stated material assumptions.

Physical scale selection calls for an independent normalization.
A calibrated proper-time prescription or a four-volume rule are
possible choices. The supplied material clock and Euclidean
reference rulers belong to the source model. The separated
longitudinal branch limits the shared cone to the two shear modes
and, in the matched sector, the scalar. Universal propagation,
an operational equivalence principle and Einstein dynamics remain
distinct results to establish. @visser2002[§ 6]

= Proof scope and independent checks <verification>

The balance and traction derivation supplies the manuscript route
because it leads from measurable supports to the full symbol and
the compatible Cauchy system. The rank-one action calculation
independently checks the potential term and both mixed signs.
The pre-existing additive-elastic study supplies the trace-plus-volume
shear factor, null determinant device and flat material representative.
Its exact source and verification record, the current couple of
distinct derivations and their two mapped reviews are identified
in the companion synthesis record by SHA-256 and source locators.

The rational replays exercise finite matrix and determinant cases,
nullity on both signed sheets, stress and potential contributions,
and explicit admissible controls. The signed oblique case includes
both time and space mixing. An independent second-order Taylor
expansion of the action provides 45 exact matrix and determinant
comparisons and nine potential-dependent stress-component comparisons.
Independent rational checks reproduce the mixed witness's traction,
flux, shifted energy bound and reduced determinant. The balance
case with $J=65/64$ gives a second checked split of $1/2048$.
For its closed control path the shifted stress coefficient satisfies
$0<=q+1<1/32$ and reaches zero at the rest endpoint. The energy
estimate uses the strict upper bound. The analytic pencil, local
evolution argument and independent variation at fixed $J$ provide
the general result. The finite checks cover their stated inputs.

The two mapped reviewers independently checked the exact candidates.
This synthesis is the local implementation target for current
manager inspection. It records a classical conditional classification
and counterexample to protection by the listed symmetries. The
argument is analytic with exact rational checks of the controls.
A Lean formalization and physical experiments were outside this
study. AI-assisted derivation, independent assigned review and
synthesis are attributable in the companion record.

#bibliography("references.bib", style: "apa", title: [References]) <references>
