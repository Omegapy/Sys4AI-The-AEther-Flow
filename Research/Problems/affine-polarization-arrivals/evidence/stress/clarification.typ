#set document(title: "The full Maxwell stress on a transverse screen")
#set page(paper: "us-letter", margin: (top: 0.74in, bottom: 0.74in, x: 0.84in), numbering: "1", number-align: center)
#set text(font: "Libertinus Serif", size: 11.6pt, lang: "en", fill: rgb("#192832"))
#set par(justify: false, leading: 0.65em, spacing: 0.71em)
#show heading.where(level: 1): it => block(above: 9pt, below: 6pt, text(size: 16pt, weight: "bold", fill: rgb("#214a54"), it))
#show math.equation.where(block: true): set block(above: 5pt, below: 5pt)
#text(size: 22pt, weight: "bold")[The full Maxwell stress on a transverse screen]
#linebreak()
#text(size: 12.2pt)[Scientific correction to the polarized-arrival study]
#linebreak()
#text(size: 9.6pt)[30 November 2026 · Reader finding F1 · Signed claim C04-C6]

= Vary the field and the metric in the same coordinates <variation>

An ordinary electromagnetic wave travels along $+x$ across a background magnetic field $B$ along $+z$. Claim C04-C6 identifies the reciprocal coupling of this wave to the plus tensor polarization of gravity. The first independent reader found that one equation in the scientific synthesis (§4, p. 4) and the research article (edition R2, §7, p. 7) calls $B b_1$ the full Maxwell-stress variation. That equality needs a qualification. With the covariant magnetic increment $b_1=δ F_(x y)$ and the metric amplitude $h=δ g_(y y)=-δ g_(z z)$, the *total* fixed-coordinate variation is
$ δ S=B b_1-frac(B^2,2)h, quad S=frac(T_(y y)-T_(z z),2). $
The field variation at fixed metric supplies $B b_1$. The second term is present even for an unperturbed covariant electromagnetic two-form.

Choose a real bookkeeping parameter $η$. In the local inertial background set $g(η)=op("diag")(-1,1,1+η h,1-η h)$, $F_(x y)=B+η b_1$ and $F_(y 0)=η e$, with antisymmetry fixing the other nonzero components. The unperturbed frame defines the transverse screen. Use fixed coordinate indices throughout. The interval $|η h|<1$ keeps this family Lorentzian and both spatial factors positive. The comparison of the two affine actions also retains their local regular magnetic branch. Evaluating the tensor at finite $η$ is an algebraic check on the variation.

Write $N(η)=(B+η b_1)^2-η^2 e^2$. Raising indices in the perturbed metric gives $I=frac(1,4) F_(a b)F^(a b)=frac(N(η),2(1+η h))$. In $T_(a b)=F_(a c)g^(c d)F_(b d)-g_(a b) I$ the first product is $N(η)$ in the $y y$ component and zero in the $z z$ component. Thus
$ T_(y y)=frac(N(η),2), quad T_(z z)=-frac((1-η h) N(η),2(1+η h)), quad S(η)=frac(N(η),2(1+η h)). $
Differentiation at zero gives the displayed total variation. As a check, the crossing has $B^2=1/2$. Setting $e=b_1=0$ and $h=1$ gives $δ S=-1/4$.

The exact remainder after the constant and linear terms is
$ S(η)-frac(B^2,2)-η (B b_1-frac(B^2,2) h)
 =frac(η^2 ((b_1-B h)^2-e^2),2(1+η h)). $
At $e=0$ this reduces to the nonnegative magnetic remainder. With a nonzero electric increment its square enters at quadratic order. On $|η h|≤ρ<1$, the absolute remainder is bounded by $frac(η^2 ((b_1-B h)^2+e^2),2(1-ρ))$. A separate direct coordinate calculation checked both directional derivatives and the exact identity at 504 rational parameter combinations in the admitted metric range.

#pagebreak()
= Consequence for transport and for the receiver <transport>

For these perturbations the two independent terms in $F$ share a $y$ index, so $F ∧ F=0$. Both source laws have the Maxwell excitation in this sector. The metric density is $sqrt(1-η^2 h^2)$, with vanishing first variation. Raising the indices of $F$ in that density gives
$ δ cal(H)^(0 y)=e, quad δ cal(H)^(x y)=b_1-B h. $
In the linear harmonic plus equation, the Maxwell contribution to $(∂_t^2-∂_x^2)h$ is $2δ S=2B b_1-B^2 h$. The first term drives the gravitational wave from an electromagnetic perturbation. The second is algebraic in the metric amplitude. Geometry and the other background fields contribute additional terms to the complete gravitational equation.

In the first-order variables $(h_t,h_x,e,b_1)$ the metric-only term carries no derivative of these variables. In the high-frequency grading with $h_t,h_x,e,b_1$ of order one, $h$ is one wave-frequency order smaller. Maxwell evolution gives $∂_t e+∂_x b_1=B ∂_x h$ for the displayed cross term, and Faraday gives $∂_t b_1+∂_x e=0$. On the right-going eigenspace write $G=(h_t-h_x)/2$ and $E=(e+b_1)/2$. Keeping only its reciprocal off-diagonal transport terms gives
$ (∂_t+∂_x)G=B E, quad
  (∂_t+∂_x)E=-frac(B,2) G. $
With weights one and two on $G$ and $E$, these terms exchange amplitude while preserving $G^2+2E^2$ in isolation. This local projection has the familiar transverse-field selection rule for photon–gravity mixing @gertsenshtein @raffelt. The full fixed-coordinate stress equality and this two-way projection address different variations.

The principal symbol contains the highest-derivative terms. A smooth bounded metric-only coefficient contributes to the lower-order energy estimate. The metric and electromagnetic characteristic sheets, their Gauss-constrained modes, the zero axial cross projection, and the scalar-labeled leading-front intersections retain their separate derivations. The normalized finite bound and coefficient compare those intersections. Finite-frequency amplitudes and material detector thresholds require their own transport and response calculation.

*Correction for the public reading path.* Name the total fixed-coordinate derivative and then identify its field contribution. For example, “The full Maxwell screen-stress variation is $δ S=B b_1-u h_+$, where $u=B^2/2$. Its off-diagonal electromagnetic contribution is $B b_1$, so the corresponding cross-sector gravitational force is $2B b_1$.” Use this qualification with C04-C6 in current claims, article text and any later reuse. The earlier signed scientific record and its byte-identical public claim copy are identified in the accompanying signed clarification.

#bibliography("references.bib", style: "apa", title: [References])
