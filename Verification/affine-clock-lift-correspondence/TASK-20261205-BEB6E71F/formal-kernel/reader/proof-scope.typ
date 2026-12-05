#set document(title: "The derivative at a weighted Clebsch zero")
#set text(font: "Libertinus Serif", size: 11.5pt, lang: "en", region: "US", fallback: false)
#show math.equation: set text(font: "New Computer Modern Math")
#set par(leading: 0.65em, spacing: 0.68em, justify: false)
#set page(paper: "us-letter", margin: (x: 0.88in, top: 0.78in, bottom: 0.74in),
  header: [#text(size: 9pt, fill: rgb("#39545b"))[Æther-Flow · Affine clock lifts]],
  footer: context [#text(size: 9pt, fill: rgb("#39545b"))[Finite proof note · 5 December 2026 #h(1fr) #counter(page).display("1") / 2]])
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 22pt, weight: "semibold", fill: rgb("#203941"))
#show heading.where(level: 2): set text(size: 14.5pt, weight: "semibold", fill: rgb("#203941"))
#show raw: set text(font: "DejaVu Sans Mono", size: 8.2pt)

= The derivative at a weighted Clebsch zero <weighted-proof>

Can a rotation field represented by one smooth pair of scalar potentials vanish at a point and still vary independently in all three spatial directions? Its three derivative columns must span at most a plane. This gives a local test for a proposed clock representation in rotating dust @clock-study.

== The field and its first derivative <finite-statement>

Work in one oriented three-coordinate volume chart. At the marked point let $a$ and $b$ be the component triples of covectors. For a pair of smooth potentials $s,t$, these are the components of $d s$ and $d t$. Write $C=a times b$, where the first component is $a_2 b_3-a_3 b_2$ and the others follow cyclically. A scalar weight $w$ includes the chosen volume conversion, giving $X=w C$. The pairing $n dot u$ below evaluates a covector on a vector in these coordinates.

Let $A_i,B_i$ be the first derivatives of $a,b$ along coordinate direction $i$, and let $g_i$ be the corresponding derivative of $w$. Differentiating all three factors gives
$ D_i=g_i C + w (A_i times b + a times B_i), quad i=1,2,3. $ <columns>

The theorem is exact for every real $w$, every pair of real triples $a,b$, all three $g_i$ and all six derivative triples $A_i,B_i$. Its two hypotheses are $w != 0$ and $X=0$ at the point. The conclusion is $det(D_1,D_2,D_3)=0$, with the three vectors as columns. Gradients of smooth potentials supply symmetric Hessian data, but the algebra covers arbitrary derivative triples.

== Why the columns share a plane <proof>

Since $w != 0$, canceling $w$ in each component of $X=0$ gives $C=0$. Alternation makes $a dot C$, $b dot C$, $a dot (a times B_i)$ and $b dot (A_i times b)$ vanish. Exchanging two entries in the remaining scalar triple products changes their sign. Applying these identities to each column gives
$ a dot D_i = -w A_i dot C, quad b dot D_i = -w B_i dot C. $ <annihilators>

At the zero, both right sides vanish. If either $a$ or $b$ is nonzero, choose it as $n$. Each $D_i$ lies in the two-dimensional kernel of $n$. For the coordinate identity checked in Lean, write $D$ for the matrix of columns and $H_(j i)$ for the cofactor of its entry in row $j$ and column $i$. Expanding the determinant gives
$ n_j det(D) = sum_(i=1)^3 H_(j i) (n dot D_i). $ <cofactor-identity>
All three pairings on the right vanish. Some component $n_j$ is nonzero, forcing the determinant on the left to vanish. If both covectors vanish, the product rule gives $D_i=0$ directly.

#pagebreak()
== A zero of rank two <rank-two-example>

The plane bound is attained. Around the origin take the smooth functions
$ s=x+2y+3z, quad t=2s+(x^2+y^2+z^2)/2, quad w=3+x-y+2z. $
The weight varies and stays positive near the origin. At the origin $a=(1,2,3)$ and $b=2a$, so $X=0$. The Hessian of $s$ is zero and the Hessian of $t$ is the identity. Consequently $D_i=3(a times e_i)$ for the three coordinate basis vectors $e_i$. The columns are
$ D_1=(0,9,-6), quad D_2=(-9,0,3), quad D_3=(6,-3,0). $ <witness-columns>

Their first two rows and columns have minor $81$. Together with the zero determinant, this gives rank exactly two. Differentiating the polynomial field along each coordinate line with exact rational arithmetic reproduces all three columns. The independent referee also verified a different smooth polynomial example.

The hypotheses matter. With $s=x+x z$, $t=y+y z$ and $w=1+z$, direct differentiation at the origin gives $X=(0,0,1)$ and derivative determinant $3$. This example removes the zero. In the rank-two example above, replacing only $D_3$ with $(1,2,3)$ gives determinant $378$. That substitution violates the derivative formula.

== Interpreting a signed comparison <comparison>

Suppose a separate calculation establishes a marked zero with derivative $K="diag"(eta/3,eta/3,-2eta/3)$. Its determinant is $-2eta^3/27$. Either sign of nonzero $eta$ makes $K$ invertible, excluding a smooth single-pair representation with nonzero weight near that point. At $eta=0$ the determinant test passes. Existence of a representation then requires more information. Applying this test to a physical flow also requires the link between its rotation field and $X$, the location of the zero, and the full derivative. Spacetime evolution and clock or light measurements require separate evidence.

== What Lean and the referee checked <verification>

The theorem has the independently frozen type, and the eight lower definitions match their frozen versions. The qualified kernel replayed the compiled module. Its dependency closure uses only `propext`, `Classical.choice` and `Quot.sound`. The Director reproduced the result from the portable source, and a separate referee approved the theorem’s scope and verified that smooth data satisfy its hypotheses. The formal statement concerns finite, pointwise coordinate algebra.

From this note’s folder, #raw("../final-handoff.json") identifies the official check and review records. The editable proof is #raw("ClockLiftCorrespondence.lean") in #raw("../lean-v4/AEtherFlow/Finite/").

#bibliography("references.bib", style: "apa", title: none)
