
#import "/aether-flow-ontology/publication/shared/paper.typ": paper
#import "/aether-flow-ontology/publication/shared/notation.typ": Sub, PhiSrc, dd

#show: paper.with(
  title: "Source derivation and the Exact-GR Benchmark",
  subtitle: "A synthesis of the fixed-assumption source-boundary audit",
  short-title: "Source-boundary audit",
  revision: "native research draft",
  visible-credit: "Retained audit synthesis",
  abstract: [
    #metadata("audit-abstract") <audit-abstract>
    The source assumptions specified in _The Exact-GR Benchmark_ do not establish its displayed Einstein equation as a source-derived result. The equation belongs to an adopted effective model on a Lorentzian spacetime. The note leaves the source evolution structure untyped and supplies no reconstruction connecting it to that model. This synthesis combines two independently reviewed audits into a premise-origin argument and a precise account of the remaining obligations. The source-recovery question remains unresolved. The audit establishes neither a counterexample to a defined source theory nor an obstruction to all compatible completions, and it contains no empirical validation.
  ],
)

#set par(first-line-indent: 0pt, spacing: 0.45em)

= Question and premise origins <audit-question>

The question concerns what the supplied note establishes under its unchanged source assumptions. The N references denote lines of the exact historical TeX note identified under @audit-predecessor. P denotes its shared preamble. The historical audit uses those sources, the common frozen context, both complete candidates and their assigned reviews. It adds no source law or external evidence.

#metadata("audit-source") <audit-source>
*Source proposal (N:18–23).* #Sub is a smooth four-dimensional manifold, explicitly distinct from physical spacetime. The possible source-order or evolution structure #PhiSrc has no resolved type, parameter domain, composition law, generator, stochastic rule, gauge interpretation or physical clock. Intrinsic ordered motion, internal observers, experienced space and S-time state an intended account whose mathematical construction is absent. The note does not identify $u^mu$ with #PhiSrc.

#metadata("audit-target-premises") <audit-target-premises>
*Adopted target (N:25–54).* $(M,g)$ is a time-oriented Lorentzian spacetime with signature $(- + + +)$ and its Levi-Civita connection. Coordinates have length units with $x^0 = c t$. The Einstein–Hilbert action, constant $Lambda$, $G > 0$, ordinary matter coupled to the same metric, stress normalization and variational prescription belong to this benchmark. A named matter action alone guarantees neither a specific prediction nor healthy propagation for arbitrary matter.

#metadata("audit-measurement") <audit-measurement>
*Measurement and equivalence conditions (N:57–78, 114–125).* Exact closure chooses classical general relativity (GR). Full observational equivalence also fixes matter, constants, admissible solutions, initial and boundary data, and measurement rules, without additional coupling or restriction. Proper time, optical rules and normalized observer congruences use the effective metric. S-time is not calibrated to proper time.

#metadata("audit-source-action") <audit-source-action>
*Unfilled source action (N:127–135).* The schematic $S_(upright("src"))[q] = integral_Sub cal(L)_(upright("src"))[q]$ specifies neither $q$, an integrable density or top-degree form, variations nor boundary assumptions. A metric or volume measure would require additional premises.

P's macros supply notation only. The Sys4AI ontology packet supplies sourced vocabulary only. The shared retrieval contains no prior learned notes. Its source and vocabulary results leave the physical inference open.

= The conditional target inference <audit-target-scope>

The note adopts the action and normalization
$
  S_(upright("eff"))[g,psi] = frac(c^3,16 pi G) integral_M dd^4 x sqrt(-g)(R-2 Lambda) + S_(m)[g,psi],
$ <eq:action>
$
  T_(mu nu) = -frac(2 c,sqrt(-g)) frac(delta S_m,delta g^(mu nu)).
$ <eq:stress>
Here $mu,nu = 0,1,2,3$. $R$ and $G_(mu nu)$ are the target Ricci scalar and Einstein tensor. Conditional on the usual metric-variation identity of this adopted action, compact support removes boundary contributions. Stationarity sets its bulk coefficient to zero.
$
  frac(c^3,16 pi G)(G_(mu nu) + Lambda g_(mu nu)) - frac(1,2 c) T_(mu nu) = 0
  quad ⟹ quad G_(mu nu) + Lambda g_(mu nu) = frac(8 pi G,c^4) T_(mu nu).
$ <eq:target>
#metadata("audit-coefficient") <audit-coefficient>
This is the target-model inference checked by both historical candidates and reviews. The coefficient follows from $(1/(2 c))/(c^3/(16 pi G)) = 8 pi G/c^4$. With dimensionless $g$ in length coordinates, $[R]=[Lambda]=L^(-2)$. Physical stress has energy-density units, so both sides of @eq:target have dimension $L^(-2)$. These conventions assign no units or clock to #PhiSrc. The $Lambda=0$ specialization remains inside the benchmark. A finite-boundary variational problem needs its own terms and data (N:52).

