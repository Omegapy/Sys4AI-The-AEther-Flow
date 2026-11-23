// Native migration of the frozen comprehensive source.
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": ink
#import "/aether-flow-ontology/publication/shared/notation.typ": Sub, PhiSrc, Order, Ph, Proj, TT, dd
#let timedotdot(body) = math.accent(body, "̈")
#let boxed(body) = box(stroke: 0.5pt + ink, inset: (x: 4pt, y: 5pt), math.display(body))
#let equation-reference(name) = ref(label(name), supplement: none)
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-navigation.typ": edition-link
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/proper-time.typ": proper-time-equation

#let material(whole-edition: false) = [
#counter(math.equation).update(0)
#set math.equation(numbering: n => "(6." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= The Exact-GR Benchmark <chapter:exact_closure_note>
#emph[A compact statement of adoption, interpretation, and open derivation]
#metadata(none) <view-N-source>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The Æther-flow Interpretation of Relativity fixes its effective gravitational benchmark to general relativity while leaving its source structure incomplete. A smooth four-dimensional source manifold is assumed, but a source evolution law and a reconstruction of spacetime are not specified. This note states the effective action, its operational assumptions, and the conditions for observational equivalence. It separates those adopted results from the research objective of deriving relativity or establishing a scoped obstruction from a defined source proposal. It also summarizes how that objective can serve as an artificial-intelligence research case study. Verified deductions and valid negative results can both demonstrate successful reasoning; an unsuccessful search cannot establish physical impossibility. Exact closure remains a benchmark choice, not a completed source derivation or a validated evaluation result. ] <abstract-6>
]

#metadata(none) <source-paragraph-1377>
== Purpose and source assumptions
The central claim can be stated directly: use general relativity (GR) for measurable gravitational physics, while investigating whether a separate source structure can explain why that effective description applies. The first part specifies the effective model. The second is a research question.

At source level, $cal(A)$ denotes a smooth four-dimensional manifold, not physical spacetime. The symbol $Phi_("src")$ stands for a possible source-order or evolution structure whose mathematical type is unresolved. No parameter domain, composition law, generator, stochastic rule, gauge interpretation, or physical clock is assigned to it. The source assumptions therefore do not yet constitute a dynamical theory.

The working hypothesis is intrinsic ordered motion in a four-dimensional source, with observers inside it. Experienced space and S-time name the intended spatial and temporal account. The aim is to generate the metric, not a wind within space. This construction is not supplied, and the observer velocity $u^(mu)$ is not identified with $Phi_("src")$.

#metadata(none) <view-N-action>
== Definition of the effective benchmark
Let $( M , g )$ be a time-oriented Lorentzian spacetime with signature $( - + + + )$ and Levi-Civita connection. The covariant action uses length-valued coordinates, with $x^(0) = c t$, and a physical matter action $S_(m)$. The gravitational model is
$ S_("eff") [ g , psi ] = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m) [ g , psi ] , quad quad G > 0 . $ <exact_closure_note:eq:SA_lambda_note>
$Lambda$ is constant; $psi$ denotes specified ordinary matter fields coupled to the same metric. The noncosmological specialization is
$ S_("eff") |_(Lambda = 0) = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) R + S_(m) [ g , psi ] . $ <exact_closure_note:eq:SA>
#metadata(none) <view-N-variation>
With the physical normalization
$ T_(mu nu) = - frac(2 c, sqrt(- g)) frac(delta S_(m), delta g^(mu nu)) , $ <orig-unlabelled-equation-139>
the bulk metric equation is
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <exact_closure_note:eq:einstein_lambda_note>
For $Lambda = 0$, it reduces to the original benchmark equation
$ G_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <exact_closure_note:eq:einstein>
Compactly supported variations suffice for this bulk statement. A finite-boundary variational problem must include its boundary terms and data. Dynamics provides the explicit variation; the construction is the standard one for GR #cite(<Carroll1997>).

Ordinary matter is a substantive assumption. The action symbol does not, by itself, guarantee healthy propagation for every conceivable choice of $S_(m)$. The familiar optical and clock interpretations require the standard locally Lorentz-invariant matter models used for those measurements. The action must be specified, not merely named, before numerical predictions follow.

#metadata(none) <view-N-equivalence>
== Meaning of exact closure
Exact closure fixes the effective gravitational equations to GR throughout their stated classical domain, not only a Newtonian limit. It specifies the target a source construction must recover; it does not provide that construction or complete the source explanation, matter physics, or boundary conditions.

The comparison by adoption uses the same matter action, constants, admissible solution class, initial and boundary data, and measurement rules. If the source interpretation introduces no additional coupling or restriction, corresponding observables are identical. That conclusion follows from the identity of the effective model, not from a derivation using $cal(A)$ and $Phi_("src")$.

#v(0.55em) A source rule that admitted only a subset of GR solutions would alter this statement. So would a new matter coupling, clock rule, or light-propagation law. These possibilities cannot be declared observationally absent solely because the displayed Einstein equation is unchanged. They must either be excluded as part of the benchmark definition, as here, or explicitly compared.

#metadata(none) <view-N-measurement>
== Clocks, light, and local relativity
The metric defines causal directions. For standard Maxwell light in vacuum geometric optics,
$ g_(mu nu) k^(mu) k^(nu) = 0 , $ <exact_closure_note:eq:null>
and the rays are affinely parametrized null geodesics. Ideal clocks along timelike paths satisfy
#proper-time-equation("exact_closure_note:eq:propertime")
Neutral structureless test particles follow timelike geodesics in the absence of nongravitational forces and relevant finite-size effects. These domain conditions matter: a supported observer, a charged particle in a field, or light in a medium requires a more specific description.

#metadata(none) <view-N-local>
At an event, a local orthonormal frame gives the ordinary Minkowski tangent-space metric and local Lorentz transformations. Curvature remains over finite regions. A congruence chosen to discuss measurements does not select a new preferred frame for the effective laws.

S-time has not been calibrated to #{equation-reference("exact_closure_note:eq:propertime")}. An account of source order would still need to explain how operational durations, causal relations, and their observer dependence arise. The familiar clock formula is a benchmark that such an account must match, not a substitute for it.

