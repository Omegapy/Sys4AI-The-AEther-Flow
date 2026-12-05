#set document(title: "The sign of the magnetic compression numerator")
#set page(paper: "us-letter", margin: (x: 0.86in, top: 0.75in, bottom: 0.7in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(justify: false, leading: 0.58em)
#set heading(numbering: none)
#align(center)[#text(size: 21pt, weight: "bold")[The sign of the magnetic compression numerator] \
#text(size: 10.5pt)[Independent mathematical specification · 4 December 2026]]
#v(0.4em)

An affine matter model assigns a squared speed to a constrained compression of a magnetic background. Part of the sign calculation reduces to the sign of a scalar numerator. This note states the precise real-algebra problem and reports which parts Lean has checked. A proof of the proposed sign remains open in this specification.

== The proposed inequality
Let $P$ and $eta$ be dimensionless real parameters obeying
$ 1 <= P <= 7/6, quad 0 < eta <= 1. $
For these inputs define the following four quantities. The subscripts below name the closed expressions supplied by the constitutive law.
$ z &= (2 (P^2 - 1))/(1 + P^2)^2, & quad
  f &= (1-eta)(4 P^3)/(1+P^2)^2 + eta (1+z), \
  f_z &= (1-eta) P + eta, & quad
  f_(z z) &= ((1-eta)(1+P^2)^3)/(4 P (3-P^2)). $
The target is strict positivity of the following expression for *every* allowed parameter pair.
$ N(P,eta) = f_z^2 (f - z f_z) - f f_(z z) (f - 3 z f_z) > 0. $
The four interval inequalities suffice to interpret ordinary division everywhere in this statement. In particular $1+P^2 >= 2$ and $3-P^2 >= 3-(7/6)^2=59/36>0$, while $P>=1$. The sign of $N$ appears only as the conclusion.

== What the boundaries check
At $P=1$ the expressions give $z=0$, $f=f_z=1$ and $f_(z z)=1-eta$. Thus $N(1,eta)=eta$. The missing endpoint $eta=0$ matters at this edge. At $eta=1$ one has $f=1+z$, $f_z=1$ and $f_(z z)=0$, which gives $N=1$. An interior example verifies that both intervals can be satisfied strictly. Evaluating the five expressions at $(P,eta)=(13/12,1/2)$ gives $N=frac(93359375, 189057024)$. These exact substitutions test the specification at selected points.

The physical formula is $c_m^2=-z^2 N/(M E)$, where $M E$ denotes a denominator determined by the model. If its separate positivity and the proposed numerator theorem hold, then $c_m^2<0$ for $1<P<=7/6$. At $P=1$ the factor $z^2$ vanishes, giving zero under the same denominator condition. Deriving this speed for an admissible constrained perturbation requires the field equations and an independent physical argument.

#pagebreak()
#text(size: 18pt, weight: "bold")[What the independent specification fixes]
#v(0.3em)

The Lean declaration accepts two real numbers followed by four named hypotheses in the displayed order. The five local definitions carry the formulas on page 1. Lean elaborated the statement and the qualified exporter serialized its exact type. The theorem body contains one deliberate placeholder so that a separate author can supply and check a proof against the same type.

The baseline imports real arithmetic, ordered fields and standard proof tactics for polynomial normalization, denominator clearing and numeral arithmetic. The second module uses the identical imports and defines nothing. Independent full exports give 5,909 reachable imported declarations in both views. Their structural records agree byte for byte. Lean also generated three local lemmas to interpret the numerals 2, 3 and 4. Their conclusions express only a lower bound of two on those natural number literals.

The imported foundation uses propositional extensionality, classical choice and quotient soundness. The proposed policy admits these three axioms and excludes placeholders and compiler-evaluated axioms from a completed proof. A later proof must pass the kernel recheck, structural comparison, complete dependency audit and separate scientific assessment.

The full statement export contains 5,918 rows and about 218 million bytes. Its largest row occupies 8,019,901 bytes including the line terminator. The reader accepts at most 8,388,608 bytes per row. This establishes capacity for the statement and its present imports. A proof can introduce different dependencies or a larger proof body and requires a fresh measurement.

== Reproducing the checks
The editable carrier is #raw("type-carrier/AEtherFlow/Finite/MagneticCompression.lean"). The theorem is #raw("numerator_pos"). The sibling file #raw("library-audit/AEtherFlow/Finite/MagneticImports.lean") contains the independent import list. The local companions #raw("elaborated-type.json") and #raw("structural-comparison.json") retain the typed expression, recorded limits, run measurements and comparison.

The standard-library Python file #raw("check-controls.py") reproduces the endpoint and interior values using exact fractions. The recorded question and source model are in #raw("scientific-inputs/"). The target tests algebra within the supplied affine family. Its physical premises, optical comparison, observations and the origin of the affine laws in the source ontology remain separate questions.
