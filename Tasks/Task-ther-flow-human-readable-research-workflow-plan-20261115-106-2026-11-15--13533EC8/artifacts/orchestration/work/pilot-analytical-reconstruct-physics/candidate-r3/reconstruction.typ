#set page(paper: "us-letter", margin: (x: 0.85in, y: 0.7in), numbering: "1")
#set text(size: 10.5pt)
#set heading(numbering: none)

= Independent reconstruction of the observer rest-space projector pilot

Research edition `d5da9fef2774ae5af5cf70d8e7767f07`. The reading profile calls for gravitation and mathematical-physics researchers and referees familiar with real linear algebra, tensor notation, stationarity and compact support. The declared prerequisite identifies the one dependency across the parts and where the notation and variational premises appear. The transitions reconstructed below are supplied by the rendered parts themselves. The anchor numbers refer to the ordered coverage record.

The task is to identify what can be established once a pairing and normalized observer are given, then to follow a separate example from the adopted Dynamics benchmark. The proposed Æther-flow source supplies a smooth four-dimensional manifold and an untyped source-order symbol. The paper leaves the recovery of the metric, observer structure and adopted dynamics from that source open.

== Part 1. Ordered orthogonality

*1. Abstract, page 1.* The construction adds an observer-direction term to an input vector. The normalization makes the new ordered pairing vanish, so a second correction has coefficient zero. The abstract previews a real admissible example with a nonzero fixed vector and points to Part 2 for both idempotence and the distinct Dynamics calculation. The two projector claims concern exact pointwise algebra under the displayed premises.

*2. Section 1, page 1.* At a single event, an observer gives a direction against which to compare other vectors. The local question is which correction along that direction removes the ordered pairing and what the rule then does to its own output. In the mathematical setting $V$ is a real vector space and $g: V times V -> bb(R)$ is real bilinear. The argument permits an arbitrary dimension and even nonsymmetric or degenerate forms. The physical motivation comes from the separately adopted GR benchmark.

*3. Section 1, Equation (1), page 1.* Choose $c > 0$ and $u in V$ with $g(u,u) = -c^2$. Positivity makes $c^2$ nonzero, and the prescribed pairing of the direction with itself supplies the minus sign in the later cancellation. These are premises of the pointwise calculation.

*4. Section 1, Equation (2), page 1.* For every $v in V$, set $P(v) = v + (g(u,v)/c^2)u$. The scalar multiple of $u$ is defined using the same first slot and nonzero denominator as in the normalization. The output belongs to $V$ by the vector-space operations.

*5. Section 2, Equations (3)–(4), pages 1–2.* Second-slot linearity expands $g(u,P(v))$ to $g(u,v) + (g(u,v)/c^2)g(u,u)$. Inserting $-c^2$ makes the correction term $-g(u,v)$, giving zero for each $v$. The observer stays in the first slot throughout.

*6. Section 3, Equations (5)–(6), page 2.* The coordinate form $g(x,y) = -x_1 y_1 + x_2 y_2$ on $bb(R)^2$ is linear in either slot with the other fixed. With $c=1$ and $u=(1,0)$ it has $g(u,u)=-1$, as required. Then $g(u,(a,b))=-a$ and $P(a,b)=(0,b)$. In particular $P(0,1)=(0,1)$, whose second component proves that the fixed vector is nonzero. This is a witness to the premises and the fixed-vector claim in one two-dimensional model. The text reports retained formal evidence for admissibility and the fixed-vector equality and retained scientific review for the explicit nonzero check.

The first part's title block and final paragraph point to Part 2 and its Section 1. The second part identifies Part 1 as the predecessor. Its opening recalls the same $V,g,c,u$ and the full cancellation from Part 1, Section 2. The guide identifies the corresponding edition, the two filenames and the PDF and guide locations inside the work. The staged reading package resolves both positions through its frozen ordered PDF table. The guide describes the repository destinations for the reviewed edition.

== Part 2. Idempotence and the Dynamics coefficient

=== Applying the projector twice and interpreting its scope

*7. Section 1, Equations (1)–(2), page 1.* Substitute $P(v)$ for $v$ in the rule. The new coefficient is $g(u,P(v))/c^2$. Part 1, Section 2 gives its numerator as zero, and this section reproduces the expansion and the nonzero-denominator check. Thus $P(P(v))=P(v)$ under the same local premises for every input. The second application fixes any first output.

