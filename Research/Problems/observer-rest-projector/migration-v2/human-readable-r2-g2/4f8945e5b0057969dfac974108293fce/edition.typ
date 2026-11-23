#import "/aether-flow-ontology/publication/shared/paper.typ": paper, references
#import "navigation.typ": navigation, part-one-title, part-two-title
#show: paper.with(
  title: "Observer rest-space projector",
  subtitle: "Complete research edition · exact pointwise algebra in the adopted GR benchmark",
  short-title: "Observer projector",
  revision: "15 November 2026",
  abstract: include "overview.typ",
)

#text(size: 14pt, weight: "bold")[Part 1 · #part-one-title]
#navigation(1)
#include "projector-orthogonality.typ"

#pagebreak(weak: true)
#counter(heading).update(0)
#counter(math.equation).update(0)
#text(size: 14pt, weight: "bold")[Part 2 · #part-two-title]
#navigation(2)
#include "idempotence-and-dynamics.typ"

#references()
