#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark

#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": paper, references
#import "/aether-flow-ontology/publication/shared/notation.typ": Aether, Aflow, TheoryProgram, Sub, PhiSrc
#import "/aether-flow-ontology/publication/shared/source-boundary.typ": arena-definition, unresolved-flow-definition
#import "/aether-flow-ontology/publication/shared/benchmark-scope.typ": adopted-spacetime-conventions, clock-coordinate-components
#import "/aether-flow-ontology/publication/shared/research-protocol.typ": audit-and-construction, outcome-definitions

#show: paper.with(
  title: "Ontology: Foundations",
  short-title: "Foundations",
  abstract: [
    The Æther / Æther-flow framework asks whether spatial and temporal relations can be recovered from intrinsic ordered motion in a proposed four-dimensional source structure. Its present assumptions specify a smooth four-dimensional manifold and leave the mathematical type of the source flow unresolved. General relativity is adopted separately as the quantitative gravitational benchmark. This paper defines the source vocabulary, separates interpretive aims from mathematical results, and states how a future reconstruction can be assessed. The research asks whether the source can explain relativity and whether an artificial-intelligence research system can produce independently checkable deductions or scoped negative results. A counterexample to entailment, an obstruction within a specified model class, and an unresolved search make different claims. No source-to-spacetime derivation or general impossibility theorem is established here.
  ],
)

*Research edition.* Current Lean proof checks cover eight abstract Logic theorems, nine conditional ModelIdentity theorems, and six ordered rest-space theorems. Four Logic definitions and two ModelIdentity inductive declarations have separate statement checks. The accompanying claim map records the remaining formal, model, and specification duties.

#reading-navigation("721ceb193ebbf7f381a2b5e665db22ea", "aether-flow-foundations", 1, 1, [Ontology: Foundations], ("../../../publication/human-readable-r2-g2/task", "-space/r5-corrections-g3/aether-flow-foundatio", "ns/721ceb193ebbf7f381a2b5e665db22ea/guide.md"))

Which source assumptions have actually been specified, and what would an admissible reconstruction have to supply?

#source-and-benchmark

Readers need smooth manifolds, basic Lorentzian geometry and the relation between a normalized velocity and its local rest space. The paper introduces the source and operational vocabulary. The manifold witness concerns the arena clause. Source dynamics, operational clocks and the source-to-spacetime bridge remain open.

#outline(depth: 1, title: [Contents])

= The question and the present answer <foundations-question>

The #TheoryProgram asks whether the spacetime relations described by relativity can arise from a more basic organization. The words #emph(Aether) and #emph(Aflow) express that aim. A mathematical answer also needs specified objects and laws.

The project uses this source question as a physics investigation and as a proposed AI-assisted research case study. Its physical aim is a deeper account of general relativity (GR) that recovers the benchmark predictions in the specified domain. Agreement with GR is the target against which source candidates are tested. A valid argument against a specified candidate is an acceptable research result.

The framework adopts GR with a single Lorentzian metric and specified ordinary matter as the effective gravitational model. It keeps the source proposal separate. This choice supports familiar relativistic calculations within the adopted model.

Two questions follow. Does the effective model reproduce the observations of the same GR model? It does when matter, constants, admissible solutions, initial and boundary data, and measurement rules coincide. Do the present source assumptions produce that effective model? The source specification supplies no construction establishing this implication.

The companion papers have distinct roles. _Dynamics_ states the effective action. _Consistency_ examines its local gravitational degrees of freedom. _Relativistic Recovery_ derives representative measurement relations. _Geometry_ explains the observer congruences used to interpret them. Their effective calculations concern the adopted model unless they explicitly supply a source-to-target connection.

= Physical intent and intrinsic ordered motion <foundations-intent>

The working ontological hypothesis treats the #Aether as a physical four-dimensional substrate and #Aflow as its intrinsic ordered motion. Here _substrate_ means a proposed underlying physical reality. The intended explanation would connect its organization to spacetime geometry as measured through clocks, distances, and light signals. The assumed smooth manifold supplies a mathematical arena. Its physical realization remains a hypothesis.

Observers are conceived as part of the same proposed reality, with access to local relations. “Experienced space” names the proposed account of local three-dimensional spatial measurements. “S-time” names the intended connection between ordered change and temporal experience. Neither name supplies an embedding or a calibrated duration.

The flow is conceived as intrinsic to the source. The research asks whether its relations can generate a metric that assigns spacetime intervals and causal directions. Ordinary kinematics already uses a metric and a clock to describe motion. A proposed source account therefore needs to specify its ordering or parameter structure before it can connect that structure to measured time.

