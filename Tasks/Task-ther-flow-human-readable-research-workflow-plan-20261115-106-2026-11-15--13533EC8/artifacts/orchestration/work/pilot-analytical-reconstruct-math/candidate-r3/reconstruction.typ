#set page(paper: "a4", margin: 21mm)
#set text(size: 11pt)

= Independent reconstruction of the observer rest-space projector pilot

First assessment for round 3 of the human-readable workflow, Task
#raw("TASK-20261115-13533EC8"), execution #raw("EXEC-20261115-1065D00E-R2"),
generation 2, admission revision 573. The assigned reader is the
physics-mathematics researcher, native assignment
#raw("pilot-analytical-reconstruct-math"). The assessed research edition is
#raw("d5da9fef2774ae5af5cf70d8e7767f07") of
#raw("observer-rest-projector-pilot"). The candidate identifies
#raw("pilot-analytical-layout-builder") as its producing owner. The PDFs
credit Alexander Samuel Ricciardi and carry the revision date 15 November 2026.

== Reading context and result

I received a fresh native start with the role instructions, then the manager's
dispatch for this exact package. I had no prior reading of the assessed edition
or its derivation. The required repository overview supplied general project
orientation. For the argument I used the profile, guide, declared prerequisite,
two PDFs and neutral locators from the approved package. The frozen memory packet
was empty. Current dispatch and a read-only capture of the active admission bind
the context and native identity. Settings equality is recorded by native
inheritance, with no resolved model or effort value returned separately. I had
no drafting discussion, author explanation, source derivation, proof map,
worked answer or other reader's assessment before recording this account.

The reader profile names gravitation and mathematical-physics researchers and
referees. Its prerequisite supplies real linear and scalar algebra, standard
relativistic tensor notation, action stationarity and compact support. It
points to Part 1, Sections 1 and 2 for setup and ordered cancellation. It
requires no external reading. I read the guide and prerequisite, then read
Part 1 from page 1 to page 2 and Part 2 from page 1 to page 4. I used PyMuPDF
1.28.2 to read the text and inspected the rendered pages for equations, indices
and navigation. The ordered coverage table copies all 19 neutral locators.
In the following account, anchor numbers carry that table's order and the
prose follows the actual section order of the PDFs.

The printed next and previous filenames identify Part 2 and Part 1 respectively.
The PDFs share an edition and work directory and point to the guide in the
edition's source directory. The guide's reciprocal relative paths resolve to
the named edition directory in the checkout. At this review checkpoint the
ordered table supplies the two staged candidate files in those same positions.
The part-specific reference lists supply the edition's references without
requiring a visit to another paper to recover either argument. Reading the
staged package establishes this path through the candidate. Installation at
the named destination is a later operation.

All 19 assessed transitions and scope statements were recoverable from the
PDFs using the declared preparation. The basis of each row is the paper.
In particular, Part 2 identifies Stokes' theorem and gives the support
condition for its application. The local test-function argument on pages 3–4 supplies the pointwise inference.
The result of this first reading is #raw("passed").

== Part 1. Ordered orthogonality

*Anchor 1, Part 1, p. 1, Abstract.* The paper asks how a chosen observer
direction can define a rest projection at one point, conditional on an
available pairing and a normalized observer. It isolates the reason a
correction along the observer direction removes one ordered pairing, then
uses the vanishing pairing to explain why a second application leaves the
first output fixed. A real example shows that the premises are realizable
and the image can contain a nonzero vector. The abstract announces a second
calculation inside the adopted Dynamics benchmark, where an already specified
bulk coefficient yields a field-equation component by scalar cancellation.

*Anchor 2, Part 1, p. 1, Section 1.* The general algebra uses a real vector
space $V$ and a real bilinear map $g: V times V -> bb(R)$. It works at a single
point for arbitrary dimension subject to the stated premises, including forms
that are nonsymmetric or degenerate. The observer vector $u$ stays in the
first slot throughout. In the adopted relativistic application $V$ is a
tangent space, $u$ is a normalized observer four-velocity and $g$ is the
supplied metric. The source proposal leaves the recovery of those data open.

*Anchor 3, Part 1, p. 1, Eq. (1).* Choose $u in V$ and $c in bb(R)$ with
$c > 0$ and $g(u,u) = -c^2$. Positivity gives $c^2 != 0$ for both the definition
and the cancellation. The negative sign supplies the contribution that cancels
the initial pairing.

