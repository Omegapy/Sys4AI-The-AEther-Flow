#set document(title: "Can a regular flow determine a spacetime light cone?")
#set page(paper: "a4", margin: (left: 24mm, right: 24mm, top: 21mm, bottom: 21mm), numbering: "1")
#set text(font: "Libertinus Serif", size: 10.8pt)
#set par(leading: 0.63em, spacing: 0.78em)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 16.5pt)
#show heading.where(level: 2): set text(size: 12.5pt)
#set math.equation(numbering: none)

#text(size: 22pt, weight: "bold")[Can a regular flow determine a spacetime light cone?]
#linebreak()
#text(size: 10pt)[Æther-Flow research programme · 29 November 2026 · Research edition 2]

*Abstract.* A smooth vector field gives a trajectory and its parameter through each regular point. Could it also select the null directions that general relativity assigns to that event? We ask for one Lorentzian conformal class on the same tangent space, compatible with every local symmetry of the source. A volume-preserving stretch fixes a uniform flow and a normalized clock covector, yet no nonsingular real bilinear form transforms conformally under it. Local rectification carries this obstruction to every regular bare-flow germ. With an added clock or volume, the homogeneous example excludes a rule on any admitted class containing it. Given a clock covector normalized to one on the flow, a positive spatial metric on its kernel and a positive conversion speed, we construct a Lorentz metric. Two Lean proofs check the row argument and its literal real-matrix form. The geometric argument and its physical reach are given below.

= From ordered change to a geometric question <original-source-and-natural-target>

The Æther-Flow proposal starts with a smooth four-dimensional manifold of events and an intrinsic order of change. The order currently has no specified mathematical type. We test one addition by representing it with a smooth, parametrized, nowhere-zero vector field $X$ on a real four-manifold $M$. This is a candidate interpretation. The separately adopted general-relativistic benchmark motivates the target. Its metric and its dynamics do not enter the source assumptions.

At each $p ∈ M$ the target is one class $[g_p]$ of real symmetric forms of signature $(-,+,+,+)$ on $T_p M$. Two representatives differ by a positive scalar at $p$. The nonzero vectors with $g_(p) (v,v)=0$ form the associated light cone. A smooth assignment would provide these classes compatibly on neighborhoods. It need not set an absolute time or length scale. We impose no causal character on $X$.

A local isomorphism $F$ of two source neighborhoods carries $X$ to $X'$ and preserves all supplied fields there. Naturality requires $F^* [g']=[g]$. At a fixed point of a source automorphism, its derivative $A$ must preserve the assigned class. In a basis this gives $A^T H A=lambda H$ with $lambda>0$, where $H$ represents $g_p$. The factor may depend on the point and the transformation. Passive coordinate covariance describes how the components of an already chosen form change. Here two descriptions of the same source must lead to one form up to scale, so active symmetries impose an additional test.

#pagebreak()
= A stretch that the source cannot detect <regular-flow-homogeneous-obstruction>

Use the ordered coordinates $(t,x,y,z)$ on $RR^4$ and set $X=partial_t$. When chosen, let the normalized clock covector be $tau=dif t$, so $tau(X)=1$, and the oriented volume be $Omega=dif t ∧ dif x ∧ dif y ∧ dif z$. The diagonal map
$ D=op("diag")(1,2,2,1/4) $
fixes the origin. Its first column preserves $X$, its first row preserves $tau$, and its determinant $1·2·2·(1/4)=1$ preserves $Omega$. Thus the same map is a source automorphism for the bare flow and for each of these optional enrichments. The three fields exist together without selecting a metric.

Suppose a nonsingular $H$ satisfies $D^T H D=lambda H$. Taking determinants gives $(det D)^2 det H=lambda^4 det H$. Nonsingularity permits cancellation. Positivity forces $lambda=1$. If $d_i$ denotes the $i$th diagonal entry of $D$, the $(i,j)$ entry on the left is $d_i d_j H_(i j)$. Only $d_0 d_0$ equals one. Every other entry, including every mixed time–space term, must vanish. The remaining form has rank at most one and cannot be Lorentzian.

== A second route through the rows <weight-check>