Calling the source four-dimensional gives its dimension. The source laws, observer representation, and relation to the GR benchmark remain reconstruction duties.

Einstein-aether theory introduces a dynamical unit timelike vector with an action and additional coupled modes @JacobsonMattingly2001 @JacobsonMattingly2004. The present effective model contains no independent gravitational vector of this kind. Its observer four-velocity specifies a measurement frame. Introducing that observer field does not add a gravitational field equation.

= The source assumptions <foundations-source>

#arena-definition

The original term _primitive debt_ refers here to structure assumed at the start. A later specification may justify or replace these assumptions. Their presence supplies no derivation from #Aflow.

#unresolved-flow-definition

A conventional flow might consist of maps $Phi_lambda$ with a composition rule on a specified parameter domain. Those maps and their possible invertibility would be extra assumptions. The present source package leaves these choices open.

$ cal(A) quad "smooth", quad dim cal(A) = 4, quad Phi_"src" quad "type unresolved". $ <eq-foundations-source>

The smoothness and dimension clauses have the ordinary real four-dimensional Euclidean space as a mathematical witness. This witnesses the arena assumption alone. The package still supplies no evolving state space, admissible variations, dynamics, observables, or map to clocks or detectors. These omissions limit the present inference.

#block[The smooth manifold is the only mathematical source structure specified here. Its dimension counts local coordinates. Neither that count nor smooth chart transitions assign intervals, causal order, evolution, or a rule for reading a clock. The Euclidean arena witness illustrates this limited existence claim: its use as a manifold does not choose its Euclidean metric as a physical source law. Typing the placeholder as parameterized maps, a vector, or a clock would be a new premise in an open construction. This fixed audit leaves those choices open.] <task020-arena>

= Source arena and physical spacetime <foundations-bridge>

Let $M$ denote the effective spacetime manifold and $g_(mu nu)$ its metric. The source arena #Sub and the effective pair $(M, g)$ have separate roles. Equal dimension does not identify them. Smoothness alone supplies no metric or causal cone.

A reconstruction would need to specify how independently defined source data determine, approximate, or represent $(M, g)$ and its operational content. Depending on the source model, that bridge might use a map of manifolds, a map of state spaces, a quotient, or a limiting construction. The present proposal selects none of these.

The GR observer congruence $u^mu$ is a vector field on an already Lorentzian spacetime. #PhiSrc has no assigned type or target map. The effective congruence describes observers and cannot serve as a definition of source evolution.

The physical role of #Sub remains a hypothesis. In the adopted model, the metric already enters the rules for comparing clocks, trajectories, and light signals. A reconstruction must explain the relation between these roles explicitly.

= What “experienced space” would need to mean <foundations-rest>

The phrase _experienced spatial slice_ names the aim of explaining local three-dimensional measurements. GR supplies a local construction. At a point in the four-dimensional Lorentzian model, take a future-directed timelike four-velocity $u$ normalized by $u^mu u_mu = -c^2$, with $c > 0$. The observer spatial tensor is

$ h_(mu nu) = g_(mu nu) + (u_mu u_nu) / c^2. $ <eq-foundations-rest-tensor>

Raising the first index gives the mixed projector $h_nu^mu=delta_nu^mu+frac(u^mu u_nu, c^2)$. It acts on a tangent vector $X$ by $X + g(u,X) u / c^2$. Its image is the kernel of $g(u,-)$. The normalization makes $g(u,-)$ nonzero, so rank-nullity gives an image of dimension three. The signature $(-+++)$ gives a positive-definite spatial restriction there. This is a local statement about the adopted GR tangent space @EllisVanElst1999. The current ordered algebra checks cover orthogonality, idempotence, and decomposition within their stated pointwise bilinear premises. The tensor correspondence and the dimension and signature hypotheses have separate evidence.

#block[A normalized observer already belongs to the adopted spacetime. With $g(u,u)=-c^2$ and $c>0$, adding $g(u,X)u slash c^2$ to $X$ cancels its ordered pairing with $u$. The second application adds zero because the new vector is already orthogonal. The map therefore gives a spatial component at a point. The dimension-three statement also needs a four-dimensional tangent fiber and the nonzero covector $g(u,-)$; spatial positivity uses the Lorentzian signature. Neither follows from the ordered bilinear identities alone. The explicit rest-space decomposition and Lorentz-frame argument below show where these extra assumptions enter.] <task020-projector>