*Anchor 4, Part 1, p. 1, Eq. (2).* For each $v in V$ the map adds a multiple
of the same $u$. The coefficient is $g(u,v)/c^2$, so the scalar that selects the
correction uses exactly the ordered slot that the calculation will test.
$ P(v) = v + (g(u,v)/c^2) u. $

*Anchor 5, Part 1, pp. 1–2, Section 2, Eqs. (3)–(4).* Holding the first
argument fixed, linearity in the second slot expands the pairing. In its
second term, $g(u,u) = -c^2$ cancels the nonzero factor $c^2$ in the denominator.
$ g(u,P(v)) = g(u,v) + (g(u,v)/c^2) g(u,u) = g(u,v) - g(u,v) = 0. $
The conclusion is the ordered equality for every $v$. The opposite slot
does not enter the derivation. The resulting zero coefficient is what Part 2
needs for the second application.

*Anchor 6, Part 1, p. 2, Section 3, Eqs. (5)–(6).* For $V = bb(R)^2$ take
$g(x,y) = -x_1 y_1 + x_2 y_2$, $c=1$, and $u=(1,0)$. Each slot is linear
with the other held fixed and $g(u,u)=-1=-c^2$. For $v=(a,b)$ the ordered
pairing $g(u,v)$ is $-a$, so adding $-a$ times $u$ gives $P(a,b)=(0,b)$.
$P(0,1)=(0,1)$ is a fixed vector whose second coordinate establishes it is
nonzero. This is an admissible example and witness for a nontrivial image.
The general image dimension lies outside the example's scope.
Part 1's final paragraph directs the reader to Part 2, Section 1. The general
calculation in Section 2 supplies the required identity. The two-dimensional
witness establishes nonvacuity.

== Part 2. Idempotence and physical interpretation

*Anchor 7, Part 2, p. 1, Section 1, Eqs. (1)–(2).* The new part restates
the one-point premises and the same rule $P$. It identifies Part 1,
Section 2 and repeats its cancellation under the same $V,g,c,u$ for the
given $v$. The formula applies again with $P(v) in V$ as input. The
correction coefficient is now $g(u,P(v))/c^2 = 0$, so the second output
equals the first.
$ P(P(v)) = P(v) + (g(u,P(v))/c^2)u = P(v). $
Idempotence is exact for all inputs in the same premises, without introducing
a new hypothesis at the part boundary.

*Anchor 8, Part 2, p. 1, Section 2, first paragraph.* In the GR reading the
event's tangent space carries the metric with signature $(-+++)$ in coordinates
of length. Its metric components are dimensionless. Both $u$ and the speed
of light $c$ have dimensions of velocity, so $g(u,v)$ has units of velocity
times the units of $v$. The factor $1/c^2$ and the subsequent multiplication
by $u$ return the units of $v$. This is a dimensional reading of the physical
application. The algebra has real vectors and scalars as its objects.

*Anchor 9, Part 2, p. 1, Section 2, second paragraph.* The two results use
only the ordered pairing and normalization at one point. They permit
degeneracy and arbitrary dimension within the premises. They require no
connection, boundary data, selected spacetime solution or evolution equation.
Global hypersurface orthogonality, the dimension of the general image, a
positive spatial metric, laws for clocks and measurement, and gravitational
dynamics lie outside the demonstrated result.

*Anchor 10, Part 2, p. 2, Section 2, concluding paragraph.* The paper describes
retained checks of the two conditional projector identities. The physical
Æther-flow starting data are a smooth four-dimensional manifold and an untyped
source-order symbol. Connecting those data to the metric and observer
structure used in the projector is still an open source-recovery problem.
The Dynamics example starts from a different adopted premise and does not
depend on the projector. Both examples clarify consequences of assumptions
already supplied inside the benchmark.

== Part 2. The Dynamics coefficient

*Anchor 11, Part 2, p. 2, Section 3.1.* Adopt a smooth, four-dimensional,
time-oriented Lorentzian spacetime with signature $(-+++)$ and the
Levi-Civita connection. The coordinate units are length, with $x^0=c t$
in a time-adapted chart. The physical benchmark takes $c>0$, $G>0$, a fixed
$Lambda$ and the usual $pi$. At a fixed point and a fixed pair of indices
$mu,nu$ in $0,1,2,3$, the scalar slots $E,m,S$ receive the respective values
$G_(mu nu), g_(mu nu), T_(mu nu)$. Here $G$ without indices is Newton's
constant, distinct from the Einstein tensor. The equivalence itself is over
seven real parameters $c,pi_"arg",G,Lambda,E,m,S$, with $c$, $pi_"arg"$ and $G$
all nonzero. The formal scalar slots are arbitrary, and the identification
with components belongs to the application.

