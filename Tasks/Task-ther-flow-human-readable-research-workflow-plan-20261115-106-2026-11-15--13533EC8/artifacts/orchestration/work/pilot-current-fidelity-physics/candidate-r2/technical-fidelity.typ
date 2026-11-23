#set text(lang: "en", size: 10.5pt)
#set page(margin: 0.85in)
#set par(justify: false)

= Technical fidelity of the observer rest-space projector pilot

Edition 507f9f7dfebc2ad9028def11f3a36fbb. Task TASK-20261115-13533EC8,
execution EXEC-20261115-1065D00E-R2, generation 2, round 2. The assigned
physics reviewer is pilot-current-fidelity-physics. The exact active
admission was captured at revision 465.

I compared all 19 positions in the current correspondence table with the
frozen reader package, the matched physics reader's preserved first account,
and the assigned scientific evidence. I inspected the mathematical content
of all five rendered candidate pages. The two copies of the matched first
review were byte-identical and marked defective. Its two reviewer-supplied
transitions are material to the delivered explanation of the Dynamics
coefficient. Both require a successor reading package.

== Projector statements and supporting evidence

The exact Lean declarations in RestSpace.lean, lines 15–30, quantify over
an implicit type $V$ with an additive commutative group and real module
structure. The explicit inputs are a real bilinear form $g$, $c$ in $bb(R)$,
and $u,v$ in $V$, with $0 < c$ and $g(u,u) = -c^2$. The definition in
RestProjectorModel.lean, lines 25–30, uses the ordered scalar $g(u,v)$.
Real bilinearity yields linearity in the second slot. The proof expands
$g(u,P(v))$, substitutes the negative normalization, and cancels the
nonzero $c^2$. The idempotence proof applies the same map to $P(v)$ and
uses that zero pairing. Both exact equalities retain every input and premise.
The first account followed these transitions from Part 1, equations (1)–(4)
and Part 2, equations (1)–(2). The term ordered refers to $u$ in the first
slot throughout.

The retained public formal record binds both typed exports to the original
frozen target and the same definition, candidate module, and run envelope.
The retained target match covers those two exports. The replay evidence
identifies the RestSpace module and the pinned Lean 4.34.0 kernel checker
with fresh replay. The transitive audit names Classical.choice, Quot.sound
and propext under the pinned policy. That record supplies no native-evaluation
extension. I compared these retained references and the declaration sources.
The current fidelity check did not launch Lean.

The concrete form on $bb(R) times bb(R)$ is bilinear by the displayed
coordinate formula. With $c=1$ and $u=(1,0)$, $g(u,u)=-1$ and
$P(a,b)=(0,b)$. Taking $(a,b)=(0,1)$ gives a fixed vector whose second
coordinate is one. RestSpace.lean, lines 32–47, supplies the witness
definition and admissibility and fixed-vector equalities. The nonvacuity
review supplies the explicit nonzero check. The mathematical results concern
an exact local identity even when the pairing is nonsymmetric or degenerate.
The GR interpretation specializes to a tangent space and a four-velocity.
Dimensionless metric components in length coordinates give the correction
the same units as $v$ because the two factors of velocity cancel $c^2$.
The pilot leaves global orthogonal slicing, image dimension, spatial-metric
positivity, measurement, clocks, and gravitational dynamics open. The
smooth four-dimensional source manifold and untyped source-order symbol
do not supply the adopted metric or observer normalization.

== Adopted Dynamics conventions and scalar calculation

The benchmark uses length coordinates, signature $(-+++)$, the
Levi-Civita connection, positive physical $c$ and Newton's constant $G$,
and fixed $Lambda$. One component at one event supplies the slots
$E,m,S$ from the Einstein tensor, metric and stress tensor. The formal
scalar statement in EinsteinEquation.lean, lines 9–45, has seven arbitrary
real inputs and nonzero $c$, $pi_("arg")$ and $G$. It admits the physical
specialization $pi_("arg")=pi$. With $A=c^3/(16 pi_("arg")G)$,
the ratio $(1/(2c))/A$ is $8 pi_("arg")G/c^4$. Thus
$B=A(E+Lambda m-kappa S)$. Cancelling the nonzero $A$ proves the forward
implication, and the vanishing bracket proves the reverse implication.
Setting $Lambda=0$ removes its metric term. The selected Dynamic candidate
has retained compile and replay evidence for these scalar statements.
Public proof acceptance remains unverified. The open geometric and analytic
duties lie upstream of the supplied pointwise scalar coefficient.

