# One axial sign change for every intermediate coupling

The regular magnetic chart connected to zero field contains one change in the sign of the axial compression speed squared for each strictly intermediate affine mixture. At lower magnetic bias the longitudinal density mode grows. At larger bias on the same chart its principal speed is real. At a fifty-fifty mixture the transition has the exact branch coordinate \(P=\sqrt{6}-1\). This is a prospective result for independent review of the coupling family. The full field variation, nondegeneracy test, realizable backgrounds and constrained principal mode come from the [source derivation](../derivation.md).

Use \(0<\eta<1\) for the fraction of direct affine law, \(b=\lambda B^2/\rho\), and \(x=P^2=(1+t)/(1-t)\), so \(1<x<3\). The branch stops at the first fold of the incremental input. At each fixed \(\eta\), \(b\) increases with \(x\). The sign of \(c_\parallel^2\) is the opposite of the sign of
\[
 H=(1-\eta)^2 B_0(x)+2\eta(1-\eta)B_1(x)+\eta^2,\qquad
 B_0=\frac{3x^2-4x-3}{2(x-3)},\quad
 B_1=\frac{x^3+9x^2-21x-5}{8\sqrt{x}(x-3)} .
\]
The sign calculation divides by a positive \(\eta\). The original incremental endpoint has \(c_\parallel^2=0\) on this chart. The direct endpoint has \(H=1\) and \(c_\parallel^2<0\) at nonzero bias on the common chart.

Both coefficients equal 1 at \(x=1\). Their derivatives are
\[
 B'_0=\frac{3(x-5)(x-1)}{2(x-3)^2},\qquad
 B'_1=B'_0\frac{x^2+4x-1}{8x^{3/2}}.
\]
Both are negative in the interior. As \(x\uparrow3\), the quantities \((3-x)B_0\) and \((3-x)B_1\) tend to \(-6\) and \(-5/\sqrt3\), respectively. Hence \(H\) decreases continuously from 1 to minus infinity at every intermediate coupling and has exactly one zero.

The critical \(x\) increases strictly with \(\eta\). To check this, put \(u=\sqrt{x}\). Then
\[
 B_1-B_0=\frac{(u-1)^2(u^4-10u^3-12u^2+2u-5)}{8u(u^2-3)}>0 .
\]
In \(1<u<\sqrt3\), one has \(u^4<2u^3\) and \(2u<2u^2\). Together with \(B_1<1\) this gives \(\partial_\eta H=2(1-\eta)(B_1-B_0)+2\eta(1-B_1)>0\). As \(\eta\downarrow0\) the root approaches \(x=(2+\sqrt{13})/3\). The regularized function \((3-x)H\) at \((x,\eta)=(3,1)\) has derivatives \(-1\) with respect to \(x\) and \(10/\sqrt3\) with respect to \(\eta\). Thus \(3-x_{\rm crit}=(10/\sqrt3)(1-\eta)+O((1-\eta)^2)\). At \(\eta=1/2\) the factorization
\[
 H=\frac{(P+1)^4(P^2+2P-5)}{16P(P^2-3)}
\]
gives the exact interior root.

The physical value of \(b\) at the transition has a different ordering, since the map between \(x\) and \(b\) also depends on \(\eta\).

| Direct fraction \(\eta\) | Enclosure for critical \(b\) |
| --- | --- |
| \(1/8\) | 0.3070221 to 0.3070222 |
| \(1/2\) | 0.3207421 to 0.3207422 |
| \(7/8\) | 0.3321221 to 0.3321222 |
| \(31/32\) | 0.3304538 to 0.3304539 |

The last three bounds exclude a monotone ordering of the physical threshold across the family. They follow by exact rational bisection in \(P\), evaluation of \(b^4=z^4f/D^3\) at the enclosing endpoints, and rational bounds for its fourth root. At \(1/8\) the earlier single calculation at \(b\simeq0.31748\) falls above the threshold, as it should. A real axial speed above a threshold settles that one compression test. Other physical modes, gauge and constraints, kinetic signs and admissible evolution require separate study. Each positive direct fraction still fails the common weak-bias test on the admitted continuum. [Symbolic identities and rational bounds](verify.py) · [Exact calculation output](result.json)
