#set document(title: "Independent elastic–scalar derivation")
#set page(paper: "us-letter", margin: (x: 0.82in, y: 0.72in), numbering: "1")
#set text(font: "Libertinus Serif", size: 10.5pt)
#set par(justify: false, leading: 0.64em)
#show heading.where(level: 1): set text(size: 14pt)

#align(center)[#text(size: 18pt, weight: "bold")[Independent elastic–scalar derivation]]
#align(center)[Second-variation review · TASK-20261127-FEC7F73D · round 1]

This record was written from the frozen study, approved plan revision 2, TRD
revision 2 and additive-elastic predecessor before opening the assigned
candidate. The comparison concerns infinitesimal wavefronts at the same
material event. It uses an assumed clock $t$, Euclidean material coordinates
$X$, the placement $chi$, and one independently dynamical scalar $phi$.

= Balances and characteristics <first-symbol>

Let $F = D_X chi$, $J = det F > 0$, $C = J F^(-top)$, $p = D_X phi$ and
$q = partial_t phi$. The density is kinetic elastic energy minus
$W = mu ("tr"(F^top F) - 3)/2 + g(J)$, plus
$a(J)q^2/2 - b(J)|p|^2/2 - V(J,phi)$. Here $rho_0$ and $mu$ are positive
constant reference inertia and shear modulus, $a,b>0$, and
$c_0^2 = mu/rho_0$. Taking minus the deformation derivative of the
Lagrangian gives the nominal stress and coupled equations
$ rho_0 partial_t^2 chi = "Div"_X P, quad
  P = mu F + (g' + V_J + b' |p|^2/2 - a' q^2/2) C, $
$ partial_t (a q) = "Div"_X (b p) - V_phi. $
For a compatible wave increment $H = u ⊗ xi$, the determinant is affine
in the wave amplitude. Thus $D J[H] = C:H = u ⋅ (C xi)$ and
$D^2 J[H,H] = 0$. With phase $xi ⋅ X - omega t$, define $d = C xi$,
$s = |d| > 0$ for $xi != 0$, and
$ T = mu |xi|^2 - rho_0 omega^2, quad D = b |xi|^2 - a omega^2, $
$ Gamma = g'' + V_(J J) + b'' |p|^2/2 - a'' q^2/2, quad
  M = a' q omega + b' p ⋅ xi. $
The elastic block is $T I + Gamma d d^top$. The mixed column is $M d$ and
the scalar entry is $D$. Terms with a variation of $phi$ without a derivative
are lower order, including the terms proportional to $V_(J phi)$. The shear
plane $d^perp$ gives two independent placement polarizations with zero
scalar amplitude. In the longitudinal and scalar amplitudes the reduced
matrix is $mat(T + Gamma s^2, M s; M s, D)$, so the complete determinant is
$T^2[(T+Gamma s^2)D-M^2 s^2]$.

On either shear sheet, $omega = ± c_0 |xi|$, the third mode exists
precisely when
$ Gamma (b - c_0^2 a) |xi|^2
    = (± a' q c_0 |xi| + b' p ⋅ xi)^2. $
For $Gamma>0$, an agreeing reduced block has a one-dimensional kernel.
At each $J$ represented by admitted states with independently variable
$p,q$ near zero, start with $p=q=0$. The nonzero $Gamma$ forces
$b=c_0^2a$. Then vary $q$ at $p=0$ and vary $p$ along $xi$ at $q=0$.
These states force $a'=b'=0$ at that $J$. Over the connected realized
interval the two coefficients are constant with the matched ratio.
Conversely, the matched constants decouple the principal symbol. Both
sheets then have two shear polarizations and one scalar polarization, with
a different longitudinal pair. In a smaller domain with a positive
resting gap, the reduced roots on each sheet continue separately from the
decoupled scalar and longitudinal roots. Branch names need a gap or an
explicit continuation path when reduced roots can coincide.

= Realized states and propagation <first-evolution>

With $V=0$ the affine fields $chi=F_0 X+v_0 t$ and
$phi=phi_0+p ⋅ X+q t$ are exact solutions. Their constant stresses and scalar
fluxes obey the balances. A finite reference patch can be held with nominal
traction $P N$ and scalar flux $b p ⋅ N$ on outward normal $N$, or the
comparison can use interior data before boundary influence. With a general
potential a stationary scalar at a fixed $J$ needs $V_phi (J,phi_*)=0$.
A state with vanishing scalar derivatives at one event can also be
prepared as initial data. It need not be a spacetime-constant solution.
The stress-free resting specialization adds $V_J (1,phi_*)=0$ since
$g'(1)=-mu$. A supported resting preparation can use the actual stress.

To check the nonlinear Cauchy problem use momenta $Pi=rho_0 partial_t chi$
and $r=a q$. The Hamiltonian has quadratic momentum terms
$|Pi|^2/(2rho_0)+r^2/(2a)$ and stored terms
$W+b|p|^2/2+V$. Add a constant multiple of $J$ with coefficient
$mu - V_J (1,phi_*)$ to the Hamiltonian for the interior estimate.
The Piola identity makes this adjustment null in compatible interior
equations. Physical tractions still use the original stress. The Hessian
at rest in $z=(F,Pi,p,r)$ at fixed $phi$ is block diagonal. Its $F$ form is
$mu |H|^2+Gamma_* ("tr" H)^2$, with
$Gamma_* = K+mu/3+V_(J J)(1,phi_*)$. The other blocks are
$rho_0^(-1) I$, $b(1) I$ and $a(1)^(-1)$. With $Gamma_*>0$ they stay
uniformly positive on a sufficiently small neighborhood. Smoothness and
the compact sphere of directions also preserve a positive gap between
the scalar and longitudinal roots near a matched rest law.

The spatial derivative matrices before symmetrization pair $Pi$ with each
column of $F$ and $r$ with each component of $p$. These pairings are
constant and symmetric. Multiplication by the positive Hessian yields
symmetric spatial matrices and a positive time matrix. The additional
equation $phi_t=r/a$ has no spatial derivative. Terms involving
$D_X phi$ from differentiating the Hamiltonian may be replaced with $p$
on the compatible subspace. The gradient equations preserve
$F=D_X chi$ and $p=D_X phi$. The local symmetric-hyperbolic theorem applies
to smooth coefficients and small compatible $H^m$ perturbations for
integer $m >= 3$ in three dimensions. Time continuity and finite propagation
keep a smaller interior patch in the admitted domain for short time.
Cutoff affine initial fields about a compatible rest realize arbitrary
small local first derivatives, including shear, volume changes and
independently adjustable $p,q$. This controls derivative energy and
finite-time evolution. A general derivative-free potential may still have
long-time lower-order instabilities.

Choose a placement and scalar wave amplitude in the required kernel and
choose initial time derivatives with multiplier $-i omega$ for the
complex Fourier convention. Taking real parts and cutting off the initial
fields preserves compatibility. This is an exact local plane-mode
preparation for constant-coefficient linearizations and gives the
leading polarization for variable backgrounds. The observations are
the two oriented transverse components, the incremental volume
$delta J = i d ⋅ u$, and the scalar amplitude or a nonzero Fourier
component of its derivatives. For a mixed eigenline its longitudinal
and scalar components are jointly prepared and measured. Scalar
Cauchy data remain independently adjustable even when a pure-scalar
initial pulse generally excites both mixed modes.

= Rest-matched splitting and geometric scope <first-controls>

Take $rho_0=mu=K=A=1$ in compatible units, $V=0$, $a=A$ and
$b=A c_0^2[1+epsilon(J-1)]$. Compare this law with constant $b=A c_0^2$.
The perturbative actions agree to quadratic order at undeformed
constant-scalar rest since the change carries one order of $J-1$ and two
scalar derivative orders. For $F="diag"(1+tau,1,1)$ and $p=q=0$,
$J=1+tau$ and the squared-speed split is $epsilon tau$.
Next take $q=0$, $p=tau e_1$, $xi=e_1$ in inverse length units, and
$epsilon=tau>0$ small. Here $|C xi|=1$ and
$Gamma=(1+tau)^(-2)+1/3$. The reduced squared-speed matrix has
diagonals $1+Gamma$, $1+tau^2$ and off-diagonal $tau^2$.
At squared speed $1$ its determinant is $tau^2(Gamma-tau^2)>0$ for
sufficiently small $tau$, and its first diagonal after subtracting
the identity is $Gamma>0$. Both reduced squared speeds exceed one
and the nonzero off-diagonal mixes the amplitudes. This is an exact
family of supported affine states in the stable neighborhood for small
enough $tau$. Ordinary rotations preserve $J$, $|F|^2$ and $|p|^2$,
and $V=0$ preserves constant scalar shifts. Both symmetries allow this
splitting. The matched scalar coefficients are prescribed within the
tested class.

The unchanged material shear cone has the flat representative
$h_T=-c_0^2 dif t^2+dif X^top dif X$. A compatible invertible placement
gives the same flat geometry in laboratory coordinates. The conformal
class has zero Weyl tensor in four dimensions. A representative can
acquire Riemann and Ricci curvature under a nonconstant rescaling.
An independently calibrated volume or clock rule would be needed
to identify a physical scale. There is a remaining longitudinal cone,
and this model leaves the nonzero-Weyl benchmark, universal propagation
and Einstein dynamics open.

_Exact inputs._ Frozen study SHA-256
#raw("edea8f044e8003a7e5019e6bf34adbcfcc0f65ccad45391cda16c5c397130b84").
Plan PLAN-20261127-6E1D15BC r2 and TRD-20261127-FCA59028 r2. The
predecessor is #raw("Research/Problems/shared-shear-cone/note.typ"),
particularly its shear, domain and geometry sections. Its application
of Kato's local symmetric-hyperbolic theorem supplies the theorem
used with the larger system above. This record is analytical evidence.