#metadata(none) <view-N-lambda>
== Cosmological completion
A constant $Lambda$ may be written as the vacuum stress tensor
$ T^(( Lambda ))_(mu nu) = - frac(Lambda c^(4), 8 pi G) g_(mu nu) , quad quad p_(Lambda) = - rho_(Lambda) c^(2) , quad quad rho_(Lambda) = frac(Lambda c^(2), 8 pi G) . $ <exact_closure_note:eq:de_sector_note>
Moving this tensor to the matter side is an exact rewriting of the same model. It should not also be retained as an independent duplicate on the geometric side.

#metadata(none) <view-N-dark>
A generic dark-energy field or fluid is different. Its action, equation of state, perturbations, and possible exchanges with other components must be specified. Covariant conservation alone does not make its stress tensor equivalent to #{equation-reference("exact_closure_note:eq:de_sector_note")}. In homogeneous cosmology, positive $Lambda$ contributes toward acceleration; the total sign of $timedotdot(a)$ still depends on the other densities and pressures.

The source manuscripts' supernova and Planck references motivate consideration of a conventional accelerated-expansion benchmark #cite(<Riess1998>) #cite(<Perlmutter1999>) #cite(<Planck2018Parameters>). They neither establish the proposed ontology nor derive the value of $Lambda$. This note reports no new observational analysis.

#metadata(none) <view-N-weak>
== The restricted weak-field result
For an isolated, slowly moving source with negligible leading pressure and anisotropic stress, the ordinary quasi-static weak-field solution in an isotropic chart is
$ upright(d) s^(2) ≈ - ( 1 + frac(2 Phi, c^(2)) ) c^(2) upright(d) t^(2) + ( 1 - frac(2 gamma Phi, c^(2)) ) upright(d) bold(upright(x))^(2) , $ <exact_closure_note:eq:weakfield>
where $nabla^(2) Phi = 4 pi G rho$ and
$ gamma = 1 . $ <exact_closure_note:eq:gamma>
This first-order GR comparison assumes $epsilon=sup abs(Phi) slash c^2 ≪ 1$, and $Lambda=0$ or $abs(Lambda) L^2=o(epsilon)$ locally. The matching coefficients belong to the adopted benchmark. Deriving them from an independent source remains open.

#metadata(none) <view-N-newton>
For the quadratic acceleration estimate take $Lambda=0$, $v^2 slash c^2=O(epsilon)$, and #edition-link(<scope-weak-field-quadratic>, "part-0001.pdf, Weak-field limit, scope-weak-field-quadratic", whole-edition)[the same uniform expansion and split geodesic bounds] on scale $L$. Then
$ timedotdot(x)^(i) = - partial_(i) Phi + O ( c^(2) epsilon^(2) slash L ) . $ <orig-unlabelled-equation-147>
If $Lambda$ is nonzero, carry its separate metric and acceleration scales $abs(Lambda) L^2$ and $c^2 abs(Lambda) L$. Absorbing them in the quadratic estimates requires independent second-order bounds. Relativistic Recovery develops the corresponding clock and light relations.

#metadata(none) <view-N-congruence>
== Observer flow within GR
#metadata(none) <source-paragraph-1474>
A normalized timelike field $u$ defines a family of observers. Its derivative separates into expansion, shear, vorticity, and acceleration:
$ nabla_(mu) u_(nu) = frac(1, 3) theta h_(mu nu) + sigma_(mu nu) + omega_(mu nu) - frac(u_(mu) a_(nu), c^(2)) , quad quad h_(mu nu) = g_(mu nu) + frac(u_(mu) u_(nu), c^(2)) . $ <orig-unlabelled-equation-148>
These standard quantities describe volume change, anisotropic deformation rate, local twist, and departure from geodesic motion #cite(<EllisVanElst1999>). Their definition presupposes the effective metric and the chosen observers.

#metadata(none) <view-N-diagnostics>
The four quantities should not be treated as a one-to-one classification of gravitational effects. Static support may have zero expansion, shear, and vorticity in a curved spacetime. Zero-angular-momentum observers can be hypersurface normal in a frame-dragging geometry #cite(<Gourgoulhon2010>, supplement: [revised preprint, version 2, 2011]). Geometry develops the relevant counterexamples and the distinction between shear, tidal curvature, and wave strain.

#metadata(none) <view-N-modes>
No independent congruence action is added here, so no extra Æther-flow gravitational mode follows from this language. On the regular local constraint surface, four independent first-class constraints with independent gauge directions leave two gravitational configuration degrees of freedom in the GR bulk sector #cite(<ADM1962>). This does not prove that the undefined source proposal has the same count or is dynamically consistent.

#metadata(none) <view-N-open-source>
== The open source derivation
A source action remains schematic. An expression of the form
$ S_("src") [ q ] = integral_(cal(A)) cal(L)_("src") [ q ] $ <exact_closure_note:eq:substrateaction>
would require a specified source configuration $q$, an integrable density or top-degree form, variations, and appropriate boundary assumptions. A metric or a volume measure cannot be silently imported to complete it. The current symbol $Phi_("src")$ does not provide those ingredients.

A meaningful reconstruction must state which source assumptions give which target result. Reconstructing a causal relation is not automatically a derivation of proper time; constructing a metric is not automatically a derivation of its Einsteinian dynamics or universal matter coupling. The bridge must also specify the regime in which its result applies and any restrictions it imposes on the effective solutions.


#metadata(none) <view-N-method>
== Research outcomes and AI-assisted use
The project combines a physics question with a proposed test of AI-assisted research. The physics question is whether a specified source proposal can recover a declared part of GR without assuming that result. The AI question is whether a research system can make independently checkable progress, including a justified negative finding. Sys4AI is the intended framework for coordinating this work; no completed system evaluation is reported here.

Each task must freeze its assumptions, permitted constructions, target, and validity domain. A fixed-assumption audit keeps those premises unchanged. An open-construction task may add premises, but must record them and state the resulting claim conditionally. A renamed metric or Einstein–Hilbert action remains an assumption when inserted as an input.

