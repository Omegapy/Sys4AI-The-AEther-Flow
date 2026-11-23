#set page(paper: "a4", margin: 21mm)
#set text(size: 11pt)

= Technical fidelity of the observer rest-space projector pilot

This technical assessment retains the first comparison at revision 591
and rechecks the historical pointwise regularity finding under the exact
material rebind at revision 599. It covers round 3 of
#raw("PILOT-INDEPENDENT-REVIEW"), Task #raw("TASK-20261115-13533EC8"),
execution #raw("EXEC-20261115-1065D00E-R2"), generation 2. The assigned
physics-mathematics reviewer is #raw("pilot-analytical-fidelity-math"), native
actor #raw("/root/human_readable_manager_g2/pilot_analytical_fidelity_math").
The exact active admission at revision 599 is saved in this review's owned
directory with mode 0600. The baseline, current edition, role pair, and
matched original reconstruction carry the same digests as at revision 591.

The technical reading used the staged two-part edition
#raw("d5da9fef2774ae5af5cf70d8e7767f07"), including its declared reader
prerequisites, the selected part builds and page images, the native exposition,
the current typed author maps, and the linked scientific and formal sources.
It compares only the original paired mathematical reader's record, SHA-256
#raw("3d3836040fe90e14db57daa3cdf265956316d5b8e3997256c3af0f38e0c7fde2"),
and its editable note, SHA-256
#raw("3db91ca5b5e54335b94c2263601d29c07bfbbce49ce1db38879d05e27d5ec7cc").
The recorded canonical copy is byte-identical. The record identifies an
earlier clean, first reconstruction at revision 573 by a distinct native
actor. My own clean reservation had role-preparation context and then the
manager's bounded dispatch after this matched account existed. I opened no
other first reconstruction or verdict. Exact inheritance is recorded by
the native dispatch evidence. The actual effective model and effort strings
were not returned as separate observations.

The staged candidate and the matched reconstruction both reopened through
the installed typed reader with this assignment's fit. Each of the 19 items
in the argument map, correspondence map and reconstruction names the same
exact locator and position. All 19 reconstruction rows cite the paper and
carry no supplied repair. I checked 15 distinct mapped support files and
68 dependency rows against their recorded digests. I read the staged renders
of both parts, pages 1–2 and 1–4 respectively, for meaning, equation notation
and locators. This is scientific and technical review. Qualified layout
acceptance is a distinct observation and decision.

== The ordered projector

*1. Abstract.* Part 1, p. 1, gives the premises and the two exact one-point
equalities, announces the normalized witness and describes a separate
Dynamics calculation. The matched account, Anchor 1, retains the restrictions
and the benchmark origin. The abstract does not infer the geometric action
from the projector.

*2. Setup.* Part 1, p. 1, Section 1, takes a real vector space and real
bilinear form. The Lean definition and both theorems use an implicit
universe-polymorphic #raw("V : Type v") with #raw("[AddCommGroup V]") and
#raw("[Module ℝ V]"), and explicit #raw("g : LinearMap.BilinForm ℝ V"),
#raw("c : ℝ") and #raw("u v : V"). No finite-dimensional, symmetric, nondegenerate
or Lorentzian condition is in those signatures. A normalized $u$ is required.
The Geometry source makes the application to a prescribed observer at an
event. The matched account does not turn that application into another
theorem premise.

*3. Normalization.* Part 1, p. 1, Eq. (1), states $c > 0$ and $g(u,u)=-c^2$,
matching #raw("hc") and #raw("hu"). Positivity entails $c^2 != 0$. Both the
negative sign and that nonzero condition carry through Anchor 3.

*4. Definition.* Part 1, p. 1, Eq. (2), agrees with
#raw("AEtherFlow.GRBenchmark.restProjector"). The coordinate-free real scalar
$g(u,v)/c^2$ multiplies $u$ by scalar multiplication. The map domain is $V$
and its value lies in $V$. The order $g(u,v)$ agrees with Anchor 4.

*5. Orthogonality.* Part 1, pp. 1–2, Eqs. (3)–(4), keeps $u$ in the first
slot. Second-slot linearity and $g(u,u)=-c^2$ give
$g(u,v)+(g(u,v)/c^2)(-c^2)=0$. This is exactly the ordered theorem for each
$v$ under the same assumptions. The paired Anchor 5 preserves the equality
and the reason for cancellation.

