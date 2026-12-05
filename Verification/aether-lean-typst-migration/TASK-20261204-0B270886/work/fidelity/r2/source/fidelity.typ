#set document(title: "Scientific correspondence of the second Cauchy article")
#set page(paper: "us-letter", margin: (x: 0.84in, y: 0.7in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.47em, spacing: 0.6em)
#show heading.where(level: 1): set text(size: 18pt, fill: rgb("#263f4a"))
#show heading.where(level: 2): set text(size: 13pt)
#let dd = math.upright("d")

= Scientific correspondence of the second Cauchy article <assessment>
_Independent technical review of the eleven-page revised edition_

The eight claims in _Local Cauchy evolution and a curvature fold in an incremental affine gravity model_ agree with their accepted evidence at the stated scope. The first edition needed a normalization in the curvature derivative and an explanation of how a periodic evolution theorem supports a locally prepared material clock. Both now appear in the printed argument. The original independent reader also recovered them on rereading the complete second edition. This assessment compared both reader accounts with the actual sources, the rendered pages and a fresh replay of the independent controls.

== Maxwell stress and curvature · article p. 9
For a null field write $F=f F_1$, with $F_1=l∧s$. At fixed coordinate current, oscillator energy and covariant field, the stress is quadratic in $f$. The derivative for physical stress and the derivative for curvature normalized by the fixed reference density $rho_*$ are
$ D_g T(g,F)=f^2 B C, quad D_g cal(K)=D_g Z+beta B C, quad beta=2 lambda f^2 / rho_* . $
The maps $B,C$ use the unit-amplitude form. Varying $g_(11)=1+t$ with $f=3$ gives $delta T_(00)=-9$. Exact differentiation with symbolic $f$ in all ten independent symmetric directions reproduced both formulas. The determinant lemma gives the full relative determinant $(1+2 beta)(1+2 beta-beta^2)$. At $beta_c=1+sqrt(2)$ the exhibited minor is nonzero. Pairing the left null covector with each independent off-diagonal entry once gives $6-5sqrt(2)$ for the seed and $16-14sqrt(2)$ for the unit-field stress. Their sum with the stated field multiplier is $-6-3sqrt(2)$. The rank and this surviving second derivative establish the local fold. This resolves R1-F1.

== Local clocks and a periodic solution · article pp. 1, 4, 6, 8, 11
The periodic metric, field, velocity and mass-density equations close before adding the clock labels. For $U_0$ compactly inside the preparation patch $U$, multiply the three initial labels by a fixed smooth cutoff supported in $U$ and equal to one near the closure of $U_0$, then extend by zero. This gives bounded periodic $H^r$ data. Two extensions agreeing on $U_0$ are transported by the same Lipschitz bulk flow and solve the same ordinary differential equations on those worldlines. Their oscillator energy and reconstructed current also agree there.

The contact residual has zero contraction with the dust tangent and is Lie-transported, so its initial equality propagates on that material tube. The same bounded extension, common short interval and common smaller patch yield continuous dependence for the chosen labels. The abstract, local theorem and conclusion maintain this locality. A global smooth choice of compatible labels from unlabelled dust remains open. This resolves R1-F2.

#pagebreak()
= The eight results and their scope

*Variation, initial data and jets (AFCE-01–03, pp. 2–5).* Positive density, regular constitutive inversion, compactly supported variations and torsion freedom yield Levi-Civita compatibility and the metric and matter equations of the postulated action. On the flat torus, Maxwell's normal-frame energy bounds the dust-frame value after a boost. In the article's normalized example,
$ T^F lr((u,u))<=gamma^2 e_F (1+abs(v))^2, quad beta<=3056/555025<1/16 . $
This covers the whole seed. The two nonzero matter fluxes and dust rotation overlap locally. The initial periodic potential includes its flat component. On a constant-rank-two patch, straightening the kernel of the closed two-form and integrating its transverse area density supply the local clock labels. The spatial dust covector $sigma$ is distinct from the rest-frame magnetic field. The jet argument identifies nine spatial-last-index components and four time-column traces for the full-Ricci rank of thirteen. Selecting a metric first jet and imposing the four normal gauge conditions explains which ten-dimensional metric acceleration space represents compatible data.

*Evolution, finite polynomial and weak inverse (AFCE-04–06, pp. 6–9).* The common-density gradient survives in the prolonged equations. For a nonzero covector and strict timelike/spacelike margins, fifteen wave fields and their three differentiated copies contribute sixty longitudinal eigenvectors per null speed. The other 196 augmented coordinates carry the material speed. The symbol is diagonalizable, its spectral projectors are smooth, and the cited periodic theorem gives common-time estimates in the compatible graded topology for integer $r>=4$. The equations for the auxiliary errors and the Einstein and Maxwell gauges restore the full equations. The reference choices, frame bound, ranks, multiplicities and notation resolve R1-F3.

The Lean proof checks $(A^2-h_0 A-l I)(A+a I)=0$ for arbitrary real spatial triples and coefficients on one five-coordinate state, including zero frequency and repeated roots. Its replay used #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). Matching that statement to the physical principal operator and carrying one density into the full system are analytic arguments. The Frobenius estimate gives a sufficient regular-inverse window $beta<1/16$.

*Fold and crossing (AFCE-07–08, pp. 9–11).* A distinct smooth Bianchi I solution with a moving scalar meets the fold with $dot(beta)=11/9+13sqrt(2)/18>0$. The field $F=a_0 (dd z-C^(-1) dd t)∧dd x$ and the clock increment $dd tau=gamma^(-1) dd t$ have the required differential grouping. For $C=2+t$ at $t=1$, $1/C$ is $1/3$; differentiating $t/C$ would give $2/9$. The local phase restricts to $4/sqrt(17)$ per coordinate-time unit along the dust worldline at $C=3,w=3/4$. Finite proper time, regular metric and matter, and the failure of a local open constitutive inverse are mutually consistent. The paper leaves evolution from the weak seed to the fold, caustics, vacuum, selection of the action and empirical verification open.

The signed correspondence records eight distinct qualified source labels. The assessment covers quantifiers, premises, domain, precision, locality, dimensions, solution class and repeated claims. The formal grade of the finite identity and the seven other analytic results have separate evidence.