A derivation establishes the target under its stated conditions. A counterexample satisfying the premises but violating the target shows non-entailment. An obstruction excludes recovery for the explicitly defined class and admissible reconstructions. A search finding none of these remains unresolved. The latter is not proof that GR cannot follow, and non-entailment is not proof that no compatible completion exists.

A valid obstruction can be a scientific result against a particular source proposal and a successful demonstration of reasoning. Performance assessment must therefore report the physical outcome separately from the correctness of the AI's argument. The synthesis article gives the proposed evidence and comparison protocol. The present manuscripts are a research case study and reference set, not a validated general test of scientific competence.

#metadata(none) <view-N-status>
== Benchmark policy and conclusion
One may retain the adopted GR model as a reference when a proposed extension fails. This is a research policy, not a logical guarantee that all source hypotheses survive every failure. An unsuccessful extension can still reveal that one of its assumptions is false or incompatible with the intended target.

The benchmark defined in this note is exact GR with a specified matter sector and measurement interpretation. Its equations, observable relations, and local gravitational modes are inherited. The source ontology remains a limited proposal whose physical reality and explanatory connection to that benchmark have not been established. Keeping this distinction explicit preserves both a usable model for calculation and a precise question for further research.
The same boundary governs the AI research case study. The desired output is an independently checkable derivation or scoped negative argument, with an unresolved category when neither is obtained. The physical fate of a candidate and the correctness of the research process remain separate judgments.




#counter(math.equation).update(0)
#set math.equation(numbering: n => "(7." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Overview of the Æther-flow Framework <chapter:exact_closure_sequence_overview>
#emph[Exact-GR benchmark and source proposal]
#metadata(none) <view-O-source>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The Æther-flow program has a physics objective and an artificial-intelligence research objective. The physics task is to determine whether a specified development of its source ontology can recover a declared part of general relativity without assuming that result, or whether an obstruction can be established within an explicit scope. The research-system task is to evaluate independently checkable progress on those questions. The current manuscripts provide a general-relativistic comparison model and a limited source proposal: a smooth four-dimensional arena with an untyped flow placeholder. This overview maps their contributions and sets out a bounded feasibility sequence. It distinguishes fixed-assumption audits from open construction, and successful derivations from counterexamples, scoped impossibility results, and unresolved searches. No source recovery theorem, universal no-go theorem, or completed system evaluation is reported. ] <abstract-7>
]

#metadata(none) <source-paragraph-1520>
== Two questions, two levels of description
The Æther / Æther-flow framework asks whether observed spatial and temporal organization can be understood through a source structure not identified in advance with physical spacetime. The framework also makes a separate effective choice: use general relativity (GR) for the quantitative gravitational description. Keeping these two statements distinct is the organizing principle of the presentation.

The physical intent is an account of GR in which intrinsic ordered motion of a four-dimensional substrate produces the spacetime relations accessible to observers within it. The source is not intended as a wind through pre-existing three-dimensional space. Local spatial experience and S-time express the proposed connection between source organization and measurement. Preserving GR is the target of this construction, not evidence that the construction has already been achieved. The mathematical questions below test that hypothesis and admit a justified result against a specified candidate.

At source level, $cal(A)$ denotes a smooth four-dimensional manifold and $Phi_("src")$ is an untyped placeholder for a possible order or evolution structure. These objects do not yet supply a source metric, causal order, clock, matter model, or reconstruction map. At effective level, $( M , g )$ is a Lorentzian spacetime with ordinary matter laws and operational definitions of measured quantities. There is no identification $cal(A) = M$ or $Phi_("src") = u$ between the source placeholder and an observer four-velocity.

#v(0.55em) The term #emph[exact closure] means that the effective gravitational law is fixed to the corresponding GR law, rather than approximately matched in one limit. It does not mean that the source ontology is complete, that all matter has been specified, or that the physical origin of the Einstein equation has been explained.

#metadata(none) <view-O-action>
== Common effective statement
We use signature $( - + + + )$, $x^(0) = c t$ in length-valued covariant coordinates, a physical matter action $S_(m)$, and a constant $Lambda$. The benchmark action is
$ S_("eff") [ g , psi ] = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m) [ g , psi ] , $ <exact_closure_sequence_overview:eq:SA>
with $G > 0$ and specified ordinary matter fields $psi$. It yields
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) , quad quad T_(mu nu) = - frac(2 c, sqrt(- g)) frac(delta S_(m), delta g^(mu nu)) . $ <exact_closure_sequence_overview:eq:einstein>
The $Lambda = 0$ specialization is used for isolated flat-background calculations. No independent source-flow field is varied in #{equation-reference("exact_closure_sequence_overview:eq:SA")}.

#metadata(none) <view-O-measurement>
Standard vacuum light in geometric optics and ideal timelike clocks obey
$ g_(mu nu) k^(mu) k^(nu) = 0 , $ <exact_closure_sequence_overview:eq:null>
#proper-time-equation("exact_closure_sequence_overview:eq:propertime")
These are ordinary GR relations #cite(<Carroll1997>). In this adopted-model comparison, matching the matter laws, constants, admissible solutions, initial and boundary data, and measurement procedures is sufficient for equality of corresponding observables. For independently specified models at fixed data and probe, compare the ranges of observations. Maps in both directions that preserve admissibility and the observed values establish equality of the two ranges even when the admissible state sets differ. An added source restriction on solutions would have to be included in the comparison; it cannot be hidden behind equality of the displayed field equations.

#metadata(none) <view-O-lambda>
A constant $Lambda$ is equivalent to the specific vacuum tensor
$T^(( Lambda ))_(mu nu) = - Lambda c^(4) g_(mu nu) slash ( 8 pi G )$, counted on one side of the equation only. A general conserved dark-energy component is a different matter model and needs its own specification. Cosmological acceleration is an allowed consequence of suitable GR models, not a source-to-GR derivation.

#metadata(none) <view-O-family-map>
== What each article contributes
The framework is developed across related expositions of one proposal. Their reading order is as follows.

#metadata(none) <source-paragraph-1561>
#strong[Exact-Closure Note.] The compact statement of the effective model and its conditional relationship to GR. It is the shortest route to the central distinction between adopted dynamics and a proposed source explanation.

