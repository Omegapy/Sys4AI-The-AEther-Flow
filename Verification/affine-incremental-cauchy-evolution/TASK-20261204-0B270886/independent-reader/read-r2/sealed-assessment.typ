#set document(title: "Rechecking the domain of the affine evolution")
#set page(paper: "us-letter", margin: (x: 0.8in, y: 0.7in), numbering: "1")
#set text(font: "Libertinus Serif", size: 10.6pt)
#set par(leading: 0.5em)
#show heading.where(level: 1): set text(size: 19pt, fill: rgb("#163f51"))
#show heading.where(level: 2): set text(size: 13pt, fill: rgb("#163f51"))

= Rechecking the domain of the affine evolution <recheck>
#text(size: 12pt)[Original reader’s assessment of edition 2 · Mathematical relativity]

Edition 2 resolves the material gap I identified in the first reading of _Local Cauchy evolution and a curvature fold in an incremental affine gravity model_. The paper now constructs the periodic metric, fields and dust first, extends locally prepared labels by a fixed cutoff, and proves that their values on the smaller material tube are independent of the extension. The constrained data, multiplicity count and curvature-fold calculation now also contain the steps I previously had to supply. I found no remaining material reading defect.

I reopened the four files of `affine-cauchy-article-r2` and read all eleven rendered pages, from the abstract to the references. I used the same professional preparation as in the first reading and my own preserved account. The passages below distinguish the new text from elementary checks I made. This is a rereading by the original independent reader. The technical comparison with the underlying sources is a separate assessment.

== The result and its premises · §§1–3, pp. 1–3

The abstract and the box on p. 1 now distinguish the periodic solution from the affine lift on a smaller material tube. The latter depends on the chosen contact-compatible labels and the gauges. The oriented four-manifold and unspecified order leave the action open. For the additional action on p. 2, the positive seed gives a Lorentz metric by a rank-one reflection at nonzero timelike current. The shift by Maxwell stress is the separate map whose smooth inverse can fail. The compactly supported variations and traced connection equation on p. 3 give the Levi-Civita connection, neutral geodesic dust, source-free Maxwell field and scalar wave. The oscillator gives a material clock of period $2 pi / omega$ for nonzero amplitude. Recovery of an affine current also uses the densities, oscillator energy and contact equation.

== The constrained data · §4, p. 4

The displays for $D,P_i$ subtract scalar and electromagnetic energy and momentum. The strict inequality $D>abs(P)_h$ gives $v=P^♯/D$ and $rho=D-frac(abs(P)_h^2,D)$. The new middle paragraph specifies the periodic initial potential, including its flat harmonic part. A gradient and a harmonic one-form can both preserve the magnetic curl. The text now says precisely which potential is used in the forward jet map on p. 5. Both Maxwell divergences vanish. At the marked point the scalar momentum, Maxwell momentum and exterior derivative of the spatial dust one-form are all nonzero. The magnetic two-form lies in the exact class.

For $epsilon=1/16$ the revised paragraph gives the component expressions which imply $D>=191/64$, $abs(P)<=19/256$ and $abs(v)<=19/764$. The dust-frame estimate is explicit. The Poynting and spatial-stress bounds yield $T^F (u,u)<=gamma^2 e_F (1+abs(v))^2$. Substituting $rho=D/gamma^2$ and $2e_F<=1/64$ gives $beta<=3056/555025<1/16$. This puts the entire example in the sufficient regular range of §9. The spatial dust one-form is now $sigma$. The magnetic field measured by dust retains its distinct notation on p. 9.

#pagebreak()
== Local clocks and compatible jets · §4.1, p. 4, and §5, p. 5

On a contractible constant-rank-two patch, §4.1 straightens a nonzero vector in the kernel of $"d"sigma$. Cartan’s identity makes this closed two-form invariant along its kernel flow. The two transverse coordinates therefore give $j(x,y) "d"x ∧ "d"y$ with $j!=0$. Taking $W_0=y$ and integrating $j$ in $x$ gives $"d"sigma="d"v_0 ∧ "d"W_0$. Subtracting $v_0 "d"W_0$ leaves a closed one-form with a local primitive $U$. On a smaller patch reciprocal rescaling and a constant shift give $0<v_0<1/m$. The supplied action-angle data then have $mu=1/v_0$. The identity $p_0 "d"q_0 = I "d"alpha + frac("d"(p_0 q_0),2)$ recovers $"d"theta_0+p_0 "d"q_0=-mu sigma$. The spatial condition and zero contraction of the contact error give zero initial error; its Lie transport preserves contact along these worldlines. The construction now needs only the declared differential-forms preparation.

The wave gauge fixes the remaining metric velocities and the wave equations fix the ten pure normal accelerations. Returning from the reconstructed slice data to its Levi-Civita jet checks all coefficients. The variation of Ricci on p. 5 gives nine outputs with spatial last index and four independent spatial traces with temporal last index. Symmetrizing retains ten outputs. The specific change to $W^1_(2 2)$ keeps even full Ricci fixed while violating Levi-Civita curvature symmetry. In the restricted metric-jet image, Ricci has rank six and the four normal gauge conditions complete the rank-ten test. The topology in §8 is carried by this compatible graph.

