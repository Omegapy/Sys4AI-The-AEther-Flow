// Native migration of the frozen comprehensive source.
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/dynamics-variation.typ": metric-variation, interior-stationarity, scalar-equivalence, variational-formal-scope
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": ink
#import "/aether-flow-ontology/publication/shared/notation.typ": Sub, PhiSrc, Order, Ph, Proj, TT, dd
#let timedotdot(body) = math.accent(body, "̈")
#let boxed(body) = box(stroke: 0.5pt + ink, inset: (x: 4pt, y: 5pt), math.display(body))
#let equation-reference(name) = ref(label(name), supplement: none)
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-navigation.typ": edition-link

#let material(whole-edition: false) = [
#counter(math.equation).update(0)
#set math.equation(numbering: n => "(1." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Ontology: Foundations <chapter:foundations>
#metadata(none) <view-F-aim>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The Æther / Æther-flow framework asks whether spatial and temporal relations can be recovered from intrinsic ordered motion in a proposed four-dimensional source structure, rather than assumed at the outset. Its present assumptions specify a smooth four-dimensional manifold but leave the mathematical type of the source flow unresolved. General relativity is adopted separately as the quantitative gravitational benchmark. This paper defines the source vocabulary, separates interpretive aims from mathematical results, and sets the conditions for assessing a future reconstruction. The research has two purposes: investigate a source explanation of relativity and evaluate whether an artificial-intelligence research system can produce independently checkable deductions or scoped negative results. A counterexample to entailment, an obstruction within a specified model class, and an unresolved search have different meanings. No source-to-spacetime derivation or general impossibility theorem is established here. ] <abstract-1>
]

== The question and the present answer
#metadata(none) <source-paragraph-0198>
The Æther / Æther-flow framework is motivated by a question about physical explanation: could the spacetime relations described by relativity arise from a more basic organization, rather than being the starting point of the account? The words #emph[Æther] and #emph[Æther-flow] express that aim. They do not, by themselves, specify the objects or laws needed to answer it.

#metadata(none) <source-paragraph-0200>
The project uses this source question as both a physics investigation and a proposed AI-assisted research case study. Its physical aim is a deeper account of GR, not a departure from its predictions introduced for its own sake. GR agreement is the recovery target against which source candidates are tested, not a guaranteed outcome. A valid argument against a specified candidate is therefore an acceptable research result.

The present framework takes a conservative position on the measurable physics. It adopts general relativity (GR), with a single Lorentzian metric and specified ordinary matter, as the effective gravitational model. The source proposal is kept separate. This separation allows familiar relativistic calculations to be used without implying that the proposed source already explains their origin.

There are consequently two different questions. One is whether the adopted effective model reproduces the observations that the same GR model reproduces. Conditional on identical matter, parameters, solutions, and measurement rules, it does. The other is whether the source assumptions produce that effective model. No construction establishing the second statement is supplied here. The distinction is substantive: agreement obtained by adopting a theory is not evidence that its equations have been derived from another theory.

This paper establishes the vocabulary and the scope of that distinction. Dynamics states the effective action; Consistency examines its local gravitational degrees of freedom; Relativistic Recovery derives representative measurement relations; Geometry explains the observer-congruence language used to interpret them. Those companion analyses concern GR unless a source-to-target connection is explicitly supplied.

#metadata(none) <view-F-intent>
== Physical intent and intrinsic ordered motion
The working ontological hypothesis is that the Æther is a physical four-dimensional substrate and that Æther-flow is its intrinsic ordered motion. Here #emph[substrate] means a proposed underlying physical reality, not an independently observed material. The intended explanation would connect its organization to the spacetime geometry measured through clocks, distances, and light signals. The smooth manifold specified below supplies a mathematical starting point; it does not establish the physical existence of that substrate.

Observers are conceived as part of the same underlying reality, with access to local relations rather than a view from outside it. “Experienced space” names the proposed account of local three-dimensional spatial measurements. “S-time” names the intended connection between ordered change and temporal experience. These remain working hypotheses. Neither an embedded spatial slice nor a calibrated clock functional follows merely from giving them names.

The flow is not intended as a wind through an already existing three-dimensional space. Rather, the research asks whether intrinsic source relations can generate the metric, the structure that assigns spacetime intervals and causal directions. This reverses the explanatory order of ordinary motion described using a metric and a clock. A mathematical definition of source motion must therefore state its ordering or parameter structure without silently treating that structure as already measured physical time.

This distinction preserves the physical intent without treating it as an accomplished mechanism. Calling the source four-dimensional does not supply its laws, explain how observers are represented, or establish agreement with GR. Those are reconstruction requirements. The effective model below is the comparison target, not evidence that the proposed source already produces it.

#metadata(none) <source-paragraph-0217>
It is also important not to confuse this use of Æther with Einstein-aether theory. The latter introduces a dynamical unit timelike vector with an action and additional coupled modes #cite(<JacobsonMattingly2001>) #cite(<JacobsonMattingly2004>). The effective model here contains no corresponding independent gravitational vector. An observer's four-velocity will appear in the geometric description, but choosing observers is not the same operation as adding a field equation for a new physical substance.

#metadata(none) <view-F-source>
== The source assumptions
#block[
*Definition (Source arena).*
The symbol $cal(A)$ denotes a smooth four-dimensional manifold. Its manifold structure and dimension are assumed. No particular topology is selected by this statement, and no Lorentzian metric, causal order, physical clock, or matter content is assigned to it.
]
The source text describes these assumptions as #emph[primitive debt]: they are structure used at the beginning, not structure recovered by a derivation. Here that phrase means only “assumed rather than explained.” A later proposal may justify or replace these assumptions, but they cannot currently be advertised as consequences of Æther-flow.

#metadata(none) <view-F-untyped>
#block[
*Definition (Unspecified source structure).*
$Phi_("src")$ is a placeholder for a possible source-order or evolution structure. Its mathematical type has not been fixed. It is not yet a map, vector field, differential operator, stochastic process, group action, or physical-time parameter.
]
The distinction between a placeholder and a mathematical flow matters. A conventional flow might be specified by maps $Phi_(lambda)$ obeying a composition law and defined on a parameter domain. Writing such maps here would add assumptions about that domain, composition, and perhaps invertibility. The source definition explicitly leaves those choices unresolved. We therefore retain $Phi_("src")$ without assigning it a convenient but unsupported type.

The source package can be summarized as
$ cal(A) quad "smooth" , quad quad dim cal(A) = 4 , quad quad Phi_("src") quad "not yet typed" . $ <orig-unlabelled-equation-001>
This is a statement of the current setup, not a closed source theory. It supplies no state space for evolving degrees of freedom, no admissible variations, no dynamics, no observables, and no map to clocks or detectors. These omissions constrain what can be inferred; they do not establish that every future specification will fail.


#block[
*An arena witness.* Ordinary $bb(R)^4$ with its identity chart gives a nonempty, Hausdorff, second-countable smooth four-dimensional example. This witnesses the arena clause. A model of source motion, observers or an operational clock requires further data. The independent atlas and dimension correspondence and complete public checking remain open.

#block[The smooth manifold is the only mathematical source structure specified here. Its dimension counts local coordinates. Neither that count nor smooth chart transitions assign intervals, causal order, evolution, or a rule for reading a clock. The Euclidean arena witness illustrates this limited existence claim: its use as a manifold does not choose its Euclidean metric as a physical source law. Typing the placeholder as parameterized maps, a vector, or a clock would be a new premise in an open construction. This fixed audit leaves those choices open.] <task020-arena>
] <scope-arena-witness>
#metadata(none) <view-F-bridge>
== Source arena and physical spacetime
#metadata(none) <source-paragraph-0238>
Let $M$ denote the effective spacetime manifold and $g_(mu nu)$ its metric. Writing $( M , g )$ separately from $cal(A)$ prevents an ambiguity present in informal descriptions of the ontology. Both arenas may be four-dimensional, but equal dimension does not identify them. Nor does smoothness supply a metric or a causal cone.

A source-to-target reconstruction would need to explain how some independently defined source data determine, approximate, or otherwise represent $( M , g )$ and its operational content. Whether this requires a map between manifolds, a map between state spaces, a quotient, or a limiting construction depends on the source model. No one of these possibilities is adopted here.

