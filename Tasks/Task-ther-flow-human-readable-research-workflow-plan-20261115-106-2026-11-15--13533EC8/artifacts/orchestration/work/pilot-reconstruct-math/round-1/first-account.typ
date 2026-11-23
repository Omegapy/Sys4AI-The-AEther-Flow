#set page(paper: "us-letter", margin: 0.85in)
#set text(size: 10.5pt)
#set par(justify: false, leading: 0.65em)

= Independent mathematical reconstruction

Observer rest-space projector. Edition 585742a401ec4a27a9ea90fd7c9778d1.
Assignment pilot-reconstruct-math, generation 2, round 1. First account for
the frozen review package, written before scientific comparison.

== Part 1 · Ordered orthogonality

=== 01 · Question and result in the abstract

At one event, the question is what follows for a given ordered bilinear pairing
and a velocity with a fixed negative normalization. A correction parallel to
the velocity makes the ordered pairing vanish for every input. The second part
uses that identity to show the correction stops after one application. The
two-dimensional witness gives a model with a nonzero fixed vector. The abstract
also distinguishes the Dynamics example, whose starting coefficient comes from
the adopted variational benchmark. [Part 1, p. 1, abstract]

=== 02 · Objects and assumptions

Fix a real vector space $V$, a real bilinear form $g: V times V -> RR$, a
positive real $c$, and a vector $u$ satisfying the stated normalization. The
statement ranges over every $v in V$ at the same point. The pair is ordered
with $u$ occupying the first slot. The allowed $g$ includes nonsymmetric
and degenerate forms whenever the chosen $u$ satisfies the premise. The GR
benchmark supplies the pairing and normalization. [Part 1, p. 1, §1]

=== 03 · Normalization and denominator

Equation (1) gives $c > 0$ and $g(u,u) = -c^2$. Thus $c^2 != 0$.
The negative sign makes the contribution of the added multiple of $u$ cancel
the original pairing. The choice of $u$ and the equality are common premises
of both projector identities. [Part 1, p. 1, §1, Eq. 1]

=== 04 · Correction along the observer

Equation (2) defines $P: V -> V$ by adding a multiple of the given $u$:
$
 P(v) = v + frac(g(u,v), c^2) u.
$
The coefficient is the ordered scalar $g(u,v)$ divided by the same squared
speed used in the normalization. This is the definition whose first
application sets the input to the second. [Part 1, p. 1, §1, Eq. 2]

=== 05 · Ordered orthogonality

Holding $u$ in the first slot, apply linearity in the second slot to $P(v)$:
$
 g(u,P(v)) = g(u,v) + frac(g(u,v), c^2) g(u,u)
            = g(u,v) - frac(g(u,v), c^2) c^2 = 0.
$
The last cancellation uses $c^2 != 0$. The equality is pointwise and exact
for every $v$ under the hypotheses. The pairing order matters because the
form can lack symmetry. [Part 1, pp. 1–2, §2, Eqs. 3–4]

=== 06 · Nonvacuity and a fixed vector

Choose $V = RR^2$, $g(x,y) = -x_1 y_1 + x_2 y_2$, $c=1$, and
$u=(1,0)$. Holding either slot fixed leaves a linear function of the other.
Here $g(u,u)=-1=-c^2$ and $c>0$. For $v=(a,b)$ the pairing is $-a$ and the
added vector is $(-a,0)$, so $P(a,b)=(0,b)$. In particular $P(0,1)=(0,1)$
and $(0,1)$ is nonzero by its second coordinate. The example establishes
that the assumptions are realized and that a nonzero fixed vector is
possible. The paper attributes the admissibility and fixed-vector
equalities to retained Lean evidence and the nonzero-vector argument to
retained scientific review. [Part 1, p. 2, §3, Eqs. 5–6]

== Part 2 · Idempotence and the Dynamics coefficient

=== 07 · The dependency and its second application

