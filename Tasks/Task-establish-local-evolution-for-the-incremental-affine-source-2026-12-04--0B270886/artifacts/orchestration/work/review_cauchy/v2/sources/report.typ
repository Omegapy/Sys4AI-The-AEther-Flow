#set document(title: "Referee decision on the revised affine Cauchy candidate")
#set page(paper: "us-letter", margin: (x: 0.83in, top: 0.77in, bottom: 0.77in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11.25pt)
#set par(leading: 0.48em)
#show heading.where(level: 1): set text(size: 16pt)
#let dd = math.upright("d")
#text(size: 22pt, weight: "bold")[Referee decision on the revised affine Cauchy candidate]
#parbreak()
#text(size: 10pt)[Mathematical physics · Evolution-first candidate · Scientific edition 2, round 1]
#parbreak()
*The revised candidate passes.* The candidate establishes a local, fixed-gauge evolution for its postulated affine model. A separate smooth Einstein–matter solution reaches a fold of its curvature-to-metric map. The original referee finding RC-01 concerned the defining electromagnetic two-form and the elapsed proper time in that second solution. Both expressions in the revised PDF now have the coefficients required by the component equations. I close RC-01 for scientific edition 2. The first verdict and its evidence remain attributable to edition 1.

= Direct test of the revised field and clock <repair>
The spacetime on page 8 has a diagonal Bianchi I metric with $g_(t t)=-1$, transverse coefficients $A^2$ and longitudinal coefficient $C^2$, with positive $A,C$. The revised first display reads
$ F=a_0 (dd z-C^(-1) dd t)∧dd x. $
Its independent nonzero components are $F_(t x)=-a_0/C$ and $F_(z x)=a_0$. Raising indices gives $A^2 C F^(t x)=a_0$. All four Maxwell divergences and all four independent components of $dd F$ vanish. The contractions of $F$ with itself and with its Hodge dual vanish separately. The first follows from cancellation between its electric and magnetic components. The second follows directly from the repeated $dd x$ in $F∧F$. I also evaluated both contractions explicitly.

The decisive check from the first review used the variation of $C$ along the solution. With $Z=dot(C)/C$, the old reading $dd(t/C)$ gave flux $a_0(1-t Z)$ and a nonzero derivative $a_0 sqrt(2)/4$ at the encounter. The revised field has exactly constant flux for arbitrary positive time-dependent $A,C$. This tests the expression visible to the reader.

The revised paragraph states $dd tau=gamma^(-1) dd t$ on a material worldline. With conserved covariant momentum $u_z=-w$ and $gamma^2=1+w^2/C^2$, the coordinate speed is $-w/(gamma C^2)$. Pulling back the metric gives $(dd tau)^2=gamma^(-2)(dd t)^2$, and future orientation fixes the positive square root. The clock potential has differential $gamma dd t+w dd z$ and its pullback gives the same answer. An independent control with $C(t)=2+3t$ and $w=2$ at $t=1$ distinguishes the old quotient derivative from the corrected rate by $12/(29 sqrt(29))$. The oscillator equations and its contact relation hold for the corrected proper time.

#pagebreak()
= Scope of the current decision <criteria>
*Source equations and constrained data (REQ-001, REQ-002).* The stationary constitutive shift cancels all implicit seed variations, leaving the curvature momentum and the free matter derivatives of the stated action. The second, positive-seed inverse yields a Lorentz metric compatible with the torsion-free connection. Maxwell, scalar, neutral dust and clock equations follow on the regular branch. I replayed the original independent fixed-current derivative checks and the residual-constraint calculation. The marked torus event has electromagnetic energy flux, scalar momentum and dust vorticity at positive density. Its dust-frame field ratio is bounded by $3056/555025<1/16$. The connection and contracted curvature jets must agree with reconstructed geometric data. The material labels can be chosen on a rotating patch. A prescribed set must obey the initial contact condition.

*Local nonlinear evolution (REQ-003).* The moving scalar and the density column belong to the full 316-variable first-order system. After shifting by the material speed, its wave gradients are longitudinal. The remaining two-dimensional wave block and the timelike separation give a square-free cubic with smooth spectral projectors. This allows the periodic variable-coefficient theorem of #cite(<ds>, form: "prose") to control the common short lifetime and graded continuous dependence. The charged-dust result of #cite(<cbf>, form: "prose") provides the constant-scalar comparison. The derivative constraints propagate, the zero Maxwell residual propagates from Gauss, and the Einstein constraints and Bianchi identity propagate the wave gauge. Uniqueness applies to fixed gauge and clock preparation while the flow remains single-stream.

*The singular chart (REQ-004).* My ten-direction seed-coordinate calculation again gave determinant $(1+2 beta)(1+2 beta-beta^2)$ on the null family. At $beta=1+sqrt(2)$ the rank is nine and the paired second derivative is $-6-3sqrt(2)$. The exact spacetime calculation gave $dot(beta)=1+sqrt(2)/2$ at the critical event. Geodesic dust, the material clock and the Lorentz metric stay regular for a two-sided local interval. The scalar is constant in the spacetime used for this boundary test.

*Current evidence and remaining gates (REQ-005).* I compared all 134 source lines and both nine-page PDFs. Only source lines 110 and 118 and rendered page 8 changed. I inspected that page in the current edition and verified byte-identical native rasters and identical independent rerenders for the other eight. The candidate’s calculation and formal sources have the same hashes as in the first assessment. My earlier independent symbolic checks reproduced the same output. The four Lean declarations concern the algebraic symbol and a trace estimate. This verdict supplies the current assigned science review. The integrated article’s separate reader, technical review, and publication decisions belong to their respective owners.

#bibliography("references.bib",style:"apa",title:"Primary Cauchy results")
