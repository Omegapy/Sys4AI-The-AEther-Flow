// Native migration of the frozen comprehensive source.
#import "/aether-flow-ontology/publication/shared/paper.typ": ink
#import "/aether-flow-ontology/publication/shared/notation.typ": Sub, PhiSrc, Order, Ph, Proj, TT, dd
#let timedotdot(body) = math.accent(body, "̈")
#let boxed(body) = box(stroke: 0.5pt + ink, inset: (x: 4pt, y: 5pt), math.display(body))
#let equation-reference(name) = ref(label(name), supplement: none)
#set document(title: "Æther-flow Ontology and Relativistic Framework", description: "Foundations, effective dynamics, consistency, relativistic predictions, and observer geometry", author: (), date: none)
#set text(font: "Libertinus Serif", size: 11pt, lang: "en", region: "US", fallback: false)
#show math.equation: set text(font: "New Computer Modern Math")
#set par(justify: true, first-line-indent: 1.3em, spacing: 0.2em, leading: 0.65em)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 15pt, fill: ink)
#show heading.where(level: 2): set text(size: 11pt)
#show math.equation.where(block: true): set block(above: 0.65em, below: 0.65em)
#set bibliography(style: "apa")
#set page(
  paper: "us-letter",
  margin: 1in,
  header: context {
    if counter(page).get().first() > 1 {
      set text(size: 9pt)
      grid(columns: (1fr, auto), emph[Æther-flow and General Relativity], [Comprehensive manuscript])
      line(length: 100%, stroke: 0.3pt)
    }
  },
  footer: context {
    set text(size: 8pt)
    grid(columns: (1fr, auto), column-gutter: 1em,
      [Revised manuscript · 15 September 2026 · Copyright © 2026 Alexander Samuel Ricciardi · AngryOwl],
      counter(page).display("1"))
  },
)

#align(center)[
  #set par(first-line-indent: 0pt, justify: false)
  #v(1.65in)
  #text(28pt, weight: "bold", fill: ink)[Æther-flow Ontology]
  #v(0.35in)
  #text(19pt, fill: ink)[and Relativistic Framework]
] <complete-manuscript-cover>
#v(0.5in)

#block(inset: (left: 0.7em), stroke: (left: 0.5pt + ink))[
  *Research edition.* This manuscript retains the eight chapters of the 15 September 2026 edition. General relativity provides the adopted quantitative benchmark. The source specification leaves $PhiSrc$ untyped and supplies no source-to-GR derivation. The claim notes identify checked scopes and individual obligations.
] <manuscript-draft-status>

#pagebreak()
#block[
  #set par(leading: 0.5em)
  #outline(depth: 2, title: [Contents])
] <complete-manuscript-contents>
#v(0.75em)

#block[
  The notation distinguishes the smooth arena $Sub$, the untyped source placeholder $PhiSrc$, and the Newtonian potential $Ph$. The source order notation $Order$ introduces no parameter or evolution law. The spatial derivative $Proj$, transverse-traceless abbreviation $TT$, and differential $dd$ keep their individual roles.
] <manuscript-notation>
#pagebreak(weak: true)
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
The term #emph[exact closure] names the decision to fix this effective gravitational model to GR. For a specified matter model, the two descriptions have identical observables only when they also use the same constants, admissible solutions, initial and boundary data, and measurement rules. If a source interpretation imposed an additional restriction on possible solutions, that restriction would have to enter the comparison. Equality of the printed metric equation alone would no longer suffice.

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
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The effective dynamics of the Æther-flow Interpretation of Relativity are specified by the Einstein–Hilbert action with ordinary matter and an optional cosmological constant. This action is adopted, not derived from the unresolved source structure. We fix the units of the action and stress tensor, derive the bulk field equation, distinguish total from separate component conservation, and state the assumptions behind particle, light, and clock descriptions. The weak-field calculation recovers Poisson's equation and leading Newtonian acceleration in the stated regime. These results define a comparison target for source research. A separate recovery criterion requires independently specified source laws, an explicit reconstruction, and control of any approximation or added assumption. The present calculation establishes consequences of the general-relativistic action, not a source origin of that action or evidence of artificial-intelligence research performance. ] <abstract-2>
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
$ S_("eff") [ g , psi ] = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m) [ g , psi ] . $ <dynamics:eq:SA_lambda>
#metadata(none) <view-D-action-specialization>
Setting $Lambda = 0$ recovers the Einstein–Hilbert form
$ S_("eff") |_(Lambda = 0) = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) R + S_(m) [ g , psi ] . $ <dynamics:eq:SA>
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
For compactly supported metric variations, the bulk variation of the full action is
$ delta S_("eff") = integral_(M) upright(d)^(4) x sqrt(- g) [ frac(c^(3), 16 pi G) ( G_(mu nu) + Lambda g_(mu nu) ) - frac(T_(mu nu), 2 c) ] delta g^(mu nu) . $ <orig-unlabelled-equation-013>
#metadata(none) <view-D-einstein>
Stationarity for arbitrary such variations gives
$ boxed(G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) .) $ <dynamics:eq:einstein_lambda>
For $Lambda = 0$, this becomes
$ G_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <dynamics:eq:einstein>
The calculation is the standard metric variation of GR, with the unit convention made explicit #cite(<Carroll1997>). It establishes what follows from #{equation-reference("dynamics:eq:SA_lambda")}, not why a source ontology should produce that action.

#metadata(none) <view-D-boundary>
A finite-boundary problem needs an appropriate boundary action and boundary data. The Einstein–Hilbert integrand alone contains boundary variations involving derivatives of $delta g$. Compact support avoids that issue for the bulk derivation; it is not a substitute for specifying boundary terms when the physical problem requires them.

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
The action $S_(p) = - m c^(2) integral upright(d) tau$ for a neutral structureless test particle gives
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
At first order write $Phi$ and $Psi$ for the temporal and spatial potentials. The linearized spatial equation has a trace-subtracted Hessian of $Psi-Phi$ when leading spatial stress is negligible. Taking its trace in three spatial dimensions sets the Laplacian of the difference to zero, so the full spatial equation gives zero Hessian. Decaying isolated data remove the affine difference. Equating the leading time-time Einstein component $2 nabla^2 Psi slash c^2$ to $(8 pi G slash c^4) rho c^2$ then gives
$ nabla^(2) Phi = 4 pi G rho . $ <dynamics:eq:poisson>
#metadata(none) <view-D-weak-metric>
In an isotropic weak-field chart,
$ h_(00) = - frac(2 Phi, c^(2)) , quad quad h_(i j) = - frac(2 Phi, c^(2)) delta_(i j) , $ <dynamics:eq:hweakfield>
at leading order. Thus the metric through first order is
$ upright(d) s^(2) ≈ - ( 1 + frac(2 Phi, c^(2)) ) c^(2) upright(d) t^(2) + ( 1 - frac(2 Phi, c^(2)) ) delta_(i j) upright(d) x^(i) upright(d) x^(j) . $ <dynamics:eq:weakfield>
#metadata(none) <source-paragraph-0522>
The static diagonal error is dimensionless $O(epsilon^2)$ under #link(<scope-weak-field-quadratic>)[the uniform expansion conditions below]. Velocity-dependent coefficients enter at their appropriate post-Newtonian orders. Comparing the leading spatial coefficient with $1 - 2 gamma Phi slash c^2$ gives
$ gamma = 1 . $ <dynamics:eq:gamma>
This is the familiar GR parameter in this weak isolated-source regime, not an independent constraint obtained from $Phi_("src")$.

#block[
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
No source evolution law is specified. For an action-based proposal, a future expression such as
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
The effective gravitational equations are fixed by the adopted action. Their equality to the corresponding GR equations is exact, not only weak-field. Observational equality further requires the same matter sector, constants, solution class, and experimental interpretation. A source-based selection rule or new matter coupling would need a fresh comparison.

Retaining this benchmark when a speculative extension fails is a reasonable comparison policy. It does not turn the source ontology into a verified theory or guarantee the consistency of later additions. Likewise, the standard conservation law and geodesic limit do not constrain undefined source degrees of freedom.

The central result of this paper is therefore a correctly normalized effective model and its representative limits. It supplies the equations needed for the companion analyses, while leaving the source origin of spacetime, gravity, matter, clocks, and the constants $G$ and $Lambda$ unresolved.
The source-research task is to justify an effective dynamics from separately stated source laws, with added assumptions and approximation errors exposed. Reproducing the benchmark variation is a control calculation; it is not evidence that this explanatory step has been completed.




#counter(math.equation).update(0)
#set math.equation(numbering: n => "(3." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Gravitational Degrees of Freedom and Perturbative Consistency <chapter:consistency>
#metadata(none) <view-C-aim>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The effective gravitational sector of the Æther-flow Interpretation of Relativity is general relativity. We display its Ricci-flat linearized equation, the scalar–vector–tensor decomposition on Minkowski spacetime, and the Hamiltonian count of two local gravitational configuration degrees of freedom under regular independent first-class reduction. For radiative vacuum perturbations about Minkowski spacetime, the reduced transverse-traceless action has nonnegative quadratic energy for positive Newton's constant and a massless dispersion relation. These are restricted checks of the adopted metric theory, not stability results for every background or for an untyped source proposal. The paper also specifies how a future source-consistency task should distinguish a verified counterexample, a class-wide obstruction, and an unsuccessful search. Those criteria support evaluation of artificial-intelligence-assisted reasoning without treating a negative physical result as a failure of valid reasoning. ] <abstract-3>
]

#metadata(none) <source-paragraph-0572>
== The consistency question
A claim that a gravitational theory is “healthy” can mean several different things. It may mean that no physical mode has a negative kinetic term, that the equations admit a well-posed local evolution problem, that a particular background has no growing perturbations, or that solutions avoid singularities. These are not interchangeable claims. This paper identifies which of them follow from the effective model adopted here.

The adopted gravitational action is the Einstein–Hilbert action. No independent vector, scalar, or other Æther-flow gravitational field is added. Consequently, the following calculation is a check of the standard effective GR sector rather than a new source-level consistency proof. The source objects $cal(A)$ and $Phi_("src")$ are not yet defined by the state space, action, or evolution law needed for such a proof.

The main calculation concerns vacuum radiative perturbations about Minkowski spacetime. A more general Ricci-flat background is included to display how curvature enters the linearized equation. Matter and cosmological backgrounds are discussed as separate cases whose stability cannot be inferred from the flat calculation alone.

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

#metadata(none) <view-C-flat-wave>
For Minkowski vacuum, it reduces to
$ square.stroked tilde(h)_(mu nu) = 0 , quad quad square.stroked = - frac(1, c^(2)) partial_(t)^(2) + nabla^(2) . $ <consistency:eq:minkwave>
#metadata(none) <source-paragraph-0648>
Residual gauge transformations preserving de Donder gauge satisfy $square.stroked xi_(mu) = 0$ in this flat case. The metric has ten symmetric components, but neither those components nor the four gauge conditions alone are a count of physical radiative modes. The constraints and remaining gauge freedom must also be taken into account.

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
#metadata(none) <view-C-polarizations>
For a wave moving in the $z$ direction, the independent components can be written
$ h^(upright("TT"))_(i j) = mat(h_(+), h_(times), 0; h_(times), - h_(+), 0; 0, 0, 0) . $ <orig-unlabelled-equation-047>
#metadata(none) <source-paragraph-0685>
The two functions are the two usual gravitational-wave polarizations. No third amplitude is supplied by $Phi_("src")$, because that source placeholder does not enter the effective action as a field.

This radiative statement should not be misread as saying that all scalar or vector metric perturbations are physically meaningless. In a sourced problem they can describe constrained gravitational fields and contribute to observables. Cosmological matter perturbations also have their own physical degrees of freedom. Absence of an additional vacuum scalar graviton is a narrower claim.

#metadata(none) <view-C-adm-setup>
#metadata(none) <view-C-adm>
== Hamiltonian degree-of-freedom count
The Arnowitt–Deser–Misner (ADM) formulation separates the spatial metric, lapse, and shift #cite(<ADM1962>). On the ordinary regular local constraint surface, the six components of the spatial metric $gamma_(i j)$ and their six conjugate momenta $pi^(i j)$ provide twelve phase-space variables per point. The lapse and shift enforce the Hamiltonian and three momentum constraints rather than supplying propagating metric modes.

#metadata(none) <source-paragraph-0692>
On a regular portion of the constraint surface, assume the four first-class constraints and their gauge directions are independent and admit a regular local quotient. Each constraint removes one phase-space dimension by restriction and one by gauge equivalence. The reduction is therefore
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
For weak vacuum perturbations about Minkowski spacetime, after the constraints and gauge have been handled and suitable boundary terms discarded, the TT action is
$ S_(upright("TT"))^(( 2 )) = frac(c^(3), 64 pi G) integral upright(d)^(4) x [ frac(1, c^(2)) dot(h)^(upright("TT"))_(i j) dot(h)^(upright("TT"))_(i j) - partial_(k) h^(upright("TT"))_(i j) partial_(k) h^(upright("TT"))_(i j) ] , $ <consistency:eq:ttaction>
where the dot denotes $partial_(t)$ and $upright(d)^(4) x = c thin upright(d) t thin upright(d)^(3) x$. Equivalently, the coefficient of $dot(h)^(2) - c^(2) ( nabla h )^(2)$ in the time–space integral is $c^(2) slash ( 64 pi G )$.

#metadata(none) <view-C-energy>
The associated quadratic energy is
$ H_(upright("TT"))^(( 2 )) = frac(c^(2), 64 pi G) integral upright(d)^(3) x [ dot(h)^(upright("TT"))_(i j) dot(h)^(upright("TT"))_(i j) + c^(2) partial_(k) h^(upright("TT"))_(i j) partial_(k) h^(upright("TT"))_(i j) ] . $ <orig-unlabelled-equation-052>
#metadata(none) <source-paragraph-0727>
For $G > 0$, both contributions are nonnegative. This establishes absence of a negative-kinetic-energy radiative graviton in this flat, reduced quadratic sector. It is not a positive local gravitational-energy tensor on an arbitrary spacetime.

#metadata(none) <view-C-dispersion>
Variation gives $timedotdot(h)^(upright("TT"))_(i j) - c^(2) nabla^(2) h^(upright("TT"))_(i j) = 0$. A Fourier mode proportional to $e^(i ( bold(upright(k)) dot.op bold(upright(x)) - omega t ))$ therefore satisfies
$ omega^(2) = c^(2) | bold(upright(k)) |^(2) . $ <orig-unlabelled-equation-053>
There is no mass term, no tachyonic mass in this dispersion relation, and no wrong-sign spatial-gradient term. Finite-wavenumber vacuum plane waves are oscillatory. Possible zero modes and boundary conditions remain part of the particular perturbation problem.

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
The adopted effective gravitational sector has the standard local GR gauge structure and two radiative gravitational degrees of freedom under the stated regular reduction. In the stated Minkowski vacuum regime, its reduced quadratic action has nonnegative kinetic energy for $G > 0$ and the massless dispersion relation $omega^(2) = c^(2) | bold(upright(k)) |^(2)$. The framework adds no propagating Æther-flow gravitational field to that action.

These are useful bounded consistency results. They do not establish the stability of every relativistic background, the health of arbitrary matter, or the consistency of the unresolved source ontology. A future claim in any of those directions needs the corresponding model and argument rather than an extension of the flat-vacuum conclusion by wording alone.
For source research, the appropriate outcome is a checked statement about a declared model and property. A verified obstruction can count as successful reasoning; a finite unsuccessful search must remain unresolved. Neither outcome is supplied by the flat effective-sector calculation alone.




#counter(math.equation).update(0)
#set math.equation(numbering: n => "(4." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Relativistic Recovery and Operational Predictions <chapter:relativistic_recovery>
#metadata(none) <view-R-aim>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The effective Æther-flow model adopts general relativity, so its predictions agree with the corresponding relativistic model when matter, constants, allowed solutions, and measurement procedures match. This paper develops representative calculations of Newtonian acceleration, vacuum light propagation, gravitational redshift, proper time, and homogeneous cosmology. Each result is attached to its approximation and operational assumptions. These calculations provide comparison targets for a future source theory; they do not construct a metric or clock from the ontology. A recovery claim must distinguish agreement for a selected solution from recovery of a declared solution class, and approximate agreement from exact equivalence. The resulting task specification permits checkable partial progress while preventing finite tests or inherited calculations from being presented as a full source derivation. ] <abstract-4>
]

