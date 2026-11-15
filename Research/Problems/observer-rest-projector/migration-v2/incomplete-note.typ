#import "/aether-flow-ontology/publication/shared/paper.typ": paper
#show: paper.with(
  title: "Source reconstruction remains unspecified",
  subtitle: "Research draft · an unresolved specification, not an accepted proof",
  short-title: "Unresolved source specification",
  revision: "16 October 2026",
)

= Question and present status <note-question>

Can the Æther-Flow source proposal determine the spacetime geometry used in the
observer-projector calculation? This note records an existing specification gap.
It supplies neither a source-to-spacetime construction nor a proof that every
possible construction fails. Its publication channel remains #raw("research_draft").

= What is supplied <note-source>

The original source account assumes a smooth four-dimensional manifold
$cal(A)$ and leaves the mathematical type of $Phi_"src"$, the proposed
source-order or evolution structure, unresolved. It does not yet specify a
Lorentzian metric, physical clocks, matter content, source dynamics, or a map
from source data to a target spacetime. Equal dimension does not identify the
source manifold with that spacetime.

= What the projector result establishes <note-benchmark>

In a separately adopted real-vector-space model, a bilinear form $g$, a positive
real scalar $c$, and a vector $u$ normalized by $g(u,u)=-c^2$ define
$ P(v)=v+frac(g(u,v),c^2)u. $
The checked identities $g(u,P(v))=0$ and $P(P(v))=P(v)$ are exact pointwise
algebra. They use the form and normalization as premises. They do not construct
those premises from $cal(A)$ or $Phi_"src"$.

= Missing specification and continuation <note-gap>

A source-recovery claim would require an explicitly defined source structure,
admissible models, a declared reconstruction map or procedure, and a precise
target and regime. Those choices are not made here. No new type, flow law,
metric, clock, universal time, or identification with the observer velocity is
assigned to the placeholder.

The outcome of this note is an unresolved specification. It is not a
counterexample to entailment or a scoped obstruction, and an unsuccessful search
would not turn it into either. Any future authorized construction must state
its added premises and verify the claimed implication separately. This note
has no accepted formal proof and cannot supply proof support for the two
projector theorems or enter an accepted-proof publication channel.