The adopted action matches Dynamics lines 34–42 and Action.lean, lines
7–18. The latter receives an integration functional, density, curvature
and a matter-action value. In the physical interpretation the metric and
matter fields are arguments of $S_(m)[g,psi]$. The integration volume has
length to the fourth power, curvature and $Lambda$ have inverse length
squared, and $c^3/G$ has mass per time. The product has dimensions of
action. The inverse-metric functional derivative defines the physical
stress normalization. MetricVariation.lean, lines 9–23, keeps the minus
sign and the factor $2c$. The corresponding bulk term on the matter
equations is $-frac(sqrt(-g) T_(mu nu) delta g^(mu nu),2c)$ with boundary
terms controlled by the assumed test class. The resulting $T_(mu nu)$ has
energy density units. Division by $2c$ then matches the units of the
gravitational bulk coefficient. A chosen matter model and the actual
on-shell integral representation remain explicit scientific obligations.

== Current defects in the reader's path

*Part 2, page 3, equation (9), correspondence d06.* The text names the
density and Ricci contributions and the compact support that removes the
connection divergence. The first reader supplied the identities for the
inverse-metric variation of the density and for the Ricci split of
$delta R$. The current source, pages and prerequisite list omit those
identities. The retained Dynamics passage gives the Ricci contraction, and
the Lean bulkCoefficient definition takes the resulting expression as
input. Equation (9) agrees with that expression when the missing
identities are supplied. To make the transition checkable, carry the
adopted curvature convention, state the density variation with its
negative half factor and the decomposition of $delta R$, and identify
the contracted connection variation as a divergence for this connection.
The density term then gives $-(1/2)R g_(mu nu) + Lambda g_(mu nu)$.
Smooth variations compactly supported in the interior remove the boundary
flux. A precise imported variation identity with those conventions and
conditions can supply the same reading dependency.

*Part 2, page 3, following equation (9), correspondence
d07-fundamental-lemma.* The displayed premise assumes stationarity for
arbitrary admissible smooth compactly supported symmetric inverse-metric
tests. The text invokes the lemma to claim pointwise vanishing. A
locally integrable symmetric bulk coefficient pairs to zero as a
distribution on the interior domain covered by the test variations.
Smoothness of the adopted metric controls the curvature terms. The
specified matter action and stress definition leave the regularity of
the stress field unstated. The first reader supplied continuity to pass
to every interior point. State continuity of the bulk coefficient or of
the stress field on the test domain, or keep the bulk inference at its
distributional scope and explain the hypothesis required for a pointwise
specialization. The formal scalar result retains its original assumptions
in either case.

Both findings concern the explanation of the adopted benchmark. The
finite-boundary Lean statement assumes flux cancellation for each
admissible variation. A finite-boundary model requires its own data,
boundary action and verified cancellation. Source derivation of GR
dynamics remains open.

== Recheck of the matter-action notation

The preserved prior defect identified the matter arguments in the
subscript on the predecessor's Part 2, page 2. In the current source at
lines 110 and 115, the explicit notation is #raw("S_(m)[g,psi]").
On the current Part 2, page 2, Section 3.3 prose and equation (7), the
subscript is only $m$ and the bracketed $g,psi$ arguments sit on the
baseline. The current matched first account correctly identifies the
functional and its arguments. Lines 160–161 of its editable first note use
#raw("S_m[g, psi]"), the previously flagged ungrouped source pattern. This
is a source-level formatting issue in the saved reconstruction itself.
Use the explicit grouping in any successor note and preserve the first
note as evidence. The checked glyph repair applies to the candidate PDF.

== Record and handoff limits

The saved review and check files identify the exact package, paired
reconstruction, coverage, evidence and correction versions. The prior
result register records private draft distribution for both projector
results. The current two review findings leave the reader acceptance
pending. These observations cover scientific correspondence, the
identified glyph recheck and review-side checks. Qualified visual
acceptance, publication and external distribution have their own owners.
