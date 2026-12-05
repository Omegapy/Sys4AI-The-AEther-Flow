#set document(title: "What the affine data determine")
#set page(paper: "us-letter", margin: (x: 0.78in, y: 0.70in), numbering: "1", number-align: center)
#set text(font: "Libertinus Serif", size: 10.4pt)
#set par(justify: false, leading: 0.48em)
#show heading.where(level: 1): set text(size: 19pt, fill: rgb("#163f51"))
#show heading.where(level: 2): set text(size: 13pt, fill: rgb("#163f51"))
#let paper = strong[Paper.]
#let prep = strong[Declared preparation.]
#let reader = strong[Reader supplied.]

= What the affine data determine <reading>
#text(size: 12pt)[An independent first reading of _Local Cauchy evolution and a curvature fold in an incremental affine gravity model_]

The paper constructs a local, continuously data-dependent development for compatible initial connection jets, neutral matter and prepared clock labels on an invertible branch of its chosen action. It also gives a different smooth history that reaches an explicit fold of the curvature-to-metric map in finite dust proper time. Neither example establishes evolution from the first data set to the second. The most consequential explanation I had to supply was how to apply a torus theorem when the compatible clock labels exist only on a material patch.

I read edition `affine-cauchy-article-r1`, its single PDF in printed order, pages 1–11, with the instructions, profile and part order supplied alongside it. My role was independent AI reader in mathematical relativity. I had no prior exposure to this paper, its derivation, its author discussions or its technical assessment. The declared preparation covers tensor calculus, differential forms, action variation, hypersurface and Maxwell constraints, principal symbols, energy estimates and Sobolev spaces. Below, *Paper* identifies an argument or a value the article gives, *Declared preparation* identifies field-standard steps used to read it, and *Reader supplied* identifies work necessary to fill an omission. Page numbers and display openings identify equations in the article's unnumbered displays.

== The question and the two examples · §1, p. 1
#paper The introductory box restricts the result to smooth constrained data on the three-torus with a future timelike current, positive single-stream density, fixed gauges, a regular chart and compatible labels. A connection gives parallel transport. Recovering a clock duration and developing the initial connection require additional structure. The second question is whether that structure can lose its inverse while ordinary metric and matter fields remain smooth.

== Constitutive choice · §2, p. 2
#paper The oriented four-manifold and unspecified intrinsic order are the source starting point. The torsion-free connection, current density $J$, three material scalars $theta,q,p$, scalar field $phi$, potential $A$, positive constants and zero cosmological constant are additional choices. The displays beginning $F = "d" A$ and $K = kappa^(-1)$ fix the curvature sign, the scalar subtraction, $chi = "d" theta + p "d" q$ and the oscillator energy $mu$. At fixed $J,mu,F$, one must invert $K=Y+lambda T^F(g(Y),F)$ locally. A second map, from the positive seed to the metric, is explicit. The rank-one reflection gives one negative direction along the current. Its inverse is $Y=rho(g/2+ell ⊗ ell)$, where the product denotes the tensor product and $ell$ is the unit dust covector. This distinguishes the inverse which can fold from the inverse which stays regular for a timelike current. The last sentence supplies the units in length coordinates.

== Field equations and affine lift · §3, p. 3
#paper In the first paragraph the defining shift cancels the coefficient of the varied conjugate momentum. The remaining seed variations cancel, giving the curvature momentum. Compact support removes the boundary term in the connection variation. The trace $U=5U/2$ forces $U=0$. Compatibility with the invertible inverse metric density and torsion freedom give the Levi-Civita connection. Scalar, electromagnetic and material variations give the wave equation, source-free Maxwell equations and conserved current. Contact gives $chi=-mu ell$. The oscillator laws conserve $mu$ and imply $iota_u "d" ell=0$, hence geodesic dust. Its phase period is $2 pi/omega$ for nonzero amplitude.

