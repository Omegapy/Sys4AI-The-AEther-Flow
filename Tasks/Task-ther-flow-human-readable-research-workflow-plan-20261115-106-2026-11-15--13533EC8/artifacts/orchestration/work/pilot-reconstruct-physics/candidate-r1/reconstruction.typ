#set page(margin: 0.86in)
#set text(size: 10.5pt)
#set par(justify: false)
#set heading(numbering: none)

= Independent reconstruction of the projector pilot

Work #raw("observer-rest-projector-pilot"). Edition #raw("585742a401ec4a27a9ea90fd7c9778d1"). First assessment, round 1, generation 2, Task #raw("TASK-20261115-13533EC8").

== Part 1. Ordered orthogonality

*Abstract, page 1 (locator 1).* The reader starts with what a normalized observer direction lets one infer at an event in the adopted general relativity benchmark. The first result identifies a correction along that direction which makes the ordered pairing vanish. The second applies the same map again. A real two-dimensional example realizes the premises and exhibits a nonzero vector that survives the projection. A separate Dynamics calculation concerns a bulk coefficient in the adopted metric variation.

*Section 1, page 1 (locator 2).* Fix a real vector space $V$ and a real bilinear form $g : V times V -> bb(R)$. The benchmark problem supplies a velocity direction at a point, represented in the algebra by $u in V$. The rule takes an arbitrary $v in V$ and uses the ordered pairing with $u$ in the first slot. The algebra admits arbitrary dimension and a degenerate or nonsymmetric $g$. The physical identification with a tangent space and a Lorentzian metric belongs to the adopted benchmark.

*Section 1, equation (1) (locator 3).* Take a real $c > 0$ and a vector with $g(u,u) = -c^2$. The negative sign fixes the sign of the correction below. Positivity ensures $c^2 != 0$, the condition needed to divide by it.

*Section 1, equation (2) (locator 4).* Define $P(v) = v + (g(u,v) / c^2) u$. The added vector is parallel to $u$. Pairing it against $u$ in the first slot brings in the prescribed value of $g(u,u)$, so a correction proportional to $g(u,v)$ can cancel the original pairing.

*Section 2, equations (3) and (4), pages 1–2 (locator 5).* Apply linearity in the second slot and use the normalization.
$ g(u,P(v)) = g(u,v) + (g(u,v) / c^2) g(u,u)
  = g(u,v) - (g(u,v) / c^2) c^2 = 0. $
The last equality uses the nonzero $c^2$. This is an exact equality for all $v$. The pairing that vanishes is the same one the map reads to set the size of its correction, which makes the result usable in Part 2, Section 1.

*Section 3, equations (5) and (6), page 2 (locator 6).* In $bb(R)^2$, take $c=1$, $u=(1,0)$ and the form with diagonal entries $-1$ and $1$. Its coordinate formula is linear in each slot and gives $g(u,u)=-1$. For $v=(a,b)$ the ordered pairing is $-a$ and the correction subtracts $(a,0)$. Thus $P(a,b)=(0,b)$ and $P(0,1)=(0,1)$. The surviving second coordinate certifies a nonzero fixed vector. The witness realizes the algebraic premises and exhibits a nontrivial output. The dimension of the image in a general model is beyond that example.

== Part 2. Idempotence and physical scope

*Section 1, equations (1) and (2), page 1 (locator 7).* Part 2 restates the same $V,g,c,u$ and map. It points to the full ordered calculation in Part 1, Section 2, and reproduces the key cancellation under the same assumptions. Substituting the vector $P(v) in V$ for $v$ gives $P(P(v)) = P(v) + (g(u,P(v)) / c^2) u$. The numerator of the added term vanishes by ordered orthogonality, so every output is fixed by a second application. This use of Part 1 requires its ordered pairing and normalization at the same point. The local restatement makes the dependency recoverable from Part 2 as well.

*Section 2, page 1 (locator 8).* In the physical application, $V$ is the tangent space at an event and $u$ the observer four-velocity. The benchmark uses Lorentzian signature $(-+++)$ and length coordinates, so the metric components are dimensionless in that convention. With $u$ and $c$ in velocity units, $g(u,v)$ has units of velocity times those of $v$. Division by $c^2$ and multiplication by $u$ give the correction the units of $v$. The ordered algebra has a rest-space interpretation under those physical choices.