#metadata("audit-separation") <audit-separation>
The metric, connection, curvature, measure, matter coupling and variational principle enter before @eq:target. No supplied step reconstructs them from $(Sub,PhiSrc)$. Target-action stationarity therefore leaves source origin unresolved. Renaming the action as a source action would strengthen the premises (N:141).

= Logical extent and nonvacuity <audit-admissibility>

Candidate A makes the missing theorem data explicit. A defined class $cal(C)$ of admissible source models and reconstruction $cal(R)$ would be needed for a claim of the schematic form
$
  cal(C) != ∅, quad forall s in cal(C): E(cal(R)(s)) = 0, \
  E(g,psi) = G[g] + Lambda g - frac(8 pi G,c^4) T[g,psi].
$ <eq:obligation>
@eq:obligation records an obligation. The note defines neither the full admissible class nor the reconstruction, so the equation is not yet evaluable on the proposed source models. Candidate B separates the determinate finding about the text's inference from a universal claim about future source completions.

#metadata("audit-witness") <audit-witness>
$bb(R)^4$ with its ordinary smooth structure realizes the smooth-manifold clause alone. It supplies no realization of the undefined motion, observers or S-time and gives no counterexample to @eq:target. Full source existence and consistency remain unresolved. The untyped symbol creates no demonstrated contradiction. An empty or unspecified model class earns no recovery credit.

#metadata("audit-outcome") <audit-outcome>
A counterexample would need an admissible model satisfying every relevant premise and a defined target interpretation that fails. A scoped obstruction would need a specified model and reconstruction class plus an exclusion argument. The missing bridge supplies neither. No search campaign occurred. Candidate A's policy label _unresolved search_ and candidate B's _unresolved source recovery_ have the same bounded meaning here. This textual audit establishes neither a source derivation nor a valid negative theorem. It identifies the target origin of the inference and the missing reconstruction.

= Obligations and valid use <audit-obligations>

A further source investigation must define the source objects and laws, admissibility and realizability, specify action ingredients if it uses that route, and explain the relation of #Sub to reconstructed spacetime. It must distinguish reconstruction of causal order, metric, proper time, Einsteinian dynamics and universal matter coupling. Each claimed result needs its regime, boundary assumptions and any restriction on effective solutions (N:127–143).

Matching the displayed equation alone cannot establish full observational equivalence. The conditions in N:59–61 and the uncalibrated clock relation in N:78 remain material. Weak-field predictions and observer-flow mode statements are conditional results within the adopted target (N:94–125). This audit leaves validation of the physical ontology and exclusion of future completions open. Any added source premise belongs to a separately authorized construction.

= Synthesis, attribution and exact sources <audit-predecessor>

Candidate A supplies the formal obligation schema and explicit nonvacuity boundary. Candidate B supplies the target inference and source/target interpretation. Both give the whole premise ledger, calibrated outcome and reconstruction obligations. Their distinct assigned reviews pass the exact candidates without mandatory corrections. The historical synthesis retains these compatible contributions, consolidates duplicate explanations and normalizes only the outcome terminology. It records no evidence dispute, scope conflict or mutually exclusive commitment. The original candidates and reviews remain preserved.

The canonical contributions are #raw("AUDIT-CANDIDATE-A-1") and #raw("AUDIT-CANDIDATE-B-1"). Their mapped reviews are #raw("AUDIT-REVIEW-A-1") and #raw("AUDIT-REVIEW-B-1"). The retained #raw("synthesis-v1.json") binds their registered artifacts, complete hashes, native attribution and exact original source/PDF delivery. The senior synthesis integrates those independently reviewed historical candidates for manager inspection. This successor preserves that attribution. Editorial and build evidence concern the current draft delivery. The audit makes no numerical experiment, formal proof-checker, general AI-competence, human-author-approval or external-distribution claim.

#text(size: 9pt)[
  N is _The Exact-GR Benchmark_, revised manuscript of 15 September 2026, at \
  #raw("aether-flow-ontology/aether_flow_manuscript-sets/TeX/") \
  #raw("aether_flow_exact_closure_note.tex"). \
  SHA-256 (join the two lines) \
  #raw("0ba0822738719b25c3354f8c8d3dce4fe") \
  #raw("2c6fcd0dd4db4f2e9405b93ea9794d1").

  P is the same TeX tree's #raw("shared/preamble.tex"). \
  SHA-256 (join the two lines) \
  #raw("12da90f3fe519c0db718ab75fcc9b0b5be") \
  #raw("335bd44a1d8c3e02af2485a9a877b5").
]
