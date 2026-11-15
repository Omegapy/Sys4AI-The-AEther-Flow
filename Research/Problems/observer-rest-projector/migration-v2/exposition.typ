#import "/aether-flow-ontology/publication/shared/paper.typ": paper, references
#show: paper.with(
  title: "Observer rest-space projector",
  subtitle: "Research draft · exact pointwise algebra in the adopted GR benchmark",
  short-title: "Observer projector",
  revision: "16 October 2026",
  abstract: [
    Let $V$ be a real vector space, $g$ a real bilinear form, and $c > 0$.
    If $g(u,u) = -c^2$, the map $P(v) = v + (g(u,v)/c^2) u$ satisfies
    $g(u,P(v)) = 0$ and $P(P(v)) = P(v)$ for every $v in V$.
    The first identity follows by cancellation using the normalization; the
    second uses the first. A concrete real product-space example satisfies the
    hypotheses and has a nonzero fixed vector. The checked result is pointwise
    algebra within the separately adopted General Relativity (GR) benchmark.
    It establishes no source-to-spacetime reconstruction, global spatial slicing,
    or general image-dimension theorem.
    <claim-abstract>
  ],
)

= Question and assumptions <claim-setup>

The observer rest-space construction separates directions relative to a chosen
observer in an already specified spacetime. The project's Geometry manuscript
uses this standard relativistic setting, citing @EllisVanElst1999. The present
pilot isolates two algebraic identities from that construction. It does not
formalize the entire geometric account or derive the adopted spacetime from the
Æther-Flow source proposal.

Take any real vector space $V$ and any real bilinear form $g: V times V -> bb(R)$.
Choose $c in bb(R)$ and $u in V$ with
$ c > 0, quad g(u,u) = -c^2. $ <eq-normalization>
For every $v in V$, define
$ P(v) := v + frac(g(u,v),c^2) u. $ <eq-projector>
The proof does not assume symmetry or nondegeneracy of $g$, finite dimension,
a connection, or field equations. In particular, the order $g(u,v)$ is fixed;
the argument never exchanges the two slots. The positive-$c$ hypothesis ensures
that division by $c^2$ is legitimate. These are imported benchmark assumptions,
not additional laws for the unresolved source ontology.

= Orthogonality <claim-orthogonal>

Under @eq-normalization, the first identity is
$ g(u,P(v)) = 0 quad "for every" v in V. $ <result-orthogonal>
Bilinearity in the second slot expands the left-hand side of this statement.
Substituting the normalization then gives
$
  g(u,P(v)) &= g(u,v) + frac(g(u,v),c^2) g(u,u) \
            &= g(u,v) - frac(g(u,v),c^2)c^2 = 0.
$ <eq-cancellation>
Thus the component added along $u$ cancels the pairing with $u$. Here
"orthogonal" means precisely the ordered equation $g(u,P(v))=0$; no
positive-definite spatial metric is inferred for a general bilinear form.

#pagebreak()

= Idempotence <claim-idempotent>

Applying @eq-projector again and using @result-orthogonal yields
$
  P(P(v)) &= P(v) + frac(g(u,P(v)),c^2) u \
          &= P(v).
$ <result-idempotent>
This is idempotence: once the map has been applied, a second application leaves
the result unchanged. The second proof depends on the first identity with the
same $V,g,c,u,v$ and the same normalization. No stronger hypotheses are added.

= A concrete admissible example <claim-witness>

The hypotheses are realized by $V = bb(R) times bb(R)$ with
$ g(x,y) = -x_1 y_1 + x_2 y_2, quad c = 1, quad u = (1,0). $ <eq-witness>
Real addition and multiplication make this form bilinear in both arguments.
Its value on $u$ is $g(u,u)=-1=-1^2$, and $1>0$. For $v=(a,b)$ the definition
therefore reads
$ g(u,v)=-a, quad P(a,b)=(0,b), quad P(0,1)=(0,1). $ <eq-witness-fixed>
The fixed vector $(0,1)$ is nonzero because its second coordinate is $1$.
The formal source checks the admissibility and fixed-vector equality; the
current scientific review also checks this explicit nonzero-vector argument.
This two-dimensional example witnesses consistency of the selected hypotheses.
It supplies no theorem about the image dimension for arbitrary $V$.

= Interpretation, units, and limits <claim-interpretation>

In the intended GR interpretation, $u$ is an observer velocity and the
normalization follows the timelike sign convention. The historical Geometry
account uses signature $(-+++)$ and length-valued coordinates, so $u$ and $c$
have velocity dimensions. In that convention the factor $g(u,v)/c^2$ has the
units needed for its product with $u$ to be added to $v$. The formal statement
uses real scalars and vector operations; it has no dimensional type system and
does not verify a clock or measurement law. The concrete example uses normalized
algebraic values, not measured physical quantities.

#block[
  The established result is exact and pointwise. There is no approximation,
  selected spacetime solution, boundary condition, or evolution equation in
  these two identities. Neither identity proves global hypersurface
  orthogonality, a universal image dimension, a positive-definite spatial metric,
  or gravitational dynamics. The source-order placeholder remains untyped;
  identifying it with the observer velocity would add an unsupported premise.
] <claim-limits>

#block[
  The two Lean theorem exports and their current formal acceptance record
  support @result-orthogonal and @result-idempotent under the stated hypotheses.
  The accompanying results register and correspondence record identify their
  exact versions and the existing independent scientific review. This local benchmark
  result and its draft delivery leave the nine-paper migration and
  source-to-GR recovery open.
] <claim-conclusion>

#references()
