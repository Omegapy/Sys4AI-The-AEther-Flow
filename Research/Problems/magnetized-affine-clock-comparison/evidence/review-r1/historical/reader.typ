#set document(title: "What the gravitating clock experiment can distinguish")
#set page(paper: "us-letter", margin: (top: 0.69in, bottom: 0.69in, left: 0.79in, right: 0.79in), footer: [#text(size: 8pt, fill: rgb("#545a5c"))[Independent first reading · 2 December 2026] #h(1fr) #context counter(page).display()])
#set text(font: "Libertinus Serif", size: 10.5pt, lang: "en")
#show math.equation: set text(font: "New Computer Modern Math")
#set par(justify: false, leading: 0.59em, spacing: 0.65em)
#let blue = rgb("#203e4a")
#let title(t) = block(above: 0pt, below: 10pt)[#text(size: 20pt, weight: "bold", fill: blue)[#t]]
#let part(t, loc) = block(above: 9pt, below: 3pt)[#text(size: 12.6pt, weight: "bold", fill: blue)[#t] #linebreak() #text(size: 9pt, style: "italic")[#loc]]

#text(size: 10pt)[Mathematical physics · Independent reader’s first account · 2 December 2026]
#v(9pt)
#title[What the gravitating clock experiment can distinguish]
The article _Two affine laws for a gravitating clock and a returning light pulse_ asks how much one can infer from a material clock, a scalar reference and a polarized pulse when the clock-carrying material, magnetic field and scalar source the geometry. The returning pulse is a weak probe. Both proposed actions agree at zero field. Their finite-field predictions are distinguishable in smooth, magnetized experiments even though reducing four measured increments to one number can conceal that difference. The inverse question has a different answer. On an existing solution of the incremental model, full curvature and calibrated matter can fix a metric at an event.

This account follows the 17-page article, edition 2026-12-02-magnetic-clock-r1. The reader profile assumes tensor calculus, local relativity, first-order variation, characteristic speeds, ordinary differential equations, bounded errors, spectral theory and multivariable calculus. “Article” below identifies an argument or reported result printed on the cited page. “Prerequisite” identifies how the declared preparation enters. “Reader” identifies an independently supplied calculation, clarification or unresolved step.

// SECTION 01
#part([Which physical structures enter?], [Article p. 1, abstract and §1, both paragraphs.])
*Article.* The source is a smooth four-manifold with an order of unspecified mathematical type. The study identifies events and adds an orientation, torsion-free connection, future-directed current, material oscillator, scalar, gauge field and measurement protocol. The reference model separately supplies Lorentz geometry and Einstein dynamics. Associating the current’s future with the source order is an extra interpretation. Ontology software records those distinctions.

*Reader.* These are competing constitutive completions. An attainable difference in their readings defeats an inference from their common normalization to the finite experiment. It leaves the choice of a physical law and the original derivation of general relativity open.

// SECTION 02
#part([Why zero-field agreement leaves two models], [Article p. 2, §2, definitions of K and the bulk action, momentum reflection, and final two paragraphs.])
*Article.* The current is a weight-one vector density. The mass per particle includes the oscillator energy. In units $c=ℏ=1$, the positive tensor $K="Ric"_("sym")/kappa - upright(d)phi ⊗ upright(d)phi$ and the contraction $W=K(J,J)$ define the zero-field affine density. Differentiating it reverses one eigenline along $J$ in a $K$-orthonormal frame. The Lorentzian momentum density $pi=2P$ defines $V=sqrt(-det pi)$ and $g=V pi^(-1)$. At zero field its inverse gives the dust term. Direct coupling adds a finite Maxwell generator evaluated at the zero-field momentum. Incremental coupling uses the *current* momentum for every increment.

*Prerequisite.* The determinant variation and the rank-one reflection explain the one negative eigenvalue. Positivity of $K$, nonzero $J$, a nondegenerate momentum, positive proper density and the selected Lorentzian sign are essential. Parity, locality, covariance, quadratic field dependence and weak normalization are assumptions of the generator.

