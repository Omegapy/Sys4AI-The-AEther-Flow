#set document(title: "Independent derivation before the balance review")
#set page(paper: "us-letter", margin: (x: 0.8in, y: 0.72in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(leading: 0.65em)
#show math.equation: set text(font: "New Computer Modern Math")
#let Cof = math.op("cof")
#let Div = math.op("Div")
#let curl = math.op("curl")

= Independent derivation before the balance review

This record was fixed from the approved open-construction inputs before the
assigned reviewer opened any candidate. It addresses whether a scalar field
and two elastic polarizations share one material wavefront cone while the
longitudinal elastic response remains separate.

Task TASK-20261127-FEC7F73D, execution generation 1, round 1, assignment
`check_balance`. Reviewer session `01a21ea4-343a-7df0-8760-a1d55e888621`.
Recorded 2026-11-27T20:17:50.245287+00:00. Sources are TRD-20261127-FCA59028 revision 2, the
immutable approved PLAN-20261127-6E1D15BC revision 2, the neutral
`frozen-study.md` work packet and the admitted additive elastic predecessor.
The opening context excluded drafting exchanges, candidate content and other
review verdicts. The assignment supplied one candidate locator and digest.

== Balance and characteristic polynomial

Use the frozen common material time $t$ and Euclidean material coordinates
$X$. For $F=D_X chi$, $J=det F>0$, $q=partial_t phi$ and $r=D_X phi$, set
$C=Cof F=J F^(-top)$. The pressure-like coefficient
$B=g' (J)+V_J-frac(a' (J) q^2,2)+frac(b' (J) abs(r)^2,2)$ gives the physical nominal stress
$P=mu F+B C$. Variation of the frozen action gives
$ rho_0 chi_(t t)-Div P=0, quad partial_t (a q)-Div(b r)+V_phi=0. $
The kinetic derivative in $B$ carries a minus sign because $P$ is minus the
placement-gradient derivative of the Lagrangian. The scalar potential gives
stress $V_J C$, an elastic tangent proportional to $V_(J J)$, lower-order
terms proportional to $V_(J phi)$ and a scalar term $V_(phi phi)$.

For the phase $xi ⋅ X-omega t$, put $d=C xi$, $k=|xi|$,
$ T=mu k^2-rho_0 omega^2, quad S=b k^2-a omega^2, $
$ h=g''+V_(J J)-frac(a'' q^2,2)+frac(b'' abs(r)^2,2),
  quad G=a' q omega+b' (r ⋅ xi). $
Both terms in $G$ enter with the written plus signs. In the placement
equation they come from $-Div$ acting on $-a' q C delta q$ and
$b' C (r ⋅ delta r)$. In the scalar equation the same signs follow from
$partial_t (a' q delta J)-Div(b' r delta J)$.
The rank-one determinant line is affine in its parameter, so its second
derivative vanishes. By polarization this removes the acoustic contraction
of the whole $B D^2 J$ term. The frozen matrix and determinant are
$ cal(P)=mat(T I+h d d^top, G d; G d^top,S),
  quad det cal(P)=T^2 [(T+h |d|^2) S-|d|^2 G^2]. $
Each displacement in $d^perp$ with zero scalar amplitude is a shear
polarization. The remaining block acts on displacement along $d$ and the
scalar. At scalar rest, its branches are $b/a$ and
$c_0^2+frac(h abs(C n)^2,rho_0)$ in squared material speed, where
$n=xi/k$ and $c_0^2=mu/rho_0$. For a strict rest separation and a smaller
open state set, the two roots per sheet in this block persist as simple
real roots by continuity and the implicit function theorem. Uniform
separation follows by compactness of the directions and the finite sheet
set. Owing to the mixed term the sign of $omega$ matters. At a generic
branch root take a nonzero vector in the two-by-two kernel, for example
$(-|d|G,T+h |d|^2)$ when that vector is nonzero. Use the decoupled block
axes at a diagonal root. On a shared sheet the mixed block must supply its
own amplitude in addition to the two independent shear amplitudes.

== Admissibility and physical modes

For sufficient near-rest evolution, use momenta $m=rho_0 chi_t$ and $p=a q$
together with $F,r,phi$. Use the Hamiltonian density with potential $V$ and
subtract $B_(*) J$, with $B_(*)=g'(1)+V_J (1,phi_(*))$. The Piola identity removes
the divergence of the subtracted stress on compatible placements. At
$r=p=0$, $F=I$, the remaining Hessian in $(F,r,m,p)$ has elastic block
$mu I+(K+mu/3+V_(J J) (1,phi_(*))) I ⊗ I$ on matrix increments, positive
gradient block $b I$, and positive momentum blocks $1/rho_0$ and $1/a$.
A positive rest increment $K+mu/3+V_(J J) (1,phi_(*))$, positive $a,b$ and
continuity give a common positive Hessian in a small compact state region
and for sufficiently small coefficient changes there. The momentum and
gradient equations pair each derivative using constant symmetric exchange
matrices. Multiplying by the state Hessian symmetrizes their principal part.
Substitute $D_X phi=r$ in lower-order terms and adjoin $phi_t=q$.
Since $q=p/a(J)$ and $chi_t=m/rho_0$, the gradient equations enforce
$partial_t (F-D_X chi)=0$ and $partial_t (r-D_X phi)=0$.

Smooth coefficients, a uniformly positive symmetrizer and compatible
Sobolev data for the first-order variables with $s>3/2+1$ give a local
symmetric-hyperbolic Cauchy problem through the standard quasilinear energy
estimate and iteration. These conditions support local stability and
continuous dependence. A global spectral or equilibrium-stability claim
for arbitrary $V$ would need additional lower-order conditions. On the
short interval, continuity keeps solutions inside the state region with
$J>0$ and the required branch gaps. Embed affine jets near an event by using
smooth cutoffs that equal one on an inner ball. Prescribe the placement,
placement velocity, scalar value and scalar velocity independently. The
compatible data realize arbitrary small independent $q,r$ and all near-rest
$F$ there. Constant-scalar equilibrium jets at a range of $J$ also have
exact affine stationary realizations when $V_phi (J,phi_J)=0$. The approved
controls use $V=0$, so any constant scalar and any constant $F$ in the
small domain satisfy balance. Constant $P$ is supported by tractions $P N$
or affine clamps and no interior body force. For a finite patch, compare
before a boundary signal reaches the observation region. The local Cauchy
construction can use compact disturbances on uniform reference data on all
of material space and so supplies a boundary-free interior alternative.

A scalar packet can be set through independent compatible $phi,phi_t$
and read with $phi$ or $q$. Displacement or velocity projected onto two
orthonormal axes in $d^perp$ and onto $d$ gives the three elastic channels.
For mixed modes choose the displacement and scalar amplitudes from each
signed matrix kernel, and choose leading velocities by multiplication by
$-i omega$. A smooth envelope preserves independent preparability at
principal order. Reading the two components at the same events and
resolving their signed characteristic branches recovers the mixed
signals. Pure scalar or longitudinal stimuli can excite both branches.

== Coefficient test and controls

On either shear sheet $T=0$, a third amplitude requires
$h (b-c_0^2 a) k^2=G^2$. With scalar derivatives zero and $h>0$ this
requires $b=c_0^2 a$ on the realized interval of $J$. On that interval the
open independent derivative data then force $G=0$. With $r=0$, any
nonzero $q$ and either nonzero shear frequency force $a'=0$. With
$q=0$ and a direction with $r ⋅ xi != 0$, nonzero $r$ forces $b'=0$.
Conversely, these constants and the matched ratio leave the scalar axis
and the two shear axes in the kernel on each sheet. The positive $h$
and nonzero $d$ keep the fourth mode outside the shared cone. A match
on the constant-scalar slice alone gives only the ratio. Perturbing
off that slice can restore mixing.

The matched positive control with constant $a=A$ and $b=A c_0^2$
has exactly the three shared modes. For the small change
$b=A c_0^2 [1+epsilon(J-1)]$, both laws have identical quadratic
propagation at undeformed rest with constant scalar because the differing
coefficient multiplies a quadratic gradient term. At nearby constant-scalar
$J!=1$ the two speeds differ by $epsilon c_0^2 (J-1)$ in squared material
speed. At $F=I$, $q=0$, and small constant $r!=0$, the scalar and placement
equations still hold with static affine fields for this law and $V=0$.
For $xi$ along $r$, normalize the two inertia coefficients. The squared
speeds are
$ lambda_(±)=frac(L+s,2) ± sqrt(frac((L-s)^2,4)+gamma^2), $
where $L=c_0^2+frac(h abs(C n)^2,rho_0)$, $s=b/a$ and
$gamma=frac(abs(C n) b' (r ⋅ n),sqrt(rho_0 a))$. At $J=1$, nonzero $gamma$
gives $lambda_(-)<c_0^2<L<lambda_(+)$ and sufficiently small $r$ ensures
$lambda_(-)>0$. The two signed sheets of each mixed branch follow from
this even-in-frequency specialization. Their inertia-normalized eigenvectors
have both components. This control keeps ordinary rotations and the scalar
shift with $V=0$. Both symmetries admit the coefficient change and therefore
leave the constant coefficients and matched ratio unenforced.

The supplied clock and Euclidean reference yield
$h_T=-c_0^2 dif t^2+dif X^top dif X$. This representative has zero Riemann
curvature. Its conformal class has zero Weyl curvature and permits representatives
with nonzero Ricci curvature. An invertible compatible placement changes
coordinates and preserves that geometric limit. Every propagation conclusion
here concerns the specified sectors of an added local material model. The
material clock, a physical scale selection, universal wavefronts and
Einstein dynamics have distinct premises and evidentiary requirements.