*6. Witness.* Part 1, p. 2, Eqs. (5)–(6), uses $V=bb(R) times bb(R)$,
$g(x,y)=-x_1 y_1+x_2 y_2$, $c=1$ and $u=(1,0)$. Addition and real scalar
multiplication verify bilinearity in each argument. The ordered pairing
is $-a$ for $v=(a,b)$, giving $g(u,u)=-1$ and $P(a,b)=(0,b)$. The witness
$(0,1)$ is fixed and has second coordinate 1. Anchor 6 matches the calculation.
The Lean source encodes the admissibility conjunction and the fixed-vector
equality, and the retained nonvacuity review also checks the explicit
nonzero argument. The public formal receipt selects the two general
projector theorem exports. The concrete witness supports nonvacuity in
the retained model review.

*7. Idempotence.* Part 2, p. 1, Eqs. (1)–(2), repeats the same premises
and uses the first result at the same $V,g,c,u,v$. The second application
uses $P(v)$ in $V$, with zero ordered pairing, so the correction is zero.
This matches the checked idempotence declaration and Anchor 7.

*8. Physical interpretation.* Part 2, p. 1, Section 2, and Anchor 8 identify
the tangent space, observer four-velocity and $(-+++)$ convention of Geometry.
In length-valued coordinates the metric components are dimensionless and
$u$ and $c$ have velocity units. The units of $g(u,v)$ are velocity times the
units of $v$, so the correction has the units of $v$. The Lean signatures
use real scalars and vectors. The dimensional check belongs to the physical
interpretation.

*9. Limits.* Part 2, p. 1, Section 2, and Anchor 9 preserve arbitrary dimension
subject to the premises and exact locality at one point. The checked
equalities use no spacetime solution, connection, field equation or boundary
condition. A general image-dimension theorem, positivity of a spatial metric,
global slicing, clocks and gravitational dynamics have separate premises
and obligations.

*10. Scope of recovery.* Part 2, p. 2, and Anchor 10 keep the real algebra
in the separately adopted GR benchmark. The retained unresolved note leaves
the source-order placeholder untyped on the smooth four-dimensional source
manifold. The delivered work and matched reconstruction leave source-to-GR
recovery open. The projector supplies no premise for the separate Dynamics
coefficient.

The installed #raw("formal_check.validate_record") reopened the exact
retained proof receipt
#raw("2c65553f015762608dcdf1c1653927019d8ff513db61e6e51ff4ceddfe22782d")
with status #raw("current") under this fit. The frozen declarations are
#raw("restProjector_orthogonal") and #raw("restProjector_idempotent") from
#raw("RestSpace.lean"), bound to the same imported #raw("RestProjectorModel").
The retained target match, exports and #raw("--fresh") module replay are
linked in that receipt. The transitive audit reports #raw("Classical.choice"),
#raw("Quot.sound") and #raw("propext"). The policy forbids native-trust
extensions. This result uses retained Lean kernel evidence. I ran the
read-only owner validation and did not start another Lean kernel run.

== The Dynamics coefficient and its upstream argument

*11. Conventions.* Part 2, p. 2, Section 3.1, and Anchor 11 keep the adopted
smooth four-dimensional time-oriented Lorentzian benchmark with $(-+++)$,
Levi-Civita connection, length coordinates and $x^0=c t$ in a time-adapted
chart. $c,G$ are positive and $Lambda$ is fixed in that benchmark. The Lean
equivalence takes seven real parameters with independent nonzero hypotheses
on $c$, $pi_"arg"$ and $G$. For a fixed event and fixed pair of indices the
three arbitrary real slots are interpreted as $G_(mu nu)$, $g_(mu nu)$ and
$T_(mu nu)$. The identification of scalars with components and the substitution
$pi_"arg"=pi$ belong to the application.

*12. Adopted action and notation recheck.* Part 2, p. 2, Section 3.3, shows
$S_(m)[g,psi]$ with only $m$ in the subscript both in the introductory
sentence and Eq. (7). The part's native source groups the subscript at lines
109–116. The retained Dynamics source, lines 34–42, treats $g$ and $psi$ as
the arguments of the specified matter functional. Here $sqrt(-g)$ is the
positive density written using the determinant. Curvature and $Lambda$ have
dimension $L^(-2)$, coordinate volume has dimension $L^4$, and $c^3/G$ has
dimension $M/T$. Their product has the matter action's dimension $M L^2/T$.
The retained Lean action takes the integral, volume and curvature inputs
and the real matter-action value as supplied data.