#pagebreak()
== Stress and material data · §3 continued, p. 3
#paper The stacked Ricci and Einstein displays give dust, Maxwell stress with coefficient $lambda$, and the canonical scalar stress. Tracing removes the $rho g/2$ term from the Ricci equation. The homogeneous seed also supplies the Einstein kinetic normalization. The last paragraph sets the converse conditions for lifting a metric solution. These include regular inversion, its Levi-Civita jet, the reconstructed current $J=V rho u/mu$ and contact-compatible labels. #prep Metric-density compatibility in four dimensions, trace reversal, Cartan's identity and compactly supported integration by parts suffice for these steps.

== A rotating constrained example · §4, p. 4
#paper The displays for $e,j$ and $D,P_i$ reserve dust energy and momentum after subtracting scalar and Maxwell contributions. The strict inequality $D>abs(P)_h$ gives $v=P^♯/D$ and $rho=D-abs(P)_h^2/D$. Substitution returns $rho gamma^2=D$ and $rho gamma^2 v_i=P_i$. At the marked point of the periodic example both matter fluxes are nonzero, while the displayed negative component of the exterior derivative of the dust covector gives rotation. These open properties persist nearby in the constrained exact magnetic class. The periodic potential selects that cohomology class.

#reader The paper states three global bounds with no intervening estimate. For $epsilon=1/16$ its displayed data give
$ D = 3-epsilon^2(2+cos^2 x/2+3 cos^2 z/2), $
$ P_x=-epsilon sin z + epsilon^2(cos x+cos z), quad P_z=-epsilon^2 cos z. $
Thus $D>=191/64$, $abs(P)<=19/256$ and $abs(v)<=19/764$. For Maxwell stress the dust-frame energy is bounded by the normal-frame energy times $gamma^2(1+abs(v))^2$. This follows by bounding the Poynting contraction and the spatial stress contraction by the normal energy times $abs(v)$ and $abs(v)^2$, respectively. Using $rho=D/gamma^2$ gives
$ beta <= (abs(E)^2+abs(B)^2)/(D(1-abs(v))^2)
<= (1/64)/((191/64)(1-19/764)^2) = 3056/555025 < 1/16. $
This missing frame estimate is what places the entire example inside the sufficient regular chart of §9. The local nonvanishing alone would establish less.

== Clock preparation · §4.1, p. 4
#paper The displayed initial contact law and $u(theta)=mu-p^2$ make the contact error zero on $u$ and Lie-transported. The spatial condition on the slice therefore suffices on its material development. On the rank-two patch the paper writes the dust one-form as $B_u="d"U+v_0 "d"W_0$. Its action-angle formula gives $mu=m+omega I=1/v_0$. Substituting $p_0 "d"q_0=I "d"alpha+"d"(p_0 q_0)/2$ proves contact and leaves freely selectable labels.

#reader “Local Darboux coordinates” invokes a constant-rank normal form that the preparation list does not name. A short construction suffices locally. Flow along the kernel of the closed two-form. Cartan's identity makes the transverse area form invariant along that flow. In two transverse coordinates integrate its nonzero scalar density in one coordinate to produce $"d"v_0 ∧ "d"W_0$. The remaining closed one-form has a local primitive on a smaller contractible patch. This is a local preparation result.

#pagebreak()
== The connection-jet test · §5, p. 5
#paper Start with lapse one, zero shift, $g_(i j)=h_(i j)$ and $partial_t g_(i j)=-2k_(i j)$. The first display fixes the other initial metric velocities using the wave gauge. The electric field, initial potential and reference divergence gauge fix the potential velocity. The reduced metric waves, with $g^(0 0)<0$, determine all ten pure normal accelerations. Slice differentiation gives the other second derivatives. Forming the Levi-Civita connection and its derivatives now gives the full jet. Conversely, form $K$ from an offered jet, invert the two algebraic maps, impose both Gauss laws, four Einstein constraints and contact, then repeat the forward construction. Equality of the entire returned jet defines the data graph.