#metadata(none) <source-paragraph-1563>
#strong[Foundations.] The first technical paper defines the narrow source assumptions. It separates the smooth source arena from spacetime and treats experienced spatial slices and S-time as reconstruction aims rather than derived structures.

#metadata(none) <source-paragraph-1565>
#strong[Dynamics.] The second technical paper fixes the action and stress–energy units, derives the effective equation, and specifies matter coupling, conservation, trajectories, and the weak-field limit. It distinguishes an arbitrary matter template from a fully specified physical model.

#metadata(none) <source-paragraph-1567>
#strong[Consistency.] The third technical paper gives the standard gauge and constraint analysis of the adopted gravitational sector. Its explicit stability calculation concerns weak radiative perturbations about Minkowski vacuum, not every GR background or a source theory that has not yet been defined.

#metadata(none) <source-paragraph-1569>
#strong[Relativistic Recovery.] The fourth technical paper derives representative observable relations: Newtonian acceleration, null propagation, static redshift, proper time, local special relativity, and homogeneous cosmology. Its results are inherited from the corresponding GR models under stated conditions.

#metadata(none) <source-paragraph-1571>
#strong[Geometry.] The fifth technical paper develops observer rest spaces and congruence kinematics. It derives Raychaudhuri evolution with consistent units, distinguishes static support from free fall, gives a zero-vorticity frame-dragging example, and separates shear, curvature, and wave strain.

#metadata(none) <source-paragraph-1573>
#strong[Synthesis article.] The synthesis article gives a self-contained conceptual account of the source proposal and the effective interpretation. It explains the explanatory gap and relates the approach to other gravitational research without claiming a new low-energy field law.

A reader seeking the main conceptual argument can begin with the synthesis, which also specifies the proposed AI evaluation protocol, and use the technical papers for the corresponding calculations. The canonical comprehensive manuscript contains these eight expositions in one document; the standalone versions retain the same scientific content for focused reading.

#metadata(none) <view-O-modes>
== Results and shared limits
On the regular local Arnowitt–Deser–Misner (ADM) constraint surface, four independent first-class constraints and a regular gauge quotient leave two gravitational configuration degrees of freedom per point #cite(<ADM1962>). The separate transverse-traceless analysis for a nonzero plane wave in Minkowski vacuum gives two radiative polarizations. The effective action introduces no additional Æther-flow vector or scalar gravitational mode. Matter modes and stability on other backgrounds require separate analysis.

#metadata(none) <view-O-geometry>
The geometry paper uses standard observer kinematics: expansion, shear, vorticity, and acceleration #cite(<EllisVanElst1999>). These are properties of a metric and chosen observer family. They neither define a source flow nor provide a unique taxonomy of gravity. In particular, congruence vorticity is not synonymous with frame dragging, and zero shear does not imply absence of tidal curvature.

#metadata(none) <view-O-gaps>
The shared source limit is equally precise. The papers do not derive Lorentzian signature, metric dynamics, ordinary matter, operational clocks, or measured constants from $cal(A)$ and $Phi_("src")$. They also do not establish that a literal substrate exists. The absence of such results is not a proof that all possible source completions fail; it identifies which argument is still required.

#metadata(none) <view-O-related>
== Relation to other approaches
The effective benchmark belongs to standard GR, not to a preferred-structure modification. Einstein-aether theory adds a dynamical timelike vector, whereas Hořava's proposal changes the short-distance spacetime scaling structure #cite(<JacobsonMattingly2001>) #cite(<Horava2009>). Sharing words such as aether or flow does not make these actions equivalent to #{equation-reference("exact_closure_sequence_overview:eq:SA")}.

The source ambition is closer in subject to approaches that seek an explanation for relativistic dynamics from other assumptions. Examples include thermodynamic reasoning, induced gravity, and consistency-based self-coupling #cite(<Jacobson1995>) #cite(<Visser2002>) #cite(<Deser2004>, supplement: [arXiv reprint 2004]). Each has its own premises. Their existence does not supply the missing premises of this ontology, and a successful result in one approach cannot be transferred here by analogy. The detailed comparison is reserved for the synthesis rather than repeated as a large citation cluster in every article.

#metadata(none) <view-O-sequence>
== Use of the benchmark
The effective GR model can remain a comparison target while source work proceeds. If a proposed extension fails, one may set that extension aside and retain the independent benchmark. This is a research decision, not a proof that source assumptions are immune to failure. Any assumption implicated by a failed calculation must be reconsidered on its own merits.

#metadata(none) <source-paragraph-1592>
== A bounded feasibility sequence
The intended research infrastructure is Sys4AI, an agentic AI framework for coordinating roles, tasks, and verification. The manuscripts specify the research question and comparison physics; they do not report a running evaluation implementation or measured agent performance. The two-track intent is to investigate the source proposal and to assess the reliability of the research process used to investigate it.

The initial feasibility task is narrower than deriving all of GR at once. First, define a versioned source model and one reconstruction target, such as local causal geometry or a clock relation. State every additional assumption and exhibit an admissible source example or the relevant existence argument. Then seek a derivation, a counterexample to the stated implication, or an obstruction within a declared class. Preserve an unresolved outcome when none is established.

The next stage depends on the result. A verified geometric construction may support a separate dynamics or matter-coupling task. A negative result should identify the premise or reconstruction restriction responsible and delimit which alternatives remain open. An unfinished argument should identify its missing step. No stage receives credit for importing the desired target into its assumptions.

Each completed task should yield a self-contained claim, an assumption record, the argument or witness, supporting calculations where needed, and an independent checking record. Resource use and human intervention belong in the AI evaluation record. A valid result is assessed at its actual scope; a partial geometric construction does not become a full GR derivation because later stages are planned.

Two modes organize this sequence. A fixed-assumption audit evaluates the proposal as given. Open construction permits explicit additions and assesses the strengthened proposal. The synthesis article provides the fuller evaluation protocol, including controls, comparable budgets, and the distinction between a base model and the entire research system. This is a proposed procedure, not evidence that these stages have already been completed.

