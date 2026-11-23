#import "/aether-flow-ontology/publication/shared/paper.typ": ink
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-017/aether-flow-ontology/c7824b71fc8cb78da08e586ad0feb938/part-0004-material.typ": material, final-references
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

[*Æther-flow Ontology and Relativistic Framework*]

#reading-navigation("15979a318bf39dd4c0d3a615f4de08e0", "aether-flow-ontology", 4, 4, [Claim evidence and open obligations], [#raw("../../../publication/human-readable-r2-g2/task-nav/") #raw("aether-flow-ontology/") #raw("15979a318bf39dd4c0d3a615f4de08e0/guide.md")], previous: "part-0003.pdf")

Which claims have scoped support, and which exact proofs or physical correspondences remain open?

#source-and-benchmark

The preceding parts contain the arguments to which these claims refer. The notes identify assumptions, supporting results, and the outstanding obligation at each claim. The guide provides the argument and evidence destinations.

Claim notes cover Foundations, Consistency, Dynamics, Geometry, manuscript provenance, Relativistic Recovery, and synthesis.

#counter(heading).update((8,))
#material()

#final-references