A rest space gives local spatial directions. A spacelike hypersurface organizes events when the orthogonal planes are integrable. A visual scene is reconstructed from signals and can contain events that were not simultaneous in the rest frame. The source package gives no construction of any of these objects in #Sub.

For a smooth timelike congruence, vanishing vorticity gives local hypersurface orthogonality. A global slicing needs additional global conditions. The framework assumes neither a global three-space for every observer family nor an embedding of a hypersurface $Sigma$ in #Sub. A source account of experienced space must choose and reconstruct its intended operational or geometric target.

= S-time, order, duration, and experience <foundations-clock>

S-time names the proposed connection between the organization of change and temporal experience. The source package defines no S-time functional, monotonicity law, or calibration from source order to measured duration.

An order can specify which events precede others without assigning seconds. Proper time gives a duration along a timelike trajectory using the metric. A thermodynamic arrow involves irreversible behavior and boundary conditions. Subjective temporal experience presents a further question. The source manuscripts do not derive a relation among all four.

The effective model uses ordinary proper time. Along a future-directed timelike worldline $Gamma$, with parameter $lambda$ increasing to the future,

$ tau[Gamma] = 1/c integral_Gamma sqrt(-g_(mu nu) upright(d) x^mu upright(d) x^nu). $ <eq-foundations-proper-time>

In parameter form, the integrand is $c^(-1) sqrt(-g_(mu nu) dot(x)^mu dot(x)^nu)$ on the timelike segment, with $c>0$. The scalar substitution used here takes the squared metric speed to be represented by a function $q$ continuous on the whole real line. For a change $t=f(s)$, assume that $f$ has an ambient derivative at every point of the closed interval between the parameter endpoints and that $f'$ is continuous and positive there. Given the scalar transformed speed $(f'(s))^2 q(f(s))$, substitution gives the same proper time over the interval with endpoints $f(a)$ and $f(b)$, in the same order as the original endpoints $a$ and $b$. The tangent chain rule on this domain has current Lean compilation and replay evidence. Complete formal export, general piecewise assembly, and inverse-clock regularity require separate checks. This is a calculation within the adopted GR clock prescription @Carroll1997. A source interpretation would require a reconstruction that gives the same clock readings and their trajectory dependence.

= The adopted relativistic benchmark <foundations-benchmark>

== Fields, action, and conventions <foundations-action>

#adopted-spacetime-conventions
The matter term $S_m$ has the units of physical action.
#clock-coordinate-components

$ S_("eff")[g, psi] = c^3/(16 pi G) integral_M upright(d)^4 x sqrt(-g) (R - 2 Lambda) + S_(m)[g, psi]. $ <eq-foundations-action>

Here $G > 0$, $Lambda$ is constant, and $psi$ denotes specified matter fields. Taking $Lambda = 0$ gives the noncosmological specialization. Matter couples to the same metric. The standard light and clock interpretation uses ordinary locally Lorentz-invariant matter laws.

$ T_(mu nu) = - (2 c)/sqrt(-g) (delta S_m)/(delta g^(mu nu)). $ <eq-foundations-stress>

This physical-action convention for the stress tensor gives the bulk field equation

$ G_(mu nu) + Lambda g_(mu nu) = (8 pi G)/(c^4) T_(mu nu). $ <eq-foundations-einstein>

Length coordinates give the volume element units of length to the fourth power and curvature units of inverse length squared. With the units of $c^3/G$, the integral has units of action. On matter shell the variation contributes $-T_(mu nu)/(2c)$ to the bulk coefficient. Compact support permits dropping the boundary divergence. A finite-boundary problem requires suitable boundary data and an appropriate boundary action. _Dynamics_ retains the variational and matter-law proofs. The adopted action contains no independent propagating source-flow field. A proposed source action would have to supply its own fields, density or top-degree form, integration domain, variations, and boundary data.

== Operational content and equivalence <foundations-equivalence>

For a nonzero tangent vector $X$, the sign of $g(X,X)$ classifies the direction as timelike, null, or spacelike according as it is negative, zero, or positive. Time orientation selects a future cone. It supplies no preferred observer congruence.

In standard vacuum Maxwell geometric optics, a nonzero ray direction $k$ is null,

$ g_(mu nu) k^mu k^nu = 0. $ <eq-foundations-null>

Ideal clocks measure @eq-foundations-proper-time. Neutral structureless test bodies follow timelike geodesics when nongravitational forces and finite-size effects can be neglected. These benchmark premises and consequences provide targets for source recovery.