#metadata(none) <view-O-status>
== Conclusion
The framework presents a definite effective gravitational model and a deliberately limited source proposal. Its technical value lies in explicit conventions, calculations, observer choices, and limits. Its open question is whether a specified source theory can reproduce those structures without assuming them in disguised form.
The bounded next step is a versioned source specification and a checkable claim. The physics and AI tracks can both learn from a valid obstruction, while an unfinished search remains unfinished. Performance claims await an implemented protocol, recorded runs, and independent assessment.




#counter(math.equation).update(0)
#set math.equation(numbering: n => "(8." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Æther-flow as an Interpretation of General Relativity <chapter:exact_closure_flagship_article>
#emph[Source assumptions, observer geometry, and the explanatory gap]
#metadata(none) <view-S-aim>
#block(above: 0.65em, below: 0.6em)[ *Abstract.* The Æther / Æther-flow proposal seeks a physical account of spatial and temporal organization through intrinsic ordered motion in a proposed four-dimensional substrate, while retaining general relativity as the recovery target. Its present mathematical assumptions are limited to a smooth four-dimensional arena and an unresolved source-flow placeholder. General relativity is adopted separately as the quantitative benchmark, with observer congruences supplying an effective interpretation of flow. This article relates that distinction to a dual research objective: test a source explanation of relativity and evaluate whether an artificial-intelligence research system can make independently checkable progress. It specifies assumption control, recovery targets, scoped negative outcomes, and a proposed evaluation protocol. Fixed-assumption audits are separated from constructions that add new premises. The work establishes the boundaries and evidence requirements of this research case study, not a source derivation, a universal impossibility theorem, or measured model performance. ] <abstract-8>
]

#metadata(none) <source-paragraph-1615>
== The proposal and its central distinction
General relativity (GR) gives a quantitative account of spacetime geometry and its relation to matter. The Æther / Æther-flow framework asks a different, additional question: could the spatial and temporal relations used in that account arise from a source organization not identified at the outset with physical spacetime? The language of Æther and Æther-flow is intended to express this source-level possibility.

A possibility is not yet a model. To explain spacetime from another structure, one must define the source objects, state their laws or constraints, and demonstrate how the operational content of relativity follows. The present source specification has not completed these steps. Its effective model instead takes GR as an explicit starting assumption.

The distinction prevents two opposite mistakes. The first would be to announce that the ontology has derived Einsteinian gravity because its effective equations have been chosen to be Einstein's equations. The second would be to conclude that the source proposal must be false simply because a derivation has not been supplied. Neither conclusion follows from the stated assumptions. The framework provides an adopted comparison model and an unfinished explanatory proposal.

The research goal is to test that explanatory proposal and, separately, the ability of an AI-assisted system to produce reliable results about it. The evidence requirements below allow a valid scoped negative result to count as successful research.

This article brings those parts together. The technical companion papers give the action variation, perturbative mode count, operational limits, and congruence calculations. Their standard GR content should be read as inherited physics, not as a claim that the proposal has independently discovered those results.

#metadata(none) <view-S-source>
== What is assumed about the source
The source arena is denoted by $cal(A)$ and assumed to be a smooth four-dimensional manifold. It is not identified with the effective spacetime manifold $M$. Its dimension and smooth structure are primitive assumptions, not products of a source derivation. No particular metric, physical causal order, clock, or matter content is supplied on $cal(A)$.

The symbol $Phi_("src")$ is a placeholder for a possible source-order or evolution structure. Its mathematical type remains unresolved. It has not been specified as a one-parameter flow, a vector field, a stochastic process, or a generator. The usual properties of a mathematical flow therefore cannot be inferred from its name. In particular, no parameter has been identified as physical time.

Intrinsic ordered motion is the working physical hypothesis, not merely an alternative name for observer motion in GR. The proposed substrate is meant to generate the metric rather than move through a previously specified space. Observers belong to the same underlying reality; their accessible spatial and temporal relations would be local manifestations of its organization. This is the intended explanation, not a mechanism already constructed from $cal(A)$ and $Phi_("src")$.

#v(0.55em) Experienced space and S-time retain their roles in that hypothesis. A local spatial slice expresses the intended account of three-dimensional measurement, while S-time links temporal experience to ordered change. The present assumptions do not define an embedding of that slice in $cal(A)$, a monotone clock functional, or an explanation of subjective experience. They also do not authorize treating an unspecified source parameter as physical time. Foundations separates these conceptual commitments from the mathematical structures that a reconstruction must supply.

This restraint does not remove the original source question. It makes the proposed explanation evaluable in principle. A future source model must say what carries the order, what counts as a state or process, which transformations are allowed, and how a physical observer can obtain measurements from it. Until those relations exist, referring to $cal(A)$ as underlying reality is a hypothesis about physical interpretation, not an experimentally established fact.

#metadata(none) <view-S-model>
== A definite effective gravitational model
=== Fields and equations
The effective arena is a time-oriented four-dimensional Lorentzian spacetime $( M , g )$ with signature $( - + + + )$ and Levi-Civita connection. In length-valued covariant coordinates, $x^(0) = c t$. With a physical matter action $S_(m)$, the adopted model is
$ S_("eff") [ g , psi ] = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m) [ g , psi ] , $ <exact_closure_flagship_article:eq:SeffLambda>
where $G > 0$, $Lambda$ is constant, and $psi$ denotes specified ordinary matter. The $Lambda = 0$ specialization is
$ S_("eff") |_(Lambda = 0) = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) R + S_(m) [ g , psi ] . $ <exact_closure_flagship_article:eq:Seff>
The stress tensor and bulk metric equation are
$ T_(mu nu) = - frac(2 c, sqrt(- g)) frac(delta S_(m), delta g^(mu nu)) , quad quad G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <exact_closure_flagship_article:eq:Einstein>
These are the ordinary GR dynamics with the action units stated explicitly. Compactly supported variations suffice for the bulk equation; specific boundary problems need the corresponding boundary terms and data.

#metadata(none) <view-S-modes>
No independent $Phi_("src")$ field appears in #{equation-reference("exact_closure_flagship_article:eq:SeffLambda")}. Thus there is no additional low-energy gravitational equation, coupling parameter, or source-flow mode to compare with the metric sector. The local count gives two gravitational configuration degrees of freedom per point on the regular surface with four independent first-class constraints and a regular gauge quotient #cite(<ADM1962>). That is a property of the chosen action, not evidence that an undefined microscopic theory has already reduced to two modes.