It follows that a familiar GR congruence $u^(mu)$ cannot simply be declared equal to $Phi_("src")$. The former is a well-defined vector field on an already Lorentzian spacetime; the latter has neither a type nor a target map. The geometric use of the word flow here is therefore an effective description of observer motion, not a construction of source motion.

A further distinction concerns reality claims. Selecting $cal(A)$ as a mathematical arena does not establish that a physical substrate with that structure exists. Its proposed physical role is an ontological hypothesis. The effective metric, in contrast, already has an operational role within the adopted model: it enters the rules used to compare clocks, trajectories, and light signals. A future bridge must connect these roles rather than relying on the common use of geometric language.

#metadata(none) <view-F-rest>
== What “experienced space” would need to mean
#metadata(none) <source-paragraph-0247>
The phrase #emph[experienced spatial slice] originally expressed the aim of explaining why observers describe local measurements using three spatial directions. GR already provides a precise local construction for that purpose. Given a future-directed four-velocity normalized by $u^(mu) u_(mu) = - c^(2)$, define
$ h_(mu nu) = g_(mu nu) + frac(u_(mu) u_(nu), c^(2)) . $ <orig-unlabelled-equation-002>
The projector $h^(mu)_(nu)$ selects vectors orthogonal to $u^(mu)$. Its image is a three-dimensional local rest space. This is an observer-dependent tangent-space statement, not a new source derivation #cite(<EllisVanElst1999>).

#metadata(none) <view-F-slice>
Three different ideas must not be merged. A rest space specifies local spatial directions. A spacelike hypersurface organizes events into a spatial surface when the required integrability conditions hold. A visual scene is reconstructed from received signals and need not correspond to events simultaneous in that rest frame. The ontology has not shown that any of these is an embedded slice of $cal(A)$.

#metadata(none) <source-paragraph-0255>
For a smooth timelike congruence, vanishing vorticity gives local hypersurface orthogonality. A global slicing needs additional global conditions. The present framework does not assume that every observer family defines a global three-space, and it does not derive a source embedding $Sigma ↪ cal(A)$. A future account of experienced space must state which of these operational or geometric targets it aims to reconstruct.

#metadata(none) <view-F-stime>
== S-time: order, duration, and experience
S-time is retained as the name of an interpretive aim: relating temporal experience to the organization of change. No S-time functional is defined by the present source package. In particular, no monotonicity law or calibration identifies source order with measured duration.

Order and duration are different. An order may distinguish which events can precede others without assigning a number of seconds to an interval. In relativity, proper time assigns duration along a timelike trajectory using the metric. A thermodynamic arrow introduces further questions about irreversible behavior and boundary conditions. Subjective temporal experience raises questions not settled by the mere existence of a clock variable. The source manuscripts contain no derivation connecting all these notions.

#metadata(none) <view-F-clock>
The effective model therefore uses ordinary proper time. For a timelike worldline $Gamma$,
$ tau [ Gamma ] = frac(1, c) integral_(Gamma) sqrt(- g_(mu nu) thin upright(d) x^(mu) upright(d) x^(nu)) . $ <foundations:eq:propertime>
This operational prescription is adopted from GR #cite(<Carroll1997>). Calling it an expression of S-time is an interpretation only until a source construction reproduces the same clock readings and their dependence on trajectory. No universal preferred clock or source time is inferred from the notation.

#metadata(none) <view-F-action>
== The adopted relativistic benchmark
=== Fields, action, and conventions
The effective arena is a time-oriented four-dimensional Lorentzian spacetime with signature $( - + + + )$ and Levi-Civita connection. Greek indices run from $0$ to $3$. In the covariant action, coordinates are length-valued, with $x^(0) = c t$; $S_(m)$ has the units of physical action. The benchmark is
$ S_("eff") [ g , psi ] = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m) [ g , psi ] , $ <foundations:eq:SA>
where $G > 0$, $Lambda$ is constant, and $psi$ denotes specified matter fields. Taking $Lambda = 0$ gives the original noncosmological specialization. Matter is coupled to the same metric, with ordinary locally Lorentz-invariant matter laws when the standard light and clock interpretations are used.

#metadata(none) <view-F-field-equation>
With the physical-action stress tensor
$ T_(mu nu) = - frac(2 c, sqrt(- g)) frac(delta S_(m), delta g^(mu nu)) , $ <orig-unlabelled-equation-005>
the bulk field equation is
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <foundations:eq:einstein>
Dynamics gives the variation and its boundary assumptions. No source variable occurs in this action as a new propagating gravitational field.

#metadata(none) <view-F-measurement>
=== Operational content and equivalence
The effective metric supplies the causal classification of tangent directions. Standard Maxwell light in vacuum geometric optics follows null directions,
$ g_(mu nu) k^(mu) k^(nu) = 0 , $ <foundations:eq:null>
and ideal clocks measure #{equation-reference("foundations:eq:propertime")}. Neutral structureless test bodies follow timelike geodesics when nongravitational forces and finite-size effects can be neglected. These are model assumptions and standard consequences, not new laws induced by an already defined source flow.

#metadata(none) <view-F-equivalence>
The term #emph[exact closure] names the decision to fix this effective gravitational model to GR. For a specified matter model, the adopted descriptions have identical observables when they use the same constants, admissible solutions, initial and boundary data, and measurement rules. If a source interpretation imposed an additional restriction on possible solutions, that restriction would have to enter the comparison. Equality of the printed metric equation alone would no longer suffice.

#block[It helps to separate relabeling states from showing that two independently given models agree. Fix the same physical inputs $d$ and probe $p$. If a supplied equivalence sends $s$ to $e(s)$ and the second description defines both admission and evaluation by first applying $e^(-1)$, substitution of $e^(-1)(e(s))=s$ preserves admission and the observation at that state. Conversely, for any admitted $t$ in the second description, $e^(-1)(t)$ is admitted in the first and produces the same observation. The two inclusions give equality of attainable observations for that same $d$ and $p$. Adopting the GR model makes this a comparison of effective descriptions. A proposed source model must establish its own correspondence, including the matter, permitted solutions, data and physical meaning of the probes. An additional source constraint may remove a reference solution even when the two descriptions print the same metric equation.] <task020-state-comparison>

The action with unspecified $S_(m)$ thus defines a family of possible GR models. It does not select one cosmological history or one laboratory outcome. Its purpose is to provide a reference against which a completed source model could be compared.

#metadata(none) <view-F-expansion-interpretation>
== Expansion, light, and the limits of interpretation
The motivating ontology includes expansion, light propagation, and temporal change. In the adopted benchmark, cosmological expansion is described by a changing FLRW scale factor and the expansion of comoving worldlines. No external container is needed for that description. Light propagation and gravitational redshift follow the same metric and observer measurements developed in Relativistic Recovery.

These facts provide a vocabulary for the proposed interpretation, not evidence that $Phi_("src")$ produces them. A comoving expansion scalar $theta = 3 H$, for example, is calculated after a spacetime metric and congruence have been supplied. It cannot serve as the missing source dynamics without reversing the intended explanatory direction.

The same caution applies to metaphor. Static support, rotational observer motion, and wave-induced deformation can all be described using congruences, but no single image of a vortex exhausts gravity. Geometry makes these distinctions quantitative. Its quantities depend on the chosen observers as well as the metric and are not separate manifestations of an independently established source field.

#metadata(none) <view-F-recovery-policy>
== How a later source proposal should be assessed
A useful source development would first define the objects left open here. It would then state a particular reconstruction claim and show which source assumptions imply it. The claim might concern a causal structure, an operational clock, a metric, or a field equation; these are different levels of achievement. Recovering one does not automatically recover the others.

A successful bridge must avoid importing its intended conclusion as a disguised premise. Starting with a Lorentzian source metric and identifying it with $g$ may define a model, but it would not derive Lorentzian geometry from the present metric-free source assumptions. Similarly, postulating the Einstein–Hilbert action under a different name is not a derivation of that action. Such choices can be legitimate assumptions if they are acknowledged as assumptions.

If an optional extension fails a consistency or observational test, the independent GR benchmark remains a reference. This is a research policy, not a theorem protecting all source hypotheses. A failure may provide evidence against the source assumptions responsible for it. Conversely, absence of a bridge in these manuscripts is not a proof that no bridge can be constructed.

