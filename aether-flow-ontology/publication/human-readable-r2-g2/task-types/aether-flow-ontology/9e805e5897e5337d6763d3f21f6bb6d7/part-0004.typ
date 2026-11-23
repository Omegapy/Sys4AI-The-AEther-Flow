#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper.typ": ink, body-leading, paragraph-spacing, display-clearance
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/aether-flow-ontology/9e805e5897e5337d6763d3f21f6bb6d7/part-0004-material.typ": material, final-references
#set document(title: "Æther-flow Ontology and Relativistic Framework", description: "Foundations, effective dynamics, consistency, relativistic predictions, and observer geometry", author: (), date: none)
#set text(font: "Libertinus Serif", size: 11pt, lang: "en", region: "US", fallback: false)
#show math.equation: set text(font: "New Computer Modern Math")
#set par(justify: true, first-line-indent: 1.3em, spacing: paragraph-spacing, leading: body-leading)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 15pt, fill: ink)
#show heading.where(level: 2): set text(size: 11pt)
#show math.equation.where(block: true): set block(above: display-clearance, below: display-clearance)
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

#reading-navigation("9e805e5897e5337d6763d3f21f6bb6d7", "aether-flow-ontology", 4, 4, [Claim evidence and open obligations], ("../../../publication/human-readable-r2-g2/task-types/", "aether-flow-ontology/", "9e805e5897e5337d6763d3f21f6bb6d7/guide.md"), previous: "part-0003.pdf")

Which claims have scoped support, and which exact proofs or physical correspondences remain open?

#source-and-benchmark

The preceding parts contain the arguments to which these claims refer. The notes identify assumptions, supporting results, and the outstanding obligation at each claim. The guide provides the argument and evidence destinations.

Claim notes cover Foundations, Consistency, Dynamics, Geometry, manuscript provenance, Relativistic Recovery, and synthesis.

#counter(heading).update((8,))
#material()

#final-references