Allow an arbitrary real multiplier and an arbitrary real matrix. A nonzero entry needs $d_i d_j=lambda$ by cancellation. The three distinct sets of available weights are
$ W_t={1,2,1/4}, quad W_x=W_y={2,4,1/2}, quad W_z={1/4,1/2,1/16}. $
Only $2$ is common to the first two sets, and it is absent from $W_z$. Thus at least one row vanishes for every real $lambda$, and the determinant is zero. Rank at most one was specific to unit scale. At $lambda=4$ the middle two-by-two block can have rank two.

A different source-preserving stretch tests what causes the failure. For $A=op("diag")(1,2,1/2,1)$, put ones in $H_(t t)$, $H_(z z)$, $H_(x y)$ and $H_(y x)$, and zeros elsewhere. Each occupied position has weight one. The middle block has eigenvalues $+1$ and $-1$, while the outer diagonal entries are positive. This Lorentz form obeys $A^T H A=H$. It is the incompatible row weights of the chosen $D$ that defeat selection.

#pagebreak()
= Every bare-flow germ and one enriched example <regular-flow-locality>

A germ specifies the source on arbitrarily small neighborhoods of an event. Fix a regular point $p$. Through $p$ choose a three-dimensional slice transverse to $X$. Send a parameter $s$ and a point $q$ of the slice to $Phi_(s) (q)$, where $Phi$ is the local flow of $X$. At $(0,p)$ the derivative takes the parameter direction to $X_p$ and the slice directions to themselves. Transversality makes that derivative invertible. The inverse-function theorem produces local coordinates, and the local composition law $Phi_(s) (Phi_(u) (q))=Phi_(s+u) (q)$ makes the field $partial_s$ throughout the chart. Smoothness and the composition law hold on the domain of the local flow @kolar1993[§3.7].

Choose the coordinates to put $p$ at the origin. Conjugate the stretch $D$ through this chart and restrict the domain until its image also lies in the chart. The resulting local isomorphism fixes $p$, preserves the whole vector field and acts on its tangent space by a conjugate of $D$. A conformal form there would pull back to the excluded matrix. This gives an obstruction at *every regular bare-flow germ*. It also applies if a proposed local rule examines derivatives of the vector field, since the isomorphism preserves the entire germ.

For a clock, a volume, or both, a universal rule must apply in particular to the uniform example on page 2. That one example already excludes it. This argument has a different quantifier from the bare-flow result. For instance, the smooth covector $tau=dif t+x dif y$ remains normalized on $partial_t$, but pulling it back by $D$ gives $dif t+4x dif y$. An individual nonuniform enriched germ can lose the symmetry used above.

== Measurements that do suffice <spatial-ruler-control>

Supply $tau$ with $tau(X)=1$, a smooth positive definite spatial form $h$ on the three-plane bundle $E=ker tau$, and a speed $c>0$, constant or a smooth scalar field. The projection along the flow is $P v=v-tau(v)X$. Indeed $tau(P v)=tau(v)-tau(v)tau(X)=0$, $P X=0$, and $P e=e$ for $e ∈ E$. The decomposition $v=tau(v)X+P v$ is unique. Define
$ g(v,w)=h(P v,P w)-c^2 tau(v)tau(w). $
On the flow line $g(X,X)=-c^2$. On $E$ the form equals $h$, and $g(X,e)=0$. The direct sum therefore has one negative and three positive directions. Smooth inputs give a smooth metric even if $E$ does not integrate to spatial slices. If $tau(v)$ has time units and $h(P v,P v)$ length squared, $c$ carries length per time and both terms have the same units.

#pagebreak()
= Which data fix the cone? <equal-volume-different-cones>

For a source isomorphism with derivative $A$, preservation of $X$ and $tau$ gives $P' A v=A v-tau'(A v)X'=A P v$. Preservation of $h$ on $E$ and of the scalar $c$ then gives $g'(A v,A w)=g(v,w)$. The construction on page 3 thus defines a natural metric for these augmented data. It returns the metric specified by that formula. No classification of all possible augmented rules is needed.