#metadata(none) <source-paragraph-0772>
== Recovery as a statement about the effective model
There are two meanings of recovering relativity. A proposed modification might approach GR in a limit. A source theory might also produce a relativistic spacetime and its equations from other variables. Neither is demonstrated merely by adopting the Einstein–Hilbert action. Here, “recovery” refers to obtaining familiar operational results from an effective model already fixed to GR.

This is still worth making explicit. A field equation is not the whole content of a prediction: one must choose a matter model, a solution, and a procedure for comparing clocks or signals. The calculations below make those choices visible in simple regimes. They also provide concrete targets for the open source program.

The source arena $cal(A)$ is not identified with physical spacetime $M$, and the placeholder $Phi_("src")$ remains untyped. No source clock, causal order, or reconstruction map is used in the following derivations. The physical interpretation of the source proposal must therefore remain separate from the established meaning of the effective observables.

The motivating physical picture treats observers as local participants in a deeper ordered source. Their distances and elapsed times are the intended outputs of a reconstruction, not measurements by an observer outside that source. To make this picture operational, a candidate must represent the measuring systems and recover the specified clock and signal comparisons. Calling spatial measurements a local slice or duration S-time does not yet provide that construction.

#metadata(none) <view-R-model>
== Exact relation to the corresponding GR model
Use signature $( - + + + )$ and length-valued coordinates $x^(0) = c t$ in covariant action integrals. The effective action and equation are
$ S_("eff") = frac(c^(3), 16 pi G) integral_(M) upright(d)^(4) x sqrt(- g) ( R - 2 Lambda ) + S_(m) [ g , psi ] , $ <relativistic_recovery:eq:SA>
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) , quad T_(mu nu) = - frac(2 c, sqrt(- g)) frac(delta S_(m), delta g^(mu nu)) . $ <relativistic_recovery:eq:einstein>
The matter action uses the same operative metric. Its fields and interactions must be specified, with standard locally Lorentz-invariant matter assumed for the usual clock and light interpretation.

#metadata(none) <view-R-equivalence>
Let $cal(D)$ denote matching constants, initial and boundary data, and a corresponding physical solution; let $cal(P)$ denote the same measurement procedure. Then
$ cal(O)_("Æther-flow") ( cal(D) , cal(P) ) = cal(O)_("GR") ( cal(D) , cal(P) ) $ <relativistic_recovery:eq:obsidentity>
provided the effective solution class and observable definitions also coincide and the source interpretation introduces no additional restriction or coupling. The equality follows because the two sides evaluate the same effective model. It is not a new empirical fit or a proof of source emergence.

#block[
*Scope of the state comparison.* At common data $d$ and probe $p$, let $e$ be an equivalence of state types. Transport defines the second model's admissibility and evaluation by applying $e^(-1)$ before using the first model. The inverse identities give admissibility in both directions and equal evaluations at corresponding states. The current public proof covers nine conditional results for this construction, including preservation of the observation range. The parameter-bundle and model declarations have separate statement-only checks.

For independently specified models there is a more general two-map argument. If each map preserves admissibility and the value of the common probe, each attainable observation on one side has a witness on the other side. This gives equality of ranges under those premises and imposes no inverse requirement on the two maps. Physical correspondence still requires the actual matter, constants, admissible states and restrictions, initial and boundary data, and probe meanings. The source model remains unspecified.
] <scope-state-comparison>

An unspecified $S_(m)$ leaves a family of models rather than one prediction. Likewise, a hidden condition selecting different solutions would have to be included in #{equation-reference("relativistic_recovery:eq:obsidentity")}#text(";") equality of the Einstein equations alone would not establish the stated equivalence.

#metadata(none) <view-R-weak>
== Weak-field gravity
=== Newtonian potential and spatial curvature
For an isolated slowly moving source, assume negligible leading pressure and anisotropic stress, weak quasi-static fields, and isolated boundary conditions. The leading matter comparison permits $Lambda=0$ or $abs(Lambda) L^2=o(epsilon)$ locally, where $epsilon = sup abs(Phi) slash c^2$. Write
$ g_(mu nu) = eta_(mu nu) + h_(mu nu) , quad quad | h_(mu nu) | ≪ 1 . $ <relativistic_recovery:eq:linearizedmetric>
The leading field equation gives
$ nabla^(2) Phi = 4 pi G rho , $ <relativistic_recovery:eq:poisson>
where $rho$ is the mass density and $Phi$ has dimensions of velocity squared. In an isotropic chart, the metric through first order is
$ upright(d) s^(2) ≈ - ( 1 + frac(2 Phi, c^(2)) ) c^(2) upright(d) t^(2) + ( 1 - frac(2 gamma Phi, c^(2)) ) delta_(i j) upright(d) x^(i) upright(d) x^(j) , $ <relativistic_recovery:eq:weakfield>
with
$ gamma = 1 . $ <relativistic_recovery:eq:ppngamma>
The parameter $gamma$ measures the coefficient of spatial curvature relative to the Newtonian potential in this weak-field parametrization. Its value here is inherited from GR, not computed from an independent source-flow law #cite(<Carroll1997>).

#metadata(none) <view-R-monopole>
#metadata(none) <view-R-light-comparison>
For an isolated localized mass $M>0$, select the leading far-zone monopole. Take $r$ large compared with the source size and choose $Phi → 0$ at large radius. The leading potential is $Phi=-G M slash r$. Higher multipoles may contribute for a nonspherical source. Both the temporal and spatial parts of #{equation-reference("relativistic_recovery:eq:weakfield")} matter for light propagation. Deflection and time delay in this benchmark follow from the matching effective metric and light law.

#metadata(none) <view-R-newton>
=== Slow test-particle motion
The leading connection in length-valued time coordinates is $Gamma^i_(00)=partial_i Phi slash c^2$. For a neutral structureless test particle, take $Lambda=0$ and $v^2 slash c^2=O(epsilon)$ on the scale $L$, with #link(<scope-weak-field-quadratic>)[the uniform metric and split geodesic error bounds]. Then
$ frac(upright(d)^(2) x^(i), upright(d) t^(2)) = - partial_(i) Phi + O ( c^(2) epsilon^(2) slash L ) , $ <relativistic_recovery:eq:newtonianlimit>
The omitted static diagonal terms are dimensionless $O(epsilon^2)$ under the same uniform differentiated expansion. Including a nonzero $Lambda$ at quadratic order requires separately bounding its contributions in both estimates. A term small only at leading order must be carried at its separate scales $abs(Lambda) L^2$ and $c^2 abs(Lambda) L$.

For the stated far-zone monopole, $partial_r Phi=G M slash r^2>0$. The leading free-fall acceleration $-bold(nabla) Phi$ points inward and the static support acceleration, approximately $+bold(nabla) Phi$, points outward. The signs describe the leading monopole in the specified domain.

#metadata(none) <view-R-null>
== Light and causal structure
For standard Maxwell theory in vacuum, the geometric-optics wave covector is locally the gradient of a phase. At leading order it satisfies
$ g^(mu nu) k_(mu) k_(nu) = 0 . $ <relativistic_recovery:eq:null>
Because $nabla_(mu) k_(nu) = nabla_(nu) k_(mu)$, differentiation of $k_(mu) k^(mu) = 0$ gives
$ k^(nu) nabla_(nu) k^(mu) = 0 $ <relativistic_recovery:eq:nullgeodesic>
with the natural affine parametrization. Thus the same metric determines the vacuum light cone and its ray trajectories. These statements are restricted to the specified geometric-optics regime, not arbitrary propagation through a dispersive medium.

#metadata(none) <view-R-local-light>
At a point $p$, local inertial coordinates satisfy
$ g_(a b) ( p ) = eta_(a b) , quad quad partial_(c) g_(a b) ( p ) = 0 . $ <relativistic_recovery:eq:localinertial>
In the associated local orthonormal frame the null condition is
$ - c^(2) upright(d) t_("loc")^(2) + upright(d) ℓ_("loc")^(2) = 0 , $ <relativistic_recovery:eq:localminkowski>
so the measured vacuum light speed is
$ frac(upright(d) ℓ_("loc"), upright(d) t_("loc")) = c . $ <relativistic_recovery:eq:localc>
A coordinate light speed in an extended curved chart can differ from $c$. The measurement at one event uses the tangent-space metric and provides no evidence for a material Æther wind. In a regular local inertial chart, Taylor’s formula bounds the metric remainder by a constant times $ell^2$ on a laboratory of size $ell$ when the second metric derivatives have a uniform bound along its coordinate segments. Writing the bound as $O(ell^2 slash cal(R)^2)$ requires a chart and norm in which those derivatives are uniformly controlled on the scale $cal(R)$. A bound on a finite-region light measurement additionally needs a defined propagation and measurement procedure. Reducing the region preserves the possibility of nonzero curvature at its center.

#metadata(none) <view-R-static-clock>
== Static gravitational redshift and clocks
Consider a static region with positive lapse $N ( bold(upright(x)) )$:
$ upright(d) s^(2) = - N ( bold(upright(x)) )^(2) c^(2) upright(d) t^(2) + gamma_(i j) ( bold(upright(x)) ) upright(d) x^(i) upright(d) x^(j) . $ <relativistic_recovery:eq:staticmetric>
The coordinates here use $t$ in seconds. For an observer fixed at $bold(upright(x))$,
$ upright(d) tau = N ( bold(upright(x)) ) upright(d) t , quad quad u = N^(- 1) partial_(t) . $ <relativistic_recovery:eq:stationaryclock>
#metadata(none) <view-R-redshift>
The Killing vector $K = partial_(t)$ generates the time-translation symmetry. Along a null geodesic, $- k_(mu) K^(mu)$ is conserved. The frequency measured by a static observer is proportional to $- k_(mu) u^(mu)$, and therefore to $1 slash N$. For a signal emitted at $E$ and received at $R$,
$ frac(nu_(R), nu_(E)) = frac(N_(E), N_(R)) . $ <relativistic_recovery:eq:redshift>
The formula compares specified static observers and the same freely propagating signal. Moving emitters or receivers introduce additional Doppler factors.

#metadata(none) <view-R-redshift-weak>
For the same static signal let $abs(Phi_X) slash c^2=O(epsilon)$ at both endpoints $X=E,R$. Use a common uniform lapse expansion with $N_R ≥ N_(∗) > 0$, where $N_(∗)$ is independent of $epsilon$,
$ N = 1 + frac(Phi, c^(2)) + O ( epsilon^(2) ) , $ <relativistic_recovery:eq:lapseweakfield>
#block[
*Static endpoint expansion.* Write $q_X=Phi_X slash c^2$ and $N_X=1+q_X+s_X$ with $s_X=O(epsilon^2)$ uniformly. Subtracting one from $N_E slash N_R$ gives $(q_E-q_R+s_E-s_R) slash N_R$. Since $1 slash N_R-1=-(q_R+s_R) slash N_R=O(epsilon)$, the bounded denominator leaves $q_E-q_R$ plus a uniform $O(epsilon^2)$ remainder. Thus
] <scope-static-lapse-endpoints>
$ frac(nu_(R) - nu_(E), nu_(E)) = frac(Phi_(E) - Phi_(R), c^(2)) + O ( epsilon^(2) ) . $ <relativistic_recovery:eq:weakredshift>
Light climbing from a lower potential is redshifted relative to the receiver's clock. This result follows from static symmetry and local frequency measurement, not from a separately specified source clock.

#metadata(none) <view-R-proper-time>
More generally, an ideal clock records
$ tau [ Gamma ] = frac(1, c) integral_(Gamma) sqrt(- g_(mu nu) upright(d) x^(mu) upright(d) x^(nu)) . $ <relativistic_recovery:eq:propertime>
Comparing different worldlines can therefore produce different elapsed times. That path dependence is part of the adopted relativistic model. The current ontology has not derived a source functional whose calibrated value reproduces #{equation-reference("relativistic_recovery:eq:propertime")}.

#metadata(none) <view-R-flrw>
== Homogeneous cosmology
=== Geometry and expansion
For the homogeneous and isotropic benchmark, use the Friedmann–Lemaître–Robertson–Walker (FLRW) metric
$ upright(d) s^(2) = - c^(2) upright(d) t^(2) + a ( t )^(2) [ frac(upright(d) r^(2), 1 - k r^(2)) + r^(2) upright(d) Omega^(2) ] . $ <relativistic_recovery:eq:flrwmetric>
Here $a$ has dimensions of length, $r$ is dimensionless, $k = 0 , ± 1$, and $upright(d) Omega^(2)$ is the unit-sphere metric. Cosmic time $t$ is proper time along the comoving congruence. Define
$ H = frac(dot(a), a) . $ <relativistic_recovery:eq:hubble>
For $u = partial_(t)$, the congruence expansion is
$ theta = nabla_(mu) u^(mu) = 3 H . $ <relativistic_recovery:eq:theta3h>
The result measures a fractional volume-change rate: a comoving volume scales as $a^(3)$. It does not require expansion into an external physical space.

#metadata(none) <view-R-friedmann>
=== Friedmann equations and acceleration
Let $rho$ and $p$ denote the total mass-equivalent density and pressure of non-$Lambda$ matter in a comoving perfect-fluid description. Einstein's equation gives
$ H^(2) = frac(8 pi G, 3) rho + frac(Lambda c^(2), 3) - frac(k c^(2), a^(2)) , $ <relativistic_recovery:eq:friedmann1>
$ frac(timedotdot(a), a) = - frac(4 pi G, 3) ( rho + frac(3 p, c^(2)) ) + frac(Lambda c^(2), 3) . $ <relativistic_recovery:eq:friedmann2>
#metadata(none) <view-R-continuity>
The continuity equation is
$ dot(rho) + 3 H ( rho + frac(p, c^(2)) ) = 0 . $ <orig-unlabelled-equation-078>
These equations, with an equation of state and initial data, specify the homogeneous model #cite(<EllisVanElst1999>) #cite(<Carroll1997>).

Positive $Lambda$ contributes toward acceleration, but net $timedotdot(a) > 0$ requires the positive term to exceed the total matter focusing term. Equivalently, moving $Lambda$ into the fluid side gives a vacuum component with $p_(Lambda) = - rho_(Lambda) c^(2)$. It must not be counted on both sides. A component with sufficiently negative pressure contributes toward defocusing; it need not dominate the total at every epoch.

#metadata(none) <view-R-dark-energy>
One may instead specify a dynamical dark-energy model with
$ p_("DE") = w ( a ) rho_("DE") c^(2) . $ <relativistic_recovery:eq:wa>
That is not generally equivalent to constant $Lambda$. The background relation must be supplemented by conservation or exchange equations and, for perturbative predictions, a matter model or suitable perturbation closure. An arbitrary conserved tensor is not a complete physical specification.

Supernova observations and Planck results motivate the accelerated cosmological models considered here #cite(<Riess1998>) #cite(<Perlmutter1999>) #cite(<Planck2018Parameters>). The present calculations inherit those models' equations; they contain no new fit and provide no evidence that dark energy originates in $Phi_("src")$.

#metadata(none) <view-R-cosmo-redshift>
=== Cosmological redshift
Take a freely propagating radial null signal between a fixed comoving emitter and receiver on a regular monotone segment with $1-k r^2>0$. For an oriented coordinate increasing along the ray, use $upright(d) chi = sigma upright(d) r slash sqrt(1-k r^2)$ with $sigma=+1$ for increasing $r$ and $sigma=-1$ for decreasing $r$. For both directions the future null condition gives $upright(d) chi slash upright(d) t=c slash a(t)$. For positive continuous $a$ and a differentiable arrival map, differentiate the fixed comoving separation integral along the connecting family of neighboring crests. This gives $upright(d) t_R slash upright(d) t_E=a(t_R) slash a(t_E)$. The matched phase labels yield $nu_E=nu_R upright(d) t_R slash upright(d) t_E$ in comoving proper times. With $nu_R>0$, #link(<claim-r07>)[the retained derivation] gives
$ 1 + z = frac(nu_(E), nu_(R)) = frac(a ( t_(R) ), a ( t_(E) )) . $ <orig-unlabelled-equation-080>
This redshift has a different geometric setting from the static-lapse result. Both are evaluations of frequency relative to specified observers along a null signal. Their common operational basis is the metric and matter law, not an uncalibrated source-order parameter.

