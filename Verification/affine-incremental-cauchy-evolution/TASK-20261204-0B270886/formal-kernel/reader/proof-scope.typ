#set document(title: "A cubic identity for a wave block coupled to density")
#set page(paper: "us-letter", margin: (x: 0.87in, top: 0.65in, bottom: 0.76in),
  footer: context align(right, text(size: 9pt, fill: rgb("#485059"))[Coupled symbol · Formal proof note · #counter(page).display() / 2]))
#set text(font: "Libertinus Serif", size: 11.4pt)
#set par(leading: 0.51em, spacing: 0.72em)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 23pt)
#show heading.where(level: 2): set text(size: 15.2pt)
#let ink = rgb("#214960")
#let result(body) = block(width: 100%, inset: (x: 10pt,y: 6pt), fill: rgb("#f1f5f6"), stroke: (left: 1.6pt + ink), body)
#text(size: 10pt, fill: ink)[Affine local evolution · Finite principal symbol · Proof note 1]
= A cubic identity for a wave block coupled to density <question>

How does a density perturbation affect the directional propagation matrix of a wave block? Hold the coefficients at one point and choose an ordered spatial basis. The following identity applies to every value of the real coefficients. Its proof explains why the density coupling can change the state even though its coefficient drops out of the annihilating polynomial.

== The five coordinates <symbol>
Let $v=(p,s,d)$, with real momentum $p$, spatial covector coordinates $s in RR^3$, and real density perturbation $d$. The triples $n,b,L in RR^3$ and scalars $h,c in RR$ are arbitrary. A dot denotes the sum of the three coordinate products. Put $a=b dot n$ and $q=L dot n$. Define the linear map
$ A(p,s,d) = (h p+L dot s+c d, space (p+b dot s)n-a s, space -a d). $
Multiplication of a triple by a scalar and addition of states act coordinate by coordinate. The algebra fixes no physical units or metric. Applying it to dimensional field variables requires the coefficient identifications of that reduction.

#result[For every state, let $u=(A+a I)v$ with $I$ the identity. Then
$ A^2 u=h A u+q u. $
Thus $(A^2-h A-q I)(A+a I)=0$ on all five coordinates.] <identity>

== The shift eliminates the density coordinate <shift>
Write $W(x,y)=(x,y n,0)$. Adding $a v$ cancels both the spatial term $-a s$ and the density term $-a d$. The shifted state is $u=W(m,t)$ with
$ m=(h+a)p+L dot s+c d, quad t=p+b dot s. $
The forcing $c d$ survives in $m$. From here on the density coordinate stays zero. Contraction with $L$ gives $L dot (y n)=q y$, and contraction with $b$ gives $b dot (y n)=a y$. The spatial entry of $A W(x,y)$ reduces to $(x+a y)n-a(y n)=x n$. Therefore
$ A W(x,y)=W(h x+q y,x). $

#pagebreak()
== Two wave coefficients give the quadratic <quadratic>
On the states $W(x,y)$ the preceding formula represents the action by $C(x,y)=(h x+q y,x)$. A second application gives
$ C^2(x,y)=(h(h x+q y)+q x, space h x+q y)=h C(x,y)+q(x,y). $
Since $W$ is linear in $x,y$, this equality carries back to the state space. Every shifted input has the form $W(m,t)$, proving the cubic. The proof never divides by a component of $n$ or by a root difference. At $n=0$ the parameterization can lose rank, and the same equality still holds.

== An oblique input and a transverse control <witness>
Take $n=(1,-2,1)$, $b=(1,1,0)$, $L=(2,-1,0)$, $h=3$ and $c=2$. For $v=(2,-1,2,3,3)$ in the order $(p,s_1,s_2,s_3,d)$, we obtain $a=-1$, $q=4$ and $c d=6$. Integer matrix multiplication gives
$ u=(6,3,-6,3,0), quad A u=(30,6,-12,6,0), $
$ A^2 u=h A u+q u=(114,30,-60,30,0). $
Now add $d (2,1,0)$ to the spatial output of $A$. This direction has zero contraction with $n$. Recomputing the two sides for the altered map and its own shifted state gives a left-minus-right residual of $(45,-45,0,-9,0)$. The extra density force takes the shifted state outside the wave-coordinate construction used above.

== Root conditions and physical scope <scope>
The scalar polynomial has transport root $-a$ and wave roots $(h plus.minus sqrt(h^2+4q))/2$ when $h^2+4q >= 0$. All three are real and distinct precisely when $h^2+4q>0$ and $a^2+h a-q != 0$. These extra conditions hold for the example, with roots $1,-1,4$. They are unnecessary for the polynomial identity. Deducing a physical speed gap requires linking the coefficients to the metric and material motion for a nonzero covector on a spacelike slice. Nonlinear existence, uniqueness, gauge propagation, breakdown at a fold, and recovery of general relativity from the original source ontology need separate arguments.

#text(size: 9.8pt)[*Reproducing the check.* From the proof package, see #raw("lean-v2/AEtherFlow/Finite/CauchyEvolution.lean") (lines 45–113), #raw("witness.py"), and #raw("evidence-c80c71d6655c/current-formal-check.json"). The declaration agrees with the frozen type. The offline kernel replay used only #raw("propext"), #raw("Classical.choice"), and #raw("Quot.sound") as foundational axioms. The independent referee approved the scientific scope and its witness.] <evidence>