*Section 2, pages 1–2 (locator 9).* The result is exact and pointwise. The algebra uses the form, $u$ and its normalization. A general image dimension, a positive-definite spatial metric, global hypersurface orthogonality and clock or measurement laws require separate arguments. The paper describes the two Lean checks as covering the pointwise identities and records scientific review of their stated premises.

*Section 2, page 2 (locator 10).* The Æther-flow physical source starts with a smooth four-dimensional manifold and an untyped source-order symbol. Obtaining the benchmark metric and observer structure from this source remains open. The proof establishes the ordered identities and witness under the given assumptions. It then changes subject to a coefficient in a separate variational calculation. That coefficient has no dependence on the projector proof.

== Part 2. The Dynamics coefficient

*Section 3.1, page 2 (locator 11).* The adopted spacetime is smooth, four-dimensional, time-oriented and Lorentzian, with signature $(-+++)$ and the Levi-Civita connection. The coordinates have length units, with $x^0 = c t$ in a time-adapted chart. At a fixed point and a fixed pair of indices from 0 through 3, the scalar slots $E,m,S$ stand for $G_(mu nu),g_(mu nu),T_(mu nu)$. The indexed $G$ is the Einstein tensor and the unindexed $G$ is Newton's constant. The benchmark takes $c,G > 0$, uses a fixed $Lambda$ and sets $pi_"arg"$ to $pi$. The real algebra quantifies over arbitrary scalar slots and requires nonzero $c,pi_"arg",G$.

*Section 3.2, equations (3) and (4), page 2 (locator 16).* Define $A=c^3/(16 pi_"arg" G)$ and $B = A(E + Lambda m) - S/(2c)$. Both $A$ and $2c$ are nonzero. The ratio of the matter prefactor $1/(2c)$ to $A$ simplifies to $kappa = 8 pi_"arg" G/c^4$. In particular, $A kappa=1/(2c)$. This step isolates the coefficient multiplying the stress slot.

*Section 3.2, equations (5) and (6), page 2 (locator 17).* Use $A kappa=1/(2c)$ to factor $B = A(E+Lambda m-kappa S)$. In the forward implication divide the zero product by nonzero $A$. In the reverse implication a zero bracket makes $B=0$. After the benchmark identifies the slots and sets $pi_"arg"=pi$, the zero-coefficient premise yields $G_(mu nu)+Lambda g_(mu nu)=(8 pi G/c^4) T_(mu nu)$ for the chosen component. The $Lambda=0$ specialization drops the metric term. The paper reports compile and kernel replay for this scalar candidate and leaves public formal-proof acceptance unverified. The coefficient's vanishing requires the separate argument below.

*Section 3.3, equation (7), pages 2–3 (locator 12).* The benchmark adopts an Einstein–Hilbert action with the cosmological term and a specified matter action for fields $psi$. It uses $A$ at $pi_"arg"=pi$ to multiply the integral of $sqrt(-g)(R-2Lambda)$ over $M$. In the determinant occurrence of $g$, the square root is the Lorentzian volume density. The coordinate volume has length-to-the-fourth units, $R$ and $Lambda$ have inverse-length-squared units, and $A$ has units of mass per time. The gravitational term has units of action and can be added to the matter action.

*Section 3.3, pages 2–3 (locator 13).* The paper makes the zero-coefficient premise a consequence of the adopted variational setup. The matter action and inverse-metric derivative determine the stress sign and normalization. The gravitational variation uses the density and scalar curvature. The density supplies the curvature trace contribution and the cosmological term. The scalar-curvature variation supplies the Ricci term and a divergence through the connection variation. The paper gives this route as a variational outline. It invokes compact support to remove the divergence and cites Carroll at that step.

*Section 3.3, equation (8), page 3 (locator 14).* The stress convention is $T_(mu nu) = -(2c/sqrt(-g)) (delta S_m)/(delta g^(mu nu))$. Isolating the functional derivative gives the minus sign and factor $1/(2c)$. On the matter equations of motion the term in the inverse-metric variation is $-sqrt(-g) T_(mu nu) delta g^(mu nu)/(2c)$ in the integrand. With the stated length-coordinate and action conventions, this gives the stress component units of energy per spatial volume, so its contribution to $B$ has the units of $A(E+Lambda m)$.