*Anchor 16, Part 2, p. 2, Section 3.2, Eqs. (3)–(5).* The definition
$A=c^3/(16 pi_"arg" G)$ has nonzero numerator and denominator. Also $2c != 0$.
These nonzero factors make the ratio of the matter coefficient to $A$ well defined.
$ kappa = (1/(2c))/A = (1/(2c)) (16 pi_"arg" G/c^3) = 8 pi_"arg" G/c^4. $
The identity $A kappa = 1/(2c)$ permits $B=A(E+Lambda m)-S/(2c)$ to be
rewritten as $A(E+Lambda m-kappa S)$.

*Anchor 17, Part 2, p. 2, Section 3.2, Eq. (6) and the following paragraph.*
If $B=0$, cancellation of the nonzero $A$ gives $E+Lambda m=kappa S$.
Conversely the equality makes the factored bracket zero, hence $B=0$.
After the benchmark identifies the slots and replaces $pi_"arg"$ by $pi$,
this is the fixed-component relation
$ G_(mu nu) + Lambda g_(mu nu) = (8 pi G/c^4) T_(mu nu). $
At $Lambda=0$ only the cosmological term drops. The equivalence starts from
$B$ and identifies the implication of its vanishing. Section 3.3 is where
the adopted geometric and variational argument supplies $B=0$. The PDF
reports compile and kernel replay evidence for the scalar calculation
and leaves public formal-proof acceptance unverified.

*Anchor 13, Part 2, pp. 2–3, Section 3.3, opening through the divergence
argument.* The second argument starts from the adopted Einstein–Hilbert
and matter actions in the benchmark geometry. It requires the geometric
variation of the chosen action, removal of its divergence against the
volume density and an interior stationarity inference. These are the
upstream premises and calculations for vanishing of the coefficient.
The scalar factorization of Section 3.2 uses the coefficient after this
step and does not supply any of those geometric ingredients.

*Anchor 12, Part 2, pp. 2–3, Section 3.3, Eq. (7) and units paragraph.*
At the benchmark value of $pi_"arg"$ the adopted action is
$ S_"eff"[g, psi] = A integral_M dif^4 x sqrt(-g) (R-2 Lambda) + S_m[g,psi]. $
The scalar curvature is $R$ and $sqrt(-g)$ is the density from the
Lorentzian metric determinant. The coordinate volume has units $L^4$.
Both $R$ and $Lambda$ have units $L^(-2)$, and $c^3/G$ has mass per time.
The prefactor times the integrated curvature therefore carries action units,
as does $S_m$.

*Anchor 14, Part 2, p. 3, Section 3.3, Eq. (8) and following paragraph.*
The stress convention is defined by the derivative of the matter action
with respect to the inverse metric. With the matter fields on their
equations of motion this contributes the negative bulk term
$ -sqrt(-g) T_(mu nu) delta g^(mu nu)/(2c). $
The coefficient, sign and factor of $c$ follow by solving the displayed stress
definition for that functional derivative. This gives the matter term used in
$B$, with units and index placement belonging to the adopted conventions.

*Anchor 15, Part 2, p. 3, Section 3.3, determinant and curvature identities
through Eq. (9).* In the inverse-metric variation, varying the inverse
relation changes the density variation to
$ delta sqrt(-g) = -(1/2) sqrt(-g) g_(mu nu) delta g^(mu nu). $
With $Lambda$ fixed, this contributes $(-R/2+Lambda)g_(mu nu)$
after factoring out the density and variation. The paper adopts
$[nabla_mu,nabla_nu]V^rho=R^rho_(sigma mu nu)V^sigma$
and $R_(mu nu)=R^rho_(mu rho nu)$. Varying the curvature contraction
adds $R_(mu nu) delta g^(mu nu)$ and $g^(mu nu) delta R_(mu nu)$.
The displayed Levi-Civita Ricci variation has two covariant derivatives of
the connection variation. Metric compatibility brings the metric through
those derivatives and packages the contraction as $nabla_rho W^rho$,
with $W$ linear in the displayed connection variations. The latter depend
locally on the metric variation and first derivatives. For smooth interior
compact support, $W$ vanishes near the boundary as well. Stokes' theorem then
sets the volume integral of the divergence to zero, which is the boundary
removal used in this calculation. Adding the Ricci and density terms gives
$G_(mu nu)+Lambda g_(mu nu)$, where
$G_(mu nu)=R_(mu nu)-(R/2)g_(mu nu)$. The matter term from Eq. (8) yields
the symmetric coefficient
$ A(G_(mu nu)+Lambda g_(mu nu))-T_(mu nu)/(2c) $
paired with $delta g^(mu nu)$ and the positive density in Eq. (9).