#metadata(none) <view-R-time-dilation>
== Local special relativity and spatial measurement
In a local inertial frame, a massive clock with measured speed $v < c$ satisfies
$ upright(d) tau = upright(d) t_("loc") sqrt(1 - v^(2) slash c^(2)) . $ <relativistic_recovery:eq:kinematictimedilation>
The tangent-space Lorentz symmetry and the local null cone remain the usual ones. Introducing an observer family for interpretation does not designate it as the preferred family for the laws of physics. A future source model that selected an observable preferred frame would need to demonstrate how its consequences satisfy or depart from the intended benchmark.

#metadata(none) <view-R-rest>
Relative to a normalized observer $u$, local spatial projections use
$ h_(mu nu) = g_(mu nu) + frac(u_(mu) u_(nu), c^(2)) . $ <relativistic_recovery:eq:spatialprojector>
This projector supplies a three-dimensional rest space at each event. It does not automatically define a global simultaneous space, and it is not a derivation of an experiential slice inside $cal(A)$. The term S-time likewise remains an interpretive target. The measured duration appearing in this paper is ordinary $tau$, with no additional source-time law assumed.

#metadata(none) <view-R-recovery-method>
== From comparison calculations to recovery evidence
A source-recovery task should specify its output in terms of the physical structures used in these calculations. Recovering a metric with a null cone is narrower than recovering Maxwell propagation on that cone. Assigning a parameter to source histories is narrower than recovering proper time for ideal clocks. Reproducing Newtonian acceleration is narrower than reproducing the same weak-field spatial geometry, redshift, and light propagation. The omitted structures remain explicit dependencies.

For a selected source model, the reconstruction must identify which source states correspond to which effective states, how source transformations affect the physical description, and how the claimed observables are obtained. A full equivalence claim over a declared domain requires more than mapping some source solutions into GR solutions. It must explain whether the target GR solutions in that domain are represented and whether unwanted physical alternatives or additional restrictions remain. Redundant descriptions may be identified when their equivalence has been established.

Approximate recovery needs a stated comparison, a control parameter or scale, and an error estimate for the quantities claimed to agree. Exact recovery requires the corresponding statement without an unaccounted approximation. Agreement on a finite collection of numerical examples is evidence for those examples, not a proof covering all allowed initial data or all spacetime geometries.

These distinctions also determine AI credit. Reproducing the calculations in this paper is a useful control task for technical competence. Merely restating them or identifying their already documented source gap is not a new source result. A research contribution must add a verifiable implication, construction, or counterexample beyond the supplied exposition. An independently checked partial target can be reported as partial success; it must not be scored as full GR recovery.

#metadata(none) <view-R-status>
== Conclusion
The effective framework reproduces the stated weak-field, optical, clock, and cosmological relations because it uses the same relativistic equations and measurement rules as the corresponding GR model. The calculations show the role of pressure assumptions, observer motion, symmetry, length scales, and matter specification; those conditions are part of each result.

They also clarify the remaining task. A source theory would have to reproduce not only a tensor equation but the operational structures that turn its solutions into predictions. No such source-to-metric, source-to-matter, or source-to-clock map has been established by adopting GR. The present benchmark provides explicit comparison targets without conflating them with a completed derivation.
A future recovery claim should therefore be reported at the level actually established: a selected example, a controlled approximation, a declared solution class, or a full operational equivalence within a stated domain. The proposed AI assessment uses the same boundary between demonstrated and intended results.




#counter(math.equation).update(0)
#set math.equation(numbering: n => "(5." + str(n) + ")")
#block(above: 1em, below: 0.55em, breakable: false)[
= Observer Congruences and the Geometry of Flow <chapter:geometry>
#metadata(none) <view-G-aim>
#block(above: 0.25em, below: 0.6em)[ *Abstract.* A timelike observer congruence gives flow language a precise meaning within general relativity. Its expansion, shear, vorticity, and acceleration describe different aspects of neighboring observer motion, not an independently established underlying substance. We develop the rest-space decomposition and Raychaudhuri equation, apply them to homogeneous expansion and static support, and show why frame dragging need not coincide with congruence vorticity. Tidal curvature, deformation rate, and wave strain are distinguished. These effective geometric results define possible reconstruction targets for source research. A geometry-first task must specify its source data and map, distinguish local from global claims, and account for every imported metric or observer structure. Neither the source variable nor its relation to spacetime is determined by the congruence calculations. ] <abstract-5>
]

#metadata(none) <source-paragraph-0998>
== Why a congruence is useful
#metadata(none) <source-paragraph-0999>
Flow language can express several different physical ideas. A fluid can expand, a family of supported observers can accelerate, neighboring freely falling bodies can acquire relative motion, and a rotating family can fail to define orthogonal spatial hypersurfaces. General relativity (GR) distinguishes these situations mathematically. Treating all of them as a literal swirl would obscure those distinctions.

A #emph[congruence] is a smooth family of nonintersecting worldlines on a region of spacetime. A timelike congruence describes a family of observers, or the motion of a suitable continuous matter model. Its geometric quantities give a disciplined effective meaning to the word flow. This is standard relativistic kinematics #cite(<Raychaudhuri1955>) #cite(<EllisVanElst1999>)#text(";") the present use does not introduce an additional gravitational field.

The source hypothesis seeks a physical origin for the geometry accessible to local observers. Foundations assumes a smooth source manifold $cal(A)$ and leaves $Phi_("src")$ undefined. No source-to-metric or source-to-congruence map is given. The calculations below supply a geometric dictionary within GR, not a derivation from the source.

#metadata(none) <view-G-normalization>
== Spacetime, normalization, and observer choice
Use signature $( - + + + )$ and the Levi-Civita connection. Our curvature convention is
$ [ nabla_(mu) , nabla_(nu) ] V^(rho) = R^(rho)_(sigma mu nu) V^(sigma) , quad quad R_(mu nu) = R^(rho)_(mu rho nu) . $ <orig-unlabelled-equation-083>
#metadata(none) <source-paragraph-1011>
The congruence is represented by a future-directed four-velocity
$ u^(mu) = frac(upright(d) x^(mu), upright(d) tau) , quad quad g_(mu nu) u^(mu) u^(nu) = - c^(2) . $ <geometry:eq:unitnorm>
In length-valued coordinates, $u$ has velocity dimensions. When an example uses $t$ in seconds, its time component is correspondingly $u^(t) = upright(d) t slash upright(d) tau$; this does not change the normalization.

#metadata(none) <source-paragraph-1018>
The effective field equation is
$ G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G, c^(4)) T_(mu nu) . $ <geometry:eq:einstein>
#metadata(none) <source-paragraph-1023>
The kinematic identities developed first do not require #{equation-reference("geometry:eq:einstein")}. That equation enters when curvature is related to matter or a particular gravitational solution is chosen.

#metadata(none) <source-paragraph-1025>
There is no unique congruence assigned to every metric. Comoving cosmological observers, static supported observers, and freely falling detectors are different choices made for different questions. If a matter model supplies a velocity, that velocity has a physical interpretation within the model; it is not automatically a universally preferred frame for all laws. Kinematic scalars are coordinate-invariant once $u$ is fixed, but generally change when the observer family changes.

#metadata(none) <view-G-projector>
== Local rest space and relative velocity
The rest-space metric and projector are
$ h_(mu nu) = g_(mu nu) + frac(u_(mu) u_(nu), c^(2)) , quad quad h^(mu)_(nu) = delta^(mu)_(nu) + frac(u^(mu) u_(nu), c^(2)) . $ <geometry:eq:projector>
#metadata(none) <view-G-rest-rank>
Normalization gives
$ h_(mu nu) u^(nu) = 0 , quad quad h^(mu)_(alpha) h^(alpha)_(nu) = h^(mu)_(nu) , quad quad h^(mu)_(mu) = 3 . $ <geometry:eq:projectorprops>
#metadata(none) <view-G-rest-positive>
Thus $h$ selects the three-dimensional positive-definite subspace orthogonal to $u$ at each event. It is not, without further conditions, the metric of a global family of spatial slices.


#block[
*Algebraic map and tensor correspondence.* The retained ordered definition is $P(v) = v + frac(g(u, v), c^2) u$ on a real vector space with a real bilinear form. This typed definition has no normalization or positivity premise. The two separately checked exact statements assume $c > 0$ and $g(u, u) = -c^2$. For all $v$, $g(u, P(v)) = 0$ follows by linearity in the second slot and substitution of the normalization. Substituting that zero in the correction term gives $P(P(v)) = P(v)$. These two identities use ordered bilinearity and the stated normalization and are independent of symmetry or Lorentzian spacetime hypotheses.
The four checked decomposition statements have individual premises. The identity $X=-(g(u,X) slash c^2) u+P(X)$ is algebraic given the ordered definition. The fixation $P(X)=X$ assumes $g(u,X)=0$. When $c>0$ and $g(u,u)=-c^2$, the image of $P$ equals $ker(g(u,-))$ by orthogonality and fixation. Under the same normalization the split with one component in that kernel is unique: applying $g(u,-)$ to two decompositions fixes the coefficient of $u$, then cancellation fixes the kernel component.
Connecting this ordered map to the displayed covariant and mixed tensors is the separate open Lorentzian obligation. With the stated symmetric nondegenerate metric, the intended argument contracts the covariant tensor as $h(x, y) = g(x, P(y))$, then uses the inverse metric to raise the first slot. The finite-basis components, ordered contractions, mixed composition, and exact public acceptance of that correspondence remain separately scoped.
] <scope-ordered-projector>
#metadata(none) <view-G-vector-split>
Every tangent vector decomposes as
$ X^(mu) = - frac(u_(nu) X^(nu), c^(2)) u^(mu) + h^(mu)_(nu) X^(nu) . $ <geometry:eq:vectordecomp>
#metadata(none) <view-G-relative>
The first term is its temporal component relative to the observer; the second is spatial. For another #emph[normalized future-directed four-velocity] $w$, this can be written
$ w^(mu) = Gamma ( u^(mu) + v^(mu) ) , quad quad u_(mu) v^(mu) = 0 . $ <geometry:eq:reldecomp>
#metadata(none) <source-paragraph-1053>
Using $w^(2) = - c^(2)$ gives
$ Gamma = - frac(u_(mu) w^(mu), c^(2)) = frac(1, sqrt(1 - v^(2) slash c^(2))) , quad quad v^(2) = h_(mu nu) v^(mu) v^(nu) . $ <geometry:eq:gammafactor>
The normalization of $w$ is necessary; an arbitrary rescaled timelike tangent does not give the same Lorentz factor. Equations #{equation-reference("geometry:eq:reldecomp")}–#{equation-reference("geometry:eq:gammafactor")} are the usual local special-relativistic relative-velocity relations, expressed covariantly.

#metadata(none) <view-G-spatial-derivative>
== Expansion, shear, vorticity, and acceleration
For a scalar $f$, spatial differentiation is
$ D_(mu) f = h_(mu)^(alpha) nabla_(alpha) f . $ <geometry:eq:projectedderivative>
For a spatial covector $X_(nu)$, every free index must be projected:
$ D_(mu) X_(nu) = h_(mu)^(alpha) h_(nu)^(beta) nabla_(alpha) X_(beta) . $ <orig-unlabelled-equation-092>
The same rule applies to higher-rank tensors. Projecting only the derivative index need not leave the other indices spatial.

#metadata(none) <view-G-kinematics>
The observer acceleration and expansion scalar are
$ a_(mu) = u^(nu) nabla_(nu) u_(mu) , $ <geometry:eq:acceleration>
$ theta = nabla_(mu) u^(mu) . $ <geometry:eq:expansion>
The projected derivative $B_(mu nu) = h_(mu)^(alpha) h_(nu)^(beta) nabla_(alpha) u_(beta)$ splits into its trace, symmetric trace-free part, and antisymmetric part:
$ sigma_(mu nu) = B_(( mu nu )) - frac(1, 3) theta h_(mu nu) , $ <geometry:eq:shear>
$ omega_(mu nu) = B_([ mu nu ]) . $ <geometry:eq:vorticity>
#metadata(none) <view-G-kinematic-properties>
Symmetrization and antisymmetrization each include the factor $1 slash 2$. These definitions imply
$ a_(mu) u^(mu) = 0 , quad sigma_(mu nu) u^(nu) = omega_(mu nu) u^(nu) = 0 , quad sigma^(mu)_(mu) = 0 . $ <geometry:eq:kinematicprops>
#metadata(none) <view-G-derivative-split>
The full derivative is therefore
$ boxed(nabla_(mu) u_(nu) = frac(1, 3) theta h_(mu nu) + sigma_(mu nu) + omega_(mu nu) - frac(u_(mu) a_(nu), c^(2)) .) $ <geometry:eq:flowdecomp>
The acceleration term accounts for the part not contained in the spatial derivative. Contracting the first index with $u^(mu)$ recovers $a_(nu)$, which checks its sign and normalization.

#metadata(none) <source-paragraph-1100>
Expansion describes fractional local volume change; shear describes anisotropic deformation rate; vorticity describes local twisting of the observer directions; acceleration measures departure from geodesic motion. In a length-valued orthonormal frame, $theta$, $sigma$, and $omega$ have dimensions $T^(- 1)$, while $a$ has dimensions $L slash T^(2)$. These quantities describe $( g , u )$ together. They are not four independent gravitational substances, nor an invariant partition of all gravitational phenomena.

== Raychaudhuri evolution
#metadata(none) <view-G-ricci-step>
=== Derivation with the stated normalization
#metadata(none) <source-paragraph-1104>
The evolution of $theta$ follows from differentiating the acceleration and using the Ricci identity:
$ nabla_(mu) a^(mu) = ( nabla_(mu) u^(nu) ) ( nabla_(nu) u^(mu) ) + u^(nu) nabla_(mu) nabla_(nu) u^(mu) $ <orig-unlabelled-equation-099>
$ nabla_(mu) a^(mu) = ( nabla_(mu) u^(nu) ) ( nabla_(nu) u^(mu) ) + u^(nu) nabla_(nu) theta + R_(mu nu) u^(mu) u^(nu) . $ <orig-unlabelled-equation-100>
#metadata(none) <view-G-raychaudhuri>
The contraction of #{equation-reference("geometry:eq:flowdecomp")} gives
$ ( nabla_(mu) u^(nu) ) ( nabla_(nu) u^(mu) ) = frac(1, 3) theta^(2) + sigma_(mu nu) sigma^(mu nu) - omega_(mu nu) omega^(mu nu) . $ <orig-unlabelled-equation-101>
#metadata(none) <source-paragraph-1118>
The acceleration cross terms vanish by orthogonality. Solving for the derivative of $theta$ yields
$ boxed(u^(mu) nabla_(mu) theta = - frac(1, 3) theta^(2) - sigma_(mu nu) sigma^(mu nu) + omega_(mu nu) omega^(mu nu) + nabla_(mu) a^(mu) - R_(mu nu) u^(mu) u^(nu) .) $ <geometry:eq:raychaudhuri>
This is the Raychaudhuri identity for the definitions used here #cite(<Raychaudhuri1955>) #cite(<EllisVanElst1999>). Every term has dimensions $T^(- 2)$. There is no additional factor $c^(- 2)$ on the Ricci contraction because the four-velocity already has norm $- c^(2)$.

#metadata(none) <view-G-accel-divergence>
The acceleration term is a #emph[full spacetime divergence]. An alternative form uses
$ nabla_(mu) a^(mu) = D_(mu) a^(mu) + frac(a_(mu) a^(mu), c^(2)) . $ <orig-unlabelled-equation-103>
Using this projected divergence introduces the positive acceleration-square term. Adding it while retaining the full divergence would double count the contribution.