// SECTION 03
#part([The variational choice reaches the clock], [Article p. 3, §3, the stationary Y equation, mixed density, connection equation, and closing paragraphs.])
*Article.* In the incremental model $K-Y=lambda T^M$ cancels the coefficient of the varied momentum in the Legendre construction. The remaining mixed density gives Einstein gravity, a canonical massless scalar, Maxwell theory and oscillator dust. The direct law retains a derivative of the zero-field momentum in the stress and current response. Compact support removes the connection boundary term. The torsion-free connection equation then enforces metric-density compatibility. The variations also give scalar, gauge and number equations and the oscillator frequency $omega r$, where $r=-L_mu/N$. Finite positive action permits a continuous lifted phase. Incrementally $r=1$.

*Prerequisite.* Contract the connection equation on its lower index and one upper index. The traced right side is $5/2$ times the same divergence in dimension four, so it vanishes. The determinant identity for a nondegenerate metric density then gives the Levi-Civita connection. The construction describes the single-stream fluid sector.

#pagebreak()
#title[Curvature branches, signals and local histories]
// SECTION 04
#part([Regularity is a ten-component test], [Article p. 4, §4, normalized variation, both determinants and the fold paragraph.])
*Article.* In a material rest frame, with axial magnetic field, the incremental inverse has principal components proportional to $(1+b,1-b,1+b,1+b)$, where $b=lambda B^2/rho$. The derivative on all ten symmetric curvature components has determinant $(1-2b)(1-b)^2(1+b)^7$. It is invertible at $1/16$ and $1/4$, has rank nine at $1/2$, and the axial map $w(1-beta w)$ turns there. A chart reached at fixed coordinate data by continuation from zero coupling selects one root. For direct coupling, a complementary minor instead yields $b^4=t^4(1+t)/(1-t)^3$ and $r=(1-t^2)^(-1/4)$. The right side is strictly increasing on $0<t<1$. Every factor of the reported direct Hessian is nonzero there.

*Prerequisite.* Finite-dimensional differentiation and the local inverse theorem apply to regular points of these maps. The displayed shear example tests a direction which a diagonal restriction would lose. A fold can coexist with full local rank on either sheet away from the turning point.

*Reader.* I interpreted the unindexed $w$ as the axial input entry $Y_(11)$ in the normalized chart. Page 4 calls it the axial diagonal entry of the map. Page 7 gives two explicit input matrices with different second entries and identical output, so that inference is dispensable for the nonuniqueness claim.

// SECTION 05
#part([Light probes the response of moving matter], [Article p. 5, §5, energy and pressures, quadratic form, electric-coefficient paragraph, squared-speed display.])
*Article.* Number and flux conservation determine the principal pressures from derivatives of rest energy. They are $(-M,M,M)$, with $M=lambda B^2/2$ incrementally and $M=rho r t/2$ directly. At fixed $B$, $e_rho=r$ couples clock frequency to the material term that gravitates. In the axial transverse block the direct electric perturbation excites a curvature shear and a transverse current. Eliminating both by their stationary equations gives magnetic stiffness divided by electric response,
$ v_D^2=(1+t+2t^2)/((1+t)(1+2t)). $
Both polarizations have that speed by axial rotation. Gauss constraints remove longitudinal gauge modes at nonzero wavenumber. Gravity, the scalar, and incremental light have the gravitational null cone on this background.

*Reader.* I differentiated the printed quadratic at unit electric probe. The stationary current and shear at $x=5/4$, hence $t=9/41$, are $81/1106$ and $-531/1106$. Substitution gives $v_D^2=1106/1475$. Holding the current fixed gives $25/34$. Holding the curvature fixed as well would give $x^2$. These are different experimental constraints.

// SECTION 06
#part([An unstable material still has exactly homogeneous histories], [Article p. 6, §6, longitudinal two-equation block and Bianchi I evolution.])
*Article.* The longitudinal mode at fixed oscillator action leaves the magnetic constraints satisfied and admits zero principal gravitational and scalar amplitudes. Its squared speed $rho e_(rho rho)/e_rho=-t^2/(2+2t-t^2)$ is negative at every nonzero regular direct bias. A Fourier perturbation then grows at a rate proportional to its wavenumber. Incremental pressureless dust has a repeated, nilpotent transport block. The actual backgrounds are exactly homogeneous, magnetized, locally regular and pre-crossing.

*Prerequisite.* Linear characteristic theory interprets the imaginary roots and their unbounded high-frequency growth. Smooth ODE existence applies to the separate Bianchi I sector. Flux gives $B=B_0/c_t^2$, number and scalar conservation give $rho=rho_0/V_s$ and $dot(phi)=sigma_0/V_s$, and $dot(C)=-2Theta C$ propagates the initially satisfied Einstein constraint. Each law evolves its own gravitating solution. A generic stable inhomogeneous direct apparatus would need additional justification.