Part 1, §2 supplies $g(u,P(v))=0$. Part 2, §1 restates the same
$V,g,c,u$, including the normalization, and repeats the cancellation
with $c^2 != 0$. The definition then applies with $P(v) in V$ as the
input. Its new coefficient is $g(u,P(v))/c^2 = 0$, so
$
 P(P(v)) = P(v) + frac(g(u,P(v)), c^2) u = P(v).
$
All outputs of the first application are fixed by the second. This uses the
general ordered identity, independent of the witness. The Part 1 closing
cross-reference and Part 2 opening cross-reference lead to the same
argument. [Part 1, p. 2, §3 closing paragraph. Part 2, p. 1, §1, Eqs. 1–2]

=== 08 · Relativistic interpretation and units

In the adopted GR setting the inputs are the tangent space at an event and
the observer four-velocity $u$. The paper uses signature $(- + + +)$ and
length coordinates, with dimensionless metric components. Then $u$ and $c$
have velocity units, and $g(u,v)$ has velocity units times the units of $v$.
Dividing the scalar by $c^2$ and multiplying by $u$ gives the same units as
$v$. This dimensional reading applies to the benchmark interpretation of
the real vector-space identities. Ellis and van Elst supply the cited
relativistic context. [Part 2, p. 1, §2, first paragraph]

=== 09 · Local scope and physical limits

The two identities use the ordered form and normalization at one event. The
algebra permits arbitrary dimension subject to the premises. Metric
nondegeneracy, a connection, boundary data, an evolution law and a selected
spacetime solution lie outside its hypotheses. Global hypersurface
orthogonality, the dimension of the general image, positivity of an induced
spatial metric, clock and measurement laws, and dynamics each require
separate arguments. [Part 1, p. 2, §3. Part 2, p. 1, §2]

=== 10 · The source question remains open

The paper assigns the identities to the adopted GR benchmark and describes
the retained review as covering their hypotheses and pointwise conclusions.
The physical Æther-flow proposal starts with a smooth four-dimensional
source manifold and an untyped source-order symbol. A source-to-GR
reconstruction would have to supply a metric and the observer structure used
for the projector. The paper leaves that step open. [Part 1, p. 1, §1
closing paragraph. Part 2, p. 2, opening continuation of §2]

=== 11 · Dynamics conventions and two uses of the scalar slots

The Dynamics interpretation fixes a smooth, time-oriented four-dimensional
Lorentzian spacetime with signature $(- + + +)$ and its Levi-Civita
connection. Coordinates have length units and $x^0 = c t$ in a time-adapted
chart. Here $c>0$, Newton's constant $G>0$, and $Lambda$ is fixed. At one
point and one pair $mu,nu in {0,1,2,3}$ the scalars $E,m,S$ stand for the
components $G_(mu nu), g_(mu nu), T_(mu nu)$, respectively. In the
standalone algebra $c, pi_"arg", G, Lambda, E, m, S$ are real,
with the three nonzero hypotheses $c != 0$, $pi_"arg" != 0$, $G != 0$.
The slots $E,m,S$ are arbitrary there. The physical specialization chooses
$pi_"arg" = pi$. [Part 2, p. 2, §§3–3.1]

=== 16 · Prefactor, coefficient and ratio

Equation (3) specifies $A = frac(c^3,16 pi_"arg" G)$ and
$B=A(E+Lambda m)-frac(S,2c)$. Both the numerator and denominator in $A$
are nonzero under the three scalar hypotheses. Also $2c != 0$. Thus the
ratio in Eq. (4) is defined and equals
$
 kappa = frac(frac(1,2c),A)
       = frac(1,2c) frac(16 pi_"arg" G,c^3)
       = frac(8 pi_"arg" G,c^4).
$
In particular $A kappa = frac(1,2c)$. This is the equality that allows
the stress term to enter the same bracket as the curvature terms.
[Part 2, p. 2, §3.2, Eqs. 3–4]

