// Shared native presentation only. Manuscript prose stays in its own .typ source.
#let ink = rgb("#193244")

#let body-leading = 1.05em
#let paragraph-spacing = 0.65em
#let display-clearance = 1.0em

#let paper(
  title: "",
  subtitle: "",
  abstract: none,
  short-title: "",
  revision: "15 September 2026",
  visible-credit: "Copyright © 2026 Alexander Samuel Ricciardi · AngryOwl",
  body,
) = {
  // Metadata never derives authorship from the local account or visible credit.
  assert(type(title) == str)
  assert(title != "", message: "The composition must supply its manuscript title.")
  assert(type(subtitle) == str)
  assert(type(short-title) == str)
  assert(type(revision) == str)
  assert(type(visible-credit) == str)
  set document(title: title, description: subtitle, author: (), date: none)
  set text(font: "Libertinus Serif", size: 11pt, lang: "en", region: "US", fallback: false)
  show math.equation: set text(font: "New Computer Modern Math")
  show raw: set text(font: "DejaVu Sans Mono")
  set par(justify: true, first-line-indent: 1.3em, spacing: paragraph-spacing, leading: body-leading)
  show math.equation.where(block: true): set block(above: display-clearance, below: display-clearance)
  set heading(numbering: "1.1")
  show heading.where(level: 1): set text(size: 13.2pt, fill: ink)
  show heading.where(level: 2): set text(size: 11pt)
  set math.equation(numbering: "(1)")
  set list(spacing: 0.25em)
  set enum(spacing: 0.25em)
  set bibliography(style: "apa")
  set page(
    paper: "us-letter",
    margin: 1in,
    header: context {
      if counter(page).get().first() > 1 {
        set text(size: 9pt)
        grid(columns: (1fr, auto),
          emph[Æther-flow and General Relativity], text(short-title))
        line(length: 100%, stroke: 0.3pt)
      }
    },
    footer: context {
      set text(size: 8pt)
      grid(columns: (1fr, auto), column-gutter: 1em,
        text("Revised manuscript · " + revision + " · " + visible-credit),
        counter(page).display("1"))
    },
  )
  align(center)[
    #smallcaps[Æther-flow and General Relativity]
    #v(0.7em)
    #text(size: 22pt, weight: "bold", fill: ink, title)
    #if subtitle != "" {
      v(0.5em)
      text(subtitle)
    }
  ]
  if abstract != none {
    block(above: 0.7em, below: 0.7em)[
      #set par(first-line-indent: 0pt)
      #align(center)[*Abstract*]
      #abstract
    ]
  }
  body
}

// Fixed local data. Call once in each independently composed document.
#let references(full: false) = {
  set text(size: 9pt)
  bibliography("/aether-flow-ontology/publication/shared/bibliography.yml", style: "apa", title: [References], full: full)
}