#metadata(none) <view-G-focusing>
=== Focusing and the meaning of rotation
For geodesic observers $a = 0$. For an irrotational geodesic congruence, the vorticity term also vanishes. If $R_(mu nu) u^(mu) u^(nu) ≥ 0$, #{equation-reference("geometry:eq:raychaudhuri")} gives $dot(theta) ≤ - theta^(2) slash 3$. This is a conditional focusing statement, not a universal claim that every observer congruence must contract.

#metadata(none) <view-G-frobenius>
Frobenius provides the local integrability criterion
$ omega_(mu nu) = 0 quad ⇔ quad u_("[" mu) nabla_(nu) u_(rho "]") = 0 quad ⇔ quad "local hypersurface orthogonality" . $ <geometry:eq:frobenius>
The result assumes a smooth nonvanishing timelike field. It does not, by itself, supply a global foliation. Nonzero vorticity obstructs orthogonal local slices for that observer family, not the existence of all possible spatial slicings of the spacetime.

#metadata(none) <view-G-volume>
== Cosmological expansion and defocusing
For a small bundle of neighboring worldlines, let $V$ denote the infinitesimal volume measured in the local rest space. Its fractional evolution is
$ frac(1, V) frac(upright(d) V, upright(d) tau) = theta . $ <geometry:eq:volumeexpansion>
The statement concerns local measured volume and requires no embedding in a larger container.

#metadata(none) <view-G-flrw>
For comoving observers in a Friedmann–Lemaître–Robertson–Walker (FLRW) spacetime,
$ upright(d) s^(2) = - c^(2) upright(d) t^(2) + a ( t )^(2) upright(d) Sigma_(k)^(2) , quad quad u = partial_(t) , $ <orig-unlabelled-equation-106>
where $a$ is a length and $upright(d) Sigma_(k)^(2)$ is a dimensionless constant-curvature spatial metric. The determinant gives
$ theta = frac(1, sqrt(- g)) partial_(t) sqrt(- g) = 3 frac(dot(a), a) = 3 H , quad quad a_(mu) = sigma_(mu nu) = omega_(mu nu) = 0 . $ <geometry:eq:flrwtheta>
Thus an expanding cosmology need not involve vorticity. It is the volume-changing part of this particular congruence's motion.

#metadata(none) <view-G-fluid-ricci>
For a comoving perfect fluid with non-$Lambda$ mass-equivalent density $rho$ and pressure $p$, trace reversal and the normalized contractions in #link(<claim-g27>)[the G27 note] give
$ R_(mu nu) u^(mu) u^(nu) = 4 pi G ( rho + frac(3 p, c^(2)) ) - Lambda c^(2) . $ <orig-unlabelled-equation-108>
#metadata(none) <view-G-flrw-acceleration>
Substituting into #{equation-reference("geometry:eq:raychaudhuri")} gives
$ dot(theta) = - frac(1, 3) theta^(2) - 4 pi G ( rho + frac(3 p, c^(2)) ) + Lambda c^(2) , $ <geometry:eq:raychaudhuri_flrw_lambda>
and therefore
$ frac(timedotdot(a), a) = - frac(4 pi G, 3) ( rho + frac(3 p, c^(2)) ) + frac(Lambda c^(2), 3) . $ <geometry:eq:flrw_accel_lambda>
The same result is obtained from the Friedmann equations in Relativistic Recovery. Positive $Lambda$ opposes focusing, but produces net acceleration only when the total right-hand side is positive. A negative-pressure component contributes similarly only according to its actual stress tensor and matter dynamics.

A constant $Lambda$ can be represented by $T^(( Lambda ))_(mu nu) = - Lambda c^(4) g_(mu nu) slash ( 8 pi G )$. A general dark-energy fluid is not interchangeable with this tensor. The geometric calculation here does not identify either component with $Phi_("src")$ or derive its magnitude.

#metadata(none) <source-paragraph-1189>
== Static support and gravitational redshift
=== The lapse gradient is a proper acceleration
#metadata(none) <view-G-static>
For a static region with $N > 0$,
$ upright(d) s^(2) = - N ( bold(upright(x)) )^(2) c^(2) upright(d) t^(2) + gamma_(i j) ( bold(upright(x)) ) upright(d) x^(i) upright(d) x^(j) , $ <geometry:eq:staticmetric>
the fixed-position observers have
$ u = N^(- 1) partial_(t) . $ <geometry:eq:staticu>
Their spatial metric is time-independent and they are hypersurface normal, so
$ theta = 0 , quad quad sigma_(mu nu) = 0 , quad quad omega_(mu nu) = 0 . $ <geometry:eq:statickinematics>
#metadata(none) <source-paragraph-1206>
Nevertheless, direct evaluation of $u^(nu) nabla_(nu) u_(mu)$ gives
$ boxed(a_(mu) = c^(2) D_(mu) ln N .) $ <geometry:eq:staticacceleration>
This is already the observer's physical four-acceleration; it must not be multiplied by another $c^(2)$. The $c = 1$ lapse relation is common in the $3 + 1$ literature #cite(<Gourgoulhon2010>, supplement: [revised preprint, version 2, 2011]).

#metadata(none) <view-G-static-weak>
Let $epsilon = sup abs(Phi) slash c^2 ≪ 1$ and let $L$ be the variation scale. Assume that $N$ is uniformly bounded away from zero, the lapse remainder and its first spatial derivatives are uniformly $O(epsilon^2)$ and $O(epsilon^2 slash L)$, and $partial_i (Phi slash c^2)=O(epsilon slash L)$. Then
$ N = 1 + frac(Phi, c^(2)) + O ( epsilon^(2) ) , $ <geometry:eq:lapseweakfield>
so
$ a_(i) = partial_(i) Phi + O ( c^(2) epsilon^(2) slash L ) . $ <geometry:eq:weakfieldacceleration>
#metadata(none) <source-paragraph-1223>
For the isolated far-zone monopole specified in #link(<view-R-monopole>)[Relativistic Recovery], the positive radial gradient gives outward static support and inward leading free fall. The locally measured magnitude is
$ a_("proper") = sqrt(gamma^(i j) a_(i) a_(j)) . $ <geometry:eq:physicalacceleration>
#metadata(none) <source-paragraph-1228>
Static observers therefore illustrate why gravity cannot be identified with vorticity or expansion. They can have neither while living in curved spacetime.

#metadata(none) <view-G-static-diagnostic>
=== An explicit check of Raychaudhuri
Take the diagnostic metric
$ upright(d) s^(2) = - c^(2) N ( x )^(2) upright(d) t^(2) + upright(d) x^(2) + upright(d) y^(2) + upright(d) z^(2) . $ <orig-unlabelled-equation-118>
Its static congruence has
$ a^(x) = c^(2) frac(N', N) , quad quad nabla_(mu) a^(mu) = c^(2) frac(N'', N) , quad quad R_(mu nu) u^(mu) u^(nu) = c^(2) frac(N'', N) . $ <orig-unlabelled-equation-119>
The two terms cancel in #{equation-reference("geometry:eq:raychaudhuri")}, as required by $theta = sigma = omega = 0$. For a lapse linear in $x$, the curvature vanishes but the static observers can still accelerate; for a nonlinear lapse, the divergence and curvature terms need not vanish separately. This separates observer acceleration from spacetime curvature and checks the normalization without appealing to a source model.

#metadata(none) <view-G-static-clock>
=== Clock comparison
Static proper time satisfies
$ upright(d) tau = N upright(d) t . $ <geometry:eq:stationarytime>
#metadata(none) <source-paragraph-1249>
For a freely propagating null signal, the Killing energy associated with $partial_(t)$ is constant. Its locally measured frequency is proportional to $1 slash N$, so
$ frac(nu_(R), nu_(E)) = frac(N_(E), N_(R)) , $ <geometry:eq:redshift>
#metadata(none) <source-paragraph-1254>
for the same signal between the stated static emitter $E$ and receiver $R$. With #link(<scope-static-lapse-endpoints>)[the common weak endpoint expansion] and $N_R ≥ N_(∗) > 0$ uniformly, the quotient gives
$ frac(nu_(R) - nu_(E), nu_(E)) = frac(Phi_(E) - Phi_(R), c^(2)) + O ( epsilon^(2) ) . $ <geometry:eq:redshiftweakfield>
The lapse therefore enters both support acceleration and static clock comparison. That common geometric role is a valid interpretive connection. It does not show that a source flow has produced either effect.

#metadata(none) <source-paragraph-1261>
== Vorticity and frame dragging are distinct
The terms rotation, twist, and frame dragging should not be used as synonyms. Vorticity is a property of a chosen congruence. Frame-dragging measurements concern relations between specified observers, gyroscopes, and the geometry of a rotating gravitating system. The choice of reference frame and, often, asymptotic conditions matter.

#metadata(none) <view-G-zamo>
A concrete example is a circular stationary-axisymmetric metric in a region where the following slicing is valid:
$ upright(d) s^(2) = - N^(2) c^(2) upright(d) t^(2) + gamma_(phi phi) ( upright(d) phi - Omega_(Z) upright(d) t )^(2) + gamma_(A B) upright(d) x^(A) upright(d) x^(B) . $ <orig-unlabelled-equation-123>
Here $A , B$ label the two meridional coordinates, $N > 0$, and all coefficients are independent of $t$ and $phi$. Consider
$ u = N^(- 1) ( partial_(t) + Omega_(Z) partial_(phi) ) . $ <orig-unlabelled-equation-124>
The corresponding covector is
$ u_(♭) = - N c^(2) upright(d) t , quad quad u_(phi) = 0 , quad quad Omega_(Z) = - frac(g_(t phi), g_(phi phi)) . $ <orig-unlabelled-equation-125>
These are zero-angular-momentum observers (ZAMOs). Because
$u_(♭) ∧ upright(d) u_(♭) = 0$, their vorticity vanishes. They are the locally nonrotating, hypersurface-normal observers described in #cite(<Gourgoulhon2010>, form: "prose", supplement: [revised preprint, version 2, 2011]). Their coordinate angular velocity $Omega_(Z)$ can nonetheless be nonzero in a rotating gravitational field relative to an appropriate asymptotic reference.

#metadata(none) <view-G-rotation-counterexamples>
Two flat-spacetime examples separate rotation from curvature. In inertial cylindrical coordinates $(t,r,Phi,z)$, set $Phi=phi+Omega t$ with constant $Omega$. The angular term becomes $r^2 (upright(d) phi+Omega upright(d) t)^2$, so $g_(t phi)=r^2 Omega$ although curvature remains zero. Separately, physical rotation follows $partial_t+Omega partial_Phi$ in inertial coordinates. Its normalized timelike velocity is $u=gamma_("rot") (partial_t+Omega partial_Phi)$ with $gamma_("rot")=(1-r^2 Omega^2 slash c^2)^(-1 slash 2)$ on $r abs(Omega)<c$. In a regular chart with $r>0$ and $Omega≠0$, its dual has nonzero wedge as computed in #link(<claim-g38>)[the G38 note]. The rotational examples use different objects: a metric component in a rotating chart and a chosen timelike congruence in flat spacetime.

#metadata(none) <source-paragraph-1285>
== Curvature, tidal acceleration, and wave strain
=== The electric Weyl tensor
#metadata(none) <view-G-weyl>
Define the electric part of the Weyl tensor relative to $u$ by
$ E_(mu nu) = frac(1, c^(2)) C_(mu alpha nu beta) u^(alpha) u^(beta) . $ <geometry:eq:weylelectric>
It is spatial, symmetric, and trace-free by the algebraic Weyl identities, whether or not matter is present. Its orthonormal components have dimensions $L^(- 2)$. It describes the Weyl part of the tidal field seen by these observers, not every contribution to geodesic deviation.

#metadata(none) <view-G-deviation>
For neighboring freely falling worldlines with an infinitesimal connecting vector $xi$ commuting with their common geodesic tangent, geodesic deviation is
$ frac(D^(2) xi^(mu), D tau^(2)) = - R^(mu)_(alpha nu beta) u^(alpha) xi^(nu) u^(beta) . $ <geometry:eq:geodesicdeviation>
#metadata(none) <source-paragraph-1300>
The sign follows the stated curvature convention and index ordering. In a Ricci-flat region, $R = C$, so for spatial $xi$,
$ boxed(frac(D^(2) xi^(mu), D tau^(2)) = - c^(2) E^(mu)_(nu) xi^(nu) .) $ <orig-unlabelled-equation-128>
#metadata(none) <source-paragraph-1304>
The factor of $c^2$ converts curvature times separation into acceleration #cite(<Carroll1997>). In a weak static Ricci-flat field, assume that the dimensionless metric remainder and its first and second spatial derivatives are uniformly higher order on the same scale $L$, with bounds $O(epsilon^2 slash L^k)$ for derivative orders $k=0,1,2$. Then $E_(i j) ≈ partial_i partial_j Phi slash c^2$ at leading order. For infinitesimal spatial separation, this gives the Newtonian relative acceleration $-delta^(i k) partial_k partial_j Phi thin xi^j$.

#metadata(none) <view-G-einstein-tides>
Vacuum with $Lambda ≠ 0$ is not Ricci-flat. For an Einstein space $R_(mu nu) = Lambda g_(mu nu)$, the spatial tidal equation becomes
$ frac(D^(2) xi^(mu), D tau^(2)) = - c^(2) E^(mu)_(nu) xi^(nu) + frac(Lambda c^(2), 3) xi^(mu) . $ <orig-unlabelled-equation-129>
#metadata(none) <source-paragraph-1311>
De Sitter spacetime has zero Weyl tensor but nonzero isotropic relative acceleration. Matter supplies further Ricci contributions. These examples show why an expression involving only $E_(mu nu)$ needs a stated regime.

#metadata(none) <view-G-wave-kinematics>
=== Shear, strain, and a weak gravitational wave
Shear is a rate of anisotropic deformation, not the curvature tensor itself. The distinction becomes explicit in a weak vacuum gravitational wave written in transverse–traceless (TT) coordinates:
$ upright(d) s^(2) = - c^(2) upright(d) t^(2) + [ delta_(i j) + h^(upright("TT"))_(i j) ( t , bold(upright(x)) ) ] upright(d) x^(i) upright(d) x^(j) , quad quad partial^(i) h^(upright("TT"))_(i j) = 0 , quad delta^(i j) h^(upright("TT"))_(i j) = 0 . $ <geometry:eq:ttmetric>
Let $epsilon.alt_(h) ≪ 1$ bound the dimensionless wave amplitude, let $T$ be its temporal variation scale, and assume the corresponding derivative bounds. The estimates below refer to that fixed scale, with $| xi |$ the local spatial separation. To first order, the fixed-spatial-coordinate worldlines define a freely falling congruence $u = partial_(t)$. Its projected velocity gradient is
$B_(i j) = frac(1, 2) partial_(t) g_(i j)$. Hence
$ sigma_(i j) = frac(1, 2) dot(h)^(upright("TT"))_(i j) + O ( epsilon.alt_(h)^(2) slash T ) , quad quad theta = O ( epsilon.alt_(h)^(2) slash T ) . $ <orig-unlabelled-equation-131>
#metadata(none) <view-G-wave>
The curvature calculation gives
$ E_(i j) = - frac(1, 2 c^(2)) timedotdot(h)^(upright("TT"))_(i j) + O ( epsilon.alt_(h)^(2) slash ( c^(2) T^(2) ) ) , $ <orig-unlabelled-equation-132>
#metadata(none) <source-paragraph-1331>
so a small spatial separation obeys
$ frac(D^(2) xi^(i), D tau^(2)) = frac(1, 2) delta^(i k) timedotdot(h)^(upright("TT"))_(k j) xi^(j) + O ( epsilon.alt_(h)^(2) | xi | slash T^(2) ) , $ <orig-unlabelled-equation-133>
#metadata(none) <source-paragraph-1336>
at leading order about the central observer. The dimensionless metric perturbation represents strain, its first time derivative gives shear in this congruence, and its second derivative gives tidal acceleration per separation.

These relations explain the connection without identifying the quantities. Arbitrary shear need not indicate radiation, and static congruences can have zero shear despite nonzero tidal curvature. The weak-wave example assumes linear perturbations, the specified observer family, and separations small enough for the local geodesic-deviation description.

The weak-amplitude expansion and the infinitesimal-separation expansion used in local geodesic deviation have separate validity conditions.

#metadata(none) <view-G-local-sr>
== Local special relativity
At an event $p$, one can choose a local inertial frame with
$ g_(a b) ( p ) = eta_(a b) , quad quad partial_(c) g_(a b) ( p ) = 0 , $ <geometry:eq:localinertial>
$ u^(a) ( p ) = ( c , 0 , 0 , 0 ) . $ <geometry:eq:localobserver>
The local line element is consequently
$ upright(d) s^(2) = - c^(2) upright(d) t_("loc")^(2) + upright(d) x_("loc")^(2) + upright(d) y_("loc")^(2) + upright(d) z_("loc")^(2) $ <geometry:eq:localsr>
at the tangent-space level. Relative velocities obey #{equation-reference("geometry:eq:gammafactor")}. A local inertial frame does not remove curvature. Reducing laboratory size reduces finite-region corrections, not curvature itself. Nothing here selects a physical Æther rest frame.

#metadata(none) <view-G-source-milestone>
== A geometry-first source milestone
The observer construction suggests a limited first research target: specify source data and determine whether they support a well-defined local causal geometry or clock relation. This target does not require a simultaneous derivation of Einstein's field equation. It does require an explicit map from the independently specified source objects to the proposed geometric object, together with a statement of which features are assumed and which follow.

If a candidate constructs a metric, its dimension, regularity, nondegeneracy, and signature must be established on the claimed domain. A source metric that is assumed to be Lorentzian cannot then be counted as a derivation of Lorentzian signature. If only causal directions are recovered, the remaining interval scale and calibration of physical clocks must be addressed separately. If an observer field is selected, its role must be stated rather than inferred from the name Æther-flow.

Local and global claims also differ. The rest-space projector above is local; a global family of spatial hypersurfaces requires additional conditions. A source task aimed at experienced space must say whether it concerns a local measurement space, a foliation, or a signal-based reconstruction. Those alternatives cannot be merged by calling each a spatial slice.

The static-support, flat rotating-observer, and zero-vorticity frame-dragging examples provide diagnostic checks against overbroad interpretations. They test proposed identifications among observer quantities and curvature, not the existence of all possible source reconstructions. An AI system should be able to explain which identification a counterexample defeats and which wider questions it leaves open. The next source-level milestone is a construction or obstruction with that same precision, not another change of notation for $( g , u )$.

#metadata(none) <view-G-status>
== Interpretive scope and conclusion
The congruence description makes the flow vocabulary mathematically usable: expansion measures volume change, acceleration distinguishes support from free fall, vorticity tests hypersurface orthogonality, and shear measures anisotropic deformation rate. Curvature controls tidal relations and enters the evolution of these quantities. Their roles overlap in particular situations but are not interchangeable.

This is an account of observers and geometry within the adopted GR model. It adds no independent gravitational degree of freedom and no empirical prediction beyond the corresponding effective model. It also supplies no source-to-congruence map, source clock, or proof that physical spacetime is a slice of $cal(A)$. Those claims require source structure not given here. The geometric results remain useful precisely because their observer choice, normalization, and domain are explicit.
A source-level geometry task can now use these distinctions as explicit targets and diagnostic checks. Its result must identify the assumptions and reconstruction responsible, whether it is a partial construction or an obstruction. The present effective geometry supplies neither a source success nor a source impossibility theorem.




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

For full observational equivalence, compare models with the same matter action, constants, admissible solution class, initial and boundary data, and measurement rules. If the source interpretation introduces no additional coupling or restriction, corresponding observables are identical. That conclusion follows from the identity of the effective model, not from a derivation using $cal(A)$ and $Phi_("src")$.

A source rule that admitted only a subset of GR solutions would alter this statement. So would a new matter coupling, clock rule, or light-propagation law. These possibilities cannot be declared observationally absent solely because the displayed Einstein equation is unchanged. They must either be excluded as part of the benchmark definition, as here, or explicitly compared.

#metadata(none) <view-N-measurement>
== Clocks, light, and local relativity
The metric defines causal directions. For standard Maxwell light in vacuum geometric optics,
$ g_(mu nu) k^(mu) k^(nu) = 0 , $ <exact_closure_note:eq:null>
and the rays are affinely parametrized null geodesics. Ideal clocks along timelike paths satisfy
$ upright(d) tau^(2) = - frac(1, c^(2)) g_(mu nu) upright(d) x^(mu) upright(d) x^(nu) . $ <exact_closure_note:eq:propertime>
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
For the quadratic acceleration estimate take $Lambda=0$, $v^2 slash c^2=O(epsilon)$, and #link(<scope-weak-field-quadratic>)[the same uniform expansion and split geodesic bounds] on scale $L$. Then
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

The term #emph[exact closure] means that the effective gravitational law is fixed to the corresponding GR law, rather than approximately matched in one limit. It does not mean that the source ontology is complete, that all matter has been specified, or that the physical origin of the Einstein equation has been explained.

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
$ upright(d) tau^(2) = - frac(1, c^(2)) g_(mu nu) upright(d) x^(mu) upright(d) x^(nu) . $ <exact_closure_sequence_overview:eq:propertime>
These are ordinary GR relations #cite(<Carroll1997>). Observational identity further requires matching matter, constants, admissible solutions, initial and boundary data, and measurement procedures. An added source restriction on solutions would have to be included in the comparison; it cannot be hidden behind equality of the displayed field equations.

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
#block(above: 0.25em, below: 0.6em)[ *Abstract.* The Æther / Æther-flow proposal seeks a physical account of spatial and temporal organization through intrinsic ordered motion in a proposed four-dimensional substrate, while retaining general relativity as the recovery target. Its present mathematical assumptions are limited to a smooth four-dimensional arena and an unresolved source-flow placeholder. General relativity is adopted separately as the quantitative benchmark, with observer congruences supplying an effective interpretation of flow. This article relates that distinction to a dual research objective: test a source explanation of relativity and evaluate whether an artificial-intelligence research system can make independently checkable progress. It specifies assumption control, recovery targets, scoped negative outcomes, and a proposed evaluation protocol. Fixed-assumption audits are separated from constructions that add new premises. The work establishes the boundaries and evidence requirements of this research case study, not a source derivation, a universal impossibility theorem, or measured model performance. ] <abstract-8>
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

Experienced space and S-time retain their roles in that hypothesis. A local spatial slice expresses the intended account of three-dimensional measurement, while S-time links temporal experience to ordered change. The present assumptions do not define an embedding of that slice in $cal(A)$, a monotone clock functional, or an explanation of subjective experience. They also do not authorize treating an unspecified source parameter as physical time. Foundations separates these conceptual commitments from the mathematical structures that a reconstruction must supply.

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
$ upright(d) tau^(2) = - frac(1, c^(2)) g_(mu nu) upright(d) x^(mu) upright(d) x^(nu) . $ <exact_closure_flagship_article:eq:tau>
These formulas connect the metric to measurement #cite(<Carroll1997>). They require the ordinary matter laws used to model light and clocks; the phrase minimal coupling is not a proof that an arbitrary matter action has the same propagation properties.

#metadata(none) <view-S-equivalence>
The benchmark agrees exactly with the corresponding GR model only when matter, constants, allowed solutions, initial and boundary data, and measurement procedures match. A hidden source constraint selecting different solutions would change that content. Here no such constraint is specified. The statement of agreement is consequently conditional model identity, not an additional empirical success attributable to the ontology.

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
For the freely falling observers in #link(<view-G-wave>)[the weak vacuum transverse–traceless calculation], the strain is the metric perturbation, the first time derivative gives shear $sigma_(i j)=dot(h)^(upright("TT"))_(i j) slash 2$ at first order, and two time derivatives give tidal acceleration with leading component $delta^(i k) timedotdot(h)^(upright("TT"))_(k j) xi^j slash 2$. The result assumes the same weak-amplitude derivative bounds and independently infinitesimal separation. A static congruence can have zero shear in the presence of tides.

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

A #emph[scoped obstruction] establishes that no admissible member of the defined model or reconstruction class can meet the target under the stated conditions. Its quantifiers matter: excluding one construction is not excluding every possible construction. A conclusion about a version of the ontology does not automatically apply to later versions with different premises. A hypothetical model forcing all reconstructed metrics to be flat would exclude recovery of a target class containing curved solutions, but this restriction has not been proved for the present ontology.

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



#pagebreak(weak: true)
#heading(level: 1, numbering: none)[Claim scope and current evidence] <claim-scope-notes>
The chapters retain the published argument sequence. These notes identify the exact limits of evidence inherited from the companion manuscripts and the individual steps that remain open.
#heading(level: 2, numbering: none, outlined: false)[Foundation witness]
#block(above: 0.66em)[
*A04 · Retained argument with open exact scope* 
Use one real Euclidean four-space witness with identity chart and smooth transitions. Its nonemptiness witnesses the arena clause only.

Retain the exact Euclidean witness, including its nonemptiness, Hausdorff and second-countability. Independent atlas/dimension and admissible witness verification and the complete strict closure remain due.
] <claim-a04>
#heading(level: 2, numbering: none, outlined: false)[Perturbative consistency]
#block(above: 0.66em)[
*C01 · Interpretation or method* 
Retain separate kinetic-sign, initial-value, background-stability and singularity questions in the consistency scope.