#metadata(none) <view-F-audit-modes>
== Research purpose and the assumption boundary
#metadata(none) <source-paragraph-0318>
The project seeks to determine whether a mathematically specified development of the ontology can recover GR, or whether a stated reconstruction claim can be ruled out within a defined scope. A negative result is an admissible scientific outcome. The project also provides a proposed research case study for artificial intelligence (AI): can a system formulate precise questions, track its premises, and produce arguments that withstand independent checking? These objectives are related but must be assessed separately.

Sys4AI is the intended agentic research framework. In this role, it would coordinate AI agents, research tasks, records of assumptions, and verification work. That intended use does not supply a physical law or establish the capability of an implemented system. The manuscripts report no completed Sys4AI evaluation runs. The protocol in the synthesis article specifies evidence that such runs would need to produce.

#metadata(none) <source-paragraph-0322>
A research task begins with a fixed version of the source assumptions. It must identify the mathematical type of every object used, the admissible source states or histories, and the rule connecting those objects to the proposed target. Smoothness and four-dimensionality remain assumed unless that task explicitly replaces them. Choosing a type for $Phi_("src")$, a topology, an evolution rule, a measure, or a metric is an addition to the present specification, not a deduction from the word flow.

There are two distinct modes of work. In a #emph[fixed-assumption audit], the agent may analyze the stated premises but may not change them to obtain the desired conclusion. In #emph[open construction], the agent may propose new definitions and physical assumptions. Each addition must be recorded, motivated, and included in the final theorem statement. Open construction is part of the research objective; it is not permission to describe a result obtained from strengthened premises as a deduction from the original ontology alone.

#metadata(none) <view-F-nonvacuity>
The first mathematical deliverable should therefore be a source specification and a precise recovery claim, together with a nonempty example or an appropriate existence argument. An inconsistent premise set cannot earn recovery credit through a vacuous implication. Where consistency or existence remains unproved, that dependency stays explicit. A conditional theorem can still be reported as conditional.

#metadata(none) <view-F-outcomes>
== Recovery targets and negative conclusions
A recovery task must name its target before its outcome is assessed. A causal structure describes which events can influence others. A metric assigns spacetime intervals; an operational clock rule relates those intervals to measured duration. Gravitational dynamics specifies how geometry responds to matter. Matter coupling and measurement rules determine which quantities an experiment would observe. Progress on one target does not establish the others.

The task must also identify its domain. A local construction, a special family of solutions, an approximate limiting theory, and exact recovery of a specified GR solution class are different claims. A limited theorem can be valuable without being relabeled as full GR. A derivation of every matter field or the numerical values of every constant is not required unless those are included in the stated claim; externally supplied inputs must nevertheless remain visible.

Four outcomes need separate labels. A #emph[verified derivation] establishes the declared target from the declared premises. A #emph[counterexample to entailment] satisfies the premises but violates the target, showing that those premises do not force that conclusion. A #emph[scoped obstruction] proves that no permitted reconstruction achieves the target within the specified model class and conditions. An #emph[unresolved search] supplies neither the requested derivation nor a valid negative argument.

#metadata(none) <view-F-nonentailment>
Non-entailment is weaker than incompatibility. A set of premises may admit a completion that reproduces GR and another that does not. The existence of the latter refutes a universal recovery claim, but not the existence of the former. Conversely, finding one GR-compatible completion does not show that the original ontology selects it uniquely. A proof excluding all admissible completions must quantify over the class actually defined, not over unspecified future meanings of $Phi_("src")$.

#block[For a declared state class, a single admissible state that violates the target defeats the universal implication. The same class can still contain a witness satisfying the target. For a class-wide obstruction, the test is stronger: for every allowed reconstruction, the claimed implication fails on the admissible domain. The distinctions do not depend on finding a preferred name for the source. They depend on specifying a nonempty domain, the allowed maps and a testable target. The present untyped placeholder supplies no such domain of source dynamics or reconstructions.] <task020-outcome-quantifiers>

#metadata(none) <view-F-status>
These distinctions set the present status. The source specification lacks the definitions needed for the intended reconstruction; this paper does not supply a countermodel to a completed source theory or a theorem excluding every completion. Recognizing that gap is an audit finding. New research progress requires a further checkable result about an explicitly stated development of the proposal.

#metadata(none) <source-paragraph-0339>
== Conclusion
The present ontology consists of a selected smooth four-dimensional source arena, an untyped Æther-flow placeholder, and an interpretive aim concerning spatial and temporal organization. Its quantitative effective model is GR with specified ordinary matter. The geometric and operational results developed in the companion papers belong to that adopted model.

This division preserves the source question without overstating its answer. The existing assumptions do not establish a physical substrate, a source clock, or a derivation of Einsteinian dynamics. They define where further explanation is sought. A future result must supply the missing source structure and demonstrate a specific bridge; until then, exact agreement with GR is a property of the adopted benchmark rather than independent confirmation of the ontology.
The research question remains open in a specific sense: the present source package is not a completed theory from which the target can be decided. The next useful result is a theorem or counterexample about a precisely defined source development. A valid scoped negative finding can advance that inquiry and the assessment of AI reasoning, without being a universal verdict on every possible completion.




#counter(math.equation).update(0)
#set math.equation(numbering: n => "(2." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Effective Dynamics and Matter Coupling <chapter:dynamics>
#metadata(none) <view-D-aim>
#metadata(none) <view-D-abstract-repeats>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The effective dynamics of the Æther-flow Interpretation of Relativity are specified by the Einstein–Hilbert action with ordinary matter and an optional cosmological constant. This action is adopted, not derived from the unresolved source structure. We fix the units of the action and stress tensor, derive the bulk field equation, distinguish total from separate component conservation, and state the assumptions behind particle, light, and clock descriptions. The isolated, weak quasi-static comparison gives Poisson's equation. The leading test-particle acceleration uses the supplied metric and its separate differentiated bounds. These results define a comparison target for source research. A separate recovery criterion requires independently specified source laws, an explicit reconstruction, and control of any approximation or added assumption. The present calculation establishes consequences of the general-relativistic action, not a source origin of that action or evidence of artificial-intelligence research performance. ] <abstract-2>
]

#metadata(none) <source-paragraph-0352>
== What is being specified
An interpretation becomes a predictive physical model only after its fields, equations, and measurement rules have been fixed. In this framework, the effective gravitational choice is explicit: retain general relativity (GR), rather than introduce an additional low-energy Æther-flow field. The purpose of this paper is to state that choice in a form that can be varied, checked, and used in calculations.

The distinction from the source proposal is essential. Foundations uses $cal(A)$ for a smooth four-dimensional source arena and $Phi_("src")$ for an unresolved source-order or evolution structure. Neither is identified here with physical spacetime or an observer velocity. The effective fields instead live on a separate manifold $M$ and are governed by the action below. No inference from the source assumptions to that action is claimed.

The project seeks a source construction that reproduces GR rather than changes its predictions. This paper supplies the independently adopted target dynamics for that investigation. It also explains the effective flow interpretation, but an interpretation of a chosen action is not a derivation of that action. If a source candidate fails to reproduce the target, retaining GR as a reference does not repair or validate that candidate.

#metadata(none) <view-D-conventions>
== Conventions and model specification
The spacetime $( M , g )$ is a smooth, time-oriented four-dimensional Lorentzian manifold, with signature $( - + + + )$ and Levi-Civita connection $nabla$. Greek indices range over $0 , 1 , 2 , 3$. The curvature convention is
#metadata(none) <source-paragraph-0362>
$ [ nabla_(mu) , nabla_(nu) ] V^(rho) = R^(rho)_(sigma mu nu) V^(sigma) , quad quad R_(mu nu) = R^(rho)_(mu rho nu) . $ <orig-unlabelled-equation-008>
Coordinates in the covariant action have dimensions of length; in a time-adapted chart $x^(0) = c t$. When a metric is instead written with $t$ in seconds, the displayed $upright(d) t$ and factors of $c$ implement that coordinate change. Tensor equations do not depend on the chosen chart.