#paper In the display for $delta R_(b d)$, changing only $W^1_(2 2)=eta$ leaves even full Ricci fixed. The curvature component with first pair $1,2$ changes while its reversed first pair stays zero. Levi-Civita curvature cannot have this asymmetry. The smooth $eta t$ perturbation thus defeats any Ricci-only test even with the same six target constraints. #reader The rank count is compressed. Nine full-Ricci outputs with spatial last index come from six symmetric spatial pairs and three mixed components. The four outputs with time last index can be adjusted through spatial traces. This gives thirteen, or ten after symmetrization. For a fixed metric one-jet, the six spatial metric accelerations determine the Ricci part, and the four gauge accelerations supply the other directions. #prep Computing the corresponding Christoffel symbols uses the given gauge and hypersurface sign convention.

The uniqueness statement uses a chosen initial potential $A_i$. The periodic magnetic field fixes its curl. Exact changes and constant flat potentials on the torus can leave that curl unchanged. Reading the initial potential as part of the data in §5 resolves what would otherwise be an ambiguity if data were specified only by $E,B$.

== Keeping the density gradient · §6, p. 6
#paper The reference reductions leave fifteen waves, for ten metric components, four potential components and the scalar. Only the metric sources depend on density. The material velocity $b^i=u^i/u^0$ transports the conserved coordinate density $N=V rho u^0$. Its divergence term would cost one derivative of $b$ at the same regularity. For the 78 variables $z=(f,p_f,s,b)$, adjoin all three spatial derivatives $w_i$. Density transport now reads the velocity derivatives directly from $w_i$. Differentiating the metric source retains $G_N partial_i N$ in the principal part. Subtracting the auxiliary and differentiated equations cancels the two copies of that term, so initially correct gradients persist. Transport of the three material labels brings the count to $78+3 dot 78+1+3=316$.

#prep In the first pair of transport equations, applying the product rule to $partial_j f-s_j$ leaves terms proportional to the same errors. In the prolonged equations, terms from differentiating the coefficients also multiply errors once the two descriptions are subtracted. Homogeneous uniqueness then gives the claimed propagation. The derivative variables encode compatibility. The coordinate count measures the size of the reduction.

#pagebreak()
== The symbol and its cubic · §§7 and 7.1, p. 7
#paper The five coordinates consist of a wave momentum, three wave gradients and a density perturbation. At spatial frequency $xi$, write $a=b dot xi$ and $l=L dot xi$. The display beginning $(A+a I)$ puts its image in the two-dimensional longitudinal space $W(x,y)=(x,y xi,0)$. There the induced matrix acts by $(x,y) ↦ (h_0 x+l y,x)$. Its quadratic identity proves
$ (A^2-h_0 A-l I)(A+a I)=0. $
The article describes Lean checking this single-block identity for arbitrary real parameters, including zero frequency and repeated roots. The reconstruction uses the displayed two-dimensional calculation. The formal replay is reported by the article.

#paper The system embeds its one density diagonally into sixty blocks and retains 75 pure transport coordinates. Each copy transports the density with the same speed. Injectivity transfers the identity back to the physical symbol. #reader For the count, four copies of fifteen wave fields (the base system and its three spatial derivatives) give sixty four-coordinate waves. Four copies of the fifteen lower-order fields and three velocities give 72 transport coordinates, and the labels give three more. The original system still has one density. At a null root its density and pure transport entries vanish, and there is one longitudinal wave eigenvector per block. The remaining multiplicity is $316-120=196$.

#paper For $xi!=0$ the lapse, shift and timelikeness give $Delta=l-a(h_0+a)>0$ in the penultimate display. The quadratic is negative at $-a$, so the material root is strictly between the distinct null roots. The eigenvalues are separated on the compact unit cosphere with strict state margins. #prep The spectral projectors are polynomials in the symbol divided by nonzero eigenvalue differences. Their squared norms sum to a positive coercive symmetrizer and bound the diagonalization. This geometric step supplies hypotheses beyond the formal block identity.