_Exact closure_ names the decision to adopt GR as the effective gravitational model. Fix the matter, constants, initial and boundary data, and experimental conditions for each comparison. These choices can change the admissible states and their observations. A state correspondence must carry admissible states and observations in both directions at that same parameter, cover the reference solutions and exclude unwanted alternatives. Any additional source restriction belongs in that comparison. The printed metric equation alone cannot establish either condition.

#block[It helps to separate relabeling states from showing that two independently given models agree. Fix the same physical inputs $d$ and probe $p$. If a supplied equivalence sends $s$ to $e(s)$ and the second description defines both admission and evaluation by first applying $e^(-1)$, substitution of $e^(-1)(e(s))=s$ preserves admission and the observation at that state. Conversely, for any admitted $t$ in the second description, $e^(-1)(t)$ is admitted in the first and produces the same observation. The two inclusions give equality of attainable observations for that same $d$ and $p$. Adopting the GR model makes this a comparison of effective descriptions. A proposed source model must establish its own correspondence, including the matter, permitted solutions, data and physical meaning of the probes. An additional source constraint may remove a reference solution even when the two descriptions print the same metric equation.] <task020-state-comparison>

The action with unspecified $S_m$ gives a family of possible GR models. Selecting one matter model and its data is needed to describe a particular cosmology or laboratory outcome. The family supplies a reference for comparison with a completed source model.

= Expansion, light, and the limits of interpretation <foundations-expansion>

The motivating ontology includes expansion, light propagation, and temporal change. In the benchmark, a changing FLRW scale factor describes cosmological expansion through a congruence of comoving worldlines. This description needs no external container. Light propagation and gravitational redshift depend on the metric and observer measurements developed in _Relativistic Recovery_.

For the comoving FLRW congruence the expansion scalar is $theta = 3 H$. The calculation already has a metric and congruence as inputs. This benchmark result therefore leaves open whether #PhiSrc produces the relevant structure.

Static support, rotational observer motion, and wave-induced deformation are distinct phenomena. _Geometry_ describes them quantitatively using the metric and the chosen observers. Rotation and vorticity can depend on observer choice. Expansion is the fractional rate of change of local volume. Shear is anisotropic deformation, vorticity is local twist, and acceleration measures departure from geodesic motion. In the weak-wave approximation the strain, shear and tidal acceleration involve zero, one and two time derivatives of the perturbation, respectively. The static redshift, rotating flat example and tidal calculation retain the domains given in the companion analyses.

= How a later source proposal should be assessed <foundations-policy>

A source development must first define the objects left open here. It can then state a reconstruction claim and identify the source assumptions that imply it. Causal structure, operational clocks, metric geometry, and field equations are different targets, with separate proof obligations.

The premises of a bridge must be independent of the conclusion it seeks to recover. Choosing a Lorentzian metric on the source and identifying it with $g$ defines a model with additional assumptions. It leaves Lorentzian geometry under the present metric-free assumptions unexplained. Likewise, assuming an Einstein–Hilbert action under a different name leaves derivation of that action open. These choices can be studied as explicit assumptions in a separately stated model.

A failed optional extension can be evidence against the source assumptions responsible for it. The independently adopted GR benchmark remains the reference for comparison. This research policy neither vindicates the tested source assumptions nor rules out a future bridge.

= Research purpose and the assumption boundary <foundations-research>

The physics question is whether a specified development of the ontology can recover GR or whether a stated reconstruction can be ruled out within its declared scope. A valid negative result can advance that question. The proposed AI case study asks whether a research system can pose precise questions, track premises, and supply independently checkable arguments. The scientific result and the evaluation of the research system require distinct evidence.

Sys4AI is the intended framework for coordinating agents, tasks, assumptions, and verification. Its proposed use supplies no physical law and establishes no evaluation result. The manuscripts report no completed Sys4AI evaluation runs. The synthesis article gives the protocol and the evidence such runs would require.

A task starts with a fixed version of the source assumptions. It identifies the mathematical types, admissible states or histories, and connection to the proposed target. Choosing a type for #PhiSrc, a topology, an evolution rule, a measure, or a metric would add to the present specification.

#audit-and-construction

The first mathematical deliverable needs a source specification, a precise recovery claim, and either an admissible example or a suitable existence argument. A vacuous implication from inconsistent assumptions earns no physical recovery credit. Unresolved existence must remain explicit. A theorem with a remaining condition can be reported with that condition.

= Recovery targets and negative conclusions <foundations-outcomes>