#pagebreak()
#title[What curvature can determine]
// SECTION 07
#part([Two metrics share a Ricci tensor. Full curvature fixes a line.], [Article p. 7, §7, two diagonal metrics and next three paragraphs.])
*Article.* At an event with the same coordinate current, field, scalar gradient and shifted covariant curvature, two regular incremental preimages satisfy the homogeneous constraint with different expansion rates. Their covariant Ricci tensors agree. Their metric contractions and a mixed tidal component differ. Equality of covariant Ricci at that event therefore leaves multiple physical histories.

*Reader.* Contracting the common diagonal Ricci tensor with the two displayed inverse metrics gives exactly $1$ and $24/25$. I inferred that the symbol $upright(d)s$ in the opening sentence denotes the first coordinate covector at the event. Subtracting $K$ from Ricci gives $op("diag")(1,0,0,0)$ there. Page 2 had already used $s$ for the affine scalar density. Explicitly labeling this covector $upright(d)x^0$ would remove a genuine notation ambiguity. The sign of the gradient does not affect this check.

*Article.* For the *full* mixed curvature tensor at an event, assume an existing four-dimensional Lorentz metric with the Riemann symmetries and strictly positive covariant Ricci. For a compatible symmetric form $h$, even a singular one, set $S=g^(-1)h$. It commutes with each curvature endomorphism. Pair exchange implies $R(S X,Y)=R(X,S Y)$. Tracing compositions in opposite orders shows that $S$ is self-adjoint for positive Ricci. A proper eigenspace split would have no mixed curvature. A one-dimensional summand has zero Ricci on its line. The remaining $2+2$ possibility has a Lorentz two-plane whose Ricci tensor is proportional to its indefinite metric. Both options violate strict positivity. Hence every compatible $h$ is proportional to $g$.

*Prerequisite.* The real spectral theorem is legitimate for the *positive Ricci inner product*. The original Lorentz signature alone does not justify diagonalization. In two dimensions the Riemann symmetries leave one algebraic curvature component, which explains the proportionality in the proof. Parallel transport extends a constant proportionality between metrics parallel for the same connection on a connected region. The paper reports that semidefinite Ricci and five-dimensional products permit counterexamples, and that rank-three curvature can already suffice in the stated four-dimensional sector. The explicit auxiliary tensors for those tests are outside the neutral PDF.

// SECTION 08
#part([Matter fixes the remaining positive scale], [Article p. 8, §8, scale display, rescaling rules and residual test.])
*Article.* Choose a representative $h$ of the recovered line with $J$ timelike and write $g=c h$ with $c>0$. Volume scales as $c^2$, the current norm as $c^(1/2)$ and proper density as $c^(-3/2)$. The covariant dust contribution then scales as $c^(-1/2)$, while the covariant Maxwell contribution scales as $c^(-1)$ and is trace-free. With $tau_h=op("tr")(h^(-1)K)>0$ the $h$-trace leaves $tau_h=rho_h/sqrt(c)$, so
$ g=(mu^2[-h(J,J)])/((-det h)tau_h^2) h. $

*Prerequisite.* This uses the scalar-subtracted $K$, the incremental material trace and the weight-one transformation of $J$. Both $h(J,J)$ and $det h$ acquire the squared basis determinant under the stated passive convention. At basis determinant six, treating the current as an ordinary vector loses a factor of 36. The proposed metric must pass the complete trace-free residual with the actual magnetic field as well. Pointwise calibration on an existing solution leaves smoothness, compatibility of the connection and the field equations as separate tests.

#pagebreak()
#title[What a single emitter observes]
// SECTION 09
#part([A shared return time matters], [Article p. 9, §9, first display, finite-enclosure table and last paragraph. C’s settings appear on p. 12.])
*Article.* The same emitter samples both phase and scalar at departure and at the return of an axial reflected ray. For initial proper separation $L$, $integral_0^T (v/a) upright(d)tau=2L$. Positivity of $dot(phi)=sigma_0/V_s$ lets the phase per scalar increment $S$ be read as a weighted mean of $omega r V_s/sigma_0$. On matched emitting preparations, $R=S(2B,L)/S(B,L)$ tends to $r(4b)/r(b)$ at short return. The speed is positive, so both returns approach the emission event. The table gives disjoint finite enclosures under the errors specific to A, B and C. For example, A’s incremental upper bound is 1.00090354 and its direct lower bound is 1.00863527. The inequalities concern continua of bounded theoretical histories.