#metadata(none) <view-D-matter-scope>
The matter fields are denoted collectively by $psi$. Their action must be specified for an actual prediction. “Ordinary matter” here means a matter model with the appropriate locally Lorentz-invariant laws and standard coupling to $g$; it does not mean every arbitrary Lagrangian containing a metric. Stability, characteristics, and interactions of a chosen matter sector require their own assessment.

#metadata(none) <source-paragraph-0369>
The intended source account would recover this shared metric coupling rather than add a direct force between matter and an Æther-flow wind. Its absence from the adopted action is explicit; its absence from a future source reduction must be demonstrated. Coupling matter only to one metric is not, by itself, a proof that the full theory has no observable preferred structure. Source-dependent gravitational dynamics or restrictions on solutions could still change the comparison. The reconstruction must therefore account for the metric dynamics and admissible solutions as well as the matter coupling.

The free constants include $G > 0$ and a constant $Lambda$. Initial and boundary conditions, topology, and the domain of the solution must also be supplied for a particular physical problem. They are not selected by the phrase exact closure.

#metadata(none) <view-D-action>
== Action and bulk field equation
The gravitational benchmark is
$ S_("eff") [ g , psi ] = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m)[g, psi] . $ <dynamics:eq:SA_lambda>
#metadata(none) <view-D-action-specialization>
Setting $Lambda = 0$ recovers the Einstein–Hilbert form
$ S_("eff") |_(Lambda = 0) = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) R + S_(m)[g, psi] . $ <dynamics:eq:SA>
#metadata(none) <source-paragraph-0386>
Both $S_(m)$ and the gravitational term have units of action. Since $upright(d)^(4) x$ has dimensions $L^(4)$ and $R$ has dimensions $L^(- 2)$ in this coordinate convention, the factor $c^(3) slash G$ provides the required normalization.

#metadata(none) <view-D-stress>
Define the physical stress–energy tensor by
$ T_(mu nu) : = - frac(2 c, sqrt(- g)) frac(delta S_(m), delta g^(mu nu)) . $ <dynamics:eq:stress>
#metadata(none) <source-paragraph-0394>
The factor of $c$ is required when $x^(0) = c t$ and $S_(m)$ is a physical action. An equivalent convention could rescale the matter action, but then its variational definition would need to say so. With #{equation-reference("dynamics:eq:stress")},
$ delta S_(m) = - frac(1, 2 c) integral_(M) upright(d)^(4) x sqrt(- g) thin T_(mu nu) delta g^(mu nu) $ <orig-unlabelled-equation-012>
on the matter equations, apart from boundary terms associated with the chosen variations.

#metadata(none) <view-D-variation>
#metric-variation(cite(<Carroll1997>))

With the matter term included, the bulk first variation is
$ delta S_("eff") = integral_(M) upright(d)^(4) x sqrt(- g) [ frac(c^(3), 16 pi G) ( G_(mu nu) + Lambda g_(mu nu) ) - frac(T_(mu nu), 2 c) ] delta g^(mu nu) . $ <orig-unlabelled-equation-013>
#metadata(none) <view-D-einstein>
#interior-stationarity

#scalar-equivalence

When the classical interior coefficient vanishes, the equation is
$ boxed(G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) .) $ <dynamics:eq:einstein_lambda>
For $Lambda = 0$, this becomes
$ G_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <dynamics:eq:einstein>
The calculation is the standard GR metric variation with the units made explicit in #{equation-reference("dynamics:eq:SA_lambda")}. Obtaining that action from source laws remains an open question.

#variational-formal-scope

#metadata(none) <view-D-boundary>
A finite-boundary problem needs an appropriate boundary action and boundary data. The Einstein–Hilbert integrand alone contains boundary variations involving derivatives of $delta g$. Compact support removes that flux from the interior argument. The chosen finite-boundary problem must establish cancellation for its own admissible variations. The retained boundary algebra assumes this cancellation.

#metadata(none) <view-D-lambda-fluid>
== Cosmological constant and other dark-energy models
A cosmological constant can be kept on the geometric side of #{equation-reference("dynamics:eq:einstein_lambda")}, or moved to the matter side as the specific tensor
$ T^(( Lambda ))_(mu nu) = - frac(Lambda c^(4), 8 pi G) g_(mu nu) . $ <dynamics:eq:de_sector>
#metadata(none) <source-paragraph-0428>
These are exactly equivalent descriptions of the same constant term, not two independent sources to be counted together. In perfect-fluid language, with $rho$ denoting mass-equivalent density,
$ rho_(Lambda) = frac(Lambda c^(2), 8 pi G) , quad quad p_(Lambda) = - rho_(Lambda) c^(2) . $ <orig-unlabelled-equation-017>
#metadata(none) <source-paragraph-0433>
Metric compatibility makes #{equation-reference("dynamics:eq:de_sector")} covariantly conserved for constant $Lambda$.

#metadata(none) <view-D-dark-energy>
An arbitrary dark-energy field or fluid may enter GR through $S_(m)$ as a specified matter model. Its background relation $p_("DE") = w(a) rho_("DE") c^2$ specifies only a homogeneous pressure–density relation. Predicting its perturbations, sound speed, anisotropic stress, or stress exchange requires a matter action or an explicit perturbation closure, with applicable initial data and interaction laws. Total stress conservation constrains that model. A general field or fluid has its own dynamics, separate from the constant vacuum tensor in #{equation-reference("dynamics:eq:de_sector")}.

The cosmological discussion uses the supernova evidence for accelerated expansion and a conventional $Lambda$CDM benchmark #cite(<Riess1998>) #cite(<Perlmutter1999>) #cite(<Planck2018Parameters>). Here these are historical reference points. Neither an added $Lambda$ nor a chosen dark-energy stress tensor derives GR from $cal(A)$ and $Phi_("src")$, or identifies the physical origin of vacuum energy.

#metadata(none) <view-D-conservation>
== Matter equations and conservation
Variation with respect to the matter variables supplies their own equations of motion. On a solution, the contracted Bianchi identity and metric compatibility give
$ nabla^(mu) T_(mu nu) = 0 . $ <dynamics:eq:conservation>
This is local covariant conservation of total nongravitational stress–energy. It does not by itself define a globally conserved total energy in every spacetime, nor does it provide a local tensor for gravitational energy. Global charges require suitable symmetries or boundary structure #cite(<Carroll1997>) #cite(<ADM1962>).

#metadata(none) <view-D-exchange>
For components $T^(( A ))_(mu nu)$, interactions can exchange energy and momentum:
$ nabla^(mu) T^(( A ))_(mu nu) = Q^(( A ))_(nu) , quad quad sum_(A) Q^(( A ))_(nu) = 0 . $ <orig-unlabelled-equation-019>
Separate conservation is an additional no-exchange condition, not a consequence of total conservation alone. For example, a separately modeled dark-energy component must either satisfy that condition or supply its exchange law.

#metadata(none) <view-D-fluid>
For a perfect fluid comoving with a normalized four-velocity $u$, the convention used here is
$ T_(mu nu) = ( rho + frac(p, c^(2)) ) u_(mu) u_(nu) + p thin g_(mu nu) , quad quad u^(mu) u_(mu) = - c^(2) . $ <orig-unlabelled-equation-020>
Its locally measured energy density is $rho c^(2)$. This convention prevents the Friedmann and Raychaudhuri equations from mixing mass density with energy density.

#metadata(none) <view-D-causal>
== Metric, trajectories, and measurements
The metric assigns a tangent vector $X$ its causal type:
$ g ( X , X ) < 0 space "timelike" , quad g ( X , X ) = 0 space "null" , quad g ( X , X ) > 0 space "spacelike" , $ <dynamics:eq:causalclassification>
with the zero vector excluded when classifying null directions. A time orientation selects the future timelike cone without supplying a preferred observer congruence.