An assessment names its recovery target. A causal structure describes possible influence. A metric assigns intervals, and an operational clock rule associates timelike intervals with measured duration. Gravitational dynamics describes how geometry responds to matter. Matter coupling and measurement rules determine which quantities can be observed. Each has its own recovery question.

The assessment also names its domain. Local constructions, special solution families, approximate limiting regimes, and exact recovery of a specified GR solution class have different scopes. A quantitative approximation also needs a comparison norm, scale and error bound on its stated domain. Deriving matter fields or numerical constants is required only when the claim includes them. Externally supplied inputs remain explicit.

#outcome-definitions

A premise set can admit both a GR-compatible completion and another completion that violates the target. The latter refutes entailment, while the former still witnesses compatibility. One successful completion does not establish that every admissible completion succeeds or that the successful one is unique. Exclusion must quantify over an explicitly defined class. #PhiSrc currently has no such source class.

The present gap is an audit finding. This paper supplies no countermodel to a completed source theory and no theorem excluding every completion. Scientific progress needs a checkable result for a specifically defined development.

#block[For a declared state class, a single admissible state that violates the target defeats the universal implication. The same class can still contain a witness satisfying the target. For a class-wide obstruction, the test is stronger: for every allowed reconstruction, the claimed implication fails on the admissible domain. The distinctions do not depend on finding a preferred name for the source. They depend on specifying a nonempty domain, the allowed maps and a testable target. The present untyped placeholder supplies no such domain of source dynamics or reconstructions.] <task020-outcome-quantifiers>

= Conclusion <foundations-conclusion>

The present ontology assumes a smooth four-dimensional source arena and leaves the type of #Aflow unresolved. Its spatial and temporal claims retain their role as interpretive aims. GR with specified ordinary matter supplies the quantitative effective benchmark used in the companion papers.

The source assumptions do not establish physical existence of the substrate, a source clock, or a derivation of Einsteinian dynamics. A future result must supply the missing source structure and demonstrate a specific bridge. The agreement of the adopted benchmark with GR follows from the stated model and operational premises.

One local development supplies material time, Euclidean material and placement spaces, positive inertia, and positive bulk and shear stiffness. At homogeneous unstrained rest, compression has one effective wavefront cone and both shear polarizations share a different cone. The separation persists as bulk stiffness varies from one half to twice its positive reference value at fixed density and shear stiffness. This finding limits the use of these collective waves to infer a common cone. Spacetime geometry, physical clocks and Einstein dynamics remain open for the source proposal.

= Mathematical scope and proof obligations <foundations-mathematical-notes>

This appendix makes the mathematical steps and their premises explicit. The
evidence section below records the current theorem and statement checks.
Candidate declarations and execution records accompany the remaining proof duties.

== The four-dimensional source clause <foundations-arena-witness>

Ordinary real Euclidean four-space has its identity chart, and the chart
transition is smooth. Its real dimension is four. It supplies a nonempty
Hausdorff and second-countable example of the assumed smooth arena. This is a
witness for the arena clause alone. The proposal chooses no particular topology
for the source and gives no metric, evolution, physical clock, matter law,
or reconstruction with this example.

== The adopted Lorentzian geometry <foundations-lorentzian>

In the adopted model, each tangent fiber has a symmetric nondegenerate
bilinear form with one negative and three positive directions. The metric
depends on the spacetime point and can vary with the selected model. A
compatible pointwise Lorentz frame writes the pairing as

$ g(X,Y) = -X^0 Y^0 + ⟨X_"sp", Y_"sp"⟩. $ <eq-foundations-lorentz-frame>

Here the spatial inner product is positive definite. A smooth timelike
orientation field can select the future cone, by requiring negative pairing
with that field for timelike vectors. A compatible Lorentz frame places that
orientation field in the positive time-component cone. The construction is
pointwise and requires no chosen global smooth frame. Zero is excluded from
the null directions. The measuring observer is a separate choice. At one event take a timelike orientation vector $o$ and a timelike test vector $v$. Align the frame so the time component of $o$ is positive. The time component of $v$ is then positive exactly when $g(o,v)<0$. For opposite time signs, the product of the absolute time components dominates the absolute spatial pairing. A negative reference time sign requires the metric-preserving time flip. In a Minkowski frame, $o=-e_0$ and $v=e_0$ give a positive time component for $v$ but $g(o,v)=1$. The geometric bridge must apply the comparison in each selected tangent fiber. Its stated domain is timelike.

