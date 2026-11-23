= Applying the projector twice <claim-idempotent>

If the first correction leaves zero ordered pairing with the observer, what
does the correction rule do on the second application? Work at one point
with the same real vector space $V$, real bilinear $g$, positive real $c$, and
$u$ satisfying $g(u,u)=-c^2$. For each $v$ in $V$ the rule is
$ P(v)=v+frac(g(u,v),c^2)u. $ <eq-projector-reprise>
Part 1, Section 2 gives the ordered identity $g(u,P(v))=0$. Linearity in the
second slot writes that pairing as $g(u,v)+frac(g(u,v),c^2)g(u,u)$. With
$g(u,u)=-c^2$ and $c^2 != 0$, the terms cancel. This gives the premise for the
second application at the same $V,g,c,u,v$.

Apply @eq-projector-reprise with $P(v)$ as input. Its correction along $u$
has zero coefficient by the ordered identity, so
$
  P(P(v)) &= P(v) + frac(g(u,P(v)),c^2) u \
            &= P(v).
$ <result-idempotent>
This is idempotence. After the first application, every output is fixed by a
second. The two retained Lean theorem checks cover precisely these pointwise
identities under the given premises.

= Physical interpretation and limits <claim-interpretation>

In the GR application, $V$ is a tangent space at the event and $u$ is the
observer four-velocity. The metric convention is $(-+++)$ and the coordinates
have units of length, as in the Geometry manuscript's use of relativistic
kinematics @EllisVanElst1999. In these length coordinates the metric
components are dimensionless, and $u$ and the speed of light $c$ have
velocity units. The ordered scalar $g(u,v)$ therefore has units of
velocity times the units of $v$. Dividing by $c^2$ and then multiplying by
$u$ gives the correction the units of $v$. The formal statements use real
scalars and vectors. This dimensional reading belongs to their physical
application.

#block[
  Both identities are exact at a point. Their algebra uses the ordered form
  and normalization, with arbitrary dimension and without metric
  nondegeneracy, a connection, a selected spacetime solution, boundary data,
  or an evolution equation. Global hypersurface orthogonality, the general
  image dimension, a positive-definite spatial metric, clock and measurement
  laws, and gravitational dynamics require separate arguments.
] <claim-limits>

#block[
  The independently reviewed retained evidence covers the two projector
  identities and their stated premises. In the physical Æther-flow proposal
  the smooth four-dimensional source manifold and the untyped source-order
  symbol are the starting data. A source-to-GR reconstruction would need to
  supply the metric and the observer structure used here. That step remains
  open.
] <claim-conclusion>

= The Dynamics coefficient <dynamics-example>

The Dynamics manuscript gives a second example of cancellation under an
explicit nonzero condition. The projector calculation starts with an
already specified pairing. The Dynamics calculation starts with an already
specified bulk coefficient at a spacetime point. The question here is which
equation follows from setting that coefficient to zero.

== What the scalar slots represent <dynamics-local-conventions>

The adopted spacetime in Dynamics is smooth, four-dimensional, time-oriented
and Lorentzian, with signature $(-+++)$ and the Levi-Civita connection.
Coordinates have length units, with $x^0 = c t$ in a time-adapted chart. The
benchmark uses $c>0$, $G>0$, and a fixed cosmological constant $Lambda$.
For a fixed point and a fixed pair of indices $mu,nu$ in $0,1,2,3$, read
the scalar slots $E,m,S$ as the components $G_(mu nu), g_(mu nu), T_(mu nu)$
of the Einstein tensor, the metric and the physical stress-energy tensor.
Here $G$ without indices denotes Newton's constant.

For the algebra take seven real parameters $c, pi_"arg", G, Lambda, E, m, S$
with $c != 0$, $pi_"arg" != 0$, and $G != 0$. The slots $E,m,S$ are arbitrary
real scalars in the Lean equivalence. The benchmark sets $pi_"arg"$ to the
usual constant $pi$. In the algebra $pi_"arg"$ is a separate parameter, so
its nonzero hypothesis is explicit.

== Why the two equations agree <dynamics-pointwise>