*Prerequisite.* Positive path speeds bound return times. A first-exit estimate keeps the ODE in its trial box over each claimed interval and permits bounding both readouts on that same history. A’s total path uncertainty, B’s pointwise speed uncertainty and C’s independent endpoint errors require different propagation. For C, $rho_0=2$, $B=1/3,2/3$ and $lambda=1$, so its nominal biases are $1/18,2/9$. The $1/16,1/4$ limit belongs to A and B.

*Reader.* I bisected the monotone equation on p. 4 at those latter two biases using rational endpoints. Taking a bounded positive fourth root of $(1-t_"low"^2)/(1-t_"high"^2)$ gives a direct limiting ratio strictly between 1.009557227941138 and 1.009557227941139. Incrementally $r=1$ makes the limit exactly one. This calculation is independent of the printed decimal and the authors’ programs. It does not replay the finite enclosure generators. A forward reference from the C table row to §12 would locate its preparation when first needed.

// SECTION 10
#part([Finite distance and shear change the interpretation], [Article p. 10, §10, time-integral expansion, displayed gap and last paragraph.])
*Article.* Isotropic initial expansion gives $dot(V)_s=3H_j$ and $dot(b)=-H_j b$. Averaging the two clock rates on the same interval and using $T=2L/v_j+O(L^2)$ retains a flight-time contribution. Combining $r_D=1+b^2/4+O(b^3)$ and $v_D=1-b+O(b^2)$ with the initial constraint yields a direct-minus-incremental difference of $15b^2/4+9b xi+O(b^3+b^2 xi+b xi^2)$, with $xi=H_0 L$. The mixed term survives because a slower pulse samples more expansion. At zero bias the fields coincide at every small distance. The integrations along two rays in parameter space are convergence checks. The incremental shear control gives a finite ratio below one at matched initial expansion and one above one for zero initial shear with respective constrained expansions. Both limits are one.

*Reader.* Replacing $b$ by $4b$ in the phase-rate term gives $(16-1)b^2/4$. The derivative difference $3H_0$ of the linear distance coefficient gives $(4-1)3H_0 b L$. This recovers both coefficients, given the printed expansions and smoothness. The mere observation of a finite ratio different from one cannot identify the direct law without matching the preparation and propagating its bounds.

// SECTION 11
#part([Synchronizing remote oscillators is an independent preparation], [Article p. 11, §11, compensated transformation and emitter–mirror example.])
*Article.* On a single-stream patch of constant positive action, change the lifted phase by a smooth comoving $f$ and subtract $I f$ from the shifted current potential. The changes in the one-form cancel, while $u(f)=0$ preserves the operating frequency. Setting $f=0$ on the emitter preserves every central reading. Choosing $f=chi/4$ can reverse the phase ordering of the distant marks while both lifted gradients stay timelike. A remote prepared phase origin can discriminate the states. If $I$ varies, the leftover term is $-f upright(d)I$.

*Reader.* To infer *metric* spacelike separation from the quoted travel bound I used the gravitational null inequality $abs(frac(upright(d) chi, upright(d) tau))<=1/a<=1$ with the time gap $1/400000$ and separation near $1/50000$. A slower direct optical signal alone would not certify spacelike separation. Stating which null cone is used would remove this ambiguity. The gradient check gives $-(dot(alpha))^2+1/(16a^2)<=-15/16$ on the given patch.

#pagebreak()
#title[Information lost during measurement]
// SECTION 12
#part([Constructing an attainable common ratio], [Article p. 12, §12, balanced shifts and the two high-field scalar inequalities.])
*Article.* For C with endpoint error $10^(-7)$ the two laws can both give $m=251/250$. Given the true cross-ratio $z$ of one history, the four specified shifts multiply it by $(m+z)/(2z)$ and $2m/(m+z)$. The product is $m/z$. The relative shift magnitude is bounded by $1/800$, and the largest absolute return shift fits the absolute error. One can keep the starts exact and alter the returns. This constructs a measurement for each law. The same preparation’s recorded high-field scalar is at most 0.0000402100004 incrementally and greater than 0.00004421556755 directly. A single calibrated scalar increment thus distinguishes them at 0.000042.