*Anchor 18, Part 2, pp. 3–4, Section 3.3, the paragraphs after Eq. (9).*
Stationarity is for admissible smooth symmetric inverse-metric variations
of compact support in the interior, with each independent component locally
testable by arbitrary scalar functions. Suppose the coefficient is continuous
and a component is nonzero at a covered point. On a small neighborhood its
sign stays fixed. In that component choose a nonnegative nonzero smooth bump
supported there. For an off-diagonal component repeat the bump in the
transposed slot. Symmetry preserves the test and introduces a positive factor
of two for that component. Since the density is strictly positive, the
contraction integrates to a nonzero value with the component's sign,
contradicting stationarity. The pointwise coefficient thus vanishes on the
covered interior, giving the premise of Eq. (6) for each pair of components.
For locally integrable coefficients the same admissible tests first give
distributional vanishing of the density-weighted coefficient. Smooth
positivity of the density allows division in the distributional statement.
This yields an almost-everywhere conclusion, with a pointwise statement for
a chosen representative requiring more justification.

*Anchor 19, Part 2, p. 4, Section 3.3, final paragraphs.* The classical argument
is a conditional covered-interior result. The full geometric variation and
fundamental-lemma step retain their own formal obligations. A finite boundary
requires allowed boundary data, a compatible boundary action and a demonstration
that boundary terms cancel. The noted boundary algebra assumes that
cancellation. Recovery of the adopted action or an equivalent dynamics
from independent Æther-flow laws remains open.

== Version and review evidence

The attached JSON records the exact candidate, admission, dispatch, PDFs and
neutral anchors. Part 1 is bound to
#raw("ac39bbfb380e3267aad2277f0621362cc2896d7ee0b3cba2f3b94ab80bc2f140").
Part 2 is bound to
#raw("f4cb184bfaf111d18be28f5654d0749764d60d2735c33353f9b398429f8d6906").
The neutral locators bind the delivered composition to
#raw("51746988b4881984773065fa671abe2b85ad656c92bc92f649c5fdac89cce260").
Source versions in the neutral locator spans are provenance only. The
reading used the delivered PDFs.
The SHA-256 of the guide is
#raw("0e7af69bac9f32167a2ddca705fef3af4f85035a25ac42402f7896a6c6905b3b").
The SHA-256 of the prerequisite text is
#raw("48aa86dc2114255fe91807cb60af530d0b4a997e6c296ed328851acd6bf5a218").

The project-local communication parent
#raw(".agents/skills/communication/SKILL.md") was read in full, with SHA-256
#raw("254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e").
The unchanged specialization
#raw(".agents/skills/communication-physics-writing/SKILL.md") was read in
full at its original pin
#raw("867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87").
Then I read the installed references #raw("lean-typst-publication.md") and
#raw("human-readable-v2.md") in that specialization's #raw("references")
directory, respectively at
#raw("33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4") and
#raw("e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c").
The bounded reconstruction section is lines 51–94 of
#raw("human-readable-packets-v2.md"), source pin
#raw("4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c").
The exact dispatched rubric copy has SHA-256
#raw("b96e1fda9af9289aa22ea48687e1692352e9c1a9392a55655a6145ec46dc7e43").
The dispatch also binds the rubric-origin and inheritance evidence. The
collaboration board's start, shared-interface and first-candidate checkpoints
returned no permitted unread items before this first record.

This assessment is limited to reconstruction by the assigned AI reader. The
proof and manuscript assertions were read in the paper. Current technical
comparison, formal-proof acceptance, qualified layout acceptance and
installation retain their own evidence and owners.
