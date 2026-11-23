#set text(lang: "en", size: 10.5pt)
#set page(margin: 0.85in)
#set par(justify: false)

= Independent reconstruction of the observer rest-space projector pilot

*Edition* 507f9f7dfebc2ad9028def11f3a36fbb · *Work* observer-rest-projector-pilot

*Reader* Physics researcher, assignment pilot-current-reconstruct-physics,
execution EXEC-20261115-1065D00E-R2 generation 2, round 2. The manager dispatched
this reader at canonical revision 447. The saved admission, dispatch and public
candidate references in the review identify the actual reader and the frozen
edition. This is the first account for that edition. The native start and
individual dispatch are recorded in the context-isolation reference. The first
account follows the two assigned PDFs and their reader prerequisites. I had
no prior exposure to the assessed edition or another first assessment in this
session. The review applies the answer-free independent reconstruction rubric
from the assigned packet.

*Reading path* Part 1, pages 1–2, develops the ordered pairing and checks an
admissible witness. Part 2, pages 1–3, uses that pairing for idempotence and then
presents the separate Dynamics calculation. The printed forward and back
destinations agree with the guide and the current ordered PDF table. Part 2,
Section 1 names Part 1, Section 2 and repeats the hypotheses and cancellation
there. The witness is useful for nonvacuity and the general identity supplies
the implication at the handoff. The guide identifies the edition-directory
destinations and the frozen table supplies the actual review files at those
positions. I read all five pages and inspected their typeset equations.

The declared preparation covers real linear algebra, scalar algebra, GR tensor
notation, action stationarity and compact support. The PDFs give the arguments
for the algebraic transitions. Below, each heading identifies the matching
row in the frozen locator order. Within Dynamics, Sections 3.1–3.3 are read
in that printed order. The locator table revisits the ratio and equivalence
after the variational inputs so the two uses can be checked separately.

== Part 1 · Ordered orthogonality

=== 01 claim-abstract · Part 1, page 1, Abstract and Section 1
The question is what an observer’s normalized direction and a given pairing
allow one to conclude about directions at a single event. The proposed
correction to an arbitrary vector changes only its component along the
observer direction. The abstract names the ordered zero-pairing result, the
repeat-application identity and an example that realizes the premises. It
introduces the separate Dynamics cancellation as a second calculation. The
projector results are exact in the declared pointwise benchmark model. The
source still needs a construction of the pairing and observer structure.
*Basis* Paper. The abstract identifies the conclusions and Sections 1–3 of
Part 1 and Section 1 of Part 2 supply their grounds.

=== 02 claim-setup · Part 1, page 1, Section 1
Choose a real vector space $V$ and real bilinear form $g$ on $V times V$.
For each candidate input $v$ in $V$ compare $v$ to the same chosen observer
direction $u$ by $g(u,v)$. Bilinearity gives linearity in the slot occupied by
$v$. The proof keeps $u$ in the first slot and is valid for arbitrary
dimension and for forms that are asymmetric or degenerate. The Geometry
citation supplies physical context. The local reasoning proceeds from the
premises stated here.
*Basis* Paper. Real vectors and linearity are declared preparation.

=== 03 eq-normalization · Part 1, page 1, equation (1)
Choose $c in RR$ with $c > 0$ and $u in V$ with $g(u,u) = -c^2$.
The sign of the self-pairing gives the negative contribution needed to
cancel $g(u,v)$. Positivity makes $c^2$ nonzero. The normalization is a
premise of the adopted benchmark.
*Basis* Paper, with ordinary scalar algebra as declared preparation.

=== 04 eq-projector · Part 1, page 1, equation (2)
The map $P(v) = v + (g(u,v)/c^2)u$ adds a multiple of $u$ to every $v$.
The coefficient uses the same ordered pairing the construction is meant to
eliminate. It is well defined since $c^2 != 0$. Its form anticipates that
adding a scalar multiple of $u$ changes the pairing by that multiple of
$g(u,u)$.
*Basis* Paper, equations (1)–(2) and the introduction to (4).

=== 05 result-orthogonal · Part 1, pages 1–2, Section 2 and equations (3)–(4)
Apply linearity in the second argument to the definition. The result is
$g(u,v) + (g(u,v)/c^2)g(u,u)$. Substitute $g(u,u) = -c^2$ and cancel the
nonzero $c^2$ to obtain $g(u,P(v)) = 0$ for every $v$. The identity is ordered.
The second application of $P$ will therefore encounter a zero coefficient
with the same $u$ still in the first slot.
*Basis* Paper. Division and multiplication of real scalars are declared
preparation.

=== 06 claim-witness · Part 1, page 2, Section 3 and equations (5)–(6)
On $RR times RR$, $g(x,y) = -x_1 y_1 + x_2 y_2$ is linear in each argument
with the other held fixed. With $c=1$ and $u=(1,0)$ the self-pairing is $-1$
and the scalar is positive. For $v=(a,b)$, $g(u,v) = -a$, so the formula
gives $P(a,b) = (0,b)$. In particular $P(0,1) = (0,1)$, and its second
coordinate proves that the fixed vector is nonzero. This is an explicit
normalized algebraic model. The example establishes existence of a model
and a nonzero fixed vector there. The general image dimension remains
outside its scope.
*Basis* Paper. The text reports Lean checks of the witness equalities and
a scientific review of the nonzero argument. This account checked the
delivered calculation directly.

