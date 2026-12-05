#set document(title: "Reading review of the second edition of The vacuum limit of affine oscillator dust")
#set page(paper: "us-letter", margin: (x: 0.85in, top: 0.8in, bottom: 0.74in),
  footer: context [#set text(size: 8.5pt, fill: rgb("#40575f")); Affine oscillator dust · Second-edition reading review #h(1fr) #counter(page).display()])
#set text(font: "Libertinus Serif", size: 11.5pt, lang: "en")
#set par(leading: 0.7em, spacing: 0.68em)
#show heading.where(level: 1): it => block(above: 0.15em, below: 0.45em, text(size: 21pt, weight: "bold", fill: rgb("#173f4b"), it.body))
#show heading.where(level: 2): it => block(above: 0.8em, below: 0.3em, text(size: 14pt, weight: "bold", fill: rgb("#173f4b"), it.body))

= The second-edition argument

_Independent reading review of “The vacuum limit of affine oscillator dust,” 3 December 2026, reading edition 2._

I could reconstruct the revised paper from its twelve pages and declared professional prerequisites. Its three changes to passages flagged in my first reading resolve those findings. I pass this edition for the assigned reading assessment.

The scientific result still rests on a strengthened affine action. In §§2–3 the nonzero current selects a timelike direction on the regular branch. In §§4–5 two different routes to the joint zero of curvature input and current defeat a continuous extension of the original local density on its full domain. A common bound on the curvature momentum and the contact data gives a zero limit for the full density. Three bounded rays with the potential data held fixed still have slopes that cannot be the restriction of a linear derivative. The abstract now states the conditions for that bounded result.

Sections 6–7 exhibit a different test along whole stationary solutions. The current and material stress go to zero on a marked positive-time slab while the metric tends smoothly to a nonflat Kasner vacuum. As §§8–9 show, the limiting connection fixes a line of parallel metrics there. The inherited norm of the contact covector $chi=d theta+p thin d q$ and the positive effective mass $mu$ fix one member in common units. Sections 10–11 introduce an independent metric and a signed multiplier. The changed theory admits local Ricci-flat solutions and a frozen oscillator label that fails a necessary per-particle equation for a regular $C^1$ material limit. An empty region carries no operating material clock.

== What changed at the three questioned steps

*Local inversion, p. 3, §3, opening paragraph.* The shift of the positive seed has identity derivative in $Y$ at zero field and is smooth near nondegenerate momentum. The new paragraph applies the parameter-dependent local inverse function theorem there. Continuing to finite fields outside that neighborhood requires another invertibility check. The theorem now appears in the declared prerequisites.

*Gaussian time, p. 10, §10, final paragraph.* The construction begins with a small spacelike slice and its future unit normals. The normal exponential map is locally invertible before crossings or focal points. The Gauss lemma yields $g_(sigma sigma)=-1$ and vanishing time–space cross terms. Hence $g^(-1)(d sigma,d sigma)=-1$ as required by the revised norm equation. The profile names this geometric background.

*Curvature under rescaling, p. 11, §11, immediately after the table.* For $g' = h^2 g$, the paper now identifies the scalar with the $h^(-4)$ law as the squared Weyl contraction. The connection and its one-up, three-down curvature stay fixed. For $h=4/3$, $64/27$ becomes $3/4$ at the mark.

#pagebreak()
= What a detached copy can establish

On p. 8, §8, three normalized boost equations force six mixed entries of a symmetric matrix to vanish and the three spatial diagonal entries to equal the opposite of its free temporal entry. The reverse implication holds. The public Lean source quantifies all ten entries and assumes right zero and zero sum exactly when one argument is the opposite of the other. The fresh Lean 4.34.0 import and kernel replay passed, with an empty axiom report. The permitted axiom list includes #raw("propext"). The proof still depends on its two explicit hypotheses. The real curvature endomorphisms, transport over the connected patch, clock normalization, dust equations and singular boundary each retain their analytic arguments. Edition 1 described an approved target. Edition 2 adds checked evidence for this component of the broader scale result.

Section 12 and the guide now connect the printed tilted preparation to #raw("changed_tilt") in the family-and-scale calculation. It gives $mu=5/2$, $h=4/3$, norm residuals $-175/36$ and zero, squared curvature $3/4$ and frozen oscillator residual $2$. The separate frozen-oscillator program labels an earlier preparation with $mu=3/2$, $h=2$, residual $-27/4$ on the old metric and frozen residual $1$. The paper identifies the geometry candidate’s measurement interpretation as the statement revised in response to review. The normalized covector is prescribed.

I checked all 27 archived files from edition 1 and all 32 from edition 2 against their exact inventories. Both reading orders point to one PDF. In each edition all ten claim-map headings occur on the specified printed pages, and all 47 cited statement, assumption and support spans match the editable article. The second-edition README and source notes together have 18 package-relative links, all present. Three external literature links retain names and equation locators in the source notes. Project-root provenance records are identified as archival. A detached reader can follow the scientific and replay routes without resolving those external or archival references.

Using only a copy of the 32 current files, the five standard-library calculations reproduced their expected bytes. A qualified Typst build reading the local paper and bibliography produced the identical published PDF. I reopened all twelve rendered pages. The changed pages were 1, 3, 8, 10, 11 and 12. Their new paragraphs, mathematical symbols, table entries, commands and references fit on their original pages.

The first independent reconstruction stays sealed at its original version. Its exposure note records an administrative lookup that displayed names of other ledger entries without their scientific contents. The present review took place after that seal and used the explicitly released public companions. General approximation of arbitrary vacuum metrics by original positive-current solutions, interface matching, stability, global clocks and empirical calibration remain open.