*Prerequisite.* The interval estimates use the positive scalar rate, distance tolerance, upper bounds on longitudinal and transverse stretch and $v_D<0.9$. Multiplication of the *same* history’s four bounded shifts is valid here. Overlap of outer ratios computed from different hypothetical histories would establish much less.

// SECTION 13
#part([Equality of four differences costs less than equality of eight readings], [Article p. 13, §13, midpoint argument, threshold ranges, error table and fixed record.])
*Article.* For one allowed pair let $D$ be the greatest componentwise gap between the four true increments, in their calibrated units. Independent endpoint errors bounded by $e$ let each law shift one increment by $2e$. Matching increments is equivalent to $D<=4e$, attained by midpoints and opposite endpoint shifts. If the two laws share exact true starts and all recorded starts must also coincide, only the return can absorb each remaining gap. Exact agreement of all eight is equivalent to $D<=2e$. The paper bounds $D$ between 5.85802175 and 5.88613078 millionths, controlled by the high-field phase. An error of two millionths allows the first agreement for each pair and excludes the second. At three millionths one fixed eight-value record fits every admitted pair.

*Reader.* The proposed fixed record has starts zero and returns $(41,41,42.921,42.75)$ millionths in low-phase, low-scalar, high-phase, high-scalar order. Its exact quotient is $42.921/42.75=251/250$. The eight numerical bands needed to verify that *every* history fits that fixed record within three millionths are not printed on this page. The single bound on $D$ proves the pairwise criterion. It cannot by itself identify one fixed record for every pair. The paper attributes the stronger enclosure to a calculation. I leave that numerical step for the supplied companion.

// SECTION 14
#part([One calibrated channel still contains the flight-time signal], [Article p. 14, §14, ratio table, gain paragraphs and optical-path identity.])
*Article.* At $e=10^(-7)$, enlarge each positive increment interval by $2e$. Lower high-field and upper low-field endpoints bound the field ratio from below, and reverse endpoints bound it above. The threshold 1.04 separates the laws in either channel. A fixed within-run offset cancels and a common channel unit change cancels if the error is rescaled with it. An independent high-to-low gain per fitted law can absorb the separation at 6% but the threshold survives 1% gain variation. Dividing $dot(phi)=sigma_0/(A C^2)$ by the magnitude of the ray speed $v/A$ cancels $A$. The scalar increment integrates $sigma_0/(v C^2)$ over the two axial coordinate legs. It gives the sharper direct lower bound 0.00004487554 and incremental upper bound 0.000040202. For matched exact $L$ and rates the direct scalar-only field ratio begins at $1+3b$ when distance goes to zero first. The double ratio cancels that order in $B^2$.

*Reader.* I applied the worst 1% gain to all four tabulated extremes, and tested the exact rational $1.04/Q$ against $[0.94,1.06]$ at both ends of all four bands. All eight bound checks give the stated distinctions. This test does not assign one shared nuisance gain to both models or both channels. Approaching the ideal limit requires the stated relative distance and scalar error to vanish.

#pagebreak()
#title[Where the mathematical proof ends]
// SECTION 15
#part([A corner test is sharp on its stated product], [Article p. 15, §15, theorem and proof, finite witnesses, variable-distance example, final scope paragraph.])
*Article.* Let the low-field phase and scalar increments be $a,s$ and high-field counterparts $b,t$. In a product of four closed intervals with positive lower endpoints, $R=frac(b s, t a)>k$ everywhere for $k>=0$ exactly when $k t_"hi" a_"hi"<b_"lo" s_"lo"$. For necessity take that included corner. For sufficiency bound each positive product monotonically and use $k>=0$. Equality fails the strict test. Singleton positive bands are allowed. B’s outer boxes separate the laws at $201/200$. For A a direct marginal box fails even at a cutoff its paired histories clear. The article also gives a fine incremental example with a positive minimum and a larger admissible phase error giving a physical subthreshold reading.

*Article.* A variable-distance incremental example keeps every same-return ratio above 0.99. Mixing extremes from different histories produces a tuple at or below 0.25025011 in any enclosing Cartesian product. A reachable corner of one fixed history’s independent instrument-error box need not be reachable after taking the bounds over many histories. This explains why the arithmetic proof alone neither proves physical ambiguity nor rules it out.