== Cauchy estimates and recovery · §8, p. 8
#paper With integer $r>=4$ on the torus, smooth coefficients and a positive state margin give assumptions A1–A2 of Disconzi and Shao. The separated real roots and constant multiplicities give A3–A4. The article invokes their Theorems 2.4–2.6 for common short time, uniqueness, and continuous dependence in $C_t H^r$. On compatible data the displayed norm assigns $H^(r+2)$ to $f$, $H^(r+1)$ to its velocity and $b$, and $H^r$ to density and labels. Free construction via curvature and divergence can use $h$ in $H^(r+3)$ and $k$ in $H^(r+2)$. This induces the topology on the affine jet graph. Smooth persistence uses higher estimates on the common interval.

#paper Maxwell antisymmetry gives a homogeneous wave for the divergence-gauge error, initially zero with zero normal derivative by electric Gauss. The full matter laws conserve stress. Contracted Bianchi then gives the homogeneous metric gauge wave with zero data by the four Einstein constraints. Together with transported auxiliary and contact identities this returns a physical affine history while the chart and flow remain regular. The cited charged-dust theorem is a constant-scalar comparison.

#reader The PDE theorem is stated on the torus, whereas §4.1 constructs compatible labels only on a patch. On a smaller patch extend smooth labels by cutoff to the torus. The metric–matter–density subsystem is independent of those labels. Solve it once and transport the labels along its Lipschitz flow. The contact error is Lie-transported; its zero value on the smaller patch persists there for any extension. In a fixed chart a bounded extension on nested patches likewise gives the local Sobolev comparison. This extra localization step is needed for the advertised patch result and grants no global contact preparation.

#pagebreak()
== A weak-field inverse · §9, p. 9
#paper In a dust rest frame hold the coordinate current, oscillator energy and covariant two-form fixed. Normalize the seed and curvature by $2/rho_"*"$ and use the Frobenius norm. The displayed trace block of the inverse seed derivative and the bounds on three Maxwell-stress variations give $norm(D_Z cal(K)-I)<16 beta$ for positive bias. At zero field the perturbation vanishes. The Neumann series gives an inverse for $beta<1/16$. Scaling $F$ by $sqrt(t)$ at fixed seed connects to zero field while curvature varies. The estimate is sufficient and says nothing universal about stronger fields.

#prep The two-by-two trace block has largest singular value $1+sqrt(3)$. The stated norm inequalities give the scalar factor $2(1+sqrt(3))(3/2+sqrt(2))<16$. The $B_u$ in the electromagnetic energy on this page denotes the rest-frame magnetic field. On p. 4 the same printed symbol denotes the restricted dust one-form. The two meanings can be distinguished by their definitions but are easy to confuse when applying the estimate to §4.

== A fold in ten dimensions · §9.1, p. 9
#paper For the null form $F=f l ∧ s$, the metric derivative includes the change in density at fixed current. The Maxwell derivative has a three-column update. Its displayed reduced matrix gives the ten-dimensional determinant ratio $(1+2 beta)(1+2 beta-beta^2)$. At $beta_c=1+sqrt(2)$ the determinant vanishes and a specified nonzero nine-dimensional minor gives corank one. The printed left and right null vectors and their nonzero projected second derivative give a nondegenerate critical point in the last coordinate after the other nine are straightened. Locally two constitutive preimages occur on one side.

#reader Two conventions are implicit here. The determinant reduction uses $det(I+B C)=det(I+C B)$ after factoring out the invertible seed derivative. The contraction with the left null covector counts each independent symmetric coordinate once, including $03$. A full Frobenius contraction with the printed coefficient in both off-diagonal slots would change the test. I checked the omitted directional differentiation separately. Put $r=sqrt(2)$, $g(t)=G+t H$, $U=1-r t$, $X=1+(1-r)t$, $Y=1+t$, $D=U+t^2$. The normalized density along the line is $sqrt(U/(D X Y))$. For unit field strength $l^2=(2-r)t/D$. The contractions with the printed left covector are
$ w dot Z = sqrt(U/(D X Y)) ((1+r)U+(2+2r)t+(2+r)Y+1+2t^2/U), $
$ w dot T = (-r-l^2(1+t))/X. $
Twice their quadratic coefficients give $6-5r$ and $16-14r$, respectively. At the critical bias the sum is $(6-5r)+(1+r)(16-14r)=-6-3r$. The paper supplies the endpoint; this reconstruction exposes the sign, normalization and off-diagonal convention which make it reproducible.