The candidate geometry specifies metric regularity, connection regularity,
torsion freedom, and metric compatibility separately. Its connection applies
an ambient derivative. On an open subset $U$, it takes sections $X$ of class
$C^k$ and $Y$ of class $C^(k+1)$ on $U$ to a section of class $C^k$ there.
Openness matters because smooth values restricted to an axis can have
transverse derivatives that are discontinuous along the axis.

For sufficiently regular tangent sections $X,Y$ and direction $Z$, the
compatibility equation differentiates the scalar pairing $g(X,Y)$ along
$Z$ and requires

$ Z(g(X,Y)) = g(nabla_Z X,Y) + g(X,nabla_Z Y). $ <eq-foundations-metric-compatibility>

The library's generic covariant derivative supplies the derivative interface.
Its Riemannian Levi-Civita construction uses a positive-definite inner
product, so it cannot establish existence for this indefinite metric. The
general Lorentzian existence and regularity bridge remains a specific
obligation. Admissible matter, field-equation solutions, and initial and
boundary data also have their own selected constraints.

Take flat four-space with constant metric of diagonal entries $-1, 1, 1, 1$.
In its standard coordinates, ordinary differentiation gives
$D_X Y(x) = D Y(x)[X(x)]$. On an open $U$, differentiating $Y$ lowers its
regularity from $C^(k+1)$ to $C^k$, and evaluating the continuous linear map
$D Y(x)$ on the $C^k$ field $X$ preserves $C^k$. In particular, for the identity
field $Y(x)=x$, the derivative is the identity and $D_X Y=X$.
The coordinate formula gives the Lie bracket by subtraction and metric
compatibility by the product rule with constant metric coefficients.
The open-coordinate regularity check is one ingredient of the flat witness. A full witness still needs the tangent-bundle identification, covariant derivative laws, torsion and metric compatibility inside the same structure. General indefinite Levi-Civita existence and regularity remain separate duties. A benchmark state carries its geometry, matter and data. Admissibility retains the selected equations, initial and boundary conditions, domain and measurement rule. A fixed geometry can describe a restricted model family. The evidence companion records the bounded formal checks.

The orientation test uses the declared timelike orientation at the point.
Rest-space positivity uses a compatible Lorentz frame, timelikeness,
orthogonality and a nonzero rest vector. Neither calculation calls the
connection's regularity field.

== Proper time and normalized velocities <foundations-proper-time-proof>