*8. Section 2, page 1.* In the stated GR application, $V$ is the tangent space at the event and $u$ is the observer's four-velocity. The convention is $(-+++)$ and the coordinates carry length units. The metric components are dimensionless in these coordinates. The scalar $g(u,v)$ has the units of velocity times the units of $v$. Dividing by the square of a speed and multiplying by $u$ returns the units of $v$. This dimensional reading applies to the physical interpretation of the real algebra.

*9. Section 2, pages 1–2.* Ordered orthogonality and idempotence are local exact identities. The required algebra uses the normalized pairing at one point. Its scope ends before global hypersurface orthogonality, a general image-dimension conclusion, a positive spatial metric, clock or measurement laws and dynamical equations. The review and formal checks reported in the parts concern the two local identities under the printed premises.

*10. Close of Section 2, page 2.* The paper identifies the source starting data and the missing step. Recovering the metric and observer structure from the source would be required to turn the benchmark construction into a source result. The exact local identities establish the normalized observer calculation within the benchmark and leave that step open.

=== Scalar slots and cancellation in Dynamics

*11. Section 3.1, page 2.* Fix a point and a pair of indices $mu,nu$ in the four-dimensional, smooth, time-oriented Lorentzian benchmark. The paper takes signature $(-+++)$, the Levi-Civita connection, length coordinates with $x^0 = c t$ in a time-adapted chart, $c>0$, Newton's constant $G>0$ and fixed $Lambda$. The slots $E,m,S$ stand for $G_(mu nu),g_(mu nu),T_(mu nu)$, respectively. The selected fixed-component equivalence treats the seven inputs $c,pi_"arg",G,Lambda,E,m,S$ as reals and explicitly assumes $c$, $pi_"arg"$ and $G$ nonzero. The benchmark identifies $pi_"arg"$ with $pi$.

*16. Section 3.2, Equations (3)–(5), page 2.* The paper defines $A=c^3/(16 pi_"arg" G)$ and $B=A(E+Lambda m)-S/(2c)$. Both the numerator and denominator of $A$ are nonzero and $2c$ is nonzero. Dividing the matter prefactor by $A$ gives $kappa=(1/(2c))/A=8 pi_"arg" G/c^4$. This gives $A kappa=1/(2c)$ and makes the bulk scalar $B=A(E+Lambda m-kappa S)$.

*17. Section 3.2, Equation (6) and the following paragraph, page 2.* If $B=0$, cancellation of the nonzero $A$ gives $E+Lambda m=kappa S$. Conversely this component equation zeros the bracket and hence $B$. In the benchmark this becomes $G_(mu nu)+Lambda g_(mu nu)=(8 pi G/c^4)T_(mu nu)$, with the cosmological term absent upon setting $Lambda=0$. The equivalence alone takes the value of $B$ as its input. The manuscript reports compile and kernel replay evidence for the scalar candidate and leaves public formal-proof acceptance unverified.

=== The variational input and interior field equation

*13. Opening of Section 3.3, page 2.* The variational argument supplies the input $B=0$ for the preceding implication. The benchmark adopts an Einstein–Hilbert term and a specified matter action for $psi$. Section 3.3 on pages 2–4 fixes those terms, reduces the first variation to a bulk contraction and applies stationarity with admissible local tests.

*12. Section 3.3, Equation (7), pages 2–3.* The benchmark adopts $S_"eff"[g,psi]=A integral_M dif^4 x sqrt(-g)(R-2 Lambda)+S_m[g,psi]$, with its gravitational prefactor $A$ and the metric determinant under the square root. The density is dimensionless in length coordinates, $R$ and $Lambda$ have inverse-length-squared units, the coordinate volume has length to the fourth power, and $c^3/G$ has mass per time. The gravitational term has action units of mass times length squared per time.

*14. Section 3.3, Equation (8), page 3.* Defining physical stress by $T_(mu nu)=-(2c/sqrt(-g)) delta S_m/(delta g^(mu nu))$ fixes both the sign and normalization. With matter on shell, solving this definition for the functional derivative gives the bulk term $-sqrt(-g) T_(mu nu) delta g^(mu nu)/(2c)$. The varied gravitational variable is the symmetric inverse metric at fixed $Lambda$.