=== 17 · Exact scalar equivalence and its specialization

Substitution of the ratio gives $B=A(E+Lambda m-kappa S)$ in Eq. (5).
When $B=0$, cancel the nonzero $A$ and rearrange to get
$E+Lambda m=kappa S$. Conversely that equality sets the bracket and hence
$B$ to zero. Part 2, Eq. (6) states this equivalence for the fixed
component. Substituting the benchmark values gives
$G_(mu nu)+Lambda g_(mu nu)=(8pi G/c^4)T_(mu nu)$. Setting $Lambda=0$
removes the cosmological term. The PDF reports a Lean compile and kernel
replay for the scalar equivalence and leaves public formal-proof acceptance
unverified. [Part 2, p. 2, §3.2, Eqs. 5–6 and the paragraph below]

=== 13 · How the reader reaches the upstream premise

The question at the start of §3 is conditional on a specified bulk
coefficient. Section 3.3 then describes where that coefficient comes from
in the adopted benchmark. This is a separate reasoning chain from the
projector, and the scalar cancellation needs the result of this chain only
when the fixed-component equality is used as a stationarity consequence.
The chain runs through the action, inverse-metric stress convention, bulk
variation and pointwise inference. [Part 2, p. 2, §§3 and 3.3 opening]

=== 12 · Adopted action and dimensions

The paper adopts the Einstein–Hilbert gravitational term and a specified
matter functional $S_m[g,psi]$, where $psi$ represents the matter fields.
With $pi_"arg" = pi$ it writes
$
 S_"eff"[g,psi] = A integral_M d^4 x sqrt(-g) (R-2 Lambda) + S_m[g,psi],
$
where $M$ is the adopted manifold, $R$ is scalar curvature and $sqrt(-g)$
uses the Lorentzian metric determinant. The coordinate volume carries length
to the fourth power, $R$ and $Lambda$ carry inverse length squared, and
$c^3/G$ has mass per time units. Thus the gravitational action has mass
times length squared per time, the action units shared by $S_m$.
[Part 2, pp. 2–3, §3.3, Eq. 7 and the dimensional check]

=== 14 · The inverse-metric stress definition

Equation (8) defines
$
 T_(mu nu) = -frac(2c,sqrt(-g)) frac(delta S_m,delta g^(mu nu)).
$
Solving this definition for the derivative gives the matter coefficient
$-sqrt(-g) T_(mu nu)/(2c)$ multiplying $delta g^(mu nu)$ on the
matter equations of motion, as the paper states. The sign and $2c$
factor are therefore fixed before putting matter together with the
gravitational bulk variation. [Part 2, p. 3, §3.3, Eq. 8]

=== 15 · Combining the bulk variation

The delivered outline assigns the curvature trace and $Lambda g_(mu nu)$
terms to the variation of the volume density. Varying $R$ contributes
the Ricci term and a divergence from the varied connection. The trace
and Ricci terms give the Einstein tensor in the bulk coefficient shown
in Eq. (9). Compact support of the inverse-metric variation lets the
benchmark discard the divergence in this bulk calculation. Carroll is
cited beside this step. With the matter sign above, Eq. (9) is
$
 delta S_"eff" = integral_M d^4 x sqrt(-g)
   [A(G_(mu nu)+Lambda g_(mu nu))-frac(T_(mu nu),2c)] delta g^(mu nu).
$
Here the bracket is symmetric and is paired with the symmetric
inverse-metric variation against positive volume density. The paper supplies
the contribution of each variation and the resulting bracket at outline
depth. It identifies the full geometric variation as a separate formal
obligation. [Part 2, p. 3, §3.3, text before Eq. 9 and Eq. 9]

=== 18 · Stationarity supplies zero componentwise