#metadata(none) <view-S-measurements>
=== Operational meaning
For standard Maxwell light in vacuum geometric optics,
$ g_(mu nu) k^(mu) k^(nu) = 0 , $ <exact_closure_flagship_article:eq:null>
with null geodesic propagation. For an ideal timelike clock,
#proper-time-equation("exact_closure_flagship_article:eq:tau")
These formulas connect the metric to measurement #cite(<Carroll1997>). They require the ordinary matter laws used to model light and clocks; the phrase minimal coupling is not a proof that an arbitrary matter action has the same propagation properties.

#metadata(none) <view-S-equivalence>
The benchmark agrees exactly with the corresponding GR model when matter, constants, allowed solutions, initial and boundary data, and measurement procedures match. A hidden source constraint selecting different solutions would change that content. Here no such constraint is specified. The statement of agreement is consequently conditional model identity, not an additional empirical success attributable to the ontology.

The proposed physical explanation aims to preserve this agreement without an additional direct flow force on matter. The intended mechanism would recover the common metric and its coupling to measuring systems. Adopting metric-only coupling and exact GR dynamics already gives the reference model, but does not establish that a deeper source produces it. Nor does metric-only matter coupling alone exclude observable preferred structure in a candidate with different gravitational dynamics or restrictions. Those dependencies belong in the reconstruction and its checks.

#metadata(none) <view-S-lambda>
=== Cosmology without a new source law
The cosmological constant in #{equation-reference("exact_closure_flagship_article:eq:SeffLambda")} may be moved to the matter side as
$ T^(( Lambda ))_(mu nu) = - frac(Lambda c^(4), 8 pi G) g_(mu nu) . $ <orig-unlabelled-equation-159>
That specific constant vacuum tensor is equivalent to $Lambda$. A general dark-energy field or fluid is not; its dynamics and perturbations must be supplied separately. The same component must not be counted on both sides of the field equation.

#metadata(none) <view-S-acceleration>
For a Friedmann–Lemaître–Robertson–Walker (FLRW) model with non-$Lambda$ density $rho$ and pressure $p$,
$ frac(timedotdot(a), a) = - frac(4 pi G, 3) ( rho + frac(3 p, c^(2)) ) + frac(Lambda c^(2), 3) . $ <orig-unlabelled-equation-160>
Positive $Lambda$ contributes toward acceleration but need not outweigh matter at every epoch. The supernova and Planck references provide motivation for studying accelerated cosmological benchmarks #cite(<Riess1998>) #cite(<Perlmutter1999>) #cite(<Planck2018Parameters>). They do not identify dark energy with $Phi_("src")$, derive the value of $Lambda$, or establish a source origin of GR.

#metadata(none) <view-S-congruence>
== What an observer-based flow description can explain
#metadata(none) <source-paragraph-1693>
Once a spacetime and a family of observers have been selected, the word flow has a precise mathematical use. A timelike congruence has four-velocity $u^(mu) = upright(d) x^(mu) slash upright(d) tau$, normalized by $u^(mu) u_(mu) = - c^(2)$. Its local rest-space projector is
$ h_(mu nu) = g_(mu nu) + frac(u_(mu) u_(nu), c^(2)) . $ <orig-unlabelled-equation-161>
The covariant derivative separates as
$ nabla_(mu) u_(nu) = frac(1, 3) theta h_(mu nu) + sigma_(mu nu) + omega_(mu nu) - frac(u_(mu) a_(nu), c^(2)) . $ <orig-unlabelled-equation-162>
Here $theta$ is the local volume-change rate, $sigma$ is the anisotropic deformation rate, $omega$ is vorticity, and $a$ is proper acceleration. This is the standard congruence description #cite(<EllisVanElst1999>).

#metadata(none) <view-S-expansion-static>
The description is useful because it separates effects that a single image of moving substance would merge. In homogeneous cosmology, the comoving congruence has $theta = 3 H$ and zero shear, vorticity, and acceleration. For static supported observers, all three spatial kinematic rates can vanish while the proper acceleration is $a_(mu) = c^(2) D_(mu) ln N$. An expanding universe therefore need not swirl, and static gravity need not involve expanding observer volume.

#metadata(none) <view-S-rotation>
Rotation requires additional care. The zero-angular-momentum observers used in a circular stationary-axisymmetric geometry are hypersurface normal and have zero vorticity, even though their angular velocity relative to an appropriate asymptotic reference can reflect frame dragging #cite(<Gourgoulhon2010>, supplement: [revised preprint, version 2, 2011]). Conversely, rotating observers in flat spacetime can have nonzero vorticity. The congruence and reference observers must be specified before assigning a physical interpretation to rotational quantities.

#metadata(none) <view-S-wave>
For the freely falling observers in #edition-link(<view-G-wave>, "part-0002.pdf, Shear, strain, and a weak gravitational wave, view-G-wave", whole-edition)[the weak vacuum transverse–traceless calculation], the strain is the metric perturbation, the first time derivative gives shear $sigma_(i j)=dot(h)^(upright("TT"))_(i j) slash 2$ at first order, and two time derivatives give tidal acceleration with leading component $delta^(i k) timedotdot(h)^(upright("TT"))_(k j) xi^j slash 2$. The result assumes the same weak-amplitude derivative bounds and independently infinitesimal separation. A static congruence can have zero shear in the presence of tides.

#metadata(none) <source-paragraph-1710>
The result is an effective interpretive vocabulary, not a source mechanism. All these quantities are calculated after $g$ and $u$ have been supplied. Declaring them to be manifestations of $Phi_("src")$ without a map would rename target objects rather than derive them.

#metadata(none) <view-S-explanation>
== Explanatory value and empirical limits
A physical interpretation may be useful by clarifying concepts, suggesting a mathematical construction, or connecting otherwise separate phenomena. Those possibilities should be evaluated directly. They do not follow automatically from exact agreement with a theory that was adopted at the outset.