#metadata(none) <view-D-clock>
An ideal clock following a timelike curve measures
$ upright(d) tau^(2) = - frac(1, c^(2)) g_(mu nu) upright(d) x^(mu) upright(d) x^(nu) . $ <dynamics:eq:propertime>
#metadata(none) <view-D-particle>
For a neutral structureless test particle of mass $m>0$, the action is $S_(p) = -m c^2 integral upright(d) tau$. Vary the curve through a smooth family of timelike curves with fixed endpoints. Use the central curve's proper time $tau$ as a common parameter, write $u$ for its tangent, and let $V$ be the variation field. The varied proper-time element is the speed factor $sqrt(-g(partial_(tau) gamma, partial_(tau) gamma)) slash c$ times the central parameter increment. At the central curve, metric compatibility differentiates the squared speed and torsion freedom exchanges the commuting family derivatives. With $g(u,u)=-c^2$ this gives $delta (upright(d) tau) = - g(u,nabla_(u) V) upright(d) tau slash c^2$. The action variation is then $m integral g(u,nabla_(u) V) upright(d) tau$. Metric compatibility lets us integrate by parts, giving $m [g(u,V)]$ evaluated at the endpoints minus $m integral g(nabla_(u) u,V) upright(d) tau$. The endpoint term vanishes because $V$ is zero there. Smooth fields supported on a compact interior subarc supply arbitrary local test directions. Sufficiently small variations preserve timelikeness on that subarc. Stationarity, $m>0$ and nondegeneracy of $g$ therefore give $nabla_(u) u=0$. In coordinates with proper time as the affine parameter this reads
$ frac(upright(d)^(2) x^(mu), upright(d) tau^(2)) + Gamma^(mu)_(alpha beta) frac(upright(d) x^(alpha), upright(d) tau) frac(upright(d) x^(beta), upright(d) tau) = 0 . $ <dynamics:eq:geodesic>
This description neglects external forces, spin, finite size, and significant self-gravity. A charged particle or a supported observer need not follow a geodesic.

#metadata(none) <view-D-light>
For standard Maxwell matter in vacuum, the leading geometric-optics limit gives
$ g_(mu nu) k^(mu) k^(nu) = 0 , quad quad k^(nu) nabla_(nu) k^(mu) = 0 , $ <dynamics:eq:null>
with an affine parametrization. Finite wavelengths, a material medium, or modified electromagnetic dynamics require a separate analysis. There is no second optical metric postulated here.

#metadata(none) <view-D-local-inertial>
At an event $p$, a local inertial chart satisfies
$ g_(a b) ( p ) = eta_(a b) , quad quad partial_(c) g_(a b) ( p ) = 0 . $ <dynamics:eq:localinertial>
#metadata(none) <source-paragraph-0496>
The local inertial metric is Minkowskian at the chosen event. In a regular local inertial chart, Taylor’s formula bounds the metric remainder by a constant times $ell^2$ on a laboratory of size $ell$ when the second metric derivatives have a uniform bound along its coordinate segments. Writing the bound as $O(ell^2 slash cal(R)^2)$ requires a chart and norm in which those derivatives are uniformly controlled on the scale $cal(R)$.

#metadata(none) <view-D-weak>
== Weak-field limit
Consider an isolated, slowly moving source with negligible pressure at leading order, no leading anisotropic stress, and weak nearly static fields. Let
$ g_(mu nu) = eta_(mu nu) + h_(mu nu) , quad quad | h_(mu nu) | ≪ 1 . $ <dynamics:eq:linearizedmetric>
Let $epsilon = sup abs(Phi) slash c^2$ and $L$ be the spatial variation scale in a fixed quasi-static isotropic chart. For the leading comparison use $Lambda=0$ or the local regime $abs(Lambda) L^2 = o(epsilon)$. Isolated boundary data select the decaying matter potential. A nonzero $Lambda$ contributes separate scales $abs(Lambda) L^2$ in the metric and $c^2 abs(Lambda) L$ in the acceleration. For example, $abs(Lambda) L^2$ of order $epsilon^(3/2)$ is small enough for the leading comparison and too large for the quadratic bounds below.

#metadata(none) <view-D-poisson>
In the static first-order part of the isotropic chart, use $x^0=c t$ and keep the two metric potentials independent. Set $h_(0 0)=-2 Phi slash c^2$, $h_(0 i)=0$ and $h_(i j)=-2 Psi delta_(i j) slash c^2$. Write $Delta$ for the flat spatial Laplacian. With time derivatives absent at this order, the metric Laplacian gives $R_(0 0)=Delta Phi slash c^2$. In twice the linearized $R_(i j)$ the two divergence terms contribute $-4 partial_i partial_j Psi slash c^2$, the metric Laplacian contributes $2 delta_(i j) Delta Psi slash c^2$, and the trace derivative contributes $-2 partial_i partial_j (Phi-3 Psi) slash c^2$. Thus $R_(i j)=(partial_i partial_j (Psi-Phi)+delta_(i j) Delta Psi) slash c^2$ and the Minkowski trace gives $R=(4 Delta Psi-2 Delta Phi) slash c^2$. Subtracting half that trace times the background metric gives $G_(0 0)=2 Delta Psi slash c^2$ and $G_(i j)=(partial_i partial_j - delta_(i j) Delta)(Psi-Phi) slash c^2$. Negligible leading spatial stress makes the spatial expression vanish. Its three-dimensional trace sets $Delta(Psi-Phi)=0$, so the full spatial equation sets the Hessian to zero. The difference is affine on the connected domain and decay on the isolated end sets it to zero. With leading $T_(0 0)=rho c^2$, the time component then gives
$ nabla^(2) Phi = 4 pi G rho . $ <dynamics:eq:poisson>
#metadata(none) <view-D-weak-metric>
In an isotropic weak-field chart,
$ h_(00) = - frac(2 Phi, c^(2)) , quad quad h_(i j) = - frac(2 Phi, c^(2)) delta_(i j) , $ <dynamics:eq:hweakfield>
at leading order. Thus the metric through first order is
$ upright(d) s^(2) ≈ - ( 1 + frac(2 Phi, c^(2)) ) c^(2) upright(d) t^(2) + ( 1 - frac(2 Phi, c^(2)) ) delta_(i j) upright(d) x^(i) upright(d) x^(j) . $ <dynamics:eq:weakfield>
#metadata(none) <source-paragraph-0522>
The static diagonal error is dimensionless $O(epsilon^2)$ under #link(<scope-weak-field-quadratic>)[the uniform expansion conditions below]. Velocity-dependent coefficients enter at their appropriate post-Newtonian orders. Comparing the leading spatial coefficient with $1 - 2 gamma Phi slash c^2$ where $Phi$ is nonzero identifies
$ gamma = 1 . $ <dynamics:eq:gamma>
This is the familiar GR parameter in this weak isolated-source regime, not an independent constraint obtained from $Phi_("src")$.

#block(above: 0.55em)[
*Quadratic weak-field conditions.* Take $Lambda=0$, a uniform first-order expansion on the scale $L$, and bounded second derivatives with respect to the perturbation parameter, both for the metric and for its first spatial derivatives scaled by $L$. In particular, the diagonal remainders are uniformly $O(epsilon^2)$ and their first spatial derivatives are $O(epsilon^2 slash L)$. For coordinate-time geodesic motion, assume $v^2 slash c^2 = O(epsilon)$ and spatial, quasi-static time, and motion bounds that control both $c^2 Gamma^i_(00) - partial_i Phi$ and the sum of the remaining coordinate-time terms by $O(c^2 epsilon^2 slash L)$. The separate locally small $Lambda$ terms may be counted within these quadratic orders only with independent bounds of the same orders on their metric, differentiated metric, and acceleration contributions.
] <scope-weak-field-quadratic>

#metadata(none) <view-D-newton>
The leading connection is $Gamma^i_(00) = partial_i Phi slash c^2$. Since $upright(d) x^0 slash upright(d) t=c$, the time-time term contributes $-partial_i Phi$. The slow-motion geodesic equation and #link(<scope-weak-field-quadratic>)[the two uniform error bounds] give
$ frac(upright(d)^(2) x^(i), upright(d) t^(2)) = - partial_(i) Phi + O ( c^(2) epsilon^(2) slash L ) , $ <dynamics:eq:newtonianlimit>
The two errors sum at the acceleration scale $c^2 epsilon^2 slash L$. Higher-order coefficients require the corresponding post-Newtonian calculation.

#metadata(none) <view-D-observers>
== What the flow language adds, and what it does not
#metadata(none) <source-paragraph-0537>
An observer congruence can be introduced after a solution $( M , g , psi )$ has been chosen. Its expansion, shear, vorticity, and acceleration describe the neighboring observer worldlines. These are useful ways to organize cosmological expansion, static support, and relative motion. Geometry develops them explicitly.