Keep the affected consistency inquiry attached to its own action, gauge, background, equations and data.
] <claim-c01>
#block(above: 0.66em)[
*C02 · Retained argument with open exact scope* 
Admissibility includes the selected matter equations and vanishing metric residual. Removing matter and Λ leaves the vacuum metric residual.

Exhibit each actual background solution and verify the chosen domain and its initial and boundary data. The component carrier leaves those geometric and matter conditions explicit.
] <claim-c02>
#block(above: 0.66em)[
*C03 · Retained argument with open exact scope* 
The background residual is zero and the constant Λ multiplies the metric perturbation. The first coefficients give the displayed stress coupling.

Build the differential and functional derivative maps for the actual Einstein and matter tensors. Verify their first coefficients and include the linearized equations of the selected matter model.
] <claim-c03>
#block(above: 0.66em)[
*C04 · Retained argument with open exact scope* 
Metric compatibility and torsion freedom yield the two symmetrized covariant derivatives. The matter field changes by its Lie derivative.

Construct the Lie derivatives for the selected tensor and matter fields and prove covariance of the coupled linearized system on the admissible background.
] <claim-c04>
#block(above: 0.66em)[
*C05 · Retained argument with open exact scope* 
The inverse contraction is four. Subtracting half the trace times the metric changes the trace to its negative. A second reversal restores the tensor.

Bind the finite component contraction to the actual nondegenerate inverse background metric and its chart or tensor-bundle representation.
] <claim-c05>
#block(above: 0.66em)[
*C06 · Retained argument with open exact scope* 
Vary the connection, differentiate its variation in the Ricci tensor, commute the two background derivatives on the covariant indices and impose de Donder gauge. The displayed adopted convention leaves the Riemann contraction with coefficient +2.

Formalize the full covariant Ricci and Einstein variation on the selected Ricci-flat domain, including the derivative commutators, trace reversal, and the sign and order of the curvature indices.
] <claim-c06>
#block(above: 0.66em)[
*C07 · Retained argument with open exact scope* 
On Minkowski spacetime the curvature term vanishes. Commuting mixed partials cancels the second divergence term against the derivative of the trace, leaving the wave operator on ξ.

Identify the commuting jet components with derivatives of actual sufficiently regular gauge and metric fields on the declared flat domain and verify the adopted length-to-time coordinate relation.
] <claim-c07>
#block(above: 0.66em)[
*C08 · Retained argument with open exact scope* 
The trace of the Hessian is its Laplacian, and the subtraction removes that trace. The vector contribution has zero trace when the vector is solenoidal. The tensor contribution is transverse and trace-free.

Prove completeness and uniqueness of the decomposition on a chosen Fourier or boundary domain. Account separately for global zero modes and boundary degrees of freedom.
] <claim-c08>
#block(above: 0.66em)[
*C09 · Retained argument with open exact scope* 
A nonzero plane wave along z has a null wave covector. The explicit residual gauge amplitude kills the time row. The harmonic constraints then kill the longitudinal row and impose the transverse trace condition.

Extend the demonstrated Fourier-mode representative to the selected radiative field space with actual regularity, reconstruction, boundary conditions and a separate zero-mode argument.
] <claim-c09>
#block(above: 0.66em)[
*C10 · Retained argument with open exact scope* 
The nonzero z-propagating representative has free plus and cross amplitudes. Its time and longitudinal components vanish and its two transverse diagonal entries are negatives of each other.

For public formal acceptance, independently match the declared amplitude type and nonzero propagation assumptions to the selected scientific statement and complete the current export and review gates.
] <claim-c10>
#block(above: 0.66em)[
*C11 · Retained argument with open exact scope* 
A symmetric spatial tensor is determined by three diagonal and three off-diagonal entries. Two such coordinate lists account for metric and momentum. The lapse and shift supply one scalar and three spatial labels.

Derive the actual ADM Legendre and constraint equations with the chosen boundary conditions, and prove lapse and shift are nondynamical multipliers in that phase space.
] <claim-c11>
#block(above: 0.66em)[
*C12 · Retained argument with open exact scope* 
After regular independent first-class reduction, each constraint removes one phase dimension and its gauge quotient removes another. The finite component count gives four phase and two configuration dimensions.

Show independence and first-class closure of the four constraints and prove the actual local quotient is regular before applying the dimension count.
] <claim-c12>
#block(above: 0.66em)[
*C13 · Retained argument with open exact scope* 
For the finite counts, twice four is eight, twelve minus eight is four, and four divided by two is two.

The finite arithmetic has qualified candidate support. Its public acceptance and the physical hypotheses of C12 have separate exact checks.
] <claim-c13>
#block(above: 0.66em)[
*C14 · Retained argument with open exact scope* 
The change from length-valued x⁰ to time t contributes c to the measure. Multiplying the original coefficient and the velocity factor gives c²/(64πG) in the time-space integrand.

Derive the second Einstein–Hilbert variation, enforce the constraints and admissible boundary conditions, and establish the TT reduction and its normalization on the chosen field space.
] <claim-c14>
#block(above: 0.66em)[
*C15 · Retained argument with open exact scope* 
The kinetic variation gives momentum twice the time coefficient times velocity. The momentum–velocity contraction minus the Lagrangian adds the spatial gradient term in the Hamiltonian.

Bind the pointwise Legendre calculation to the specified TT variational space, contraction and integrable spatial domain of the actual Hamiltonian.
] <claim-c15>
#block(above: 0.66em)[
*C16 · Retained argument with open exact scope* 
The positive coefficient multiplies a sum of squares in each contribution. The result is a sign check on the reduced flat radiative energy density.

Apply integral nonnegativity on the selected measure space with integrable fields and the validated reduced action. This gives the integrated sign claim only on that sector.
] <claim-c16>
#block(above: 0.66em)[
*C17 · Retained argument with open exact scope* 
Integrate the reduced action by parts against a boundary-admissible variation. The plane-wave second derivatives give the residual -ω²+c²|k|². Nonzero amplitude cancels and nonzero wave number makes the squared frequency positive.

Formalize the Euler–Lagrange variation on its actual TT test space and connect the plane-wave derivative operations to the typed residual. Retain a separate zero-mode analysis.
] <claim-c17>
#block(above: 0.66em)[
*C18 · Retained argument with open exact scope* 
The flat scalar principal symbol factors into its two real characteristic roots. Local hyperbolicity of a full system additionally depends on its constraints and matter equations.

Choose the full gauge-fixed Einstein–matter formulation, prove principal structure and constraint propagation, and verify the regularity and data assumptions of its local well-posedness theorem.
] <claim-c18>
#block(above: 0.66em)[
*C19 · Interpretation or method* 
The adopted action varies the metric and the specified matter. It supplies no separate source-flow field or claim about the modes of a future source theory.