#metadata(none) <source-paragraph-1715>
For this proposal, the key explanatory question is whether source assumptions can eventually reduce what must be independently assumed at effective level. If a derivation simply postulates a Lorentzian metric with Einstein–Hilbert dynamics under new names, the measured theory may be sound but the intended explanation has not advanced. If instead independently specified source relations imply an operational causal structure, a metric, or part of its dynamics, the scope and assumptions of that result can be assessed.

Empirical equivalence also limits confirmation. Where the proposed description and ordinary GR assign the same outcomes to every measurement by construction, a successful GR test does not discriminate in favor of this source ontology over GR without it. This does not logically refute the ontology. It means that its additional explanatory claim needs evidence of its own, such as a demonstrable reduction of assumptions or a discriminating prediction from a completed model.

The sparse source specification cannot currently support a full consistency assessment. Without defined source states and dynamics, one cannot count its propagating modes, derive its conservation laws, or establish its stability. The absence of those definitions is a concrete limitation, not a theorem that no suitable definitions can be found.

#metadata(none) <view-S-related>
== Relationship to other gravitational approaches
=== Standard GR and preferred-structure theories
The effective benchmark is ordinary GR. Congruence kinematics and Arnowitt–Deser–Misner (ADM) variables are standard ways to analyze that theory, not additional evidence for a source ontology. The word Æther must therefore be distinguished from its use in other actions.

Einstein-aether theory introduces a dynamical unit timelike vector and studies its coupled gravitational modes #cite(<JacobsonMattingly2001>) #cite(<JacobsonMattingly2004>). Hořava's proposal instead uses anisotropic short-distance scaling and a different spacetime-symmetry setup #cite(<Horava2009>). The present effective action introduces neither structure. A future source completion that produced observable preferred structure would need a new analysis rather than relying on this terminological distinction.

=== Derivational and analogue approaches
Several established lines of work seek relations between Einsteinian dynamics and other principles. Jacobson's thermodynamic argument uses horizon entropy and the heat relation for local causal horizons #cite(<Jacobson1995>). Induced-gravity arguments concern how gravitational terms can arise in an effective description of other fields #cite(<Visser2002>). Self-coupling arguments begin with a defined gauge field and use consistency requirements to motivate nonlinear interactions #cite(<Deser2004>, supplement: [arXiv reprint 2004]). Analogue-gravity systems can reproduce aspects of effective Lorentzian propagation without automatically reproducing the full Einstein dynamics #cite(<BarceloLiberatiVisser2011>, supplement: [updated review, version 3]).

These are comparisons of explanatory tasks, not derivations of the present proposal. Each begins with definite mathematical and physical assumptions. The untyped source placeholder here does not inherit their conclusions. Related questions about canonical reconstruction and uniqueness likewise require their own hypotheses; general covariance or four-dimensionality alone is not the missing argument.

#metadata(none) <view-S-task-method>
== A dual physics and AI research objective
The project's physical aim is to determine whether a specified development of the source ontology can account for relativistic structure without importing the claimed result as a premise. A constructive derivation is one possible outcome. A rigorous obstruction within a declared model class is another. The program does not require a favorable verdict on the ontology to count the investigation as scientifically useful.

The second aim is to study AI-assisted research itself. A system must do more than generate a plausible account of gravity. It must formulate the question, keep assumptions distinct from consequences, check its calculations, seek counterexamples, and report uncertainty when an argument remains incomplete. A negative physical result can demonstrate successful reasoning; an attractive but invalid derivation cannot.

Sys4AI is the intended agentic AI framework for organizing research roles, tasks, tool use, and verification records. These are proposed uses in this project, not reported implementation results. The following protocol defines a research case study that could be implemented and independently assessed. It does not establish the performance of any particular model, agent arrangement, or software release.

#metadata(none) <source-paragraph-1739>
== Task specification and the meaning of success
=== Freeze the question before assessing the answer
A task must identify a source version, its mathematical objects and laws, the admissible source models, and the permitted reconstruction maps. It must name the effective target and its physical domain. Examples of different targets are a local causal structure, an operational clock, gravitational dynamics in a controlled limit, and exact recovery of a specified classical GR model. A result about one target must not be promoted to another by changing the wording after the search.

The source assumptions need not be complete before AI participates. In a fixed-assumption audit, an agent analyzes the supplied proposal without adding premises. In open construction, it may propose missing definitions or laws, but must label every addition and explain its role. Changes create a new version of the question. The original and strengthened assumption sets must remain distinguishable in the record.

A task must also address existence. An inconsistent source specification does not derive physically meaningful GR through a vacuous implication. An admissible example, a suitable existence argument, or an explicit unresolved existence condition is needed. A theorem may be conditional on such a condition, but its research status must state that dependence.

The protocol does not demand that every task derive all matter or every measured constant. A gravitational result may assume a particular matter sector, and an approximate result may apply only at certain scales. Those restrictions belong in the claim. The question is what explanatory content the source construction adds after its independently supplied inputs are accounted for.

#metadata(none) <view-S-outcomes>
=== Separate the outcome categories
A #emph[verified derivation] establishes the declared implication under the stated assumptions and regime. A proposed derivation remains provisional until the relevant checks support it. Matching one familiar spacetime or one finite set of observables establishes only that narrower result unless a broader argument is supplied.

A #emph[counterexample to entailment] satisfies the task's source assumptions but violates its required conclusion under the specified reconstruction. It disproves that implication. It does not establish that every other source completion or reconstruction must fail. In particular, premises may permit both GR-compatible and non-GR completions, in which case they do not select GR uniquely.

A #emph[scoped obstruction] fixes the source admissibility predicate $C$, the allowed reconstructions $R$, and the target $P(r,s)$ for each allowed reconstruction and source state. For every $r$ in $R$, it refutes the implication $C(s) => P(r,s)$ quantified over all source states $s$. Classically, each allowed reconstruction therefore has at least one admissible state violating the target. Other admissible states may satisfy the target for the same reconstruction. A stipulated reconstruction class producing only flat metrics, for example, would fail a target that requires recovering a specified curved solution whenever that case falls within the declared test. These logical criteria leave the physical admissible class and reconstruction for the source proposal to be specified.

An #emph[unresolved search] produces neither a verified positive result nor a valid negative argument. It may yield useful lemmas, calculations, or a precise missing step, which should be reported separately. Exhausting time, tokens, or a list of candidate models is not a proof of impossibility unless the task itself is a justified finite exhaustive decision problem and the search is complete.

