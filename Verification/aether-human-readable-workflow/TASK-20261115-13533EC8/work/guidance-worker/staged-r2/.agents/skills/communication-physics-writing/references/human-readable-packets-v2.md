# Authoring and review packets for human-readable physics

Use these forms with the [successor writing contract](human-readable-v2.md).
Fill the applicable prompts in the assigned evidence, not in a new registry.
Reuse the same claim IDs, exact references and section labels across handoffs.
Use the owner's current formats for recorded evidence. Review notes use native
Typst with their PDF counterpart at the applicable handoff. The prompts specify
information to provide, so choose the form of the actual paper around its
argument.

## Authoring packet

- Give the work and edition, the original question at its exact source, the
  interpreted target, its significance, the authorized edit mode and protected
  boundary. State the actual outcome or outstanding question.
- Identify professional researchers, referees or editors who will use this
  reading path. Name the subfield, known venue audience where applicable,
  mathematical background, specialist context, project-specific concepts and
  knowledge that the work will introduce. Assume no Lean or repository knowledge.
- Set the source assumptions, adopted benchmark assumptions, admissible model
  class, relevant conventions and units, precise locality, approximation and
  validity regime. Record the existence witness or the remaining obligation
  when a model must exist.
- Map the argument before drafting.

| Claim or step | Premise and immediate goal | Decisive justification and exact support | Intermediate result and later use | Status and limits |
| --- | --- | --- | --- | --- |
| [existing claim ID and section or equation label] | [definitions, local assumptions, and what this step proves] | [algebra, condition, imported result, or source reference with locator] | [supported step and how it advances the original question] | [actual scope, separate evidence and unresolved dependencies] |

For each central result, give the exact Lean statement and relevant definitions
where they exist, its ordinary mathematical statement, objects and domains,
all material hypotheses and dependencies, guiding idea, substantive derivation,
supported interpretation or example where useful, limits, and current evidence.
For a claim with no Lean statement, identify its actual source and verification
status. Attach the precise narrative locations and companion references
readers will receive. A premise and its applicability should be clear both in
the argument and where a later section depends on it.

| Material choice or failed route | Question and obstacle | Assumptions and evidence | Reason for choice, rejection or deferral | Scientific effect and next obligation |
| --- | --- | --- | --- | --- |
| [exact existing source/decision/issue reference] | [bounded question and why this route mattered] | [objects, assumptions and cited support] | [supported reason and unresolved objections] | [what follows, what stays open, and next supported check] |

Give the ordered source compositions and delivered parts including their
local reading prerequisites, labels, citations, previous and next destinations,
and complete reading guide. Reconcile each substantive original content unit
to its destination and explain any shared reference, move or correction. Give
the exact authoritative composition, dependency and evidence hashes and the
current PDF references at applicable handoffs. The reader needs a durable way
to find technical companions outside the drafting conversation.

## Independent reconstruction

The assigned reviewer starts with the exact delivered reading package and
professional reader profile, together with their declared prerequisites. Record
the observed native assignment and role, producer, edition, part order, source
and PDF versions, evidence of the context actually sent, and review ordering.
Preserve actual isolation from drafting discussion, author explanations, worked
answers external to the reader package and other first assessments. Record any
prior exposure to the argument. Missing isolation evidence leaves review pending. Record
findings before receiving the technical comparison.

Reconstruct every central argument in exact section order. Give a reference that
locates each answer, preferably a stable section, equation or claim label.

1. What was the original question, why did the work ask it, and how does each
   principal result advance it? What remains open?
2. Which assumptions belong to the source and the adopted benchmark? What
   objects, definitions, conventions, model class, domain and regime does
   each part of the argument use?
3. What is the central idea, what obstacle does the choice of method address,
   and which intermediate results make the next step possible?
4. How does each decisive transition follow? Which conditions enable
   cancellation, passage to a pointwise result, removal of a boundary term,
   use of a cited result or application of a limit?
5. What does the result mean in its stated setting? What do the supplied
   derivation, example, limit or numerical check support? Which negative,
   conditional or incomplete results remain at their original strength?
6. When the work moves to another part, what has been established, what does
   the next part need, and where is the full supporting argument? Follow
   the actual reading order and navigation to check every affected boundary.

| Part and exact locator | Reconstructed transition and consequence | Basis | Precise supporting location | Defect or limit |
| --- | --- | --- | --- | --- |
| [part, claim, section or equation] | [premises, implication and use] | [paper, declared prerequisite, or reviewer supplied] | [paper or prerequisite reference, or precise supplied reasoning] | [none observed in this row, or exact gap and effect] |

Use **paper** where the delivered argument supplies the reasoning.
Use **declared prerequisite** where the package has identified the outside
result and shown why it applies. Use **reviewer supplied** where the reader
had to supply reasoning or look beyond the declared package. A reviewer
repair and an undeclared prerequisite are findings to resolve. Retain
the version and reason for each correction and the result of the affected
recheck. A fluent paraphrase, style score or readability formula leaves
substantive reconstruction unverified.

## Technical fidelity

A distinct assigned reviewer compares the paper and the exact preserved
reconstruction against actual formal and scientific sources. Record the
native identity, role, admitted inputs, selected scope, independence and
ordering, complete source and dependency versions, and actual checks.
Check each central claim in both directions between narrative and evidence.
Cover these fields in the note or the owning review reference.

- Inspect domains, material explicit and implicit parameters, typeclasses,
  definitions, quantifiers, locality, hypotheses and imported dependencies.
  Record precisely what was formally checked, the relevant trust evidence
  including axioms or native evaluation where applicable, and unfinished work.