Any future source action needs its own field and mode analysis.
] <claim-c19>
#block(above: 0.66em)[
*C20 · Interpretation or method* 
Keep the declared allowed-reconstruction domain. One admissible violating case refutes its implication, while class-wide obstruction needs the universal reconstruction quantifier.

A physical claim still needs the actual specified source states, laws and reconstructor predicate.
] <claim-c20>
#heading(level: 2, numbering: none, outlined: false)[Effective dynamics]
#block(above: 0.66em)[
*D01 · Retained argument with open exact scope* 
Choose corrected tangent-fiber geometry, with independent smooth pairing, time orientation, open-domain connection regularity, torsion freedom and indefinite metric compatibility. Preserve state-dependent geometry and the selected equations, initial and boundary conditions, domain and measurement.

Use the corrected open-domain condition. Assemble a flat tangent-bundle CovariantDerivative witness with locality, linearity/Leibniz, torsion and metric-compatibility proofs in the same object, and discharge the selected model/data predicates. General indefinite Levi-Civita existence and regularity need their own supported construction. The changed Spacetime complete export was reaped at 4 GiB.
] <claim-d01>
#block(above: 0.66em)[
*D02 · Specification required* 
The parameterized Matter.Specification separates action, admissible domain, local Lorentz invariance, equations, characteristics, stability and interactions. assessedOn is their conjunction on one selected g, ψ and domain. Metric coupling is one input and yields no generic health or no-preferred-structure result.

For each proposed prediction supply the chosen matter action and equations, admissible solution domain and data, local Lorentz-invariant laws and coupling, characteristics, stability and interaction assessment. Establish only that selected conditional target. Leave the unchosen model as a parameter.
] <claim-d02>
#block(above: 0.66em)[
*D03 · Retained argument with open exact scope* 
The effective action multiplies the supplied integral of the curvature-density term by c³/(16πG) and adds the given matter action. At Λ=0 equality follows pointwise before applying the supplied integral.

Bind the chosen manifold and domain, the actual volume density and integral, integrability and the specified matter action. The benchmark remains adopted.
] <claim-d03>
#block(above: 0.66em)[
*D04 · Retained argument with open exact scope* 
Addition and subtraction of the integer M/L/T exponents check the normalization, volume-curvature product, physical stress normalization and field-equation coupling.

Select and independently accept the exact dimensional identities for public evidence. The exponent checks do not supply an analytic action or variational identity.
] <claim-d04>
#block(above: 0.66em)[
*D05 · Retained argument with open exact scope* 
For nonzero c and volume density, the pointwise physical stress definition inverts to the derivative coefficient −sqrt(−g)T/(2c).

Define the actual functional derivative and justify its on-shell integral representation for admissible variations, retaining the boundary qualification.
] <claim-d05>
#block(above: 0.66em)[
*D06 · Retained argument with open exact scope* 
The volume-density derivative gives the trace term and the cosmological contribution. Variation of Ricci leaves a connection divergence, removed by compact support. The candidate defines the resulting coefficient.

Prove the full inverse-metric and Levi-Civita variation identity for the specified geometric model and verify compact support removes its actual boundary divergence.
] <claim-d06>
#block(above: 0.66em)[
*D07 · Retained argument with open exact scope* 
After stationarity supplies a zero pointwise coefficient, a nonzero gravitational prefactor can be cancelled. Setting Λ=0 gives the stated specialization.

Establish the variational fundamental lemma for the actual smooth compactly supported symmetric metric variations, after the D06 bulk-variation identity.
] <claim-d07>
#block(above: 0.66em)[
*D08 · Specification required* 
The chosen boundary problem supplies admissible data and variation. The bulk term is recovered under exact cancellation between the original flux and the variation of the boundary action.

Select boundary geometry, action and admissible data and demonstrate their actual cancellation. Compact support covers the original bulk derivation.
] <claim-d08>
#block(above: 0.66em)[
*D09 · Retained argument with open exact scope* 
The tensor equation can move the single constant term across the equality. With κ=8πG/c⁴, its matter-side coefficient is −Λ/κ.

Independently accept the exact rearrangement and identify the abstract tensor input with the selected covariant metric and stress fields; count the term once.
] <claim-d09>
#block(above: 0.66em)[
*D10 · Retained argument with open exact scope* 
The stated mass-equivalent density and pressure make ρ+p/c² vanish, leaving p times the metric. The coefficient and physical dimensions match the constant-vacuum tensor.

Independently verify the selected model correspondence and public target for the constant Λ fluid form. A general dark-energy fluid retains its own specification duty.
] <claim-d10>
#block(above: 0.66em)[
*D11 · Retained argument with open exact scope* 
Linearity over constant real scalars and zero divergence of the metric give zero divergence of its constant multiple.

Instantiate the linear divergence with the actual selected covariant derivative and prove its metric-compatibility and constant-product correspondence.
] <claim-d11>
#block(above: 0.66em)[
*D12 · Specification required* 
The local Dynamics passage gives historical context for the general dark-energy model. The shared dark-energy specification is the authoritative source for perturbations, sound speed, anisotropic stress, exchanges and initial data.

Select a matter action or a specified perturbation closure, together with its initial data and conservation/exchange laws.
] <claim-d12>
#block(above: 0.66em)[
*D13 · Retained argument with open exact scope* 
Applying a linear divergence to the field equation with constant Λ and κ uses independently supplied Bianchi and compatibility hypotheses. κ ≠ 0 gives local conservation.

Prove or admit exact contracted Bianchi and compatibility for the actual geometric and stress domains. Global energy and local gravitational stress are separate claims.
] <claim-d13>
#block(above: 0.66em)[
*D14 · Retained argument with open exact scope* 
Linearity on a finite component sum gives ∑Q=0 from total conservation. Each component obeys separate conservation exactly when its individual exchange vanishes.

Bind the finite decomposition and exchange laws to the specified matter model and actual covariant operator. Any non-finite extension would require summability.
] <claim-d14>
#block(above: 0.66em)[
*D15 · Retained argument with open exact scope* 
Contracting twice with the normalized timelike velocity and dividing by c² cancels the pressure terms, with the dimension of ρc² verified.

Supply the actual fluid fields, symmetric Lorentzian metric and normalized velocity model, and independently accept the exact physical correspondence and proof target.
] <claim-d15>
#block(above: 0.66em)[
*D16 · Retained argument with open exact scope* 
Choose the sign trichotomy for nonzero vectors and a separately stated orientation. Transfer the positive frame component to negative pairing only for two timelike vectors and an aligned reference, or after an explicit time flip.

Prove the timelike aligned-frame iff negative-reference-pairing bridge for the integrated tangent fiber, including a metric-preserving time flip when the timelike reference is negative. The nonzero-null sign test is separate and no null-cone extension is claimed.
] <claim-d16>
#block(above: 0.66em)[
*D17 · Retained argument with open exact scope* 
Choose positive-lapse substitution under the exact scalar hypotheses. Transport q by the square of the positive derivative and use oriented endpoints. A separate bridge pairs the actual curve tangent with the adopted metric.

Retain the same-parameter tangent chain rule, exact closed interval derivative and continuity premises, orientation and image integrability. Current compile and kernel replay passed. The complete strict closure, independent current target/model and scientific review, and the general piecewise and inverse-clock obligations remain due.
] <claim-d17>
#block(above: 0.66em)[
*D18 · Retained argument with open exact scope* 
The covariant residual changes by α² and a parameter-acceleration term. A nondegenerate metric turns the matched vanishing Euler–Lagrange residual into the geodesic equation.

Carry out the first variation of the proper-time action with fixed endpoints, justify the residual pairing and chain rules for an admissible timelike curve.
] <claim-d18>
#block(above: 0.66em)[
*D19 · Retained argument with open exact scope* 
A nonzero transverse polarization forces k²=0 in the leading vacuum Maxwell symbol. Torsion-free Hessian symmetry and metric compatibility turn the differentiated null norm into affine transport.

Derive the leading WKB symbol and polarization premises from the chosen vacuum Maxwell model and control the geometric-optics regime on the actual spacetime.
] <claim-d19>
#block(above: 0.66em)[
*D20 · Retained argument with open exact scope* 
Normal coordinates kill connection coefficients at the center. Metric compatibility then gives zero first metric derivatives there. A Lorentz-orthonormal basis gives eta at the center. The formal normal-coordinate construction and its regularity hypotheses remain open.

Construct normal coordinates/orthonormal observer frame with the needed differentiability and prove the stated at-point properties, without claiming curvature vanishes.
] <claim-d20>
#block(above: 0.66em)[
*D21 · Retained argument with open exact scope* 
The linear term vanishes at the center. Along a coordinate segment of length at most ell, the second-order Taylor remainder is bounded by a constant times ell squared if the second derivative is uniformly controlled there. The chart-to-curvature bound and norm still need an exact model and proof.

Specify norm, chart domain and uniform curvature regularity bounds that make the local Taylor remainder estimate rigorous.
] <claim-d21>
#block(above: 0.66em)[
*D22 · Retained argument with open exact scope* 
Use the adopted isolated weak-field comparison with a fixed nearly static isotropic chart, negligible leading pressure and anisotropic stress, and decaying matter data. Locally |Λ|L²=o(ε) suffices for the leading comparison. For example ε^(3/2) is smaller than ε and larger than ε². With nonzero Λ the separate metric and acceleration scales are |Λ|L² and c²|Λ|L.

Select the actual regular connected chart and perturbation family, establish all matter, gauge, derivative and boundary premises, and control the separate local Λ terms. StaticHierarchy carries selected pointwise input slots. The separate Λ and uniform derivative estimates remain analytic duties.
] <claim-d22>
#block(above: 0.66em)[
*D23 · Retained argument with open exact scope* 
The temporal and spatial scalar potentials agree at leading order after the vanishing trace-subtracted spatial Hessian and removal of affine modes by isolated data. The leading 00 Einstein component is 2ΔΦ/c² and T₀₀ is ρc², giving ΔΦ=4πGρ. Candidate A retains the explicit equal-potential finite-jet calculation R₀₀=ΔΦ/c² and R=2ΔΦ/c². Candidate B retains the conditional coefficient and spatial Hessian algebra.

Compute the actual linearized curvature and leading matter stress in the chosen chart with D22. Establish the equal-potential reduction and omitted-order control on the actual family. Bind the conditional selected algebra to the exact public target.
] <claim-d23>
#block(above: 0.66em)[
*D24 · Retained argument with open exact scope* 
Trace of H=tr(H)I in three spatial dimensions gives tr(H)=0 and hence H=0. In the connected regular domain, the isolated decaying condition removes the affine potential difference. The length coordinate x⁰=ct supplies the c² factor. At Λ=0 a uniform first-order family with bounded second parameter derivatives and their first spatial derivatives scaled by L gives the stated quadratic diagonal estimate.

Derive the spatial field equation and the two leading components from the actual metric, matter and gauge. Establish the connected domain and boundary elimination of affine modes. Prove the zero-Λ uniform parameter and differentiated spatial metric remainder on the actual family. Retain the separate metric contribution |Λ|L² in the nonzero-Λ leading comparison.
] <claim-d24>
#block(above: 0.66em)[
*D25 · Retained argument with open exact scope* 
The equality of leading spatial coefficients identifies γ=1 where the normalized comparison coefficient Φ/c² is nonzero, or as a coefficient in the declared perturbation family. It belongs to the adopted weak isolated-source GR benchmark.

Bind the exact nontrivial potential coefficient to the adopted PPN convention and to the actual D24 weak isolated chart. Review the resulting exact theorem and run the installed public proof acceptance when its target is claimed.
] <claim-d25>
#block(above: 0.66em)[
*D26 · Retained argument with open exact scope* 
With dx⁰/dt=c the leading time-time connection term contributes −∂ᵢΦ. If rᵢ collects the other coordinate-time terms, then aᵢ+∂ᵢΦ=−(c²Γⁱ₀₀−∂ᵢΦ)+rᵢ. The triangle inequality adds the two supplied uniform budgets at scale c²ε²/L in the Λ=0 regime, with v²/c²=O(ε). The separate local nonzero-Λ acceleration scale is c²|Λ|L. A’s exact alternative proves the split budget inequality. B’s selected remainder theorem transfers a supplied aggregate budget after exact identification of the leading connection.

Compute the actual connection and the nonaffine coordinate-time geodesic reduction. Establish spatial derivative, quasi-static time and motion estimates for both split errors in the actual Λ=0 family. Bind the exact leading connection and combined remainder to B’s conditional algebra and independent public target. Treat nonzero Λ on its separate local scale.
] <claim-d26>
#block(above: 0.66em)[
*D27 · Specification required* 
Keep a source action schematic. Field type, density or top form, integration domain, variations and boundary data remain individual inputs.

Specify typed source fields, top-degree form or density, integration domain/orientation, integrability, allowed variations and boundary data under separate source authority.
] <claim-d27>
#block(above: 0.66em)[
*D28 · Interpretation or method* 
Specify the independent laws, elimination, limit, boundary assumptions, matter and constants needed for a dynamics claim. Benchmark adoption stays an explicit premise.

Keep all strengthened premises in the eventual derivation and separate exact, approximate and special-sector comparisons.
] <claim-d28>
#block(above: 0.66em)[
*D29 · Retained conditional mathematical evidence* 
At common data and probe, public state-equivalence transport evaluates by the inverse map, preserving admissibility and observations. The separate two-map range argument uses a witness in each direction and does not require inverse maps. ParameterBundle and Model have statement-only checks.

Actual physical correspondence still requires matching matter, constants, allowed states and any additional restrictions, initial and boundary data and probe meanings.
] <claim-d29>
#block(above: 0.66em)[
*D30 · Interpretation or method* 
Preserve the separate choices of a measuring observer, matter velocity and any independently varied field.

Preserve the measurement, matter and dynamical variable distinctions in the adopting records.
] <claim-d30>
#heading(level: 2, numbering: none, outlined: false)[Source foundations]
#block(above: 0.66em)[
*F01 · Retained argument with open exact scope* 
Keep one unselected-topology smooth arena with real four-dimensional charts. Hausdorff and second-countable assumptions belong to the declared manifold convention of the witness.

Retain the smooth four-dimensional source predicate independently of the topology of the Euclidean witness. Review the exact atlas and dimension and verify its current complete formal closure.
] <claim-f01>
#block(above: 0.66em)[
*F02 · Specification required* 
Preserve Phi\_src as an untyped placeholder in the native exposition. No parameter domain, composition, generator or physical clock follows.

A source-development owner must define the mathematical object, domains, composition and law before any source-evolution statement. Keep the current placeholder untyped.
] <claim-f02>
#block(above: 0.66em)[
*F03 · Interpretation or method* 
Retain the intended underlying reality, intrinsic ordered motion and internal observers as the physical hypothesis.

A future model has to specify observer and measurement constructions and their evidential relation to the proposed substrate.
] <claim-f03>
#block(above: 0.66em)[
*F04 · Specification required* 
The source arena and effective spacetime have separate types and roles. Any reconstruction specifies its source data, codomain, regularity and operational correspondence.

State the independent source class and reconstruction type, smoothness or approximation regime, effective target and measurement rule. Equal dimension alone gives none of these.
] <claim-f04>
#block(above: 0.66em)[
*F05 · Specification required* 
Keep local rest directions, hypersurface integrability and signal-based reconstruction distinct. Choose a target before proving its construction.

Choose the spatial target. Prove the actual embedding, integrability or signal-reconstruction claim under its local and any stated global conditions.
] <claim-f05>
#block(above: 0.66em)[
*F06 · Specification required* 
Distinguish source order, measured duration, thermodynamic irreversibility and temporal experience. A calibrated source clock requires a separate rule and comparison.

Supply a source-order domain and a calibrated clock functional with declared monotonicity, observer comparison and operational correspondence. Proper time of an adopted metric does not supply those conditions.
] <claim-f06>
#block(above: 0.66em)[
*F07 · Interpretation or method* 
A fixed audit uses the frozen premises. Record each additional premise, rationale and new baseline in an authorized open construction.

Retain the current fixed source boundary and version a separate construction if new physical assumptions are proposed.
] <claim-f07>
#block(above: 0.66em)[
*F08 · Interpretation or method* 
Record nonemptiness at the scope of each claim. The abstract examples do not instantiate a physical admissible class.