Volume alone cannot supply the missing rule for lengths in different directions. Keep $X=partial_t$, $tau=dif t$ and $c=1$. Choose spatial rulers with matrices $op("diag")(1,1,1)$ and $op("diag")(4,1/4,1)$. Each has determinant one, so both have the same oriented spatial volume and the two spacetime metrics have determinant $-1$. On the same vector $v=(1,1,0,0)$ their squared intervals are $-1+1=0$ and $-1+4=3$. Changing a ruler changes which vectors are null while the clock and volume agree. An independently prescribed $Omega$ need not equal the metric volume. Taking $h$ to be four times the Euclidean spatial metric gives metric-volume density $sqrt(4^3)=8$ at $c=1$.

== Which signal and which clock? <physical-and-process-limits>

The formula assigns a geometric cone. Identifying its rays with physical light requires an equation for disturbances whose characteristics have that cone. Calibrated clock readings additionally require a material system and a coupling relating its accumulated time to the geometry. A positive conformal class alone leaves proper-time scale undetermined. Recovering Einstein dynamics requires an equation for the metric and its coupling to matter.

An acoustic metric illustrates how a physical identification can be made. In Visser's irrotational, inviscid, barotropic Newtonian fluid, linearized velocity-potential disturbances obey an effective wave equation. Its metric involves background spatial geometry, fluid density, bulk velocity and sound speed. Equations (3) and (4) of the Introduction state the result, and section 2 derives it @visser1998. The derivation identifies the sound mode that senses this geometry. It supplies a physical comparison for the added data in our construction. A common cone for different signals, an operational Æther-Flow clock, gravitational dynamics and the reverse inference from GR to an underlying ontology each require further work.

#pagebreak()
= What the formal proofs and checks cover <generic-nonzero-row-check>

The finite Lean theorem takes a type of scalars $R$, a chosen zero, a binary operation $m$ and an injective map $iota$ from natural numbers to $R$. It assumes that if $v$ is nonzero and $m(a,v)=m(b,v)$, then $a=b$. The array $H$ has four labelled rows and columns, each row containing a nonzero entry. Write $k=(4,8,8,1)$. If every entry satisfies $m(iota(k_i k_j),H_(i j))=m(mu,H_(i j))$ for a common $mu ∈ R$, cancellation and injectivity force one integer weight common to all rows. Their sets are sixteen times the sets on page 2 and have empty intersection. This theorem has 95 reachable declarations and zero logical axioms in the checked export of 127 declarations.

== Literal real matrices <real-matrix-congruence-obstruction>

The real theorem takes a $4 times 4$ matrix $G$ and any real $lambda$. Assuming $det G ≠ 0$ and $D^T G D=lambda G$ leads to a contradiction. A zero row would force the determinant to vanish, so every row has a nonzero entry. Diagonal multiplication gives $d_i d_j G_(i j)=lambda G_(i j)$. Multiplying by sixteen gives the finite theorem's hypotheses over the reals with $k_i=4d_i$ and $mu=16lambda$. The proof checks the index conversion between four labels and four matrix indices, the real embedding of natural numbers and cancellation. The identity matrix realizes nonsingularity alone. A matrix with only $G_(t t)=1$ realizes congruence alone at $lambda=1$.

== Dependency checks and independent evidence <real-trust-correction>

The first real proof compiled and passed a fresh Lean kernel replay. The proof directly referenced eleven imported library declarations outside the first frozen inventory. A separate owner authenticated these declarations and their dependencies using the original trusted template. The expanded inventory retained all 9,174 original rows and added 657 rows in total, including the eleven direct references. The unchanged proof then compiled again and its 9,770 reachable declarations matched the expanded inventory under the frozen statement. A fresh kernel replay passed. The only logical axioms were classical choice, propositional extensionality and quotient soundness. The geometric transport and ruler construction on page 3 have separately reviewed written proofs.

The project supplied the diagonal witness before two AI investigators independently developed their arguments. Two other agents reviewed the candidates separately. Two exact rational programs found no surviving determinant permutation at any of the six possible weights. They also tested the reciprocal stretch, equal-volume rulers and covariance of the augmented metric. The human set the broader question about general relativity and authorized the autonomous research programme. The Project Director selected this particular regular-flow study. This one study records the corrections and checks the team performed. A general reliability claim would require further cases and a controlled comparison.

The accompanying folder contains `verify_weights.py`, `verify_geometry.py`, both Lean modules under `lean/AEtherFlow/Countermodels/`, and a `README.md` with reproduction instructions and exact proof records.

#bibliography("references.bib", style: "apa")