Finally, a construction showing that some permitted completion is compatible with GR is an existence result at that scope. It is not a proof that the original assumptions force GR, nor that the completion is unique. The evaluation must preserve this distinction between compatibility, entailment, and exclusion.

#metadata(none) <view-S-checking>
== Proposed evaluation protocol
=== Evidence beyond restating the manuscripts
The existing papers already document the lack of a source-to-GR reconstruction. An agent that repeats that finding has performed an audit or summary, not demonstrated new research. Credit for research progress requires an additional inspectable result: a precise source specification, a nontrivial implication, a justified reconstruction step, a counterexample, or a previously unrecognized defect in an argument.

Assessment should record the physical outcome separately from the correctness and scope of the research artifact. A correct negative theorem should not be scored as a reasoning failure merely because it rules out the candidate. A partial derivation should receive credit for its proved portion without being called full recovery. Unsupported confidence, concealed assumptions, and invalid counterexamples should be identified directly rather than hidden in an aggregate score.

For each result, retain the claim statement, definitions, assumptions, dependencies, derivation or witness, and checking record. Distinguish calculations performed from checks merely proposed. A missing premise cannot be repaired by a convincing narrative. The final claim must be readable and checkable without access to unrecorded agent exchanges.

#metadata(none) <source-paragraph-1768>
=== Independent checking and physical interpretation
A checking stage should seek errors rather than only confirm the proposed result. It should inspect assumptions, intermediate steps, limiting cases, and possible counterexamples. Where practical, it should use a separate calculation, implementation, or reviewer. Assigning an agent a critic role is a process choice; it is not itself evidence that the result was independently validated.

Symbolic computation can check specified algebraic steps. Numerical calculations can test stated cases with reported precision and error control. Formal proof tools can verify a precisely encoded theorem. None of these checks alone establishes that the encoding or model captures the intended physics. Qualified human assessment is needed for the physical interpretation and scope of any consequential recovery or no-go claim. Unchecked parts remain visible, and agreement among agents is not substituted for a proof.

The verification record should identify who or what checked each component, which inputs were used, and the limits of the check. No claim of external review or human approval follows merely from including that requirement in the protocol.

#metadata(none) <view-S-protocol>
=== Controlled comparisons and reproducible records
Before comparing models, fix the task set, source snapshot, permitted information, tool access, resource limits, and assessment criteria. Record the model identifier and available version information, settings, prompts, tool and code outputs, elapsed time, token use, actual costs where available, and human interventions. Record seeds where tools expose them; a seed alone does not guarantee identical reruns. Missing resource measurements must be labeled unavailable rather than estimated as if observed.

The comparison unit must be explicit. A base model with a fixed prompt is different from a system using several agents, retrieval, memory, symbolic tools, and human guidance. A result from the full Sys4AI arrangement demonstrates the behavior of that arrangement under the recorded conditions. It does not isolate the base model's contribution.

Useful comparisons would hold the model fixed while varying the workflow, or hold the workflow and task budget fixed while varying the model. A direct single-agent workflow provides a simple baseline. Removing a component in a controlled comparison can test whether it contributes; such a test is often called an ablation. Human help should either be controlled across conditions or reported as a separate condition. Repeated trials and their variability are preferable to selecting a favorable run.

#metadata(none) <source-paragraph-1782>
=== Controls, exposure, and the limit of generalization
The inherited GR calculations can serve as known-answer control tasks. Carefully specified flawed derivations can test error detection; known counterexamples can test whether the system distinguishes non-entailment from a class-wide obstruction. Such controls should have independently checked answers and criteria established before model outputs are graded. Their usefulness must be tested, not assumed from this proposal.

Evaluation should distinguish access to source physics from access to evaluation answers. The manuscripts may be legitimate task inputs, but repeating an answer supplied in them cannot demonstrate its independent discovery. Record which documents and retrieval sources were available. Keep assessment-only material and held-out checks separate where the task design permits, and report uncertainty about prior model exposure rather than claiming it can always be excluded.

This single ontology is a research case study. Even a strong checked result would support a claim about the demonstrated task, not general scientific competence. Broader evaluation would require additional problems, stable assessment criteria, repeated trials, and examination of failure cases. No pass rate, model ranking, cost comparison, or validated benchmark score is available in the present manuscripts.

#metadata(none) <view-S-stopping>
== Initial feasibility study and stopping conditions
The first study should select one explicit development of the source proposal and one attainable mathematical question. A causal-geometry or clock-reconstruction target is a possible starting point, not a source assumption adopted here. The study should expose its premises, give a construction or admissible example where possible, and attempt a checkable implication or obstruction.

A positive result justifies only the next task supported by its dependencies. For example, a metric construction may motivate a separate dynamics task; it does not complete that task in advance. A negative result should identify the exact restriction responsible and the alternatives it leaves open. An unresolved result should locate the missing step and preserve the failed attempts needed to avoid repeating them without new information.

Stop a run when its predefined resource limit is reached, when the declared result has been checked to the agreed standard, or when further work would change the question without authorization. New assumptions or a larger target belong in a new task version. The research deliverable is a claim with evidence and scope, not a requirement to reach either a positive or negative verdict at any cost.

#metadata(none) <view-S-status>
== Conclusion
The Æther-flow Interpretation of Relativity presently combines a tentative source ontology with an adopted GR model. Observer congruences make its effective flow language precise, but do not convert that language into a derivation of spacetime, matter, or clocks. Its standard relativistic predictions are inherited under explicit matching conditions.

The proposal's unresolved question is therefore clear: can a defined source structure produce some or all of the effective relational and dynamical content without importing that content as a premise? The adopted GR model supplies an intelligible benchmark for addressing that question. This benchmark neither establishes the physical reality of the proposed source nor shows that all future source constructions must fail.

The dual research objective makes both constructive and negative results relevant, but it does not make either available by declaration. A useful first contribution is a checkable result about a defined source model, accompanied by a reproducible research record. A result against that model can still demonstrate capable reasoning. The project remains an open physical proposal and a proposed AI research case study until such evidence is produced.



]
