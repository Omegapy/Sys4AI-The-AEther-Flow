#let metric-variation(curvature-reference) = [
  #set par(spacing: 0.65em, leading: 0.95em)
  #metadata(none) <task018-dynamics-density>
  Vary the inverse metric at fixed $Lambda$. Differentiating the determinant
  gives the volume-density variation. Differentiating the inverse relation
  gives the sign when the independent variable is $g^(mu nu)$.
  #block(above: 0.65em, below: 0.65em)[
    #set math.equation(numbering: none)
    $
      delta sqrt(-g) &= frac(1, 2) sqrt(-g) g^(mu nu) delta g_(mu nu) \
                     &= -frac(1, 2) sqrt(-g) g_(mu nu) delta g^(mu nu).
    $
  ]

  #metadata(none) <task018-dynamics-ricci>
  With the curvature convention above, vary the contraction
  $R = g^(mu nu) R_(mu nu)$ and the Levi-Civita Ricci tensor.
  #block(above: 0.65em, below: 0.65em)[
    #set math.equation(numbering: none)
    $
      delta R &= R_(mu nu) delta g^(mu nu) + g^(mu nu) delta R_(mu nu), \
      delta R_(mu nu) &= nabla_rho delta Gamma^rho_(nu mu)
                        - nabla_nu delta Gamma^rho_(rho mu).
    $
  ]
  Here $delta Gamma$ is the connection variation. Metric compatibility lets
  $nabla$ pass through the inverse-metric contractions. Thus
  $g^(mu nu) delta R_(mu nu) = nabla_rho W^rho$, where
  #block(above: 0.65em, below: 0.65em)[
    #set math.equation(numbering: none)
    $ W^rho = g^(mu nu) delta Gamma^rho_(nu mu)
              - g^(mu rho) delta Gamma^sigma_(sigma mu). $
  ]

  #metadata(none) <task018-dynamics-compact-support>
  The connection variation depends locally on the metric variation and its
  first derivatives. Smooth variations supported compactly in the interior
  give $W$ compact support there. Stokes' theorem then removes this divergence
  from the volume integral #curvature-reference. The density variation of
  $sqrt(-g)(R-2 Lambda)$ contributes $(-R/2+Lambda)g_(mu nu)$ to the inverse-metric
  coefficient. Adding the Ricci term gives $G_(mu nu)+Lambda g_(mu nu)$, with
  $G_(mu nu)=R_(mu nu)-frac(1,2) R g_(mu nu)$.
]

#let interior-stationarity = [
  #metadata(none) <task018-dynamics-classical-interior>
  For the classical interior argument, suppose the symmetric tensor
  coefficient paired with $delta g^(mu nu)$ is continuous. A smooth metric and
  continuous stress suffice. Stationarity must hold for admissible smooth
  compactly supported symmetric variations. In a chart near each interior
  point under consideration, assume one can put an arbitrary smooth scalar
  test in any independent component and its transpose.

  If a component is nonzero at a point, continuity gives a neighborhood
  where it has a fixed nonzero sign. Use a nonzero nonnegative smooth bump
  supported there in that component and, for an off-diagonal entry, in its
  transpose. The contraction has twice the selected component in the
  off-diagonal case. The volume density is positive, so the integral has
  the sign of the selected component and contradicts stationarity. This
  is the fundamental-lemma step that makes each coefficient vanish
  pointwise on the covered interior.

  #metadata(none) <task018-dynamics-weak-interior>
  For a locally integrable coefficient, the same tests give zero for each
  density-weighted component as a distribution. The density is smooth
  and positive, so the component itself vanishes as a distribution and
  hence almost everywhere. A pointwise statement for the chosen
  representative needs further justification.
]

#let scalar-equivalence = [
  #metadata(none) <task018-dynamics-scalar-equivalence>
  The algebra uses real parameters $c, pi_"arg", G, Lambda, E, m, S$ with
  $c != 0$, $pi_"arg" != 0$, and $G != 0$. At a fixed point and pair of indices,
  the benchmark supplies the components $E = G_(mu nu)$, $m = g_(mu nu)$,
  and $S = T_(mu nu)$. In the algebra, $E$, $m$, and $S$ are arbitrary scalars.

  #block(above: 0.5em, below: 0.5em)[
    #set math.equation(numbering: none)
    $
      A &:= frac(c^3, 16 pi_"arg" G), \
      B &:= A(E+Lambda m) - frac(S, 2 c).
    $
  ]
  The nonzero premises give $A != 0$ and $2 c != 0$. The ratio of the
  matter prefactor to $A$ gives the coupling.
  #block(above: 0.5em, below: 0.5em)[
    #set math.equation(numbering: none)
    $
      kappa &:= frac(1/(2 c), A) = frac(8 pi_"arg" G, c^4), \
      B &= A(E+Lambda m-kappa S).
    $
  ]
  If $B=0$, cancel $A$ to obtain $E+Lambda m=kappa S$. Conversely,
  this equality sets the bracket to zero and gives $B=0$. The adopted
  benchmark uses $c>0$, $G>0$, and the usual positive $pi$ for $pi_"arg"$.
]

#let variational-formal-scope = [
  #metadata(none) <task018-dynamics-formal-scope>
  The retained Lean candidate has compilation and kernel replay evidence for
  the scalar ratio and equivalence. Public formal-proof acceptance remains
  unverified. The geometric first variation and the integral-to-pointwise
  step retain separate formal obligations.
]
