// The ordered algebra and its Lorentzian application in both Geometry reading paths.
#let ordered-projector-algebra = [
#set math.equation(numbering: none)
#metadata(none) <task019-projector-setup>
How can a chosen observer direction determine the spatial part of a vector at one event?
Start with a real vector space $V$ and a real bilinear form $g: V times V -> bb(R)$.
Choose a positive real $c$ and $u in V$ with $g(u,u)=-c^2$. For every $v in V$, add a multiple of $u$ with coefficient fixed by the ordered pairing:
$ P(v) = v + frac(g(u,v), c^2) u. $
The typed definition itself has no sign or normalization hypothesis. In this argument $c>0$ gives $c^2 != 0$. The form may be degenerate or nonsymmetric, and $V$ can have arbitrary dimension. The observer direction occupies the first slot throughout the algebra.

#metadata(none) <task019-projector-cancellation>
Linearity in the second slot gives two terms. The normalization makes the second term the negative of the first:
$
  g(u,P(v)) &= g(u,v) + frac(g(u,v), c^2) g(u,u) \
            &= g(u,v) - frac(g(u,v), c^2)c^2 = 0.
$
Here orthogonality means exactly $g(u,P(v))=0$.

#metadata(none) <task019-projector-idempotence>
Apply the same map with $P(v)$ as input. With the same $g$, $c$ and $u$, the correction coefficient is now zero:
$ P(P(v)) = P(v) + frac(g(u,P(v)), c^2) u = P(v). $
This is idempotence. The first application puts the vector in the kernel of the ordered covector $g(u,-)$, and a second application leaves it there.

#metadata(none) <task019-projector-witness>
For an algebraic example take $V=bb(R)^2$, $g(x,y)=-x_1 y_1+x_2 y_2$, $c=1$ and $u=(1,0)$. The coordinate products are linear in either input with the other fixed, and $g(u,u)=-1=-c^2$. For $v=(a,b)$ the pairing is $-a$, giving $P(a,b)=(0,b)$. In particular $P(0,1)=(0,1)$, a nonzero fixed vector with second coordinate $1$. This normalized two-dimensional example realizes the algebraic premises.
]

#let ordered-projector-decomposition = [
#metadata(none) <task019-projector-decomposition>
The ordered definition directly gives $X=-(g(u,X) slash c^2)u+P(X)$. If $g(u,X)=0$, the correction vanishes and $P(X)=X$. Under $c>0$ and $g(u,u)=-c^2$, cancellation gives the inclusion of the image in $ker(g(u,-))$, and fixation gives the reverse inclusion. The split into a multiple of $u$ and a vector in this kernel is unique. Pairing any two such splits with $u$ makes their coefficients of $u$ equal, since $g(u,u)$ is nonzero. Subtracting the common term then makes their kernel vectors equal.
]

#let lorentzian-projector-setting = [
At an event $p$ in the adopted four-dimensional spacetime $M$, take $V=T_p M$ and let $g$ denote the symmetric nondegenerate metric $g_p$ of signature $(-+++)$. The chosen future-directed observer has four-velocity $u$ with $g(u,u)=-c^2$, where $c$ is the speed of light. In length-valued coordinates $g$ has dimensionless components. Then $g(u,v)$ has units of velocity times the units of $v$, and $g(u,v)u slash c^2$ has the units of $v$.
]

#let lorentzian-projector-tensor = [
#set math.equation(numbering: none)
#metadata(none) <task019-projector-tensor>
At this event let $u_(♭)(x)=g(u,x)$ be the observer covector. The covariant tensor in the display gives
$ h(x,v)=g(x,v)+frac(u_(♭)(x)u_(♭)(v),c^2)=g(x,P(v)). $
The last equality uses symmetry to replace $g(x,u)$ by $g(u,x)$. Nondegeneracy identifies $P(v)$ as the unique vector paired with $x$ to give $h(x,v)$. Thus raising the first index gives the mixed operator with components $h^(mu)_(nu)$. Substituting $v=u$ gives $P(u)=0$ and hence $h(x,u)=0$. Composing the mixed operator twice uses the idempotence of $P$.
]

#let lorentzian-rest-geometry = [
#metadata(none) <task019-projector-rank>
The covector $g(u,-)$ is nonzero since its value on $u$ is $-c^2$. In four dimensions its kernel has dimension three. In a basis of $u$ and three rest directions, $P$ annihilates $u$ and fixes the other three vectors, giving the mixed trace $0+1+1+1=3$.

#metadata(none) <task019-projector-positive>
In the pointwise Lorentz frame aligned with the observer, $u=(c,0,0,0)$ and the metric is diagonal with entries $(-1,1,1,1)$. A rest vector has zero time component because $g(u,x)=-c x^0$. On such vectors $h(x,x)=g(x,x)$ is the sum of the three squares, positive for every nonzero rest vector. The restriction uses the timelike observer and Lorentzian signature at the event.
]

#let ordered-projector-limits = [
#metadata(none) <task019-projector-limits>
The retained Lean checks for the two ordered identities concern exact real vector algebra. Rank, positive definiteness and the tensor interpretation use the separate hypotheses above. The tensor correspondence, rank, trace and signature arguments retain their own formal evidence and open verification duties. Global spatial slicing needs further geometric conditions. The metric and observer were supplied by the GR benchmark, and recovering them from the untyped Æther-flow source order remains open.
]

#let relative-velocity-at-event = [
#metadata(none) <task019-projector-relative>
For two normalized future-directed velocities at the same event, $Gamma=-g(u,w) slash c^2$ is positive. In the observer's Lorentz frame it equals $w^0 slash c$, with $w^0>0$. The relative velocity in the display is $v=P(w) slash Gamma$ and lies in the rest space. Pairing $w=Gamma(u+v)$ with itself eliminates the cross term and gives $-c^2=Gamma^2(-c^2+g(v,v))$. The rest-space norm satisfies $g(v,v)=h(v,v)$, so $0 <= g(v,v)=c^2(1-Gamma^(-2)) < c^2$. The positive time orientation fixes the square-root branch below.
]