*Section 3.3, equation (9), page 3 (locator 15).* With the divergence removed under the stated compact-support condition, the bulk variation pairs the symmetric coefficient with $delta g^(mu nu)$ against the positive density. The bracket in equation (9) is $A(G_(mu nu)+Lambda g_(mu nu))-T_(mu nu)/(2c)$. The action and stress normalization put this coefficient in the form of $B$ for each component.

*Section 3.3, page 3 (locator 18).* The neutral locator repeats locator 13. At the end of that subsection, stationarity makes the bulk integral zero for arbitrary admissible smooth compactly supported symmetric inverse-metric variations. The paper invokes the fundamental lemma with this arbitrariness, the symmetry of the coefficient and the positive density. The coefficient therefore vanishes pointwise, which supplies the premise for equation (6) component by component. The full geometric variation and formal treatment of that lemma remain separate obligations.

*Section 3.3, page 3 (locator 19).* The compact-support argument concerns the bulk variation. A finite-boundary problem needs admissible boundary data, a compatible boundary action and established cancellation. The retained boundary algebra takes cancellation as a hypothesis. Obtaining the adopted action or equivalent dynamics from independently specified Æther-flow source laws remains open. The resulting relation belongs to the adopted benchmark.

== Reading path and evidence boundary

The professional reader profile assumes real linear algebra, tensor-component notation, action stationarity and compact support. Its declared prerequisite is preparation for reading the equations and understanding the test variations. The delivered argument supplies the decisive cancellations, the dependency across the parts, the variational conditions and the limits on the resulting equations. This account takes the outline of the adopted variation as presented and requires no outside reading or added geometric proof. The paper is the basis of each coverage row.

I read all five pages in the two PDF positions returned by the bound reading window. Their first pages agree on the edition, adjacent part titles and filenames, and printed path to the guide. The guide names Part 1, Section 2 as the dependency of Part 2, Section 1, and points to the separate Dynamics example. Its links describe the intended review installation. For these staged bytes, the frozen ordered PDF table is the operative route to the files, as the guide explains. The PDF outlines and printed section names locate the substitutions above. Navigation after installation remains to be observed at that destination.

I verified the two PDF digests and used PyMuPDF 1.28.2 to read their text, outlines and link annotations. The 19 neutral locators came from the installed reconstruction reader. The coverage table preserves that order and both occurrences of the Dynamics subsection. This note follows the physical page order, where the scalar equivalence precedes its upstream variational explanation.

The initial context was a clean native assignment with the exact dispatch, rubric and reader package. I had no prior exposure to the delivered argument in this assignment. I preserved the first account before any technical comparison or other reader assessment. The exact assignment and admission records establish the review context. Technical fidelity, formal acceptance and all-page layout assessment have their own assigned checks.

== Exact evidence and governing reads

- Part 1 (2 pages)
  #text(size: 9pt)[#raw("part-0001.pdf")]
  #linebreak()
  SHA-256 #raw("e93e4f9175baee0b0457f0389260d6a1d03f5680e3f37d39c486137dcec597e1").
- Part 2 (3 pages)
  #text(size: 9pt)[#raw("part-0002.pdf")]
  #linebreak()
  SHA-256 #raw("672d63e751a3af9fbe27d7b5ab046e2d4333a10d41bea6732a102e2721787a71").
- Common package
  #text(size: 9pt)[#raw("package.json")]
  #linebreak()
  SHA-256 #raw("214c28389b008726c6ed3dfd5b523c5b98bf393492b3f44e3a1d9e4e14320cfb").
- Declared context
  #text(size: 9pt)[#raw("declared-context.json")]
  #linebreak()
  SHA-256 #raw("74d6d1db47f0c3435d088485abb5dcdb6d3eeca41060ac32ea4760b19ec31fc5").
- Declared profile
  #text(size: 9pt)[#raw("reader-profile.json")]
  #linebreak()
  SHA-256 #raw("cbc1f90a1e72361597e8e25a529cd28fd67739d151c40249c3bcc582a4750f17").
- Edition guide
  #text(size: 9pt)[#raw("guide.md")]
  #linebreak()
  SHA-256 #raw("a81519fdaf42611f3e624f1922b9e919630713a90b0d172b2f2e6ab05d3a6077").
