#set document(title: "The cubic target for a coupled wave and density symbol")
#set page(paper: "us-letter", margin: (x: 0.84in, y: 0.72in),
  footer: context align(right, text(size: 9pt, fill: rgb("#42474b"))[Target specification · #counter(page).display() / 2]))
#set text(font: "Libertinus Serif", size: 12pt)
#set par(leading: 0.58em, spacing: 0.80em)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 22pt)
#show heading.where(level: 2): set text(size: 16pt)
#let accent = rgb("#25495b")
#let note(body) = block(width: 100%, inset: (left: 10pt, right: 10pt, top: 7pt, bottom: 7pt), stroke: (left: 1.6pt + accent), fill: rgb("#f2f5f6"), body)
#text(size: 10pt, fill: accent)[Affine local evolution · Independent formal specification · Edition 1]
= The cubic target for a coupled wave and density symbol <question>
How does an advected density perturbation enter a five-component wave block? At a single point, with the principal coefficients held fixed, the proposed identity says that a cubic polynomial of its directional symbol annihilates every input state. This note specifies the proposition for an independent proof and gives two exact arithmetic controls. The universal proof is open at this handoff.

== The map in coordinates <symbol>
Choose an ordered spatial basis. For triples $x,y in RR^3$ write $x dot y = x_1 y_1 + x_2 y_2 + x_3 y_3$. This contraction pairs the displayed coordinates. The symbol takes a direction $n$, two coefficient triples $b,L$, and real scalars $h,c$. The state $v=(p,s,d)$ has wave momentum $p in RR$, a spatial covector $s in RR^3$, and density perturbation $d in RR$. Define $a=b dot n$ and $q=L dot n$. Then
$ A(p,s,d) =
  (h p + L dot s + c d, space (p+b dot s)n - a s, space -a d). $
All three components of the middle entry use the same coefficient $p+b dot s$. Thus $c d$ forces momentum, and the density component of the output is $-a d$. Addition and scalar multiplication of states act on all five entries independently.

== What the independent theorem must establish <target>
#note[For every $n,b,L in RR^3$, $h,c in RR$, and $v in RR times RR^3 times RR$, set $u=A v+a v$. The required equality is
$ A(A u) = h A u + q u. $]
In operator notation, the proposition is $(A^2-h A-q I)(A+a I)=0$, where $I$ is the identity on the five real coordinates. The two polynomial factors commute because both are polynomials in the same linear map. The claim includes $n=0$, repeated roots, and arbitrary real coefficients. Its exactness concerns a finite linear map. Applying the statement to dimensioned fields requires a common coordinate normalization for the five entries and the coefficients of their field equations.

#pagebreak()
== One oblique state and an altered map <controls>
Use $n=(1,2,-1)$, $b=(1,-1,2)$, $L=(2,1,1)$, $h=2$, and $c=3$. List states in the order $(p,s_1,s_2,s_3,d)$ and take $v=(1,1,0,1,2)$. This yields $a=-3$, $q=3$, and a density force $c d=6$. Direct evaluation gives
$ A v=(11,7,8,-1,6), quad u=(8,4,8,-4,0), $
$ A u=(28,8,16,-8,0), quad A(A u)=h A u+q u=(80,28,56,-28,0). $
At these coefficients the scalar polynomial is $(X-3)^2(X+1)$. The equality on this input therefore exercises a direction with nonzero components, nonzero density forcing, and a repeated root.

For the negative control add $e d$ to the spatial output of $A$ alone, where $e=(2,-1,0)$ and $e dot n=0$. Call the altered map $B$ and recompute $w=B v+a v$. Then $w=(8,8,6,-4,0)$. The left side $B(B w)$ is $(128,88,86,-52,0)$, whereas $h B w+q w$ is $(92,76,62,-40,0)$. The residual $(36,12,24,-12,0)$ disproves the same cubic for this altered block. The supplied script checks each application twice using the component formula and a separately assembled five-by-five matrix with integer entries.

== Formal and physical scope <limits>
The portable Lean file declares the real coordinates, operations, map, and a proposition. A second module adds a named theorem declaration with one marked placeholder solely to export its type. The qualified exporter gives the same expression tree for that theorem type and the portable proposition body. The placeholder must be absent from any accepted proof. The original source, equality evidence and raw native exports can be located through the companion files below.

For a physical interpretation with distinct characteristic speeds, the frozen question calls for a nonzero spatial covector, a spacelike slice, and timelike material motion. The algebra alone supplies no metric, hyperbolicity estimate, or control of derivatives. The correspondence with the nonlinear affine equations, gauge and constraint propagation, local Cauchy existence and the finite fold require separate arguments. The block is part of an explicitly added affine model. Recovery of general relativity from the original source assumptions remains open.

#text(size: 10pt)[*Offline companions.* The formal-target directory contains the portable Lean source at
#text(font: "DejaVu Sans Mono", size: 8.2pt)[portable/AEtherFlow/Finite/CauchyEvolution.lean]
(lines 6–43), the numeric witness in #raw("exact-controls.json"), and the structural comparison in #raw("typed-equality.json"). The manager's #raw("formal-symbol-question.json") (lines 3–11) fixes the mathematical input and physical scope.]