Let $A$ denote the gravitational prefactor and $B$ the fixed-component
bulk coefficient:
$
  A &:= frac(c^3,16 pi_"arg" G), \
  B &:= A(E+Lambda m) - frac(S,2 c).
$ <eq-dynamics-prefactor-bulk>
The numerator $c^3$ and the denominator $16 pi_"arg" G$ are nonzero, so
$A != 0$. Also $2c != 0$. The coupling is the ratio of the matter prefactor
$1/(2c)$ to $A$:
$
  frac(1/(2 c), A)
    = frac(1,2 c) frac(16 pi_"arg" G,c^3)
    = frac(8 pi_"arg" G,c^4) =: kappa.
$ <eq-dynamics-ratio>
Since $A kappa=1/(2c)$, factor the coefficient as
$ B = A(E+Lambda m-kappa S). $ <eq-dynamics-factor>
If $B=0$, cancel $A$ to obtain $E+Lambda m=kappa S$. Conversely, that
equality makes the bracket vanish and gives $B=0$. Thus
$ B=0 <=> E+Lambda m = kappa S. $ <eq-dynamics-equivalence>
After the benchmark supplies the tensor components and sets $pi_"arg"=pi$,
this is the fixed-component relation for
$G_(mu nu)+Lambda g_(mu nu)=(8 pi G/c^4)T_(mu nu)$. At $Lambda=0$ it gives
$G_(mu nu)=(8 pi G/c^4)T_(mu nu)$. The retained Lean candidate has compile
and kernel replay evidence for the scalar calculation. Its public
formal-proof acceptance remains unverified.

== What supplies a vanishing coefficient <dynamics-upstream>

Dynamics adopts the Einstein–Hilbert action and a specified matter action
$S_(m)[g,psi]$ for matter fields $psi$. The gravitational integrand is
$sqrt(-g)(R-2 Lambda)$, with $R$ the scalar curvature and $sqrt(-g)$ the
Lorentzian volume density from the metric determinant. With the benchmark
value of $pi_"arg"$, the action is
$
  S_("eff")[g,psi] = A integral_M upright(d)^4 x sqrt(-g)(R-2 Lambda) + S_(m)[g,psi].
$ <eq-dynamics-action>
Here $M$ is the adopted spacetime. The coordinate
volume has dimensions of length to the fourth power, $R$ and $Lambda$ have
dimensions of inverse length squared, and $c^3/G$ has dimensions of mass
per time. The gravitational term has the same action units as $S_m$.

The matter derivative with respect to the inverse metric fixes the sign and
factor of the stress term:
$ T_(mu nu) := -frac(2 c,sqrt(-g)) frac(delta S_m,delta g^(mu nu)). $ <eq-dynamics-stress>
On the matter equations of motion this contributes
$-sqrt(-g) T_(mu nu) delta g^(mu nu)/(2c)$ to the bulk integrand. In the
benchmark's gravitational variation, varying the density supplies the
curvature trace and the $Lambda g_(mu nu)$ term. Varying $R$ supplies the
Ricci term and a divergence from the varied connection. The compact support
of the inverse-metric variation removes the divergence from the bulk integral
@Carroll1997.

After removing the divergence, the benchmark pairs a symmetric tensor
coefficient with $delta g^(mu nu)$ against the positive volume density:
$
  delta S_("eff") = integral_M upright(d)^4 x sqrt(-g)
  [A(G_(mu nu)+Lambda g_(mu nu))-frac(T_(mu nu),2c)] delta g^(mu nu).
$ <eq-dynamics-variation>

Stationarity for *arbitrary* admissible smooth compactly supported symmetric
variations is the hypothesis for the fundamental lemma of the calculus of
variations. That lemma takes the identity for all such test variations to
pointwise vanishing of the coefficient. Only then does
@eq-dynamics-equivalence apply to each pair of tensor components.

#block[
  The full geometric variation and that use of the fundamental lemma retain
  separate formal obligations. A finite boundary requires its own admissible
  boundary data, compatible boundary action, and demonstrated cancellation.
  The retained boundary algebra takes cancellation as a hypothesis.
  Recovering the adopted action or its equivalent dynamics from independently
  specified Æther-flow source laws remains open.
] <dynamics-scope>