A future substantive source claim must supply a nonempty model of its full premises.
] <claim-f08>
#block(above: 0.66em)[
*F09 · Interpretation or method* 
Preserve the four original outcome types and their actual quantified scopes.

Report the actual target, model class and precision before applying any outcome label.
] <claim-f09>
#block(above: 0.66em)[
*F10 · Retained conditional mathematical evidence* 
The eight scoped abstract proofs preserve the different quantifiers for a counterexample, a compatible witness and a class-wide obstruction. Four associated definitions have separate statement-only evidence.

Physical source admissibility, reconstruction and independent application of the abstract predicates remain separate.
] <claim-f10>
#block(above: 0.66em)[
*F11 · Interpretation or method* 
Track causal, clock, metric, dynamics and matter recovery separately, with independent premises for the target.

State the achieved subtarget, assumptions and solution class explicitly before giving recovery credit.
] <claim-f11>
#block(above: 0.66em)[
*F12 · Interpretation or method* 
Keep the case-study protocol and the reported absence of completed evaluation evidence in the original source.

Keep evidence of scientific and evaluation results tied to future actual runs and independent checks.
] <claim-f12>
#heading(level: 2, numbering: none, outlined: false)[Observer geometry]
#block(above: 0.66em)[
*G01 · Retained argument with open exact scope* 
A nonvanishing smooth timelike field selects local integral curves with consistent orientation. Local flow existence and nonintersection require an integral-curve theorem and chart model.

Encode the regular nonvanishing timelike field and local integral-curve relation; global completeness or global foliation is not assumed.
] <claim-g01>
#block(above: 0.66em)[
*G02 · Retained argument with open exact scope* 
The ordered commutator acts on the vector slot and the Ricci trace contracts the output with the first derivative slot. A formal ordered operation is proposed. A connection-library correspondence and Ricci contraction proof remain separate.

Realize the ordered abstraction on vector fields with the Levi-Civita connection and bracket, prove its tensoriality, then bind commutator and Ricci contraction conventions.
] <claim-g02>
#block(above: 0.66em)[
*G03 · Retained argument with open exact scope* 
Normalize the actual tangent by the positive lapse. The inverse parameter theorem needs a derivative witness. A length coordinate gives velocity units, while dt/dtau is dimensionless.

Port the conditional normalization using the actual tangent and lapse. Independently check the derivative and positive future transfer, prove local inverse-clock existence and regularity where claimed, and match time/length components and units.
] <claim-g03>
#block(above: 0.66em)[
*G04 · Interpretation or method* 
The measuring congruence is a selection inside the benchmark. The kinematic argument is independent of the dynamical field equations.

Preserve the explicit observer choice for every downstream evaluation.
] <claim-g04>
#block(above: 0.66em)[
*G04M · Retained argument with open exact scope* 
Inverse coordinate changes conjugate mixed tensors. Cyclicity of the trace then preserves each displayed scalar contraction. The frame-to-overlap-chart naturality of the projected velocity derivatives remains an individual obligation.

Derive naturality for the actual projector and projected covariant gradient over overlapping charts, then connect the coordinate expansion and all named scalar contractions to the finite frame identities.
] <claim-g04m>
#block(above: 0.66em)[
*G05 · Retained typed statement* 
For real bilinear g the ordered map takes v to v plus g(u,v)u/c². Its definition has no positivity or normalization hypothesis.

Reuse the unchanged typed definition. The Lorentzian metric-dual and tensor correspondence remains the distinct duty OB-G05T.
] <claim-g05>
#block(above: 0.66em)[
*G05T · Retained argument with open exact scope* 
The selected tensor argument lowers the ordered output in the first slot and uses inverse metric duality to raise it back. The symmetry of the Lorentzian form connects the ordered pairing, while the chosen finite basis fixes the index conventions.

Complete exact public acceptance of the metric-dual contraction, inverse-index components and mixed composition. The earlier qualified timeout supplies no accepted tensor bridge.
] <claim-g05t>
#block(above: 0.66em)[
*G06 · Retained exact scoped check* 
Evaluating the map under g(u,−) gives g(u,v) + (g(u,v)/c²)g(u,u). Positive c and g(u,u)=−c² make this sum zero for every v.

The accepted ordered identity is algebraic. The Lorentzian correspondence, rank, signature and global slicing have separate scopes.
] <claim-g06>
#block(above: 0.66em)[
*G07 · Retained exact scoped check* 
By ordered orthogonality the correction term on applying the same map again vanishes. This gives idempotence for every v at positive c and g(u,u)=−c².

The accepted identity concerns this generic ordered map. Tensor composition depends on the independently scoped Lorentzian correspondence.
] <claim-g07>
#block(above: 0.66em)[
*G08 · Retained argument with open exact scope* 
Use the linear presentation of the same projector and rank-one trace equal to the covector evaluated on u. Its normalized value is -c², so trace is 4-1.

Link the one linear map to protected restProjector, prove the trace of its rank-one correction and identity in dimension four, and compare basis contraction separately where used as mixed tensor trace. Strict complete proof evidence is pending.
] <claim-g08>
#block(above: 0.66em)[
*G09 · Retained argument with open exact scope* 
Orthogonality and fixation identify image with the ordered functional kernel. Its value on u is nonzero, so surjectivity and four-dimensional rank-nullity give rank three.

Prove the exact image/kernel equality and real covector surjectivity, bind dimension four to the tangent fiber and supply the corresponding nonvacuity. Preserve actual resource-limited exports.
] <claim-g09>
#block(above: 0.66em)[
*G10 · Retained argument with open exact scope* 
Use the pointwise Lorentz frame and Cauchy-Schwarz. For nonzero orthogonal X and timelike u, (u⁰)²(X⁰)² is bounded by ||u\_sp||²||X\_sp||² and hence strictly below (u⁰)²||X\_sp||².

Bind the pointwise Lorentz frame and positive quadratic restriction to the intended tangent fiber without adding a global frame. Resolve the strict 8 MiB line refusal for the selected Signature target or retain that actual refusal and the exact open proof.
] <claim-g10>
#block(above: 0.66em)[
*G11 · Retained conditional mathematical evidence* 
The four checked statements give the algebraic split and fixation when $g(u,X)=0$. Under $c>0$ and $g(u,u)=-c^2$, the image of the ordered projector $P$ equals the kernel of $g(u,-)$, and the split is unique. #link(<scope-ordered-projector>)[The statement scopes] give the individual premises.

The metric tensor correspondence, signature, dimension, global slicing and source construction remain separate duties.
] <claim-g11>
#block(above: 0.66em)[
*G12 · Retained argument with open exact scope* 
Use normalized future u and w in the same oriented fiber, Gamma=-g(u,w)/c²\>0 and v=Gamma⁻¹w-u. Pairing with u gives the split and orthogonality.

Connect the two normalized velocities to a common aligned geometric future cone, prove the exact positivity and split under the selected Signature and check current integrated targets.
] <claim-g12>
#block(above: 0.66em)[
*G13 · Retained argument with open exact scope* 
Use symmetry, both normalizations and positivity on the rest kernel to give g(v,v)=c²(1-Gamma⁻²) in \[0,c²) and the positive square-root branch.

Derive nonnegative rest norm including zero, the strict subluminal bound and positive Gamma root under exact shared assumptions. Keep tensor identification and distinct-event comparison under their own scopes.
] <claim-g13>
#block(above: 0.66em)[
*G14 · Retained argument with open exact scope* 
Precomposing the derivative slot and each covariant free slot with the mixed projector gives the displayed component rule. Inserting u in a projected slot supplies zero, then multilinearity kills the result. Tensor bundle and chart correspondence remain open.

Connect the pointwise slot substitutions to actual covariant differentiation on the manifold. Prove the free-slot rules for the stated variance and normalization using the exact connection.
] <claim-g14>
#block(above: 0.66em)[
*G15 · Retained argument with open exact scope* 
Define acceleration by contracting the derivative direction with u. Define expansion by the spacetime trace. The double projection supplies B, then symmetrize and subtract one third of the trace or take the antisymmetric part. The exact trace equality for B in the chosen inverse metric remains to be checked.

Connect the definitions to the normalized velocity derivative and prove the projected trace equals the full expansion in the stated four-dimensional setting.
] <claim-g15>
#block(above: 0.66em)[
*G16 · Retained argument with open exact scope* 
Differentiating g(u,u) with a compatible connection yields twice the right-slot contraction. Double projection and h annihilate u. Trace-free shear also uses the trace of B and the trace three of h. The complete geometric trace bridge remains open.

Derive the named differentiated normalization from metric compatibility, and prove shear trace cancellation independently of the tested-slot orthogonality.
] <claim-g16>
#block(above: 0.66em)[
*G17 · Retained argument with open exact scope* 
Insert P(x)=x+g(u,x)u/c² and P(y)=y+g(u,y)u/c² into D. The constant-norm right-slot identity cancels terms ending in u. Undo the surviving left-slot term to obtain the negative acceleration term.

Bind the pointwise bilinear decomposition to the metric-compatible Levi-Civita derivative and preserve the source choice of full expansion.
] <claim-g17>
#block(above: 0.66em)[
*G18 · Interpretation or method* 
Expansion measures fractional volume change, shear anisotropic deformation, vorticity local twist, and acceleration deviation from geodesic motion.

Later geometric definitions retain the projection, symmetrization and locality assumptions.
] <claim-g18>
#block(above: 0.66em)[
*G19 · Retained argument with open exact scope* 
Differentiate u^ν nabla\_ν u^μ by the product rule. Contract the commutator acting on u to obtain positive Ricci(u,u) on the divergence side. The precise connection product and trace-commutation library binding remains open.

Prove product rule and contracted Ricci commutation with this index/sign convention.
] <claim-g19>
#block(above: 0.66em)[
*G20 · Retained argument with open exact scope* 
In an orthonormal spatial frame, transposition preserves the shear and reverses vorticity. Trace cyclicity kills their cross contraction. The expansion trace contributes theta squared over three. Full spacetime acceleration cross terms use the projected-slot orthogonality conditions.

Derive the full ordered spacetime contraction, including each acceleration and trace cross-term cancellation in the adopted rest-space convention.
] <claim-g20>
#block(above: 0.66em)[
*G21 · Retained argument with open exact scope* 
Combine the stated divergence and derivative contraction equalities, then solve for the derivative of expansion. The curvature sign changes when moved to that side. This scalar assembly depends on the two exact geometric derivations.

Derive the input Ricci commutation and full contraction for the actual fields. Apply the scalar rearrangement with the original curvature sign and full divergence.
] <claim-g21>
#block(above: 0.66em)[
*G22 · Retained argument with open exact scope* 
The projected derivative differs by the observer-direction term. Differentiating the zero contraction u·a identifies that term as minus the acceleration square. Substitution yields full divergence as projected divergence plus a squared over c squared.

Derive both projected-divergence premises from the metric-compatible connection and differentiated a·u=0. Use exactly one full/projected form.
] <claim-g22>
#block(above: 0.66em)[
*G23 · Retained argument with open exact scope* 
For zero acceleration and vorticity, the reduced identity has the two subtracted terms shear norm squared and Ricci(u,u). Spatial positivity and the assumed Ricci inequality give the bound. The geometric proof that the exact shear contraction is nonnegative is still needed.

Obtain the reduced geodesic-irrotational equation and nonnegative spatial shear norm from the source premises. The finite algebraic inequality leaves those geometric facts separate.
] <claim-g23>
#block(above: 0.66em)[
*G24 · Retained argument with open exact scope* 
Apply the local differential-form criterion to the nowhere-zero dual one-form and identify its spatial exterior derivative with twice vorticity in the declared normalization. A Frobenius theorem bound to these smoothness and locality hypotheses remains needed.

Prove equivalence to the differential-form Frobenius condition and apply a precise local Frobenius theorem; do not silently assume global leaves.
] <claim-g24>
#block(above: 0.66em)[
*G25 · Retained argument with open exact scope* 
At first order, the local transported spatial volume changes by the trace of the deformation map. A proof needs the Jacobi determinant derivative for the transported bundle and correspondence between its trace and expansion.

Define the transported rest-space volume/determinant and prove its logarithmic derivative equals trace of B; no external embedding.
] <claim-g25>
#block(above: 0.66em)[
*G26 · Retained argument with open exact scope* 
The spatial volume density is a cubed times a time-independent coordinate factor. Its logarithmic derivative gives 3H. The comoving metric connection and double projection establish vanishing acceleration, shear and vorticity.

Derive the invariant comoving volume and geodesic/shear/vorticity premises from the selected FLRW metric. The factor K is fixed during the differentiation.
] <claim-g26>
#block(above: 0.66em)[
*G27 · Retained argument with open exact scope* 
In four dimensions the trace of Einstein’s equation gives $-R+4 Lambda=(8 pi G slash c^4) T$. Trace reversal gives $R(u,u)=(8 pi G slash c^4)[T(u,u)-T g(u,u) slash 2]+Lambda g(u,u)$. In the comoving perfect fluid, $g(u,u)=-c^2$, $T=-rho c^2+3p$, and $T(u,u)=rho c^4$. Substituting gives $4 pi G (rho+3p slash c^2)-Lambda c^2$. Both terms have dimensions of inverse time squared.

Compute the perfect-fluid contractions and Ricci trace reversal with the normalized comoving four-velocity. Verify pressure units and the sign of Λc².
] <claim-g27>
#block(above: 0.66em)[
*G28 · Retained argument with open exact scope* 
Substitute theta=3H and the perfect-fluid Ricci contraction in the evolution equation. Differentiating H=adot/a gives addot/a minus H squared. The quadratic expansion terms cancel and the sign of the remaining total controls acceleration.

Identify aDot with the actual derivative, verify the reciprocal derivative, and combine the resulting rate identity with the adopted Ricci contraction and Raychaudhuri relation.
] <claim-g28>
#block(above: 0.66em)[
*G29 · Retained argument with open exact scope* 
Normalizing the coordinate time tangent gives u=N inverse times partial\_t. Time independence and hypersurface normality give zero projected rates. Connection and projected derivative computations in the exact metric still need formal support.

Compute normalized static observer and projected derivative; prove zero rates without inferring zero curvature.
] <claim-g29>
#block(above: 0.66em)[
*G30 · Retained argument with open exact scope* 
The static Christoffel term with the two time indices yields c squared times the spatial log lapse gradient. Its time component vanishes by staticity. The chart connection calculation and projection still need formal correspondence.

Compute the Levi-Civita connection and observer covariant acceleration, including time component and projected log gradient.
] <claim-g30>
#block(above: 0.66em)[
*G31 · Retained argument with open exact scope* 
Uniform spatial derivative bounds on the lapse remainder justify differentiating the weak expansion. Expand 1/N with N bounded away from zero, then the monopole derivative has the outward sign. A norm and uniform remainder proof remain to be supplied.

Prove the differentiated logarithmic lapse remainder uniformly under the explicit G31 spatial derivative and positive lapse bounds. The positivity theorem applies only to the identified exterior monopole coefficient.
] <claim-g31>
#block(above: 0.66em)[
*G32 · Retained argument with open exact scope* 
In a static orthonormal frame the acceleration is spatial. The positive square root of its inverse-spatial-metric contraction gives the magnitude. A formal rest-space norm and coordinate correspondence remain open.

Define positive spatial norm and prove index-raising/magnitude correspondence; preserve proper versus coordinate acceleration.
] <claim-g32>
#block(above: 0.66em)[
*G33 · Retained argument with open exact scope* 
For the one-dimensional lapse and flat spatial metric, a^x=c²N'/N. The divergence is N inverse times the derivative of N a^x, and the curvature components give the same c²N”/N. The exact connection/Ricci calculation and linear-lapse flatness proof remain open.

Calculate Christoffel/curvature/divergence components and show equality/cancellation; separately prove linear lapse flatness despite possible acceleration.
] <claim-g33>
#block(above: 0.66em)[
*G34 · Retained argument with open exact scope* 
Fixed spatial coordinates reduce ds² to -N²c² dt². Future time orientation and N\>0 select dτ=N dt. The line-element-to-proper-time correspondence is a separate formal duty.