== Part 2 · Idempotence and physical scope

=== 07 result-idempotent · Part 2, page 1, Section 1 and equations (1)–(2)
Keep the same $V$, $g$, $c$, $u$ and $v$. Part 2 recalls the hypothesis at
the point of use and repeats the expansion $g(u,v) +
(g(u,v)/c^2)g(u,u)=0$. Insert $P(v)$ into the original rule. Its added
coefficient is $g(u,P(v))/c^2 = 0$. Thus $P(P(v)) = P(v)$ for every $v$.
Every output of the first application is fixed under the second. The
dependency is exactly the ordered identity in Part 1, Section 2.
*Basis* Paper. Both the original dependency and the local recapitulation
are present.

=== 08 claim-interpretation · Part 2, page 1, Section 2
In the GR application $V$ is a tangent space and $u$ is the observer
four-velocity. The convention is $(-+++)$ with length-valued coordinates,
so $g$ has dimensionless components and $u$ and $c$ carry velocity units.
Then $g(u,v)$ has units of velocity times the units of $v$. Division by
$c^2$ followed by multiplication by $u$ restores the units of $v$ in the
correction. At that event the construction makes the ordered pairing to
the normalized observer vanish.
*Basis* Paper, including the distinction between the unit-free real
algebra and its physical interpretation.

=== 09 claim-limits · Part 2, page 1, Section 2
The identities are exact pointwise results and permit arbitrary
dimension. The proof uses bilinearity and a normalized vector together
with the nonzero denominator. Its hypotheses require no nondegenerate
metric, connection, particular spacetime solution, boundary data or
evolution equation. Global hypersurface orthogonality, general image
dimension, a positive-definite spatial metric, physical clocks and
measurement laws, and gravitational dynamics remain separate tasks.
*Basis* Paper. The witness checks the existence question only in its
stated finite model.

=== 10 claim-conclusion · Part 2, page 2, close of Section 2
The stated source inputs are a smooth four-dimensional manifold and an
untyped source-order symbol. The pointwise results show what a supplied
metric pairing and observer normalization buy in the adopted GR benchmark.
Deriving the metric and the observer structure from the source is still
open. Section 3 changes to a separate benchmark question and uses its own
assumptions. The shared idea is cancellation of a nonzero factor.
*Basis* Paper. The status of source recovery is explicitly open.

== Part 2 · The Dynamics coefficient

=== 11 dynamics-local-conventions · Part 2, page 2, Sections 3–3.1
The specific question is what equation follows once a supplied bulk
coefficient vanishes. The adopted model has a smooth four-dimensional,
time-oriented Lorentzian spacetime, signature $(-+++)$ and its
Levi-Civita connection. It uses length coordinates, $x^0 = c t$ in a
time-adapted chart, positive $c$ and $G$ and fixed $Lambda$. Fix an event
and indices $mu, nu$ in $0,1,2,3$. The slots $E,m,S$ then take the
component values $G_(mu nu), g_(mu nu), T_(mu nu)$. Unindexed $G$
is Newton’s constant. The scalar calculation quantifies over seven real
parameters $c, pi_("arg"), G, Lambda, E, m, S$ with $c != 0$,
$pi_("arg") != 0$ and $G != 0$. In that calculation the slots are
arbitrary reals. In the physical substitution $pi_("arg") = pi$.
*Basis* Paper. The tensor symbols, sign convention and specializations
are provided.

=== 12 eq-dynamics-action · Part 2, pages 2–3, Section 3.3, equation (7)
The physical reading of $A$ uses the adopted Einstein–Hilbert term with
fixed $Lambda$ and a specified matter action $S_m[g, psi]$. Thus
$S_("eff") = A integral_M dif^4 x sqrt(-g)(R-2 Lambda) + S_m[g, psi]$.
Here $M$ is the adopted spacetime, $R$ is scalar curvature and
$sqrt(-g)$ is the volume density formed with the Lorentzian metric
determinant. In the length-coordinate convention, $dif^4 x$ has units
of length to the fourth power and $R$ and $Lambda$ have inverse
length-squared units. With $c^3/G$ having mass per time units, the
gravitational term has action units and can be added to $S_m$.
*Basis* Paper. The action is an adopted input.

=== 13 dynamics-upstream · Part 2, pages 2–3, Section 3.3
The manuscript places (7) and the matter stress convention upstream of
the bulk coefficient. Its outline uses the density variation for the
curvature trace and $Lambda g_(mu nu)$, the curvature variation for the
Ricci contribution and the connection divergence, and compact support
of the inverse-metric variation to remove that divergence. Equation (9)
is the resulting bulk expression in the benchmark. It still takes
stationarity against arbitrary admissible variations to set the
coefficient to zero.
*Basis* Paper for the order and roles of the inputs. The two gaps in
applying this outline are located below at (9) and its stationarity step.