The stationarity premise applies to arbitrary admissible smooth,
compactly supported symmetric inverse-metric variations. The paper
states that the fundamental lemma takes the resulting vanishing
integral for every such test variation to pointwise vanishing of the
symmetric coefficient. The positive density and the matching symmetry
are the pairing conditions given with Eq. (9). This application
supplies $B=0$ at each point and for each component pair, which is
where Eq. (6) enters the benchmark derivation. The use of the lemma
retains its stated separate formal obligation. [Part 2, p. 3, §3.3,
paragraph immediately after Eq. 9]

=== 19 · Boundary and recovery scope

The compact-support argument is the bulk case. A finite-boundary
calculation requires its own admissible data, compatible boundary
action and demonstrated cancellation. The paper identifies cancellation
as a hypothesis in the retained boundary algebra. The independent
Æther-flow source laws needed to recover the action or equivalent
dynamics remain open. [Part 2, p. 3, §3.3 closing paragraphs]

== Reading basis and provenance

I used both actual PDFs in their assigned order, the edition guide, the
professional profile, the delivered prerequisite note and the bounded
independent-reconstruction rubric. The staged ordered PDF table provided
the two files matching the filenames in the guide and the printed next
and previous directions. The guide specifies the final edition
directory and the local location of the full reading guide. Part 1
contains the complete ordered calculation and witness. Part 2 restates
its premises before idempotence, then introduces new benchmark conventions
before the separate scalar argument. The account follows physical reading
order. The closed coverage table preserves the exact ordered locator
positions, including both uses of the upstream heading.

Every row uses the relevant PDF as its exact source. The declared
background is real linear algebra, scalar algebra, tensor notation,
action stationarity and compact support. Part 2 gives the particular
bulk formula, identifies the fundamental lemma and states its
application conditions. The mathematical account follows those delivered
steps without a reviewer repair or an extra reading prerequisite.
The assessment covers that explanatory depth. It leaves the full
geometric variation, formal use of the fundamental lemma, finite-boundary
cancellation and source recovery at the statuses stated in the PDFs.

This was the first exposure to the assessed argument on this native
assignment. I received the exact package after the joint dispatch and
read it before any author, technical or peer assessment. I independently
read both assigned role files and acknowledged their exact versions
before dispatch. The active admission was captured at revision 352.
The original dispatch records the observed running launch, clean native
start, inherited settings and bound context. No external source was
needed for the reading.

The package SHA-256 is
#raw("214c28389b008726c6ed3dfd5b523c5b98bf393492b3f44e3a1d9e4e14320cfb").
The PDF SHA-256 values in reading order are
#raw("e93e4f9175baee0b0457f0389260d6a1d03f5680e3f37d39c486137dcec597e1")
and #raw("672d63e751a3af9fbe27d7b5ab046e2d4333a10d41bea6732a102e2721787a71").
The installed reading window and reconstruction-anchor interface supplied
both PDFs and every positional locator. PDFKit supplied all five page
texts and Poppler renders were read to confirm equations, references
and printed navigation. Those observations support this reading account.

The installed scientific writing chain was read in this order.

- #raw(".agents/skills/communication/SKILL.md") \
  #raw("254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e")
- #raw(".agents/skills/communication-physics-writing/SKILL.md") \
  #raw("867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87")
- #raw(".agents/skills/communication-physics-writing/references/lean-typst-publication.md") \
  #raw("33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4")
- #raw(".agents/skills/communication-physics-writing/references/human-readable-v2.md") \
  #raw("e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c")
- #raw(".agents/skills/communication-physics-writing/references/human-readable-packets-v2.md") \
  #raw("4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c") \
  The scope was lines 51–94, the complete independent reconstruction
  section. Its extracted, delivered copy has SHA-256
  #raw("b96e1fda9af9289aa22ea48687e1692352e9c1a9392a55655a6145ec46dc7e43").

The specialization and successor matched the exact publication-policy pins.
The adapter and successor are project additions. The scoped assignment,
registered dispatch and exact reader evidence followed the writing chain.
The authorized change boundary was this first review and its local supporting
records.