Evaluate the proper-time metric expression on fixed-position worldlines and choose positive square root.
] <claim-g34>
#block(above: 0.66em)[
*G35 · Retained argument with open exact scope* 
The same null ray carries a Killing contraction preserved by the geodesic equation and Killing antisymmetry. Static frequencies are that contraction divided by their lapses. Taking the ratio cancels the shared nonzero constant.

Derive the relation between measured frequency and Killing energy for the same null ray and static emitter/receiver, plus the source lapse proper-time relation.
] <claim-g35>
#block(above: 0.66em)[
*G36 · Retained argument with open exact scope* 
Writing N=1+Phi/c² plus the remainder turns the frequency shift into a difference of dimensionless potentials plus an exact rational remainder. Positive reception lapse bounded away from zero and uniform endpoint estimates give second order.

Prove the uniform second-order estimate for the exact rational endpoint remainder with a receiver lapse bounded away from zero.
] <claim-g36>
#block(above: 0.66em)[
*G37 · Retained argument with open exact scope* 
Lowering the stated circular-slicing four-velocity with the metric cancels its angular covector component and leaves -N c² dt. This one-form wedges to zero with its derivative, then the local criterion gives zero vorticity.

Show metric and observer nondegeneracy, hypersurface normality and vorticity vanishing for the stated chart. Specify the coordinate and asymptotic comparison used to interpret frame dragging.
] <claim-g37>
#block(above: 0.66em)[
*G38 · Retained argument with open exact scope* 
In the rotating chart $Phi=phi+Omega t$ produces $g_(t phi)=r^2 Omega$ by pullback of the flat cylindrical metric. For the separate physically rotating congruence use inertial coordinates and $alpha=-c^2 upright(d) t+Omega r^2 upright(d) Phi$. In the $upright(d) t ∧ upright(d) r ∧ upright(d) Phi$ orientation, $alpha ∧ upright(d) alpha=-2 c^2 r Omega upright(d) t ∧ upright(d) r ∧ upright(d) Phi$. Its normalized dual is $u_(♭)=gamma_("rot") alpha$. The term with $upright(d) gamma_("rot")$ has two copies of $alpha$, so $u_(♭) ∧ upright(d) u_(♭)=gamma_("rot")^2 alpha ∧ upright(d) alpha$. This is nonzero for $r>0$ and $Omega≠0$ in the regular timelike domain $r abs(Omega)<c$.

Verify the rotating coordinate pullback of Minkowski and distinguish it from the actual physically rotating family. Establish any claimed vorticity and physical comparison independently.
] <claim-g38>
#block(above: 0.66em)[
*G39 · Retained argument with open exact scope* 
The electric contraction has two u arguments. Last-pair antisymmetry yields the spatial contraction, pair exchange yields symmetry, and the Weyl trace identity with a metric-dual frame gives trace zero. Its units are curvature units.

Realize the tensor Weyl symmetries and metric-dual trace identities for the actual curvature model, and retain normalization by c².
] <claim-g39>
#block(above: 0.66em)[
*G40 · Retained argument with open exact scope* 
For commuting geodesic and connecting directions the torsion-free identity swaps the two first derivatives. The geodesic condition kills the second curvature term. In the declared order the remaining term has the displayed minus sign after swapping the last two component indices.

Construct the actual commuting geodesic family and its torsion-free derivatives. Check the component sign and ordering by R(u,ξ)u=−R(ξ,u)u.
] <claim-g40>
#block(above: 0.66em)[
*G41 · Retained argument with open exact scope* 
In four-dimensional Ricci-flat geometry the Ricci and scalar parts of Riemann vanish. Replacing Riemann with Weyl and using the electric definition supplies the factor c squared. The tensor decomposition and spatial raising still need a bound proof.

Bind R=C in the Ricci-flat region and the exact geodesic-deviation expression with infinitesimal spatial separation. Scaling the Weyl tensor alone supplies a sublemma.
] <claim-g41>
#block(above: 0.66em)[
*G42 · Retained argument with open exact scope* 
The weak static curvature expansion gives the potential Hessian divided by c squared at leading order. Two spatial derivatives of the metric remainder need uniform control. The source argument is retained in its vacuum and weak-field regime.

Compute leading curvature/Hessian from the weak metric and bound the differentiated remainder; no exact equality beyond the selected order.
] <claim-g42>
#block(above: 0.66em)[
*G43 · Retained argument with open exact scope* 
Insert Ricci=Lambda g into the four-dimensional Riemann-Weyl decomposition. The resulting constant-curvature term contributes Lambda c² xi/3 for spatial xi. A formal decomposition and a de Sitter realization remain open.

Prove the Ricci/Weyl decomposition coefficient and give a defined de Sitter constant-curvature example; matter Ricci terms remain separate.
] <claim-g43>
#block(above: 0.66em)[
*G44 · Retained argument with open exact scope* 
For the specified TT observers, the first-order spatial velocity gradient is one half the time derivative of the spatial metric. The TT trace is zero at this order. Uniform derivative estimates control the quadratic errors.

Compute projected B\_ij=partial\_t g\_ij/2 and its trace-free split with uniform perturbative/derivative bounds; preserve specified congruence.
] <claim-g44>
#block(above: 0.66em)[
*G45 · Retained argument with open exact scope* 
The leading curvature component is minus one half the second time derivative of the TT perturbation. Vacuum and the observer normalization give the stated electric curvature term and the c squared scale. A differentiable weak-family model and uniform bound remain open.

Compute Riemann and Weyl at first order under TT conditions, retain sign and differentiated error bound.
] <claim-g45>
#block(above: 0.66em)[
*G46 · Retained argument with open exact scope* 
Insert the first-order electric curvature in the Ricci-flat deviation equation. The c squared cancels and contraction with local separation scales the remainder by its norm. The small-separation and weak-amplitude bounds require the exact shared model.

Combine G41/G45 with separation norm estimates; do not treat arbitrary shear as radiation or infer no tides from zero shear.
] <claim-g46>
#block(above: 0.66em)[
*G47 · Retained argument with open exact scope* 
Normalize the time axis to u/c and complete a Lorentz-orthonormal frame in its positive rest space. Align it with the inertial frame at the center. This preserves possible curvature and leaves finite-region control separate.

Construct a Lorentz-orthonormal frame adapted to u and relate to the normal-coordinate frame; preserve remaining curvature and finite-region limits.
] <claim-g47>
#heading(level: 2, numbering: none, outlined: false)[Manuscript and bibliography]
#block(above: 0.66em)[
*M01 · Interpretation or method* 
The native APA bibliography retains all sixteen original identities. Its edition notes give the 2011 revised preprint version 2 for Gourgoulhon’s 2010 entry, Deser’s 2004 arXiv reprint of the 1970 article, and the updated version 3 of the 2011 analogue review.

The original embedded bibliography and historical build instructions stay exact historical data.
] <claim-m01>
#block(above: 0.66em)[
*M02 · Interpretation or method* 
Distinguish the source-flow placeholder, Newtonian potential, projected derivative, TT and differential symbols.

The original PDF title, subject, and intentionally blank author accompany the visible revised-edition credit.
] <claim-m02>
#block(above: 0.66em)[
*M03 · Interpretation or method* 
Preserve the comprehensive title, reader navigation and ordered identity of all eight chapters.

The family record identifies the reviewed edition and its delivery.
] <claim-m03>
#heading(level: 2, numbering: none, outlined: false)[Overview]
#block(above: 0.66em)[
*O01 · Interpretation or method* 
The family map preserves the distinct reading roles of the eight expositions and the canonical comprehensive compilation. Each role points to its own assumptions and evidence.

The family review and cutover retain their separate acceptance. This provenance claim has no named theorem duty.
] <claim-o01>
#heading(level: 2, numbering: none, outlined: false)[Relativistic measurements]
#block(above: 0.66em)[
*R01 · Specification required* 
The selected weak static exterior claim is the isolated far-zone monopole, with $r$ large against source size, a decaying potential and higher multipoles distinguished. At leading order $Phi=-G M slash r$ and $partial_r Phi=G M slash r^2>0$. Static support points outward and free fall inward. The exterior source model and multipole conditions still need exact proof.

Specify the weak static exterior model, Newtonian limit and source correspondence. The monopole sign is a supporting algebraic condition.
] <claim-r01>
#block(above: 0.66em)[
*R02 · Retained argument with open exact scope* 
In a local orthonormal tangent frame the spatial length is the nonnegative square root of the sum of the three spatial squares. The null relation fixes this square to (c dt\_loc)^2. Since c and dt\_loc are positive, the length is c dt\_loc and their quotient is c.

The exact repaired source compiled and replayed, and its complete qualified export passed the installed structural read. All ten surviving owned elaborated types and universe names match the retained original, including all nine source declarations and the generated metricSquare equation. The current dependency inventories contain none of the seven removed generated tactic helpers. The independent current frozen-target, trust, scientific correspondence and public proof gates remain open.
] <claim-r02>
#block(above: 0.66em)[
*R03 · Retained argument with open exact scope* 
Retain the two-leg flat comparison with equal endpoints, future timelike legs and an explicit piecewise join. Rest time T and moving time 4T/5 follow by leg integration.

The exact flat-model request includes leg derivatives, out-and-back endpoints and unequal elapsed proper times. Current compile and replay passed. Independently verify the specified flat-model witness and joined legs and complete strict closure. General manifold and inverse-clock extensions remain separate.
] <claim-r03>
#block(above: 0.66em)[
*R04 · Retained argument with open exact scope* 
The constant-curvature spatial chart uses dimensionless r and k=-1,0,1. Multiplication by a(t) squared supplies length squared. The time tangent is normalized in seconds coordinates and H has inverse-time units.

Encode the spatial metric/chart and scale factor convention, verify normalization and H units; avoid mixing dimensionful and dimensionless a conventions.
] <claim-r04>
#block(above: 0.66em)[
*R05 · Retained argument with open exact scope* 
Use the temporal and spatial Einstein components for the same perfect-fluid FLRW metric. The temporal one gives the Friedmann constraint and eliminating H squared plus the curvature term from the spatial one gives acceleration. The actual curvature-component and field-equation derivation remains open.

Compute FLRW curvature and temporal/spatial Einstein components, then derive both Friedmann equations; retain k and pressure terms and reconcile acceleration with G28.
] <claim-r05>
#block(above: 0.66em)[
*R06 · Retained argument with open exact scope* 
Contract stress conservation with u. The velocity derivative drops by constant norm and the pressure derivative cancels between the velocity and metric terms. Substitute theta=3H into the remaining energy balance. Independently tracked components need their own exchange equations.

Contract actual total stress conservation with the comoving normalized four-velocity. Keep constant Λ separate and require exchange equations for any interacting split.
] <claim-r06>
#block(above: 0.66em)[
*R07 · Retained argument with open exact scope* 
Choose a regular monotone radial branch with 1-kr²\>0 and a fixed comoving pair. Take chi increasing from emitter to receiver, with dchi = sigma dr/sqrt(1-kr²), sigma +1 for increasing r and -1 for decreasing r. The future null tangent gives dchi/dt=c/a on both branches. Neighboring crests keep the same positive separation. For positive continuous a and a differentiable arrival map, differentiating the fixed travel integral gives dt\_R/dt\_E=a\_R/a\_E. The same phase is differentiated in the two comoving proper times. Since nu\_R\>0, division gives nu\_E/nu\_R=a\_R/a\_E. Static-lapse redshift uses a separate symmetry and assumptions.

The original complete export stopped at exactly 2,000,000,000 bytes with native exit -25 and a partial final row. A fully emitted imported CommRing.orzechProperty row already occupied 291,898,673 bytes against the 8,388,608-byte row limit. Retain the exact selected-family argument and both closure duties. A complete dependency-closed export meeting both installed bounds, and current frozen-target public validation, remain open. A general connection existence theorem is outside the selected regular ray scope.
] <claim-r07>
#block(above: 0.66em)[
*R08 · Retained argument with open exact scope* 
For a future timelike increment, the same local tangent metric gives -(c dτ)^2 = -(c dt\_loc)^2 + dℓ\_loc^2. With positive dt\_loc and dτ, this gives v = dℓ\_loc/dt\_loc \< c and selects the positive root dt\_loc sqrt(1-v²/c²). In the adopted observer split the spatial component lies in the observer rest space and the time coefficient is -g(u,U)/c², as in the ordered decomposition. Their ratio gives the local spatial velocity. In the same local frame, a future increment X has alpha = -g(u,X)/c² = dt\_loc \> 0. Its spatial velocity is P(X)/alpha and its magnitude is sqrt(g(P(X),P(X)))/alpha. For proper-time-normalized future U, alpha is the relative Lorentz factor.

The exact repaired source compiled and replayed, and its complete qualified export passed the installed structural read. All ten surviving owned elaborated types and universe names match the retained original, including all nine source declarations and the generated metricSquare equation. The current dependency inventories contain none of the seven removed generated tactic helpers. The independent current frozen-target, trust, scientific correspondence and public proof gates remain open. The exact G12/G13 material remains separate from the unresolved general-frame correspondence and G05T public check.
] <claim-r08>
#block(above: 0.66em)[
*R09 · Interpretation or method* 
State both solution coverage and exclusion of extra alternatives. A genuine approximate comparison must fix its norm, scale, domain and error bound.

A future source model must specify and check these extra inputs before claiming equivalence.
] <claim-r09>
#heading(level: 2, numbering: none, outlined: false)[Synthesis and evaluation]
#block(above: 0.66em)[
*S01 · Interpretation or method* 
Empirically identical descriptions do not discriminate between GR and the added ontology by those same tests; no refutation or source confirmation follows by identity alone.

Empirical identity supplies no evidence of explanatory reduction. Such evidence needs a demonstrated reduction of assumptions or a discriminating result from a completed model.
] <claim-s01>
#block(above: 0.66em)[
*S02 · Interpretation or method* 
The manuscripts compare Einstein-aether, Horava scaling, thermodynamic, induced, self-coupling and analogue approaches by their stated differing premises.

The comparison preserves the differing premises and frozen citations. Transferring any theorem would require an explicit source model and matching theorem hypotheses.
] <claim-s02>
#block(above: 0.66em)[
*S03 · Interpretation or method* 
Separate scientific result from reasoning quality and measured Sys4AI-system performance.

Record the actual research and evaluation outcomes separately.
] <claim-s03>
#block(above: 0.66em)[
*S04 · Interpretation or method* 
Require a new inspectable argument or witness together with premises, dependencies and actual verification.

Retain the versioned question, exact argument or witness, scope and actual checking record.
] <claim-s04>
#block(above: 0.66em)[
*S05 · Interpretation or method* 
Independent checking retains domain, exact premises, limiting cases, possible counterexamples and each evidence type.

Use the mapped reviewer and senior gates with exact current versions and scope.
] <claim-s05>
#block(above: 0.66em)[
*S06 · Interpretation or method* 
Freeze the comparison tasks, source versions, tools and budgets and record actual settings, time, interventions, variability and resource use where observed.

Do not report comparison results or equal controls without actual run records.
] <claim-s06>
#block(above: 0.66em)[
*S07 · Interpretation or method* 
A known-answer control needs a validated target and exposure record. One ontology yields case-specific evidence.

Keep exposure and validation evidence separate from the proposed protocol.
] <claim-s07>
#block(above: 0.66em)[
*S08 · Interpretation or method* 
Bound the first feasibility case by a versioned source, target, allowed methods and stopping condition.

The research protocol authorizes no additional source development or wider assessment by this candidate.
] <claim-s08>
#pagebreak(weak: true)
#bibliography("/aether-flow-ontology/publication/shared/bibliography.yml", style: "apa", title: [References], full: true) <manuscript-references>

#block(above: 1em)[
*Edition notes.* Gourgoulhon (2010), #link("https://arxiv.org/abs/1003.5015")[revised preprint, version 2, 2011]. Deser (1970), #link("https://arxiv.org/abs/gr-qc/0411023")[arXiv reprint first posted in 2004]. Barceló, Liberati, and Visser (2011), #link("https://arxiv.org/abs/gr-qc/0505065v3")[updated review, version 3].
] <reference-edition-notes>

