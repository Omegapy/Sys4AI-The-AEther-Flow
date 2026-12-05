#set document(title: "What do three curvature boosts determine at one event?")
#set page(paper: "us-letter", margin: (x: 0.86in, top: 0.78in, bottom: 0.8in),
  footer: context [#set text(size: 8.5pt, fill: rgb("#354c55"))
    Independent scientific review · Three-boost theorem #h(1fr) #counter(page).display()])
#set text(font: "Libertinus Serif", size: 11.35pt, lang: "en")
#set par(leading: 0.54em, spacing: 0.65em)
#show heading.where(level: 1): set text(size: 16pt, fill: rgb("#1c4249"))
#let diag=math.op("diag")
#text(size: 9pt, fill: rgb("#354c55"))[Affine vacuum coverage · Scientific domain review of the exported Lean theorem]
#v(4pt)
#text(size: 21pt, weight: "bold")[What do three curvature boosts determine at one event?]

*The finite theorem passes scientific domain review.* At a marked event in the specified curved Kasner spacetime, each of three curvature endomorphisms exchanges the time direction with a distinct spatial direction, up to a nonzero coefficient. A symmetric form that makes all three endomorphisms skew has a single free component. In a fixed orthonormal frame it is $c diag(-1,1,1,1)$. The formal statement permits every real $c$, including zero. Requiring a nondegenerate metric of the stipulated signature selects $c>0$. Finding its magnitude requires an additional relation.

= The statement read from the export

I compared the official proof-bearing export for `AEtherFlow.Finite.ThreeBoosts.three_boost_metric_line` with the separately frozen elaborated type. Their expression trees and universe parameters match. The local definition `skewBlock` has the same exported body in both environments. The other 15 declarations in the proof’s 17-row dependency closure match a separate export of the imports. The theorem is safe and total, with a proof body. The approved trust policy permits `propext`. The actual proof’s axiom audit is empty. A fresh replay under this reviewer’s own lease passed with the pinned Lean kernel.

The type explicitly binds a type $S$, a binary operation $A$, a distinguished element $z$, and a unary operation $N$. Its only scalar hypotheses are
$ A(a,z)=a, quad A(a,b)=z quad arrow.l.r quad a=N(b). $
The ten additional arguments are freely chosen elements of $S$ representing $H_(t t),H_(t x),H_(t y),H_(t z),H_(x x),H_(x y),H_(x z),H_(y y),H_(y z),H_(z z)$. All upper-level arguments are explicit. There is no typeclass supplying metric structure or order. The real interpretation chooses $S=RR$, $A(a,b)=a+b$, $N(b)=-b$ and $z=0$. No coercion in the exported statement turns these scalar entries into tensors. That correspondence comes from specifying a symmetric matrix in the fixed frame.

For a spatial axis $i$, denote its two transverse axes by $j,k$. The six independent block conditions over the reals are
$ 2H_(t i)=0, quad H_(i i)+H_(t t)=0, quad
  H_(i j)=H_(i k)=H_(t j)=H_(t k)=0 . $
The three blocks permute the same ten arguments. In the forward direction use a *different* active axis to put each time–space entry in a transverse slot. The right-identity law forces that entry to equal $z$ without dividing by two. The same law forces each spatial off-diagonal to vanish. The forward zero-sum implication gives $H_(i i)=N(H_(t t))$. Conversely, substituting these nine component relations makes every transverse slot $z$, the doubled slot $A(z,z)=z$, and each diagonal equation holds by the reverse zero-sum implication. Thus the implication also runs from the stated component form to all three compatibility conditions.

#pagebreak()
= Where geometry and physical calibration enter

For a parallel covariant symmetric tensor $H$, commuting covariant derivatives gives $R^top H+H R=0$. This geometric input comes from the adopted benchmark. The theorem itself starts with the finite components. In an ordered orthonormal frame $(t,x,y,z)$ for Kasner exponents $(-1/3,2/3,2/3)$, write $R(e_t,e_i)=lambda_i B_i$. The dimensionless map $B_i$ interchanges $e_t$ and $e_i$ and annihilates the two transverse axes. Up to a common curvature-sign convention, the three coefficients are $(9T^2)^(-1) lr((-4,2,2))$. All are nonzero at finite $T>0$ and have units of inverse length squared in units with light speed one. Real scalar multiplication permits cancellation of each coefficient. The entries of $H$ share units in this fixed frame. The curved project benchmark gives the same tidal coefficients #cite(<vacuum>).

Direct real matrix multiplication gives the repeated entries $(B_i^top H+H B_i)_(t t)=(B_i^top H+H B_i)_(i i)=2H_(t i)$. The time–active entry is $H_(i i)+H_(t t)$. The four time–transverse or active–transverse entries are exactly the last four conditions on page 1, with their symmetric partners. The transverse–transverse submatrix is zero. I decoded the scalar equations from the actual exported definition and compared these two constructions on each of the ten symmetric matrix basis elements. All 480 coefficient comparisons agreed. Because both maps are real-linear, this coefficient check covers every real symmetric matrix.

At $T=2$ in the chosen time unit, the weights are $(-1/9,1/18,1/18)$. Exact rational elimination of the weighted conditions gives rank nine. The surviving parameter is $c=-H_(t t)$. Negative, zero and positive values each satisfy the finite equations. When the third curvature coefficient is set to zero the rank falls to eight. The Lorentzian form $diag(-1,1,1,3)$ then passes the remaining two conditions. Restoring the third coefficient gives $(R^top H+H R)_(t z)=1/9$ for that generator. This illustrates why cancellation depends on all three curvature coefficients. A marked fixed frame suffices for the local calculation. The result translates to other frames by transforming *both* the form and the generators.

The project source model marks the adopted curved geometry as present in the premises. The metric-line conclusion itself is absent from the ten free slots and scalar laws. An explicitly different symmetric matrix fails the compatibility test, and every multiple of the signature matrix passes. Parallel transport to a connected patch, curvature from an affine solution, the positivity convention, clock calibration, a vacuum variational principle, and the recovery of the Einstein field equations each require separate arguments. This domain review approves the finite correspondence only.

The portable check `python3 -I -B check_domain.py` runs from the project root with its path supplied. It reopens the pinned export, independently supplied type, imported declarations, axiom policy, kernel replay and concrete coefficient tests. The typed review record and `domain-handoff.json` bind the exact versions and the independent native assessment.

#bibliography("references.yml", title: "Benchmark source", style: "apa")