- Locate omitted premises, changes to a quantifier or exactness, scalar/tensor
  confusion, hidden approximations, misstated dimensions, signs or boundary
  conditions, changes in solution class, unsupported additions, stronger
  interpretations and open steps obscured by a checked algebraic result.
- Check that examples satisfy their cited assumptions and that repeated
  claims, citations, tables, figures, related papers and status notes carry
  matching scope. Check source recovery at its actual declared extent.
- Link each finding to the exact affected statement, review, composition
  and evidence. Give the proposed or completed correction, responsible
  owner, scope, preserved predecessor, new versions, actual recheck and
  remaining limits. An unresolved material finding leaves acceptance pending.

## Layout and current handoff

The assigned AI observer visually inspects every rendered page of every delivered
PDF part at a resolution suitable for reading text, notation and figures.
Grouped views are suitable when each page and all necessary features are
readable. Obtain a higher-resolution observation for every page or feature the
grouped view obscures. Record the exact part, PDF digest, page number,
rendered-page evidence, actual observer and inspected features for each page.
Check symbols and glyphs, equations and breaks, references and citations,
labels, figures, captions, tables, clipping, overlap and navigation. Record
observations, defects, dispositions and rechecks. Page counts and text extraction
leave visual inspection incomplete.

For any correction, record the affected dependencies, new source and PDF
versions, which old evidence became stale, the actual renewed science and
layout checks, and the still-current exact observations eligible for reuse.
Present the completed review notes and their accessible companions under the
installed research and delivery owners. Use the existing thin correspondence
and status evidence references for exact readable notes and current PDFs where
the installed schema and owner admit them. If they cannot admit the evidence,
retain it in the assigned evidence area with the precise pending operation.
TASK-006 owns any required versioned admission change. Keep one source-linked
research record and the canonical Task lifecycle. [Research record contract](../../../../docs/physics-research-records.md)

## Worked authoring examples

These two examples show the level of explicit reasoning expected of an
author. The initial reconstruction context for these arguments is confined
to the actual reader package, its declared prerequisites and the
reconstruction prompts.

### Observer rest-space projector

Let $V$ be any real vector space and $g$ a real bilinear form on it. Choose
$c>0$ and $u$ with $g(u,u)=-c^2$. For any $v$ in $V$, set
$P(v)=v+[g(u,v)/c^2]u$. The added vector is along $u$ and cancels the
ordered pairing with $u$. By bilinearity in the second slot,
$g(u,P(v))=g(u,v)+[g(u,v)/c^2]g(u,u)$. Insert the normalization and use
$c^2\ne0$, which follows from $c>0$. The second term cancels the first.
Applying the definition again gives $P(P(v))=P(v)+[g(u,P(v))/c^2]u=P(v)$
using the first identity. The same form and normalization govern both
steps. The order $g(u,v)$ matters for an arbitrary bilinear form.

The exact witness takes $V=\mathbb R^2$,
$g(x,y)=-x_1y_1+x_2y_2$, $c=1$ and $u=(1,0)$. Here $g(u,u)=-1$
and $P(0,1)=(0,1)$ gives a nonzero fixed vector. In the adopted velocity
interpretation with signature $(-+++)$, $g(u,u)=-c^2$ sets the units
of that pairing. The factor $g(u,v)/c^2$ gives the multiple of $u$
the units of $v$ under the same convention. Lean checks real-scalar
and vector algebra. The two statements have exact pointwise scope.
Global slicing, general image dimension, positivity and source recovery
are outside that checked scope. [Definition](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean)
[Lean declarations](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean)
[Retained exposition and witness](../../../../Research/Problems/observer-rest-projector/migration-v2/exposition-final.typ)

### Dynamics pointwise coefficient

Use seven real parameters $c,\pi_{\mathrm{arg}},G,\Lambda,E,m,S$. The Lean
hypotheses are $c\ne0$, $\pi_{\mathrm{arg}}\ne0$ and $G\ne0$.
In the adopted benchmark $\pi_{\mathrm{arg}}$ is set to the usual
mathematical $\pi$. For a component comparison, the independent scalar
slots $E,m,S$ are read as $G_{\mu\nu},g_{\mu\nu},T_{\mu\nu}$.
The Lean equivalence is scalar algebra with those parameters. The
benchmark's tensorial identification has its own premises.

Write $A=c^3/(16\pi_{\mathrm{arg}}G)$ and
$B=A(E+\Lambda m)-S/(2c)$. Taking the ratio of the subtracted
matter prefactor $1/(2c)$ to $A$ gives
$\kappa=8\pi_{\mathrm{arg}}G/c^4$, so $B=A(E+\Lambda m-\kappa S)$.
When $B=0$, the nonzero $A$ allows cancellation and gives
$E+\Lambda m=\kappa S$. In the other direction this equality makes the
bracket zero and hence $B=0$. This explains both implications and
leaves the geometric origin of the coefficient as its own argument.

The adopted action and stress definition use length-valued coordinates
$x^0=ct$. The local bulk expression supplied by the benchmark argument
uses the volume density variation for the trace and cosmological terms,
the metric variation of curvature and compact support to remove the
divergence. Passage from stationarity for arbitrary admissible smooth
compactly supported variations to vanishing of the pointwise coefficient
uses the fundamental lemma. A finite boundary requires its own
justification. The actual geometric variation, the integral-to-pointwise
step and source-to-GR recovery retain their independent evidence and
open formal obligations. [Prefactor](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/Action.lean)
[Bulk coefficient](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/MetricVariation.lean)
[Lean equivalence](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/EinsteinEquation.lean)
[Dynamics action and scope](../../../../aether-flow-ontology/publication/aether_flow_dynamics.typ)
