#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper.typ": ink, body-leading, paragraph-spacing, display-clearance
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/aether-flow-ontology/9e805e5897e5337d6763d3f21f6bb6d7/part-0003-material.typ": material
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

#reading-navigation("9e805e5897e5337d6763d3f21f6bb6d7", "aether-flow-ontology", 3, 4, [Exact closure, the research sequence, and synthesis], ("../../../publication/human-readable-r2-g2/task-types/", "aether-flow-ontology/", "9e805e5897e5337d6763d3f21f6bb6d7/guide.md"), previous: "part-0002.pdf", next: "part-0004.pdf")

Which laws and measurement rules does exact closure adopt, and how could a source proposal or its evaluation be tested?

#source-and-benchmark

Comparisons require matched matter, constants, admissible solutions and measurement rules. Parts 1 and 2 develop the action, representative predictions and observer calculations.

#outline(depth: 2, title: [Contents of this part])

#counter(heading).update((5,))
#material()

#bibliography("/aether-flow-ontology/publication/shared/bibliography.yml", style: "apa", title: [References], full: true)
