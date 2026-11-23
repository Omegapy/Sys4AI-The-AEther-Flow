#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-types/paper-spacing.typ": ink
#import "/aether-flow-ontology/publication/shared/notation.typ": Sub, PhiSrc, Order, Ph, Proj, TT, dd
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ": reading-navigation
#import "/aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-scope.typ": source-and-benchmark
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-space/scientific-correction-g3/aether-flow-ontology/d13059e129643c4ea5f4d199d4bbcc3d/part-0001-material.typ": material as material-1
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-space/scientific-correction-g3/aether-flow-ontology/d13059e129643c4ea5f4d199d4bbcc3d/part-0002-material.typ": material as material-2
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-space/scientific-correction-g3/aether-flow-ontology/d13059e129643c4ea5f4d199d4bbcc3d/part-0003-material.typ": material as material-3
#import "/aether-flow-ontology/publication/human-readable-r2-g2/task-space/scientific-correction-g3/aether-flow-ontology/d13059e129643c4ea5f4d199d4bbcc3d/part-0004-material.typ": material as material-4, final-references
#set document(title: "Æther-flow Ontology and Relativistic Framework", description: "Foundations, effective dynamics, consistency, relativistic predictions, and observer geometry", author: (), date: none)
#set text(font: "Libertinus Serif", size: 11pt, lang: "en", region: "US", fallback: false)
#show math.equation: set text(font: "New Computer Modern Math")
#set par(justify: true, first-line-indent: 1.3em, spacing: 0.65em, leading: 1.05em)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 15pt, fill: ink)
#show heading.where(level: 2): set text(size: 11pt)
#show math.equation.where(block: true): set block(above: 1.0em, below: 1.0em)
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
  #set par(leading: 1.05em)
  #outline(depth: 2, title: [Contents])
] <complete-manuscript-contents>
#v(0.75em)

#block[
  The notation distinguishes the smooth arena $Sub$, the untyped source placeholder $PhiSrc$, and the Newtonian potential $Ph$. The source order notation $Order$ introduces no parameter or evolution law. The spatial derivative $Proj$, transverse-traceless abbreviation $TT$, and differential $dd$ keep their individual roles.
] <manuscript-notation>
#pagebreak(weak: true)
#reading-navigation("d13059e129643c4ea5f4d199d4bbcc3d", "aether-flow-ontology", 1, 4, [Complete editable reading path], ("../../../publication/human-readable-r2-g2/task-space/sci", "entific-correction-g3/aether-flow-ontology/d13059e129643", "c4ea5f4d199d4bbcc3d/guide.md"), next: "part-0002.pdf")

Can intrinsic order on the proposed source explain the spacetime and measurements described by GR?

#source-and-benchmark

The volume uses Lorentzian geometry, classical field variation, observer kinematics and standard relativistic matter models. Each chapter states the conditions of its calculations.

#material-1(whole-edition: true)
#material-2(whole-edition: true)
#material-3(whole-edition: true)
#material-4(whole-edition: true)
#final-references