The earlier round-1 #raw("d03-action-arguments-subscript") finding affected
this display and its use in the upstream argument. In the current delivered
PDF the opening and Eq. (7) have the intended grouping, and Part 2, p. 3,
Eqs. (8)–(9) use the same functional and stress convention. The original
matched reconstruction separately conveys the two arguments in Anchor 12
and consistently describes the inverse-metric derivative in Anchor 14. Its
editable equation on line 186 still uses the ungrouped source tokens
#raw("S_m[g,psi]") and #raw("S_\"eff\"[g, psi]"). Those tokens are a local
transcription caveat for rendering the review note. The notation in the
delivered equation is observed directly, and the paired account's semantic
reading is supported by its surrounding explanation. The original first note
is preserved at its exact hash.

*13. Upstream dependence.* Part 2, pp. 2–3, Section 3.3, and Anchor 13
start from the adopted action. Density and curvature variation, interior
support and stationarity supply the input to the scalar equivalence. The
prefactor identity in Section 3.2 has no derivative or test-function premise
and cannot establish those steps. The retained Dynamics commentary and
formal-selection scope identify these separate obligations.

*14. Stress.* Part 2, p. 3, Eq. (8), defines the physical stress with
$-2c / sqrt(-g)$ times the matter derivative with respect to the inverse
metric. Solving for that derivative gives the negative matter term
$-sqrt(-g) T_(mu nu) delta g^(mu nu)/(2c)$ on the stated matter equations
of motion. Anchor 14 carries the sign, factor, tensor indices and meaning of
the derivative. The Lean definition takes a scalar density and derivative.
Its inversion lemma needs nonzero $c$ and density, supplied in the benchmark
by $c>0$ and the Lorentzian density at a regular point.

*15. Geometric variation and bulk coefficient.* Part 2, p. 3, Eq. (9) and
its preceding argument vary the inverse-metric relation to obtain
$delta sqrt(-g)=-(1/2) sqrt(-g) g_(mu nu) delta g^(mu nu)$. In the curvature
convention given there, varying the Ricci tensor gives the difference of two
covariant derivatives of the connection variation. Metric compatibility
moves both metric factors through the derivatives, giving the stated
$W^rho$. The Levi-Civita connection variation is linear in the covariant
first derivatives of the covariant metric variation, so interior compact
support also bounds the flux term away from the boundary. The density
divergence integral vanishes by the stated support and Stokes step. The
density variation at fixed $Lambda$ contributes
$(-R/2+Lambda)g_(mu nu)$ to the Ricci coefficient. Adding the matter term
gives the displayed symmetric coefficient. Anchor 15 retains that sign,
support condition and tensor contraction. The retained Lean
#raw("bulkCoefficient") takes scalar components and the removed divergence
as the setting of the definition. It does not implement the geometric
derivative. The native bibliography binds Carroll (1997) to the adopted
geometric variation, and Ellis and van Elst (1999) to the earlier kinematic
context. Both render under the established family keys.

*16. Prefactor ratio.* Part 2, p. 2, Eqs. (3)–(5), and Anchor 16 preserve
nonzero $2c$, nonzero $16 pi_"arg" G$ and nonzero $A=c^3/(16 pi_"arg" G)$.
Multiplication gives $A (8 pi_"arg" G / c^4)=1/(2c)$. This is the factorization
of $B=A(E+Lambda m)-S/(2c)$ under the same hypotheses as
#raw("EinsteinEquation.coefficient_ratio"). Under the length convention
$E$ and $Lambda m$ have inverse-length-squared units and the two terms of
$B$ each have dimension mass per time per length squared. No units are
carried by the formal scalar parameters.

*17. Exact scalar equivalence.* Part 2, p. 2, Eq. (6), and Anchor 17 state
both directions. $B=0$ permits cancellation of $A$ and the equality of the
slots makes the bracket vanish for the converse. With the benchmark
identification the relation applies to the fixed component. At $Lambda=0$
only the cosmological term drops. The checked source signatures and bodies
are #raw("pointwise_field_equation") and #raw("zero_cosmological_constant").
The exact retained Dynamics selection describes successful qualifying
compile and fresh kernel replay evidence for these declarations and keeps
public proof acceptance unverified. Its selected #raw("EinsteinEquation.lean")
source digest matches the granted live source. This review uses the bound
retained selection and exact source. Independent reopening of the historical
raw compile and replay leaves is outside the current fit.

