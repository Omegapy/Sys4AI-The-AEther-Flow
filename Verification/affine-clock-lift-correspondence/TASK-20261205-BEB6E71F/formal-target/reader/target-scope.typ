#set document(title: "When a weighted Clebsch field vanishes")
#set text(font: "Libertinus Serif", size: 12pt, lang: "en", region: "US", fallback: false)
#show math.equation: set text(font: "New Computer Modern Math")
#set par(leading: 0.69em, spacing: 0.80em, justify: false)
#set page(
  paper: "us-letter", margin: (x: 0.9in, top: 0.78in, bottom: 0.72in),
  header: [#text(size: 9pt, fill: rgb("#485d66"))[Æther-Flow · Affine clock lifts]],
  footer: context [#text(size: 9pt, fill: rgb("#485d66"))[Finite target · Edition 2 · 5 December 2026 #h(1fr) #counter(page).display("1") / 2]],
)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 22pt, fill: rgb("#182f3b"), weight: "semibold")
#show heading.where(level: 2): set text(size: 14pt, fill: rgb("#203b48"), weight: "semibold")
#show raw: set text(font: "DejaVu Sans Mono", size: 8.4pt)

= When a weighted Clebsch field vanishes <weighted-clebsch-target>

A rotating dust flow can carry a spatial two-form that records its local rotation. One proposed material clock represents the associated field by a pair of scalar potentials. Can that representation have an isolated zero at which the field varies independently in all three spatial directions? This note fixes the determinant test for that question. Lean has checked the type of the proposed implication. An independent proof of the implication is a later step.

== The three derivative columns <product-rule>

Work at a marked point in one oriented three-dimensional material chart. Let $a$ and $b$ be the component triples of the differentials of two scalar potentials. In the chart the alternating product $C=a times b$ has first component $a_2 b_3-a_3 b_2$ and the other two components follow cyclically. A nonzero real volume weight $w$ converts it to the field $X=w C$. The cross sign denotes this coordinate formula. It requires an orientation and a choice of volume for this interpretation.

Write $A_i$ and $B_i$ for the triples of changes in $a$ and $b$ along coordinate direction $i$, and $g_i$ for the change in the weight. Applying the product rule to all three factors gives the derivative column
$ D_i = g_i (a times b) + w (A_i times b + a times B_i), quad i = 1, 2, 3. $ <jet-columns>

The finite specification admits every real $w$, every pair of real triples $a,b$, all three $g_i$, and six independently chosen derivative triples. Its two hypotheses appear on the left of the proposed implication
$ w != 0 quad "and" quad w (a times b)=0 quad ==> quad det(D_1,D_2,D_3)=0. $ <determinant-target>

The determinant takes the displayed vectors as columns. A nonzero determinant would mean that their changes span all three directions. At a marked zero, $w != 0$ gives $a times b=0$. If either covector survives, the two covectors share a line. Every vector annihilated by a nonzero covector on that line lies in a plane. The determinant tests whether the three changes can leave this plane. If both covectors vanish, every term in each column vanishes. The finite statement allows nonsymmetric derivative data. A smooth potential supplies the more restricted, symmetric Hessian columns used in the examples on page 2.

The study requirements credit Graham and Henyey with the vorticity-zero obstruction and Deng, Hou and Yu with the determinant criterion @clock-study. The task here is to fix the exact weighted coordinate statement before its proof. The analytic passage from the physical clock to this representation has its own assumptions.

#pagebreak()
== A rank-two zero and two changed premises <control-examples>

Take Cartesian coordinates $(x,y,z)$ centered at the marked point and $w=2+x+2y-z$. This weight is nonconstant and stays positive in a neighborhood of the origin. For $alpha=x$ and $beta=2x+x y+x z+(y^2+z^2)/2$, their differentials at the origin have components $(1,0,0)$ and $(2,0,0)$. The field vanishes there. Its derivative columns are
$ D_1=(0,-2,2), quad D_2=(0,0,2), quad D_3=(0,-2,0). $ <rank-two>

All are nonzero. The $y z$ minor using columns two and three equals $4$, and $D_1=D_2+D_3$, fixing the rank at two. The exact arithmetic check evaluated the product rule and also differentiated the polynomial field along each coordinate line with an exact cubic stencil.

Keeping the weight and taking $alpha=x+x z$, $beta=y+y z$ gives $X(0)=(0,0,2)$. The derivative columns become $(-2,0,1)$, $(0,-2,2)$ and $(0,0,3)$, with determinant $12$. This case drops the zero condition. A second control returns to the first potentials and substitutes $(1,0,0)$ for their third derivative column. The determinant is $-4$ because this replacement violates the prescribed product rule.

== What the signed comparison tests <signed-control>

The study specifies the comparison matrix $"diag"(eta/3,eta/3,-2eta/3)$ at its marked rotation zero. Its diagonal product is $-2 eta^3/27$. At $eta=-1/8,0,1/8$ the determinants are $1/6912,0,-1/6912$. Once the finite implication is proved and the physical correspondence established, either nonzero sign would exclude a smooth single-pair representation at that point. The zero member passes this necessary test. Constructing potentials from a singular derivative remains a separate question. Applying the test to measured light exchanges also requires a located zero and a bound on the full derivative.

== Scope of the formal check <checked-scope>

The portable specification and the isolated theorem-type export agree on all ten inputs and both hypotheses. Their eight shared module declarations have identical exported rows. The portable source contains definitions and a proposition. The surrogate has one explicit placeholder for type export. Proof submission and a fresh kernel replay remain separate. The companion #raw("target-handoff.json") indexes the portable Lean source, exact controls and native export records. From the project root it is in

#text(size: 8.1pt, font: "DejaVu Sans Mono")[Verification/affine-clock-lift-correspondence/\
TASK-20261205-BEB6E71F/formal-target/]

#bibliography("references.bib", style: "apa", title: none)