Along a differentiable timelike curve $x(t)$, put
$q(t) = g_(x(t))(dot(x)(t), dot(x)(t)) < 0$ and
$L(t) = sqrt(-q(t)) / c$ for $c > 0$. Then $frac(upright(d) tau, upright(d) t) = L(t) > 0$ and
$L(t)^2 = -q(t) / c^2$. The scalar substitution lemma uses a continuous
function $q$ on the real line representing the speed on the segment. It assumes
an ambient derivative $f'$ at every point of the closed interval between $a$
and $b$, including both endpoints, with $f'$ continuous and positive on that
interval. Given the transformed scalar speed $(f'(s))^2 q(f(s))$, the lapse
is $f'(s) L(f(s))$. Integrating over the oriented interval from $a$ to $b$
then gives the same integral from $f(a)$ to $f(b)$.

For the manifold curve, the candidate obtains the
transformed scalar speed by the tangent chain rule and metric pairing under
the stated continuity and interval-integrability premises. General assembly
across piecewise joins and regularity of the inverse clock remain open.

On a timelike segment with an invertible local proper-time parameter, the
proper-time velocity is $u = dot(x)/L$. Positivity of $L$ preserves future
orientation, and

$ g(u,u) = q/L^2 = -c^2. $ <eq-foundations-normalization>

The convention $x^0 = c t$ gives $u^0 = c frac(upright(d) t, upright(d) tau)$.
This converts the seconds-coordinate component into the length-coordinate
component. Neither proper-time reparameterization nor the chosen units
supply a source clock.

The difference between clocks can be seen in one flat-spacetime example.
For $T>0$, let one clock stay at $x=0$ for $0 <= t <= T$. A second leaves
the same event, moves at speed $3c/5$ until $T/2$, and returns with
velocity $-3c/5$ for the second half. At the turn the two affine segments
meet, and at $T$ the second clock is again at $x=0$. Both legs are future
timelike. The tangent can jump at the turn, so the proper-time integral
is evaluated on each leg. The first clock reads $T$. The lapse on either
moving leg is $sqrt(1 - 9/25) = 4/5$, so the second reads $4T/5 < T$.
This exact piecewise example concerns two curves in the adopted model.

== The rest projector and relative motion <foundations-projector-proof>

At a tangent space with $g(u,u)=-c^2$, let $ell(X)=g(u,X)$.
The ordered formula is $P(X)=X+ell(X)u/c^2$. The contraction with $u$
cancels because $ell(u)=-c^2$. When $ell(X)=0$, $P$ fixes $X$.
Consequently the image equals $ker ell$. In four dimensions $ell$ is
surjective onto the scalars since $ell(u) != 0$. Rank-nullity then gives
dimension three for the image. Separately, the trace of the rank-one
map that sends $X$ to $ell(X)u$ is $ell(u)$. The identity term has trace four,
so $P$ has trace $4 - 1 = 3$. These statements use the explicit
four-dimensional hypothesis. The checked ordered identities require
only the original bilinear hypotheses.

The temporal coefficient in the decomposition is $-ell(X) c^(-2)$,
and the spatial component is $P(X)$. If two such decompositions
have spatial components in $ker ell$, applying $ell$ makes the
temporal coefficients equal. The spatial parts then agree as well.
Contracting the ordered map with another vector first gives $g(Y,P(X))=g(Y,X)+frac(g(u,X)g(Y,u), c^2)$. In the symmetric nondegenerate setting, this identifies the lowered tensor in @eq-foundations-rest-tensor and its mixed form after raising. The complete velocity product is divided by $c^2$. A separate check with $g(u,u)=-25$ confirms the normalized map kills $u$, fixes orthogonal vectors and has trace three in dimension four. The Geometry owner retains the formal component and contraction correspondence, including mixed composition.

To check positivity, represent a timelike $u$ and an orthogonal $X$
in a Lorentz frame. Timelikeness gives
$norm(u_"sp")^2 < (u^0)^2$. Orthogonality gives
$u^0 X^0 = ⟨u_"sp", X_"sp"⟩$. A nonzero such $X$
must have a nonzero spatial part. Cauchy–Schwarz therefore gives

$ (u^0)^2 (X^0)^2 <= norm(u_"sp")^2 norm(X_"sp")^2
   < (u^0)^2 norm(X_"sp")^2. $ <eq-foundations-rest-positivity>

Cancel the positive factor $(u^0)^2$. The resulting inequality is
$g(X,X)>0$. This is a local tangent-space argument. It neither
requires a spacetime slicing nor proves that one exists.

For future normalized $u$ and $w$, a compatible Lorentz frame gives
$g(u,w)<0$. Their positive time components exceed their spatial norms,
so Cauchy–Schwarz bounds the spatial pairing strictly below the product
of their time components. Define $Gamma=-g(u,w)/c^2>0$ and
$v=Gamma^(-1) w-u$. Then $g(u,v)=0$ and $w=Gamma(u+v)$.
Symmetry and both normalization conditions give

$ g(v,v) = c^2 (1 - Gamma^(-2)). $ <eq-foundations-relative-speed>

On the rest space, this norm equals the spatial norm given by $h$.
The positive branch is
$Gamma=(sqrt(1-g(v,v) c^(-2)))^(-1)$. Positivity and the norm relation give
$0 <= g(v,v) < c^2$. Reversing the time orientation of one observer
would change the sign premise and falls outside this branch.

The pointwise hypotheses admit an explicit four-dimensional example.
In the flat Lorentz frame, choose units with $c=1$ and take
$u=(1,0,0,0)$ and $w=(5/4,3/4,0,0)$. Both time components are positive.
Their metric squares are $-1$ and $-25/16+9/16=-1$. The projector for
$u$ fixes each of the three spatial coordinate vectors and kills the
time coordinate vector. The mixed pairing is $-5/4$, so $Gamma=5/4$
and $v=(0,3/5,0,0)$. Its norm-square is $9/25$ and the positive-branch
formula gives $1/sqrt(1-9/25)=5/4$. This example exhibits admissibility
without using the earlier two-dimensional witness as a dimension theorem.

== Conditional equivalence and quantifiers <foundations-logic>

For a fixed supplied comparison, reference coverage and exclusion of
unwanted alternatives make the image of the admitted states exactly the
reference class. If the model inputs and evaluation procedure agree,
evaluating the same mapped state gives the same observable by substitution.

For a family of comparisons, let $d$ specify the matter, constants, initial
data, boundary data and experimental conditions. Admissibility and observation
both depend on $d$. Let $e$ be a supplied equivalence of state sets $A$ and
$B$, with $p$ a fixed probe. Transport defines the second presentation by
these two equations.

#block[
  #set math.equation(numbering: none)
  $
    "adm"_(B) (d,t) &= "adm"_(A) (d,e^(-1)(t)) \
    "eval"_(B) (d,t,p) &= "eval"_(A) (d,e^(-1)(t),p)
  $
]