- Declared prerequisite
  #text(size: 9pt)[#raw("reader-prerequisites.md")]
  #linebreak()
  SHA-256 #raw("48aa86dc2114255fe91807cb60af530d0b4a997e6c296ed328851acd6bf5a218").
- Dispatched bounded rubric
  #text(size: 9pt)[#raw("g2-pilot-independent-reconstruction-rubric.md")]
  #linebreak()
  SHA-256 #raw("b96e1fda9af9289aa22ea48687e1692352e9c1a9392a55655a6145ec46dc7e43").
- Original dispatch for this assignment
  #text(size: 9pt)[#raw("pilot-reconstruct-physics-dispatch-r1-1.json")]
  #linebreak()
  SHA-256 #raw("b80c0c6f00c85094d1b93ac3839b0c661e4c824a120066cc3826b7b31629b1e8").

The first reading packet bound the original dispatch, profile and exact evidence to the live assignment. The work used the installed communication and scientific-writing chain in the order shown from the parent skill through the bounded rubric. The project policies identify the original writing specialization's provenance. The adapter and successor are project-owned additions.

- Project soul
  #text(size: 9pt)[#raw("SOUL.md")]
  #linebreak()
  SHA-256 #raw("3aa4841fa9f2dc177beabaebd341368d797d224cce3bb18b3fd494f34fa473b2").
- Project role
  #text(size: 9pt)[#raw("ROLE.md")]
  #linebreak()
  SHA-256 #raw("8d7c10f78e4de18ba8cfeaed6e9235a01d2f68f96f4fce180d3582ec07129cd0").
- Project specifications
  #text(size: 9pt)[#raw("SPECS.md")]
  #linebreak()
  SHA-256 #raw("a13c292c793179599e8a5b1b9facdab3211ad392af3679db42fb3301db966dfd").
- Assigned role instructions
  #text(size: 9pt)[#raw("Roles/physics-researcher/AGENTS.md")]
  #linebreak()
  SHA-256 #raw("a193e2423bee274d3d2ce0a63e8e7f70ce539c7c3f1594b6006cfd76d725343b").
- Assigned role definition
  #text(size: 9pt)[#raw("Roles/physics-researcher/ROLE.md")]
  #linebreak()
  SHA-256 #raw("9877941337c41232a50e9eb89cb1e7dfe97d3653d4acb7f80acc40d2ac671dd0").
- Physics research policy
  #text(size: 9pt)[#raw("Policies/physics-research.md")]
  #linebreak()
  SHA-256 #raw("64010e8b7acf3ee05b391a6f4deb3ed154b029483126479dc745b86534516df8").
- Physics publication policy
  #text(size: 9pt)[#raw("Policies/physics-publication.md")]
  #linebreak()
  SHA-256 #raw("4dbb29ded56ea95c7714c77a259a3217cf77522b6fb1f1de66193121bf551597").
- Complete installed communication parent
  #text(size: 9pt)[#raw(".agents/skills/communication/SKILL.md")]
  #linebreak()
  SHA-256 #raw("254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e").
- Complete original user-supplied specialization at the publication-policy pin
  #text(size: 9pt)[#raw(".agents/skills/communication-physics-writing/SKILL.md")]
  #linebreak()
  SHA-256 #raw("867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87").
- Project-format adapter
  #text(size: 9pt)[#raw(".agents/skills/communication-physics-writing/references/lean-typst-publication.md")]
  #linebreak()
  SHA-256 #raw("33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4").
- Complete installed project workflow successor at its policy pin
  #text(size: 9pt)[#raw(".agents/skills/communication-physics-writing/references/human-readable-v2.md")]
  #linebreak()
  SHA-256 #raw("e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c").
- Independent reconstruction section (lines 51–94 only), matched to dispatched rubric bytes
  #text(size: 9pt)[#raw(".agents/skills/communication-physics-writing/references/human-readable-packets-v2.md")]
  #linebreak()
  SHA-256 #raw("4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c").
- Installed collaboration skill
  #text(size: 9pt)[#raw(".agents/skills/collaborate/SKILL.md")]
  #linebreak()
  SHA-256 #raw("a539c9faaa7365d25e391213287a4a9aa90ce118716051b2f69d0844ee3d945a").