== The periodic system and its speeds · §§6–7.1, pp. 6–7

Page 6 expressly closes the bulk subsystem $(z,w,N)$ without $q,p,theta$. Differentiating the wave source retains $G_N partial_i N$. The derivative copies already contain the velocity divergence needed for density transport, and subtracting the differentiated and auxiliary equations cancels the shared density-gradient term. For each five-coordinate block, adding $a I$ maps into the two-coordinate longitudinal space. Its recurrence gives the cubic $(A^2-h_0 A-l I)(A+a I)=0$. The reported Lean theorem covers that one block for arbitrary real parameters. Timelikeness and nonzero frequency separately give strict separation.

Page 7 now counts the eigenspaces. At a null root the common density and pure-transport coordinates vanish. One longitudinal eigenvector per wave, fifteen waves and four copies give sixty at each null speed. The separated roots make the full symbol diagonalizable, leaving $316-2 dot 60=196$ material directions, including the three transported labels. The injective diagonal embedding duplicates the density only to prove the identity. There is one physical density field.

== The periodic theorem and its local restriction · §8, p. 8

The state lies a positive distance inside the admissible branch, with a spacelike foliation, timelike current and positive density. Smooth coefficients and the separated, constant-multiplicity symbol supply the hypotheses of the cited Disconzi–Shao theorem. In fixed gauges it gives common short time and continuous dependence in $C_t H^r$ for augmented periodic data, $r>=4$. On the graph this assigns $H^(r+2)$ to the wave fields, $H^(r+1)$ to their velocities and $b$, and $H^r$ to density and labels. The higher norms for freely generating geometric data apply to that construction. The derivative, Maxwell and Einstein gauge errors have homogeneous evolution with zero compatible data.

#pagebreak()
== Why the patch theorem now follows · §8, final paragraph, p. 8

Choose a smaller patch with closure in the preparation patch. A fixed smooth cutoff equal to one there and supported in the larger patch gives bounded zero extensions of $q_0,p_0,theta_0$ from $H^r$ to periodic $H^r$. The periodic bulk supplies a Lipschitz material flow independent of those extensions. On a worldline from the smaller patch any two agreeing initial extensions solve the same transport ordinary differential equations. They give the same labels, oscillator energy and lifted current. Contact is propagated there by §4.1. Shortening time preserves the chart, density and flow Jacobian. The same bounded extension for nearby prepared data, and comparison by the initial worldline in a common smaller patch, give dependence on those local labels. These steps now occur in the article. The proof needs no continuous rule selecting labels from unlabelled dust.

== The curvature fold · §§9 and 9.1, p. 9

The weak-field estimate holds at fixed current, oscillator energy and covariant Maxwell two-form. It gives a regular inverse whenever $beta<1/16$. For the stronger null field write $F=f F_1$ with $F_1=l ∧ s$. Page 9 now separates the physical derivative of stress, $f^2 B C$, from the derivative of normalized curvature, $D_g Z+beta B C$, where $beta=2 lambda f^2/rho_"*"$. Along the single change $g_(1 1)=1+t$, the covectors stay fixed and the null form has stress $frac(f^2,1+t) l ⊗ l$. Its $00$ derivative equals $-9$ for $f=3$. This check detects a missing amplitude factor independently of the determinant.

Factoring out the invertible seed derivative and applying the identity for $det(I+X Y)$ reduces the determinant to three coordinates. The full ratio is $(1+2 beta)(1+2 beta-beta^2)$. At $beta_c=1+sqrt(2)$ a nonzero minor gives rank nine. The left covector pairs once with each off-diagonal entry in ten independent symmetric coordinates. For $s_2=sqrt(2)$ the printed kernel line $g=G+t H$ gives the paired second derivatives $6-5s_2$ for the seed and $16-14s_2$ for unit-field stress. Their weighted sum $(6-5s_2)+(1+s_2)(16-14s_2)=-6-3s_2$ is nonzero. The rank and the surviving second derivative together establish a local fold and two algebraic preimages on one side. The coefficients reproduce my independently derived first-edition calculation. The displayed normalization and pairing settle the earlier ambiguity.

== The two time differentials and the scope · §§10–11, pp. 10–11

The separate constrained Bianchi I solution crosses the positive critical bias transversely. In the normalized data the printed bias derivative is $11/9+frac(13 sqrt(2),18)>0$, so regular states occur arbitrarily shortly before the fold. On a dust worldline $"d"tau=frac("d"t,gamma)$ measures elapsed proper time. The local spacetime phase obeys $"d"tau_("phase")=-ell=gamma "d"t+w "d"z$. I checked the relation by setting $frac("d"z,"d"t)=-frac(w,C^2 gamma)$. Pullback gives $gamma-frac(w^2,C^2 gamma)=1/gamma$ using $gamma^2=1+frac(w^2,C^2)$. Thus a finite proper-time encounter and a smooth local oscillator phase are consistent. The metric and matter remain smooth at the constitutive fold. The paper leaves global labels, evolution through caustics or vacuum, and selection of this action by the bare ontology open. Its bibliography identifies the affine, charged-dust and quasilinear comparisons. This rereading supplied algebraic and differential checks within the declared profile and required no new physical or analytical premise.