*15. Section 3.3, the calculation preceding Equation (9), page 3.* The determinant identity starts with the covariant metric variation. Varying the inverse relation gives $delta sqrt(-g) = -(1/2) sqrt(-g) g_(mu nu) delta g^(mu nu)$. The stated curvature convention is $[nabla_mu,nabla_nu] V^rho = R^rho_(sigma mu nu)V^sigma$ with $R_(mu nu) = R^rho_(mu rho nu)$. In $delta R$, the contraction of $R_(mu nu)$ with $delta g^(mu nu)$ supplies the Ricci term. In the remaining contraction, substitute $delta R_(mu nu)=nabla_rho delta Gamma^rho_(nu mu)-nabla_nu delta Gamma^rho_(rho mu)$. Metric compatibility lets the inverse metric pass through both covariant derivatives. This gives a divergence with $W^rho = g^(mu nu) delta Gamma^rho_(nu mu) - g^(mu rho) delta Gamma^sigma_(sigma mu)$. Its support follows from the local first-derivative dependence of the connection variation and the smooth interior compact support of the metric variation. Stokes then gives zero for the integrated divergence. The density term contributes $(-R/2+Lambda)g_(mu nu)$, yielding $G_(mu nu)+Lambda g_(mu nu)$ after addition of the Ricci term. Combining this result with Equation (8) gives Equation (9), the coefficient $A(G_(mu nu)+Lambda g_(mu nu))-T_(mu nu)/(2c)$ contracted with the inverse-metric variation against the positive density. This is the tensor-component instance of $B$.

*18. Section 3.3, paragraphs after Equation (9), page 3.* Stationarity is assumed for smooth compactly supported symmetric inverse-metric variations in the interior. Independent scalar tests for each symmetric component must be available in a chart near the point. With a continuous full coefficient, a nonzero component has a fixed nonzero sign on a neighborhood. Give that component a nonnegative nonzero bump in the neighborhood, placing the same bump in the transposed slot for an off-diagonal component. The factor of two there and the strictly positive density preserve the nonzero sign of the integral. This contradicts stationarity, so the coefficient vanishes pointwise on the covered interior. Equation (6) then applies to every pair of components. This step uses the conditional variational argument printed in the part.

*19. End of Section 3.3, pages 3–4.* For locally integrable coefficients the same independent tests give distributional vanishing after multiplication by the smooth positive density. Multiplying by its smooth reciprocal yields distributional vanishing of the components and hence almost-everywhere vanishing for the locally integrable representative. The part reserves pointwise conclusions for further justification in this regime. A finite-boundary treatment requires its own admissible boundary conditions and compatible boundary action with actual cancellation. The retained boundary algebra assumes cancellation. The full geometric variation and interior fundamental-lemma step retain separate formal obligations. Deriving the adopted action or its equivalent dynamics from independently specified source laws remains open.

== Review evidence

The first reading used the delivered guide, exact declared reader profile and prerequisite, both ordered PDFs and all 19 neutral anchors. The full text and rendered equations were inspected in order across both pages of Part 1 and all four pages of Part 2 with the project PyMuPDF runtime. The stage files and the section and equation locators in this account are bound by their hashes in the review record. References and their print destinations were read in the parts. The text gave the applicability of the cited divergence step through compact interior support.

The held generation-2 admission for `pilot-analytical-reconstruct-physics` is revision 573, round 3. Its actual native launch and the exact dispatch record the isolated start and inherited settings. The delivered package was the first encounter with the assessed arguments after ordinary project and role preparation. The original assessment was written before exposure to another assessment or technical comparison. The exact frozen memory input contained zero source documents. The repeated `dynamics-upstream` locator is retained at positions 13 and 18. The first entry identifies the role of the variational argument, and the second reconstructs the decisive stationarity inference.

The required writing references were read in their project order. The unchanged physics-writing specialization comes from the original adoption recorded in `Verification/aether-initialization/governance/writing-adoption-result.json`. The adapter, successor and review rubric are project references. The rubric origin and exact dispatch identify the slice and delivered inputs.

- `.agents/skills/communication/SKILL.md` 
  `254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e`
- `.agents/skills/communication-physics-writing/SKILL.md` 
  `867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87`
- `.agents/skills/communication-physics-writing/references/lean-typst-publication.md` 
  `33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4`
- `.agents/skills/communication-physics-writing/references/human-readable-v2.md` 
  `e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c`
- `.agents/skills/communication-physics-writing/references/human-readable-packets-v2.md`, lines 51–94. The source file matches `4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c`. The supplied reconstruction section matches `b96e1fda9af9289aa22ea48687e1692352e9c1a9392a55655a6145ec46dc7e43`.

The two arguments are reconstructible from this packet under the declared reader profile. This disposition answers the first-reader gate. Technical correspondence, formal acceptance, qualified all-page layout review and installation have their own evidence and decisions.