There is no separate variation with respect to that interpretive congruence in #{equation-reference("dynamics:eq:SA_lambda")}. If $u$ is a matter-fluid velocity, its behavior follows from the specified matter model. If it denotes a family of measuring observers, its choice describes the measurement setup. Neither role supplies a new gravitational field equation or fixes the meaning of $Phi_("src")$.

#metadata(none) <view-D-source-action>
#v(0.55em) No source evolution law is specified. For an action-based proposal, a future expression such as
$ S_("src") [ q ] = integral_(cal(A)) cal(L)_("src") [ q ] $ <dynamics:eq:substrateaction>
would require a defined source configuration $q$ and an integrable top-degree form or density $cal(L)_("src")$, together with a domain, variations, and any boundary terms. None of these is adopted merely by displaying the schematic integral. In particular, a source measure or metric cannot be supplied without acknowledgment to make it look complete.

#metadata(none) <view-D-recovery>
== A non-circular dynamics-recovery task
The source research task is different from repeating the variation above. It must start from independently specified source states and laws, identify how an effective metric and matter variables are obtained, and show that their induced equations meet a declared GR target. An action-based construction may derive an effective action; a construction based on evolution equations or constraints may instead establish equivalent dynamics. Neither route is selected by the untyped $Phi_("src")$.

For an action-based route, the argument must track the measure, allowed variations, boundary terms, symmetry assumptions, and normalization. If eliminating source variables or taking a limit is involved, the regime and discarded terms must be stated. Terms that become small in a controlled limit cannot be called identically absent. A nonlinear completion is not established by agreement only at the quadratic or Newtonian level.

The same discipline applies to matter. A task may assume a specified matter sector and ask only for gravitational recovery, but it must not then claim to have derived universal matter coupling. Constants may be left as parameters if that is the stated target. The contribution lies in what the source argument actually fixes, not in renaming freely chosen inputs.

In a fixed-assumption AI audit, importing #{equation-reference("dynamics:eq:SA_lambda")} as a new source premise invalidates a claim to have derived that action from the original source data. In open construction, the same addition can be recorded as a hypothesis, but it does not advance that particular explanatory step. A valid negative result would identify a contradiction with a required dynamical property or a counterexample to a precisely stated implication. Failure to find an action after a finite search is unresolved, not a no-go theorem.

#metadata(none) <view-D-status>
== Exact closure and remaining questions
The effective gravitational equations are fixed by the adopted action. Their equality to the corresponding GR equations is exact, not only weak-field. For the adopted model, matching the matter sector, constants, admissible states, data and measurement rules gives equality of corresponding observables. The separate range comparison for independently specified models uses admissibility and agreement under the stated probe. A source-based selection rule or new matter coupling would need a fresh comparison.

Retaining this benchmark when a speculative extension fails is a reasonable comparison policy. It does not turn the source ontology into a verified theory or guarantee the consistency of later additions. Likewise, the standard conservation law and geodesic limit do not constrain undefined source degrees of freedom.

The central result of this paper is therefore a correctly normalized effective model and its representative limits. It supplies the equations needed for the companion analyses, while leaving the source origin of spacetime, gravity, matter, clocks, and the constants $G$ and $Lambda$ unresolved.
The source-research task is to justify an effective dynamics from separately stated source laws, with added assumptions and approximation errors exposed. Reproducing the benchmark variation is a control calculation; it is not evidence that this explanatory step has been completed.




#counter(math.equation).update(0)
#set math.equation(numbering: n => "(3." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Gravitational Degrees of Freedom and Perturbative Consistency <chapter:consistency>
#metadata(none) <view-C-aim>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The effective gravitational sector of the Æther-flow Interpretation of Relativity is general relativity. We display its Ricci-flat linearized equation, the scalar–vector–tensor decomposition on Minkowski spacetime, and the Hamiltonian count of two local gravitational configuration degrees of freedom under regular independent first-class reduction. For radiative vacuum perturbations about Minkowski spacetime, the adopted reduced transverse–traceless action gives nonnegative quadratic energy for positive Newton's constant and massless dispersion under the stated boundary conditions. These are restricted checks of the adopted metric theory, not stability results for every background or for an untyped source proposal. The paper also specifies how a future source-consistency task should distinguish a verified counterexample, a class-wide obstruction, and an unsuccessful search. Those criteria support evaluation of artificial-intelligence-assisted reasoning without treating a negative physical result as a failure of valid reasoning. ] <abstract-3>
]

#metadata(none) <source-paragraph-0572>
== The consistency question
A claim that a gravitational theory is “healthy” can mean several different things. It may mean that no physical mode has a negative kinetic term, that the equations admit a well-posed local evolution problem, that a particular background has no growing perturbations, or that solutions avoid singularities. These are not interchangeable claims. This paper identifies which of them follow from the effective model adopted here.

The adopted gravitational action is the Einstein–Hilbert action. No independent vector, scalar, or other Æther-flow gravitational field is added. Consequently, the following calculation is a check of the standard effective GR sector rather than a new source-level consistency proof. The source objects $cal(A)$ and $Phi_("src")$ are not yet defined by the state space, action, or evolution law needed for such a proof.

The main calculation uses an adopted reduced action for vacuum radiative perturbations about Minkowski spacetime. A more general Ricci-flat background is included to display how curvature enters the linearized equation. Matter and cosmological backgrounds are discussed as separate cases whose stability cannot be inferred from the flat calculation alone.

#metadata(none) <view-C-background>
== Action and admissible backgrounds
We use signature $( - + + + )$, length-valued covariant coordinates with $x^(0) = c t$, and
$ [ nabla_(mu) , nabla_(nu) ] V^(rho) = R^(rho)_(sigma mu nu) V^(sigma) . $ <orig-unlabelled-equation-033>
The effective action is
$ S_("eff") [ g , psi ] = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m) [ g , psi ] , $ <consistency:eq:SA>
where $G > 0$ and the physical-action stress tensor is
$T_(mu nu) = - ( 2 c slash sqrt(- g) ) delta S_(m) slash delta g^(mu nu)$. Its field equation is
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <consistency:eq:einstein>
#metadata(none) <source-paragraph-0596>
A perturbation background must solve this equation together with the background matter equations. An arbitrary smooth metric is not automatically an admissible background for a fixed matter model.

For the explicit flat-vacuum calculation, take $Lambda = 0$, no background matter, and $overline(g)_(mu nu) = eta_(mu nu)$. For the displayed curved vacuum equation, take $overline(R)_(mu nu) = 0$. Initial-value discussions are restricted to suitable globally hyperbolic regions with appropriate data. This is an assumption about the evolution problem, not a claim that every GR spacetime has a global Cauchy surface.

#metadata(none) <view-C-linearized>
== Linearization and gauge symmetry
Write
$ g_(mu nu) = overline(g)_(mu nu) + h_(mu nu) , quad quad psi = overline(psi) + delta psi , $ <consistency:eq:split>
and retain terms linear in the perturbations. The general metric equation becomes
$ delta G_(mu nu) [ h ] + Lambda h_(mu nu) = frac(8 pi G, c^(4)) delta T_(mu nu) [ h , delta psi ] . $ <consistency:eq:linearizedeinstein>
#metadata(none) <source-paragraph-0613>
The linearized matter equations must accompany it whenever the background contains matter.

#block[At first order each varied term has the same background at order zero. Subtracting its field equation removes that common term. The factor multiplying the matter variation is held fixed, as is $Lambda$, so only the metric varies in $Lambda g_(mu nu)$. The retained coefficient check takes the first-variation slots as inputs. The geometric identification of the slots, including the matter functional derivative, is part of the perturbation calculation and does not follow from coefficient algebra.] <task020-first-variation>

#metadata(none) <view-C-gauge>
With an active infinitesimal diffeomorphism convention, the gauge transformation is
$ h_(mu nu) ↦ h_(mu nu) + 2 overline(nabla)_("(" mu) xi_(nu ")") , quad quad delta psi ↦ delta psi + cal(L)_(xi) overline(psi) . $ <consistency:eq:gaugetransform>
#metadata(none) <source-paragraph-0621>
The sign would reverse under the opposite coordinate convention, but all transformed quantities must use the same convention. Gauge redundancy expresses different mathematical descriptions of the same perturbative geometry and matter configuration. It is not a new physical degree of freedom.