*Prerequisite.* Ordered real arithmetic and strict positivity justify cross-multiplication. A product over *admissible* measurements would require independent attainability or a proof relating it to the physical set. The numerical witness bounds are quoted from the article. Its formal theorem covers only the arithmetic equivalence.

// SECTION 16
#part([What the comparison establishes about the source], [Article p. 16, §16 and §16.1.])
*Article.* The six earlier studies separately concerned bare-flow symmetry, selection of a material rest line, an affine scalar branch, optical freedom, clock-coupling freedom and spacelike clock order. This study varies magnetic strength while deriving stress, geometry, free-current polarization and the material rate separately for each action. The incremental law conditionally recovers its Einstein–Maxwell–scalar–clock-dust sector. The direct law is a counterexample to extrapolating the common zero-field normalization to the same finite prediction. Which law describes nature, unrestricted source-to-GR recovery and an independent overall judgment on the original question remain open.

*Reader.* The source is the article’s summary of earlier results and its own attribution history. I did not independently read those studies or their earlier reviews. A check of the finite experiment, an independent research-system comparison, and empirical validation would require different evidence.

// SECTION 17
#part([What was formally and independently checked], [Article p. 17, §17, Lean declaration, links and bibliography. The proposition is on p. 15.])
*Article.* The named declaration ends in `robust_threshold_iff_corner`. The reported fresh kernel and export bind the original real-arithmetic proposition and its imports. The paper identifies 6,589 imported declarations out of 6,593 reached rows, and names the three logical axioms. The optics, four-dimensional geometry, stability test and physical interval enclosures have separate analytic or computational support.

*Reader.* I reconstructed the interval result from the article and checked the independent numerical cases described above. The Lean source, declaration export, author code, technical assessments and public companions remained unopened. I inspected the final-page PDF annotations and saw relative destinations for a reading guide, a claim map and primary-source locations. Those files are intentionally absent from the one-PDF neutral packet. Their operability in the full public package requires a subsequent check.

#pagebreak()
#title[Scope of this first reading]
The independent calculation and this account were completed before comparison with another reader or with the authors’ technical files. The first account locates each conclusion by page, section and display or paragraph because the article’s displayed equations are unnumbered. The operational evidence identifies the exact article, tests, native assignment, compiled note and rendered pages.

#part([Prior exposure], [Reader’s own disclosure.])
Before delivery I saw the project and role instructions, the assignment’s identity and subject, and general project context. That context included the unresolved source-order premise and historical high-level activity in earlier cycles. I saw neutral workflow guidance about the distinction between a physical substrate and the adopted general-relativistic benchmark. No manuscript, author comparison, earlier candidate text, first assessment of this edition or worked reconstruction was delivered at startup. Operational searches exposed filenames of unrelated historical examples and protected predecessor titles, without opening their content.

The first scientific material about this edition consisted of the neutral profile and request and the one supplied paper. Its own abstract gave the intended result before the derivation. Sections 15–17 report earlier checks and internal decisions. Those statements inside the supplied paper were visible on the initial pass. I also used machine text extraction from this same PDF and its page images. I used the qualified offline runner for rendering and inspected the PDF link metadata without opening destinations. I derived the independent rational test directly from the printed equations.

#part([What I could reconstruct], [Scientific review boundary.])
The article supplies the physical conditions needed to separate the two readings and the conditions under which equality can occur. The local pointwise calibration and the stability limitation both have stated hypotheses. The short-distance number, moving-current speed in the printed example, Ricci contractions, common ratio and gain test have independent checks here. The exact finite enclosures and universal fit of the fixed eight readings are reported calculations. Their complete input bands and computation lie beyond the sealed first packet. I found no contradiction in those quantities on the basis of the article.

#part([Readability and navigation], [Article pp. 1–17, two independent renders of the same input.])
I inspected every page, including the pressure and optical formulas, both curvature determinants, the two displayed metrics, the finite-readout tables, the long mathematical paragraphs and the bibliography. All 17 page numbers, displayed signs, radical signs, subscripts, accented symbols and table cells were readable. I found no clipping or content overlap. The three notation or navigation clarifications above concern the coordinate covector on p. 7, the location of the C preparation on p. 9, and the null cone used for the spacelike check on p. 11. None requires a different numerical result. The per-page observations and exact render digests accompany this signed first account.
