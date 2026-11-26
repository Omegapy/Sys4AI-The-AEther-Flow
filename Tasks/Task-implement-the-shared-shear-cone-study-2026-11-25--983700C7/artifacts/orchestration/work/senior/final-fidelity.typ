#set document(title: "Final technical-fidelity review of What protects a shared shear cone?")
#set page(paper: "us-letter", margin: (x: .84in, top: .74in, bottom: .74in), numbering: "1", number-align: right)
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(leading: .57em, justify: false)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 16pt)
#show heading.where(level: 2): set text(size: 12.5pt)
#show math.equation: set text(font: "New Computer Modern Math")
#let small(x)=text(size: 9.5pt,x)

#text(size: 11.5pt, style: "italic")[Æther-Flow local research · 25 November 2026, Mountain time]
#v(.15em)
#text(size: 22pt, weight: "bold")[Final technical-fidelity review]
#linebreak()
#text(size: 14pt)[What protects a shared shear cone?]
#v(.15em)

The eight-page article and the dated independent reader addendum agree on the two transverse preparations, the longitudinal wave and the restricted geometric conclusion. I checked the full mathematical fraction that had been misprinted in the reader’s first account. I also followed the two new evidence directions and independently ran the released single-file verifier.

= The longitudinal increment in both PDFs

Let $F=D_X chi$, $J=det F>0$, $B=F F^top$, and let $n$ be a unit current wavefront normal. The reference covector is $xi=F^top n$. For the additive energy with positive, constant shear modulus $mu$ and reference density $rho_0$, the current acoustic matrix acts with stiffness $q_T=frac(mu n^top B n,J)$ on $n^perp$. It gives the normal line an additional stiffness $J g''(J)$. Both branches use the same current density $rho_c=rho_0/J$. Their squared wavefront-normal speeds therefore differ by
$ c_L^2-c_T^2 = frac(J g''(J),rho_0/J) = frac(J^2 g''(J),rho_0). $
The volume derivative is evaluated at the current determinant. Since $J$ is dimensionless and $g''$ has pressure units, dividing by reference mass density gives squared speed. The common open set imposes $g''(J)>(K+mu/3)/2>0$, where $K$ is the bulk modulus. The line through $n$ is the higher branch. The identity is exact in the admitted background and concerns an infinitesimal wave.

#grid(columns: (1fr, 1fr), gutter: 16pt, align: center + horizon,
 [#small[*Article, page 3*]#linebreak()#image("renders/final-fidelity-article-fraction.png", width: 94%)],
 [#small[*Dated reader addendum, page 1*]#linebreak()#image("renders/final-fidelity-reader-fraction.png", width: 100%)])
#v(.14em)
In both original PDF crops, the determinant squared, both derivative marks and the full parenthesized argument sit above the bar. The subscripted reference density sits below. I regenerated the reader's 978-by-157 pixel crop from its exact page, matching its recorded SHA-256 byte for byte. The earlier first account remains identifiable at its original version.

== The older uniaxial result

Page 3 now gives `../shear-prestrain/note.pdf`, pp. 2–3. I followed that path from the article’s folder. Page 2 of the predecessor gives the two-sided small-strain interval, separated compression branch and positive upper meridional root. Page 3 uses the product of roots to give the lower shift’s sign at each nonaxial normal. The in-plane shear is faster in extension and slower in compression. The axial modes remain degenerate, and the oblique meridional polarization can change local volume. This is the historical comparison cited in the new study.

#pagebreak()
= What the released verifier establishes

Page 7 gives `python3 -B verify.py` and directs the reader to the neighboring `review.md`. That record leads to both original derivations and programs and the subsequent mathematical, physical and geometric comparisons. One implementation constructs each acoustic column from the derivative of nominal stress, retaining old-law prestress. The other independently expands Green strain and the determinant, then polarizes the energy's curvature to obtain the off-diagonal entries. The public program contains both implementations, their original authorship and their source hashes.

At $K=mu=rho_0=1$ and $epsilon=1/256$, the released program tested rest, axial compression and extension, simple shear and unequal stretches. Across five normals and four constitutive choices it compared 100 material and 100 current matrices. All 1,800 entries matched exactly, as did 100 density conversions and 50 full transverse-projector and longitudinal-mode checks. At admixture $1/1024$ the extension and compression gave respectively $513/67108864$ and $-511/67108864$. At fixed extension the quartic change left shear unchanged and added $198147/1073741824$ to the longitudinal squared speed. Dropping the convective shift destroyed the moving null test. Outside the admitted conditions, a separate old-law shear stiffness was $-7/8$ and an additive volume derivative was $-1/12$.

The released script documents Python 3.10 or later. With the project’s Python 3.12.13, the project-root run, direct invocation from the note folder, the printed command after activating the environment, and a copy of the single file in an empty directory all exited successfully with identical output. Unactivated macOS Python 3.9.6 failed at `zip(..., strict=True)`. A reader can use `../../../.venv/bin/python -B verify.py` from the note folder. The companion verification guide gives the project-root form. This platform-specific limitation is recorded with both outcomes.

== Extent and attribution

The article's all-direction result uses the full acoustic tensors, their eigenspaces and a common open stability neighborhood. The paper supplies positive inertia, a determinant-adjusted bulk symmetrizer and local compatible evolution before boundary influence. The conformal-class conclusion follows from the full moving phase transformation and the inverse-placement pullback. Smooth positive rescaling can induce Ricci curvature while keeping the four-dimensional Weyl tensor zero. The two shear polarizations are preparations of the same field. Independent dynamics for a second field, a physical scale measurement and nonzero-Weyl source geometry remain open.

I performed this review as the distinct senior technical reviewer after the original reader and the dated final account. The common native context included the predicted identities and earlier finding. I checked all 76 bound context versions, the authorized article patch, both PDF editions, the reader’s correction, all eight final article pages and all three addendum pages. Only article pages 3 and 7 changed in a same-renderer comparison. The original scientific findings pass at the implemented edition. The mathematical and finite evidence has no experimental or formal-kernel certification. The publication owner handles the final delivery record. Exact versions, links, the program output and four collaboration checkpoints accompany `final-fidelity.md`.

#v(.35em)
#small[*SHA-256 of the reviewed files*]
#set text(size: 8pt)
#table(columns: (1.04in, 1fr), inset: 2.2pt, stroke: none,
 [Article source], [`e54c5abf715ffdc7550d664082e539ccf179b71703896931340ccde409fe782d`],
 [Article PDF], [`dc4f5dbf70647910180b24ce3eb9d18658a096c0701a708321abe65131a38a2d`],
 [Reader PDF], [`c17269b322ec4787e5377173238440bd5774f86aa8a6fc19ac46840af83d3ae9`],
 [Public verifier], [`9befaeb632731df0b7c6fb1b124dd224b1ebf9655ba7145e987a7c37d4619a55`],
)