The factor two in the active gauge transformation cancels the weight one half in the symmetrized derivative.

#metadata(none) <view-C-trace-reversal>
Define the trace and trace reversal by
$ h = overline(g)^(mu nu) h_(mu nu) , quad quad tilde(h)_(mu nu) = h_(mu nu) - frac(1, 2) overline(g)_(mu nu) h . $ <consistency:eq:tracereverse>
#metadata(none) <source-paragraph-0629>
In de Donder gauge,
$ overline(nabla)^(mu) tilde(h)_(mu nu) = 0 , $ <consistency:eq:dedonder>
#metadata(none) <view-C-ricci-wave>
the vacuum equation on a Ricci-flat background is
$ overline(nabla)^(rho) overline(nabla)_(rho) tilde(h)_(mu nu) + 2 overline(R)_(mu rho nu sigma) tilde(h)^(rho sigma) = 0 . $ <consistency:eq:curvedwave>
The curvature term is important: local wave propagation does not imply that perturbations on every curved background behave like flat plane waves. Equation #{equation-reference("consistency:eq:curvedwave")} is not the unchanged perturbation equation for a general matter or nonzero-$Lambda$ background #cite(<Carroll1997>) #cite(<Gourgoulhon2007>).

#block[Three steps set the scope of this reduction. Taking the trace of the reversed tensor in four dimensions gives $h-4h slash 2=-h$, so the map is its own inverse. In the stated curvature convention, antisymmetrizing the derivative of the connection variation gives the Ricci variation. The de Donder condition cancels the longitudinal derivatives after trace reversal; moving background derivatives past each other contributes their curvature action on the two tensor indices. Ricci-flatness sets the Ricci contractions to zero but leaves the displayed Riemann term. On Minkowski space that term also vanishes. These are geometric steps under the stated connection and background assumptions. The complete tensor identity and its domain retain their separate formal obligation.] <task020-curved-reduction>

#metadata(none) <view-C-flat-wave>
For Minkowski vacuum, this is the d'Alembertian wave equation
$ partial^rho partial_rho tilde(h)_(mu nu) = 0 , quad quad partial^rho partial_rho = - frac(1, c^(2)) partial_(t)^(2) + nabla^(2) . $ <consistency:eq:minkwave>
#metadata(none) <source-paragraph-0648>
Residual transformations preserving de Donder gauge satisfy $partial^rho partial_rho xi_(mu) = 0$ in this flat case. The metric has ten symmetric components, but neither those components nor the four gauge conditions alone are a count of physical radiative modes. The constraints and remaining gauge freedom must also be taken into account.

#metadata(none) <view-C-svt>
== Scalar, vector, and tensor perturbations
On Minkowski spacetime, decompose the spatial dependence using the Euclidean metric $delta_(i j)$:
$ h_(00) = - 2 phi , quad quad h_(0 i) = S_(i) + partial_(i) B , $ <consistency:eq:decomp1>
$ h_(i j) = h^(upright("TT"))_(i j) + partial_("(" i) F_(j ")") + ( partial_(i) partial_(j) - frac(1, 3) delta_(i j) nabla^(2) ) E + frac(1, 3) delta_(i j) H . $ <consistency:eq:decomp2>
The fields obey
$ partial^(i) S_(i) = partial^(i) F_(i) = 0 , quad quad partial^(i) h^(upright("TT"))_(i j) = 0 , quad quad delta^(i j) h^(upright("TT"))_(i j) = 0 . $ <consistency:eq:ttconditions>
#metadata(none) <source-paragraph-0668>
Parentheses denote symmetrization with weight $1 slash 2$. The quantities $phi , B , E , H$ are scalar components of this decomposition, not the source variable $Phi_("src")$ or the Newtonian potential $Phi$ used elsewhere. Their units follow from the derivatives in #{equation-reference("consistency:eq:decomp1")}–#{equation-reference("consistency:eq:decomp2")}.

#metadata(none) <view-C-tt-reduction>
The decomposition requires appropriate spatial boundary conditions or a Fourier description; global zero modes and boundary degrees of freedom need separate treatment. In the radiative vacuum sector, the constraints and gauge freedom permit transverse-traceless (TT) gauge:
$ h_(00) = 0 , quad quad h_(0 i) = 0 , quad quad partial^(i) h_(i j) = 0 , quad quad delta^(i j) h_(i j) = 0 . $ <consistency:eq:ttgauge>

#block[The nonzero Fourier mode makes the gauge reduction explicit. Normalize the wave covector along positive $z$ to $(-1,0,0,1)$, and let $A_(mu nu)$ be the symmetric amplitude. The residual wave condition permits a gauge amplitude at the same null covector. After absorbing the nonzero wave scale and phase factor into $b_mu$, its shift of $A_(mu nu)$ is $k_mu b_nu+k_nu b_mu$. Choose $b_0=A_00 slash 2$, $b_1=A_01$, $b_2=A_02$ and $b_3=A_03+A_00 slash 2$. These choices subtract the whole time row. With signature $(-+++)$ the raised covector is $(1,0,0,1)$. After the time row is set to zero, the zero component of the harmonic contraction is half of the shifted trace: the trace term contributes through the time-time metric component, and the time-longitudinal amplitude is already zero. Thus the trace vanishes. The spatial components of the contraction then set the longitudinal row to zero. The symmetric transverse two-by-two block has opposite diagonal entries and one off-diagonal entry. This leaves the two polarizations below. Reconstruction of a field from the individual modes still needs its boundary, regularity and zero-mode conditions.] <task020-nonzero-mode>
#metadata(none) <view-C-polarizations>
For a wave moving in the $z$ direction, the independent components can be written
$ h^(upright("TT"))_(i j) = mat(h_(+), h_(times), 0; h_(times), - h_(+), 0; 0, 0, 0) . $ <orig-unlabelled-equation-047>
#metadata(none) <source-paragraph-0685>
The two functions are the two usual gravitational-wave polarizations. No third amplitude is supplied by $Phi_("src")$, because that source placeholder does not enter the effective action as a field.

#v(0.55em) This radiative statement should not be misread as saying that all scalar or vector metric perturbations are physically meaningless. In a sourced problem they can describe constrained gravitational fields and contribute to observables. Cosmological matter perturbations also have their own physical degrees of freedom. Absence of an additional vacuum scalar graviton is a narrower claim.

#metadata(none) <view-C-adm-setup>
#metadata(none) <view-C-adm>
== Hamiltonian degree-of-freedom count
The Arnowitt–Deser–Misner (ADM) formulation separates the spatial metric, lapse, and shift #cite(<ADM1962>). The six independent components of the spatial metric $gamma_(i j)$ and their six conjugate momenta $pi^(i j)$ give twelve ambient phase-space coordinates per point before the constraints are imposed. The lapse and shift enforce the Hamiltonian and three momentum constraints rather than supplying propagating metric modes.

#metadata(none) <source-paragraph-0692>
On a regular portion of the constraint surface, assume the four first-class constraints and their gauge directions are independent and admit a regular local quotient. At a regular point four independent first-class constraints leave eight tangent dimensions on the constraint surface. With a regular local quotient, removing their four independent gauge directions leaves four physical phase-space dimensions. The reduction is therefore
$ 2 times 4 = 8 , $ <consistency:eq:firstclassremoval>
leaving
$ 12 - 8 = 4 $ <consistency:eq:phasespacecount>
local physical phase-space dimensions, or
$ 4 slash 2 = 2 $ <consistency:eq:configcount>
#metadata(none) <source-paragraph-0707>
local gravitational configuration degrees of freedom. This count agrees with the TT wave analysis.

The count concerns the gravitational bulk sector. It does not count independent matter modes, global moduli, or boundary observables, and it presumes the usual nondegenerate metric and regular constraint structure. It is also not a stability theorem: two physical modes can evolve stably or unstably depending on the background and problem.