=== 14 eq-dynamics-stress · Part 2, page 3, Section 3.3, equation (8)
The inverse metric is the varied variable. Definition (8) uses
$T_(mu nu) = -2c/(sqrt(-g)) (delta S_m)/(delta g^(mu nu))$. Solving
for the derivative gives $-sqrt(-g) T_(mu nu)/(2c)$. On the matter
equations of motion this gives the coefficient of $delta g^(mu nu)$
from the matter action. This fixes the minus sign and the factor
$1/(2c)$ used later in $B$.
*Basis* Paper. Action stationarity and the ordinary use of a functional
derivative are part of the declared preparation.

=== 15 eq-dynamics-variation · Part 2, page 3, Section 3.3, equation (9)
The displayed first variation pairs the symmetric coefficient
$A(G_(mu nu)+Lambda g_(mu nu)) - T_(mu nu)/(2c)$ with the inverse-metric
test variation and positive volume density. The PDF identifies the
sources of the terms and cites Carroll for discarding the divergence
with compact support. From the PDF alone I can recover the bulk
expression as a stated benchmark input. To reconstruct its gravitational
signs and factors from (7), I had to supply the inverse-metric density
variation $delta sqrt(-g) = -(1/2) sqrt(-g) g_(mu nu) delta g^(mu nu)$
and the split $delta R = R_(mu nu) delta g^(mu nu) +
g^(mu nu) delta R_(mu nu)$. The latter contracted term is the
connection divergence. The first identity supplies
$-(1/2)R g_(mu nu) + Lambda g_(mu nu)$ in the bulk coefficient.
*Basis* Reviewer supplied for this explicit transition. The PDF tells
which terms arise and gives (9), but omits the identities that establish
those particular signs and factors. The declared prerequisites do not
identify them as adopted results. See finding-variation.md. This gap
concerns the reading path to the given coefficient. Its supplied scalar
algebra is intact.

=== 16 eq-dynamics-ratio · Part 2, page 2, Section 3.2, equations (3)–(4)
For the scalar slots set $A = c^3/(16 pi_("arg") G)$ and
$B = A(E+Lambda m) - S/(2c)$. Nonzero $c$, $pi_("arg")$ and $G$
make $A$ defined and nonzero. Nonzero $c$ makes $2c$ nonzero as well.
The relative strength $kappa = (1/(2c))/A$ becomes
$8 pi_("arg") G/c^4$ by multiplying by the reciprocal of $A$. Hence
$A kappa = 1/(2c)$.
*Basis* Paper. The cancellation conditions are given before division.

=== 17 eq-dynamics-equivalence · Part 2, page 2, Section 3.2, equations (5)–(6)
Use $A kappa = 1/(2c)$ to write $B=A(E+Lambda m-kappa S)$.
If $B=0$, nonzero $A$ forces the bracket to vanish. If
$E+Lambda m=kappa S$, the bracket is zero and $B$ is zero. Together
these yield the exact biconditional under the three nonzero hypotheses.
With the benchmark’s component interpretation and $pi_("arg")=pi$,
this reads $G_(mu nu)+Lambda g_(mu nu) =
(8 pi G/c^4) T_(mu nu)$ for the fixed component. Setting $Lambda=0$
removes just its metric term.
*Basis* Paper. The text reports retained compile and kernel replay
for the scalar result and leaves public proof acceptance unverified.

=== 18 dynamics-upstream · Part 2, page 3, after equation (9)
The paper invokes the fundamental lemma for stationarity against
arbitrary admissible smooth compactly supported symmetric inverse-metric
variations. The PDF supplies the independent test variations, a symmetric
coefficient and a positive density. This supports the conclusion that
the coefficient is zero as a distribution. To make the further
pointwise inference for the entire bulk tensor, I had to take the stress
field, hence the coefficient, to be continuous in the benchmark class.
A locally integrable coefficient alone is determined only almost
everywhere. Smoothness of the spacetime controls the geometric terms.
The displayed assumptions leave the relevant matter regularity implicit.
Once pointwise vanishing is established, (6) applies to each component
at each event in that class.
*Basis* Reviewer supplied for the pointwise step. The named lemma and
test class are provided. See finding-pointwise.md for the missing
regularity condition. The scalar biconditional stands on its own
premises.

=== 19 dynamics-scope · Part 2, page 3, close of Section 3.3
Compact support is the condition used to remove the divergence in this
bulk calculation. A finite boundary needs admissible boundary data,
a compatible boundary action and demonstrated cancellation. The
retained boundary algebra assumes cancellation. The full geometric
variation and use of the fundamental lemma retain separate formal
obligations. The action and stress convention belong to the adopted
GR benchmark. Recovering its action or equivalent dynamics from
independently specified Æther-flow source laws is open.
*Basis* Paper. The result supported by the delivered exact scalar
reasoning is the stated conditional equivalence.

== Review limits

This first reconstruction inspected the supplied reading files and the exact
ordered locators. The repaired steps above are attributable reader reasoning
for review. No independent Lean replay, underlying source or citation
audit, delivery profile check, or all-page layout acceptance was performed.
The PDFs name the earlier checks with their own scope. The draft source
and adoption of the benchmark remain outside this review.