At the same $d$, an admitted $s$ in $A$ maps to $e(s)$ in $B$ with the same
observation because $e^(-1)(e(s))=s$. In the reverse direction, an admitted
$t$ in $B$ maps to $e^(-1)(t)$ in $A$ with the same observation by the
transport definition. The identity $e(e^(-1)(t))=t$ supplies coverage.
These directions give equality of the attainable observation sets for the
same $d$ and $p$. A comparison to an independently specified reference
model still requires proof that it satisfies those transport conditions.

For a finite check, let the state labels be $0$ and $1$, and let $e$ exchange
them. At $d_0$, the first presentation admits only $0$, so the transported
presentation admits only $1$. At $d_1$, the admissions reverse. For the probe
that returns the original state label, the matched observations are $0$ in
both presentations at $d_0$ and $1$ in both at $d_1$. The example checks
parameter-dependent admissibility and conditional comparison of effective
models. Nine ModelIdentity theorems have current proof checks for transport
along a supplied state equivalence. The Model and ParameterBundle inductive
declarations have separate statement checks. An independent finite witness
gives matched observations 5 and 13 in its two settings. The source example
above gives 0 and 1. A physical source comparison still requires a
correspondence between actual models, matter, admissible states, data, and
the meaning of the probes.

For a declared class $C$ and a target predicate $P$, a witness $s$
with $s in C$ and false $P(s)$ refutes the statement that every member
of $C$ satisfies $P$. A different witness can still satisfy $P$, so
compatibility and a failure of entailment can coexist. Even compatibility
with the same $P$ for more than one member is possible. A class-wide
obstruction is stronger because it ranges over every permitted
reconstructor and rejects success under each one. The retained
abstract Boolean examples illustrate these quantifiers and do not
represent physical source models.

The source still lacks a specified admissible model class and reconstruction. If $C$ were the admissible class, $R$ a supplied reconstruction and $E$ its target residual, the test would require both a witness in $C$ and $E(R(s))=0$ for each $s$ in $C$. The source arena witness and the Boolean tests address different assumptions from this physical existence requirement.
An action written schematically on the source would need fields, a density
or top-degree form, integration and boundary data, and admissible variations.
A reconstruction of experienced space needs an identified local, integrable,
or operational target. A reconstruction of S-time needs a domain, calibration,
and a comparison to clock readings. These are separate open specifications.

= Evidence for the selected implementation <foundations-synthesis-status>

The checked ordered projector identities G06 and G07 establish orthogonality and idempotence for the stated real bilinear form, positive scale, and normalization. For G11, the decomposition formula holds for the ordered map as defined. Fixation assumes the given vector is orthogonal. Image/kernel equality uses positive scale and normalization, and uniqueness uses these premises for decompositions with orthogonal spatial components. An independent two-dimensional real witness satisfies the generic premises. Dimension and trace also require a linear presentation of the same map, a surjective covector, and the stated dimension. Signature and relative motion require the declared Lorentz frame and normalization premises. The Geometry tensor correspondence, global slicing, and source recovery retain separate duties.

Eight abstract Logic theorems check compatibility, entailment, counterexamples, and obstruction under the stated predicates. Four logical definitions have separate statement correspondence. The Boolean example exercises the abstract premises.

The scalar clock argument uses positive parameter derivative, continuity on its declared domain, and interval substitution. The geometric candidate connects the derivative and metric pairing on each segment. The piecewise example compares clocks with the same endpoints. Joining a general path and differentiating an inverse clock need separate regularity evidence.

The incomplete formal evidence leaves separate verification obligations for the arena predicate, its Euclidean witness, the general timelike clock prescription, and the flat-model comparison. The evidence companion records the export and reader limits.

The exact statement, assumptions, admissible witness and dependency closure require separate checks. The evidence companion locates the proof, model or library evidence still due.

The physical claim and the research method also have separate criteria. Negative kinetic energy, well-posedness, background stability and singularity avoidance answer different questions. Research credit requires a checkable argument or witness beyond identifying the missing premises. A controlled AI evaluation fixes tasks, inputs, tools and budgets and records actual settings, interventions, resource use and variability where observed. Known-answer controls and held-out problems need validated answers and exposure records. One ontology case supplies evidence about the particular investigation.

The accompanying claim map identifies each proof, model or definition duty and links reused statements to their owning papers. The family record identifies the integrated sources and delivery review for all nine papers.

#references()