#metadata(none) <view-C-tt-action>
== Quadratic radiative action and its implications
For weak flat-vacuum perturbations with $Lambda=0$, we take the following reduced transverse–traceless (TT) action as the benchmark input for the energy and dispersion calculations. Deriving this normalization from the Einstein–Hilbert second variation by imposing the constraints, fixing gauge and controlling the boundary terms on the chosen field space remains open.
$ S_(upright("TT"))^(( 2 )) = frac(c^(3), 64 pi G) integral upright(d)^(4) x [ frac(1, c^(2)) dot(h)^(upright("TT"))_(i j) dot(h)^(upright("TT"))_(i j) - partial_(k) h^(upright("TT"))_(i j) partial_(k) h^(upright("TT"))_(i j) ] , $ <consistency:eq:ttaction>
where the dot denotes $partial_(t)$ and $upright(d)^(4) x = c thin upright(d) t thin upright(d)^(3) x$. Equivalently, the coefficient of $dot(h)^(2) - c^(2) ( nabla h )^(2)$ in the time–space integral is $c^(2) slash ( 64 pi G )$.

#metadata(none) <view-C-energy>
The associated quadratic energy is
$ H_(upright("TT"))^(( 2 )) = frac(c^(2), 64 pi G) integral upright(d)^(3) x [ dot(h)^(upright("TT"))_(i j) dot(h)^(upright("TT"))_(i j) + c^(2) partial_(k) h^(upright("TT"))_(i j) partial_(k) h^(upright("TT"))_(i j) ] . $ <orig-unlabelled-equation-052>
#metadata(none) <source-paragraph-0727>
For $G > 0$, both contributions are nonnegative. This establishes absence of a negative-kinetic-energy radiative graviton in this flat, reduced quadratic sector. It is not a positive local gravitational-energy tensor on an arbitrary spacetime.

#block(above: 0.75em, below: 0.55em)[Write $K=c^2 slash (64 pi G)$ for the coefficient in the time–space integral. Differentiating its quadratic velocity term gives the reduced momentum $2 K dot(h)$ in the TT tensor inner product. Subtracting the original density from the momentum–velocity contraction gives the energy, with a positive spatial-gradient term. The argument assumes the displayed reduced action and spatial boundary conditions. Neither its sign calculation nor the regular ADM count proves global, nonlinear or matter-coupled stability.] <task020-tt-energy>

#metadata(none) <view-C-dispersion>
Vary the reduced action and integrate by parts with the stated vanishing boundary terms. After the nonzero overall coefficient is removed, stationarity says that $timedotdot(h)^(upright("TT")) - c^2 nabla^2 h^(upright("TT"))$ pairs to zero with admissible TT variations. For a fixed nonzero spatial Fourier mode, the operator preserves the two TT polarizations because it commutes with the flat divergence and trace. Choose the two orthogonal polarization tensors displayed above. Their positive squared norms give a nondegenerate pairing on the amplitudes. Vary each time-dependent amplitude independently with compact temporal support in the boundary-admissible mode. The fundamental lemma applied to each amplitude then makes its residual zero. On this mode $timedotdot(h)^(upright("TT"))_(i j) - c^2 nabla^2 h^(upright("TT"))_(i j) = 0$. A Fourier mode proportional to $e^(i ( bold(upright(k)) dot.op bold(upright(x)) - omega t ))$ therefore satisfies
$ omega^(2) = c^(2) | bold(upright(k)) |^(2) . $ <orig-unlabelled-equation-053>
There is no mass term, no tachyonic mass in this dispersion relation, and no wrong-sign spatial-gradient term. Finite-wavenumber vacuum plane waves are oscillatory. Possible zero modes and boundary conditions remain part of the particular perturbation problem.

#block[The residual for a time Fourier factor is $(-omega^2 + c^2 abs(bold(k))^2)$ times the polarization amplitude. At least one nonzero amplitude is required to set the multiplier to zero. With a vanishing multiplier the residual vanishes for either polarization. The checked scalar identity concerns this last equivalence. Extending stationarity to a pointwise equation on a full field requires a separating admissible TT test space on that domain. The unreduced curvature variation also remains open.] <task020-dispersion>

#metadata(none) <view-C-hyperbolic>
== What does not follow from the flat calculation
=== Local evolution and causal structure
#metadata(none) <source-paragraph-0737>
After a suitable gauge choice, the Einstein equations have a hyperbolic evolution formulation, subject to constraints and suitable matter equations #cite(<Gourgoulhon2007>). Its principal part controls local propagation and the initial-value problem. Establishing this structure is not the same as proving that every allowed perturbation remains small indefinitely. A hyperbolic equation can have growing solutions, and a locally well-posed evolution can develop singular behavior.

On curved backgrounds, lower-order curvature terms, the matter sector, boundaries, and global geometry matter. Stability must be attached to a specified background and a specified class of perturbations. The Minkowski calculation does not establish nonlinear stability, global existence, or the absence of caustics and spacetime singularities for all GR solutions.

#metadata(none) <view-C-no-extra>
=== No additional preferred-structure sector
The absence of an independent Æther-flow field in #{equation-reference("consistency:eq:SA")} means that this action introduces no additional gravitational vector or scalar mode. That differs from a theory containing a dynamical aether vector, for which extra coupled modes must be studied #cite(<JacobsonMattingly2004>). Merely writing a normalized observer velocity in a measurement description does not alter the count.

This statement does not automatically extend to a future source theory. Such a theory might reconstruct only the existing modes, introduce additional ones, or fail to define consistent evolution. Since its dynamical variables are not fixed here, none of those outcomes has been calculated.

The intended recovery keeps the effective gravitational content of the stated GR model, with no additional observable force field or second operative metric. This is a requirement on a source construction, not an inferred property of $Phi_("src")$. Any additional source variables must have their physical role and effective consequences assessed. A candidate that requires an observable extra mode in the claimed exact-GR regime has not met that target; the two-mode count of the independently adopted GR action cannot resolve the failure.

#metadata(none) <view-C-source-method>
== Source consistency and scoped obstruction tasks
A source-consistency task must identify its mathematical variables, allowed configurations, evolution or constraint laws, and proposed reconstruction. It must also name the property being checked. Absence of a negative kinetic term, a well-posed initial-value problem, and agreement with a target mode count are separate properties. The effective GR results above cannot be transferred to source variables that have not been defined.

A negative result needs a witness or a proof with a stated scope. For a counterexample to a universal recovery claim, the witness must satisfy the source assumptions and fail the required conclusion under the specified reconstruction. One failed choice of reconstruction does not exclude every other permitted map. A class-wide obstruction must address all maps allowed by the task, or state the narrower subclass it actually excludes.

A useful diagnostic example would be a proposed source model whose laws force every reconstructed metric to be flat. If the declared target includes curved GR solutions, a proof of that restriction would rule out full recovery for that model and reconstruction class. This is a hypothetical example of the required logic, not a property proved for the present ontology. A model restricted to flat spacetime might still meet a narrower target that explicitly asks only for flat-space kinematics.

The evaluation record must separate physical and reasoning outcomes. A valid obstruction is a negative answer for the specified source proposal and a successful piece of reasoning. An invalid obstruction, an unsupported assertion of consistency, and an unsuccessful search are different outcomes. Exhausting a computation budget does not prove that a reconstruction is impossible.

Checking should be independent of the original argument where practical. Algebraic manipulations may be checked with symbolic software; a proof assistant may verify a formal statement; another researcher may inspect the assumptions and physical interpretation. Each check must identify its scope. A machine-checked theorem about an inaccurate formalization does not settle the intended physics, and a second agent's agreement alone is not a proof. No source obstruction or source-consistency result is claimed by these methodological requirements.

#metadata(none) <view-C-status>
== Conclusion
The adopted effective gravitational sector has the standard local GR gauge structure and two radiative gravitational degrees of freedom under the stated regular reduction. In the stated Minkowski vacuum regime, the adopted reduced quadratic action gives nonnegative kinetic energy for $G > 0$ and the massless dispersion relation $omega^(2) = c^(2) | bold(upright(k)) |^(2)$. The framework adds no propagating Æther-flow gravitational field to that action.

These are useful bounded consistency results. They do not establish the stability of every relativistic background, the health of arbitrary matter, or the consistency of the unresolved source ontology. A future claim in any of those directions needs the corresponding model and argument rather than an extension of the flat-vacuum conclusion by wording alone.
For source research, the appropriate outcome is a checked statement about a declared model and property. A verified obstruction can count as successful reasoning; a finite unsuccessful search must remain unresolved. Neither outcome is supplied by the flat effective-sector calculation alone.




]
