#set page(paper:"us-letter",margin:(x:0.82in,top:0.70in,bottom:0.72in),
  footer:context [#set text(size:8.5pt,fill:luma(80))
    Study 7 · first technical fidelity assessment #h(1fr) #counter(page).display("1")])
#set text(font:"Libertinus Serif",size:10.85pt)
#set par(leading:0.67em)
#set heading(numbering:none)
#show heading.where(level:1): set text(size:16.5pt)
#show heading.where(level:2): set text(size:12pt)
#let tr=math.op("tr")
#text(size:22pt,weight:"bold")[Technical review of the magnetic clock paper]
#v(1pt)
#text(size:10pt,fill:luma(65))[First public-package edition · 2026-12-02-magnetic-clock-r1 · independent assessment]

*One equation needs correction before this edition passes technical review.* The scalar stress, curvature determinant, material and optical characteristic velocities, measurement enclosures and four-reading theorem agree with the inspected evidence. The left side of the first equation on article page 3 places a variation outside an entire fraction. Read literally, that side vanishes. The two previous corrections to the earlier measurement candidate are present and legible in the public paper. I preserved this assessment before receiving the independent reader’s reconstruction.

= The volume variation in the field equations <variation>
Article page 3, editable line 48, uses $V=sqrt(-det pi)$ for a nondegenerate Lorentzian momentum density $pi$. For an arbitrary variation, determinant differentiation gives
$ frac(delta V,V)=frac(1,2) tr lr((pi^(-1) delta pi)). $
The left numerator must include both the variation symbol and the volume. The enlarged detail below is taken directly from the submitted edition.
#align(center,image("variation-detail-tight.png",width:49%))
For a diagnostic path take $pi(epsilon)=(1+epsilon)pi$ near zero in four dimensions. Then $V(epsilon)=(1+epsilon)^2 V(0)$. The relative variation is two, as is one half of the trace. The variation of $V(epsilon)/V(epsilon)$ is zero. The misplaced symbol therefore changes a nonzero identity. Replace the left side by the explicitly grouped native expression #raw("frac(delta V, V)"). Rebuild the edition, update its changed source and output references, and inspect page 3 and any reflow against this path. The receipt includes the previous version and exact crop.

*Claims C07-01 through C07-04, article pages 2–6.* Off shell the current reflection gives Lorentzian curvature momentum from positive $K$ and nonzero $J$. Differentiating the optical generator with the corrected volume identity yields $delta_P Q=-T^M : delta P$. In the incremental envelope the implicit curvature derivative cancels, whereas direct affine addition retains the initial curvature Hessian. This supports local additive Maxwell energy at fixed total momentum. Equating the source ontology itself with this constituted theory would require additional physics. The conserved-current and affine-fluid antecedents are identified correctly. @kw @brown @pop

For weak biases $1/16$ and $1/4$ the complete incremental Jacobian has rank ten. The axial fold at $1/2$ loses one rank, and the $12$ shear has factor $1-b$. Both versions of the direct Hessian and the moving-current optical reduction reproduce. The direct longitudinal density speed squared is negative at nonzero regular bias, while the two axial light polarizations have a real speed. The repeated pressureless root permits the smooth pre-caustic incremental example. Number, magnetic flux and scalar momentum propagate the homogeneous Hamiltonian constraint, and momentum flux vanishes. These statements distinguish a true homogeneous solution from stability to generic disturbances. @kreiss @jacobs

#pagebreak()
= Curvature, calibration and clock order <curvature>
*Claims C07-05 and C07-06, article pages 7–8.* At fixed coordinate matter data the two displayed positive curvature preimages give identical covariant Ricci but different Ricci scalars, 1 and $24/25$. The mixed tidal entry also differs. These are separate constrained local histories meeting stated pointwise conditions. The positive-covariant-Ricci result assumes that the full curvature already comes from a four-dimensional Lorentz solution.

Hall and Lonie’s equations (9)–(10) give the compatible symmetric forms. In class A they span the conformal line. Class O has zero curvature. The common kernel in classes C and D excludes a positive definite Ricci tensor, and equation (5) restricts Ricci to a multiple of the Lorentz metric on a two-plane in class B. Strict positivity excludes that possibility. The paper credits this classification and identifies the project Director’s commutant proof as an alternative. The traces of $A S$ and $S A$ agree, so $S=g^(-1)h$ is self-adjoint for positive Ricci and diagonalizable. Mixed curvature between distinct eigenspaces vanishes. A one-dimensional summand or a Lorentz two-plane contradicts strict Ricci positivity. @hall

The scale test adds physical information beyond the conformal line. The current has density weight one. An independent change of basis with determinant ten and a mixed time/spatial entry gives scale $1/3$ for a representative three times the transformed metric. Treating the current as an ordinary vector gives $1/300$. This factor-of-100 difference independently checks the weight. The Maxwell residual and nonzero timelike current remain necessary on the adopted incremental branch.

*Claims C07-07 through C07-09, article pages 9–11.* Common emission data include proper density, bare frequency, nonzero action, initial material phase and scalar rate. On each run one emitter reads both channels at the departure and return of its own axial pulse. The two investigators’ different optical error conventions and reflector distances are kept distinct. Time-paired separation in preparations A and B and an inconclusive enlarged enclosure at weaker field reproduce. The small-bias and short-distance calculation gives a direct-minus-incremental response beginning with $frac(15,4)b^2+9b H_0 L$ in the stated initial data. The supplied finite shear controls place the incremental ratio below or above one with its ideal limit fixed.

For constant positive advected action, the one-form paired with the current is invariant under the compensated comoving phase shift. With nonconstant action the additional term is $-f$ times the differential of the action. For another smooth tilt $f=chi/5$, preparation C still gives a timelike adjusted phase gradient with squared norm at most $-24/25$. Its central emission and return stay fixed, and the shifted emitter-minus-mirror difference is at most $-7249/5000000000$ while the untilted difference is positive. This result concerns a remote phase assignment at fixed central observations. It does not fix an absolute substrate order.

#pagebreak()
= Eight endpoints, four increments and one ratio <readings>
*Claims C07-10 through C07-12, article pages 12–14.* At $10^(-7)$ absolute error per calibrated endpoint in preparation C, the balanced multiplicative shifts give exactly $251/250$ for the double ratio in either law. They can be assigned to the actual return readouts within the error budget. The high-field scalar reading alone separates at 0.000042. The two high-to-low ratios, one per channel, likewise separate at 1.04. The scalar responds to optical flight time, and the double ratio removes that leading travel-time change. Different gains between the two field runs alter the single-channel test. The attribution distinguishes the senior’s high-field scalar comparison, the Director’s full endpoint test, the manager’s optical-path control and the senior’s gain test.

For each allowed pair of physical histories, let $D$ be the maximum absolute difference of corresponding true increments in their calibrated units. Independent endpoint shifts at most $e$ allow coincident increments iff $D<=4e$. With corresponding true starts equal, all eight endpoints can coincide iff $D<=2e$. These are decisions about attainable common records. The numerical covering intervals for $D$ need not attain their stated endpoints.

I tested another uncertainty, $e=2.8 times 10^(-6)$ per endpoint. Recombining independently the upper and lower true component bands gives $5.85802175 <= 10^6 D <= 5.88613078$. Only the high-field phase can realize the maximum for an admissible pair. Consequently $4e$ exceeds every possible $D$ while $2e$ lies below every possible $D$. Increments can coincide for each pair, yet no pair can give the same eight measured endpoints. This independent input change tests the distinction that the accepted analysis makes.

*Claim C07-13, article pages 15 and 17.* I checked the exact declaration under both documented import names, each in a separate fresh environment. It quantifies over nine real parameters with four positive closed intervals plus a nonnegative threshold. Positivity permits division by the denominator. The adverse corner belongs to the closed Cartesian product, giving the strict necessity test. Physical correlations may exclude that corner. The conditional inference to an actual physical set goes from a uniform box guarantee to its subset.

The independent scientific and nonvacuity opinions are attributed to different participants and attached at exact versions. The independent positive-density example at magnetic strengths $1/5$ and $2/5$ with distance $1/6144$ yields a least fine box ratio above 0.99716. A permitted high-field phase shift under the altered $1/80$-rad tolerance gives an actual reading below $199/200$. A genuinely physical shared return and positivity of each scalar increment are separate premises in this application. The verified real-arithmetic theorem does not prove the field equations.

#pagebreak()
= Source history and the detached edition <delivery>
*Claim C07-14, article page 16.* I reopened the six preceding papers’ signed passages against their source files. Study 1 distinguishes regular bare flow from additional clock, volume and spatial ruler data. Study 2 distinguishes a vacuum metric from a nondegenerate fluid that can select a rest line. Study 3 studies a regular affine scalar determinant through a change in Ricci rank. Study 4 varies polarization propagation on one specified gravitational history. Study 5 has different material displays at one common optical reception event. Study 6 uses vacuum chronology and marked free-fall durations, while its fixed-observer example leaves a spacelike ranking ambiguous. The present material-clock construction and its assumptions support a different, conditional forward comparison. The surviving open questions about the original substrate and the broader pending assessment are stated accurately.

The source/register check covered 30 original and predecessor passages, all 54 packaged files with archived source provenance, and the signed statement and proof spans of all 14 accepted claim IDs. The two investigators received the initial actions, fold, longitudinal issue and comparison proposal. They used different variables and distance/error preparations but the same normalized bias pair. The paper records the first measurement edition’s rejection and its successor’s acceptance. Later curvature, order and coarse-readout evidence is identified in the technical record. These internal results concern one model family and carry no external scientific judgment.

*Independent public reproduction.* I extracted the 81-file archive into a new empty directory and compared every file with the frozen reading folder. The package checker verified all 80 indexed component hashes, and the independently pinned inventory binds the 81st file. All 17 standard-library calculations and the five symbolic calculations reproduced their advertised outputs. The symbolic run used Python 3.12.13, SymPy 1.14.0 and mpmath 1.3.0. A detached typeset with the qualified fonts reproduced the exact 17-page PDF.

Each Lean route compiled the exact source and ran a fresh kernel check through its own import name. The theorem reported #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). Its qualified structural comparison verifies 6,589 imported rows among 6,593 reachable declarations. Success of the two separate imports does not prescribe loading both modules into one environment. The technical receipt binds the paper, both import outputs, the per-page visual observations and the independent error and basis calculations. The distinct reader’s reconstructed argument is reserved for the subsequent two-direction comparison.

#block[#set text(size:9pt)
  #set par(leading:0.43em)
  #bibliography("sources.yml",style:"apa",title:[Primary literature checked])]