*18. Fundamental lemma and regularity.* Part 2, pp. 3–4, following Eq. (9),
and Anchor 18 state continuity of the full coefficient for the pointwise
argument, stationarity for admissible smooth interior compactly supported
symmetric inverse-metric variations, and arbitrary local tests in each
independent component on the covered interior. A continuous nonzero
component has a neighborhood of fixed nonzero sign. A nonzero nonnegative
bump placed in that component makes the integral have the same sign because
the density is positive. For off-diagonal entries a matching transposed test
keeps symmetry and yields a positive factor of two. This contradicts
stationarity and establishes componentwise vanishing wherever the tests
are admitted. For a locally integrable coefficient, the same test identity
means the density times each component is the zero distribution. Multiplication
by the smooth reciprocal density gives zero as a distribution and almost
everywhere. Both sources reserve a pointwise conclusion for a chosen
representative in this weaker regularity setting. This is a complete
narrative argument under its declared hypotheses. Its formal implementation
beyond the pointwise scalar lemma is open.

*19. Boundary and recovery limits.* Part 2, p. 4, and Anchor 19 distinguish
the compact-support interior argument, geometric and fundamental-lemma
formal duties, and the finite-boundary problem. The retained
#raw("BoundaryVariation.full_variation_after_cancellation") takes
#raw("cancelsBoundary") for the chosen admissible variations as a
hypothesis. It supplies no boundary action, data or unconditional
cancellation. The source recovery of the adopted action or equivalent
dynamics remains open.

== Earlier rechecks and limits of the handoff

The observed scientific comparison passes all 19 current positions. The
round-1 matter-action finding retains its current typed recheck and the
separate transcription caveat for the original editable reconstruction.

At revision 591 the round-2 findings table
#raw("ed1a273ecd3f0cee81e251b59b1df8a766c4aaae87cdd2104c35b057b9e4042f")
was readable and the one-row leaf
#raw("594b831ec0bea953c5f4a42f366a77a2df80f5f46995712e38131daf516eb657")
returned #raw("reference_read_scope"). That incomplete first review is
preserved at #raw("0b2eb5de81b6c0770ce7e87ba0bc3e965f1ada1e1ee86042c38cfb4194496bec").
The exact input binding at revision 599 admits that leaf and its only
member, #raw("d07-fundamental-lemma-coefficient-regularity") at SHA-256
#raw("b5768f198923014baf8ecbfbec5a0df0793cc9f087dfb164e9762316b903e0e1").
I reopened the table, leaf and finding with the current typed reader.

The historical finding concerns the step from stationarity in Eq. (9) to
pointwise application of Eq. (6). Smooth geometry controls the geometric
terms. The matter term also needs regularity for that pointwise inference.
The original finding records that the earlier paired reader supplied
continuity. A representative of a locally integrable component can be
nonzero at a single point while inducing the zero distribution.

I rechecked Part 2, Section 3.3, after Eq. (9) in the exact current render on
pages 3–4, the native source lines 170–193, and the matched first account
lines 225–241. The delivered argument states continuity of the *full*
symmetric coefficient for the classical step. A smooth metric and
continuous stress suffice. The argument also requires stationarity against
smooth interior compactly supported symmetric inverse-metric variations whose
independent components admit arbitrary local scalar tests. If a component is
nonzero at a covered point, its continuity supplies a strict sign near that
point. A nonnegative smooth bump tests that component, with a second equal
entry for an off-diagonal pair. Positive density and the positive off-diagonal
factor make the integral nonzero, contradicting stationarity. The covered
interior is the domain of the resulting pointwise statement. At locally
integrable regularity, the same tests first give distributional vanishing
of the density-weighted coefficient. The density has a smooth reciprocal,
so the coefficient vanishes as a distribution and almost everywhere. The
text preserves the need for further justification for a chosen representative's
pointwise value.

Matched Anchor 18 reproduces both branches and their hypotheses using the
paper as its basis. No reader-supplied continuity premise is needed for the
current package. The revised argument and reconstruction answer the material
finding within the stated benchmark and interior scope. Actual finite-boundary
analysis, full geometric and variational formalization, and source recovery
remain separate scientific obligations. The originally recorded Dynamics
historical raw-run read limit retains its scope.

The final typed record passes the assigned fidelity checks. Its two typed
rechecks identify the exact prior findings and this package. The retained
first record and the exact preserved reconstruction are separately available
in the verification evidence. Internal acceptance, qualified layout and
delivery follow their assigned evidence.

The read chain was the complete project communication parent at
#raw("254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e"),
the complete original physics-writing specialization at
#raw("867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87"),
the project Lean/Typst adapter at
#raw("33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4"),
and the complete human-readable successor at
#raw("e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c").
The Technical Fidelity section was read from lines 95–119 of the pinned
packet file #raw("4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c")
and the exact bound manager copy
#raw("1da86af6203b47014f0360aaeb498fc248556558cee43b66506eb315b0a5b9e9")
before the candidate comparison. The adjacent owned verification record
identifies the exact dispatch, documents, renders, proof sources, checkpoint
reads and scope boundaries.