== A physical approach to the fold · §10, p. 10
#paper In the locally rotationally symmetric Bianchi I metric, the Killing momentum $u_z=-w$ is conserved. The displayed null Maxwell form is closed, and $A^2 C F^(t x)=a_0$ verifies its source equation. The explicit rest density gives mass conservation, the scalar momentum is constant, and $M w=lambda a_0^2$ cancels dust and field momentum. The displayed spatial Einstein equations give smooth ordinary differential equations at positive scale factors. The Hamiltonian residual obeys a homogeneous scalar equation.

#pagebreak()
== Proper time and the interpretation · §10 continued, p. 10
#paper With $v=sqrt(2)-1$ and the supplied constrained constants, the bias equals $beta_c$. The equation $dot(beta)=-Z_c(1+v)^2 beta$ is strictly positive there. Earlier regular points therefore approach that same event. Proper time satisfies $"d"tau="d"t/gamma$, finite on a short interval with smooth finite $gamma$. The closed local covector $ell=-gamma "d"t-w "d"z$ gives a phase whose material derivative is one, so a nonzero clock can be carried to the event.

#prep With $r=sqrt(2)$ in the stated normalized data, $gamma^2=1/(2(r-1))$. Direct substitution gives $M w=2$, $H^2+2H Z_c=11/9+r/2$ and $e=1/(1-v)+(2/3)^2/2=11/9+r/2$. Likewise $2v/(1-v)^2=1+r$ and $dot(beta)=11/9+13r/18>0$. These checks connect the printed constants to the constraint and the direction of crossing. The positive root is isolated by the §9.1 determinant, even though these earlier points can lie outside the weak-field norm bound.

The metric and matter continue through the event in this description. The affine action on an open single-valued regular chart reaches its boundary. The existence of two nearby algebraic preimages leaves the number of complete histories for identical initial jets undetermined.

== What the reading establishes · §11 and references, p. 11
#paper The rotating, overlapping-flux example concerns constrained data with exact magnetic two-form on a torus. The fold uses a separate homogeneous history and a local potential. The unresolved questions include global evolution through dust caustics or vacuum, global clock labels, selection of the action from the bare ontology and empirical tests. The paper lists `augmented_cubic` as a finite real polynomial theorem and identifies the purposes of its independent arithmetic tests. These are reported computational checks. Continuous dependence and constraint propagation rely on the mathematical argument on p. 8.

The three bibliography entries have distinct uses. Kijowski and Werpachowski give the affine variational comparison. Choquet-Bruhat and Friedrich give a charged-dust comparison with a constant-scalar specialization. Disconzi and Shao supply the evolution theorem actually invoked. Its theorem numbers and the hypotheses used are specified on p. 8. The exact external statements, formal source and arithmetic scripts lie outside this first reading.

== First-reading judgment
Both main conclusions can be followed for this specified model. I found no contradictory numerical value in the checks displayed here. The patch-to-torus localization affects the logical scope of the evolution proof. The weak-field frame estimate, the constant-rank label construction, the characteristic multiplicities and the fold's coordinate pairing were reproducible after supplying the steps identified above. Keeping the chosen global potential explicit and giving the magnetic field a distinct symbol would reduce ambiguity. These findings concern this edition and the declared reader. The later evidential comparison with the source and formal record belongs to a distinct technical review.

#v(0.8em)
#text(size: 8.7pt)[Article PDF SHA-256 ​c7d2857481567481b410f96fbcc20bef4276ff590d9b95dc6cff83e4eb6d9a8f. The reading selection, all four file versions, assignment and exact governance reads are recorded in the accompanying first-reading provenance.]
