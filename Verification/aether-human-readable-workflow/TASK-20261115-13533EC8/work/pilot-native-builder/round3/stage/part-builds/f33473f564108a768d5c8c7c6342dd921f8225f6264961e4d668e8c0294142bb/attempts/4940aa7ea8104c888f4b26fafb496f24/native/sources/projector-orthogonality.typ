= Question and assumptions <claim-setup>

At a single spacetime point, a chosen observer's velocity sets a direction
against which other directions can be compared. The Geometry manuscript uses
this construction in the standard relativistic setting described by
@EllisVanElst1999. Here the question is what follows once we supply a bilinear
pairing and normalize the observer's velocity. In particular, what correction to
$v$ makes its pairing with $u$ vanish, and what happens when the same correction
rule acts again?

Take any real vector space $V$ and any real bilinear form
$g: V times V -> bb(R)$. Bilinearity means that the form is linear in each
argument with the other held fixed. Choose $c$ in $bb(R)$ and $u$ in $V$ with
$ c > 0, quad g(u,u) = -c^2. $ <eq-normalization>
For any $v$ in $V$, use $g(u,v)$ to set the size of the correction along $u$:
$ P(v) := v + frac(g(u,v),c^2) u. $ <eq-projector>
Positivity of $c$ makes $c^2$ nonzero. The assumptions allow arbitrary
dimension and bilinear forms, including ones that lack symmetry or are
degenerate. Throughout, $u$ stays in the first slot. The source of these
premises is the separately adopted general relativity (GR) benchmark. Their
reconstruction from the Æther-flow proposal is an open question.

= Ordered orthogonality <claim-orthogonal>

The target is an exact equality for every input:
$ g(u,P(v)) = 0 quad "for every" v in V. $ <result-orthogonal>
Expand $g(u,P(v))$ by linearity in the second slot. In the correction term the
pairing is $g(u,u)$, so its negative normalization supplies the opposite sign:
$
  g(u,P(v)) &= g(u,v) + frac(g(u,v),c^2) g(u,u) \
            &= g(u,v) - frac(g(u,v),c^2) c^2 = 0.
$ <eq-cancellation>
The last equality uses $c^2 != 0$. Here _orthogonal_ means that the ordered
pairing with $u$ in the first slot vanishes. The same ordered pairing also
sets the coefficient of the correction when $P$ acts a second time.

= A real witness <claim-witness>

Take $V=bb(R) times bb(R)$ and choose the form and parameters
$ g(x,y) = -x_1 y_1 + x_2 y_2, quad c = 1, quad u = (1,0). $ <eq-witness>
With either argument held fixed, this coordinate expression is linear in
the other. The form has $g(u,u)=-1=-1^2$ and the chosen $c$ is positive. For
$v=(a,b)$, the pairing is $-a$, so the correction changes the first coordinate
to zero and leaves the second coordinate $b$ unchanged:
$ g(u,v)=-a, quad P(a,b)=(0,b), quad P(0,1)=(0,1). $ <eq-witness-fixed>
The second coordinate of $(0,1)$ is $1$, so this fixed vector is nonzero.
The example realizes the premises and the fixed-vector equality in a
normalized algebraic model. The general image dimension is outside the
scope of this example.

The retained Lean evidence checks the ordered identity and the witness
admissibility and fixed-vector equalities. The retained scientific review
also covers the explicit nonzero-vector argument. Part 2, Section 1 uses
the general ordered identity to establish idempotence.
