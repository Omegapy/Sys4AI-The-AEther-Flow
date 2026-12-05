#set document(title: "A smooth Cauchy reduction with a moving scalar and neutral dust", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.85in, y: 0.73in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.56em)
#set heading(numbering: none)
#text(size: 20pt, weight: "bold")[A smooth Cauchy reduction with a moving scalar and neutral dust]
#parbreak()
#text(size: 10pt)[Æther-Flow GR recovery programme · Preliminary extension for independent audit]

Can the incremental branch evolve smooth data when both the electromagnetic field and a nonconstant massless scalar respond to the dust and metric? Choquet-Bruhat and Friedrich treated Einstein–Maxwell dust in wave and Lorenz gauges. Their theorem has no dynamical scalar. The argument below adds a covariant scalar wave and chooses a neutral Maxwell reduction that introduces no second derivatives of the metric into its principal equation. It gives a smooth, high-regularity local Cauchy argument for the declared system. A small-data example has a smooth scalar which is nonanalytic on one plane. #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, §§2–3.]

= Reduced equations with their gauge variables present
Assume a smooth spacelike initial surface with a Riemannian induced metric, positive dust density, a future unit velocity and the Einstein and Maxwell constraints. Work on a local potential patch with fixed positive $kappa,lambda$. Let a smooth reference connection define the wave-map vector $H^a=g^(b c)(Gamma^a_(b c)-hat(Gamma)^a_(b c))$. Use the reduced Ricci tensor $R^H_(a b)=R_(a b)-frac(nabla_a H_b+nabla_b H_a,2)$. Its metric principal operator in fixed coordinates is $-frac(1,2)g^(c d)partial_c partial_d$. Set
$ S_(a b)=kappa lr([rho lr((u_a u_b+g_(a b)/2))+lambda T^M_(a b)+phi_a phi_b]). $
Here $T^M$ is the normalized Maxwell stress and $phi_a=partial_a phi$. Give the metric equation the form $D_u lr((R^H_(a b)-S_(a b)))=0$, transporting the components of the residual. Use the exact geodesic and continuity equations $nabla_u u=0$ and $D_u rho=-rho op("div")(u)$ to remove the derivative of density from its source. The derivative of the scalar stress is at most second order in $phi$, and the derivative of the Maxwell stress is at most second order in its potential $A$. The undifferentiated reduced Einstein equation will be imposed initially.

Keep the scalar wave $square_g phi=0$ covariant. For the potential use $F=dif A$ and $C=g^(a b) hat(nabla)_a A_b$. Equivalently $C=nabla_a A^a +H^a A_a$. Take the reduced Maxwell equation
$ nabla_a F^a_b+partial_b C=0. $
At principal order the divergence of $F$ gives $g^(a c)partial_a partial_c A_b-partial_b lr((g^(a c)partial_a A_c))$. Adding $partial_b C$ cancels the second term. All derivatives of the unknown metric in this equation are first order or lower. Derivatives of the fixed reference connection are prescribed coefficients. The full gravitational and electromagnetic gauge variables therefore remain available for a subsequent propagation argument.

#pagebreak()
= Principal order and the smooth local theorem
Write $Q=g^(a b)xi_a xi_b$ and $U=u^a xi_a$. Assign Leray unknown weights $ell(g,A,phi,u,rho)=(3,3,3,2,1)$. The weight of an equation is $m$. In its principal matrix a derivative of an unknown $v$ has order $ell(v)-m$. The entries below give the highest lower orders in each unknown after its own diagonal principal term has been removed. A dash means the field does not enter that row at lower order.

#table(columns: (1.65fr,0.55fr,0.85fr,0.48fr,0.48fr,0.48fr,0.48fr,0.48fr),inset:4pt,stroke:0.35pt,
  table.header([Equation],[$m$],[Symbol],[$g$],[$A$],[$phi$],[$u$],[$rho$]),
  [Transported metric],[0],[$-U Q/2$],[2],[2],[2],[1],[0],
  [Maxwell potential],[1],[$Q$],[1],[1],[—],[—],[—],
  [Scalar],[1],[$Q$],[1],[—],[1],[—],[—],
  [Geodesic velocity],[1],[$U$],[1],[—],[—],[0],[—],
  [Dust continuity],[0],[$U$],[1],[—],[—],[1],[0],
)
Every entry in a lower-order column is strictly below its assigned principal order. The leading coefficients depend smoothly only on the spacetime metric and the dust velocity. In a slice-normal orthonormal frame a spatial covector $k!=0$ gives two simple wave roots $± abs(k)$, with the advective root $-bold(v) dot k$ strictly between them. A timelike dust velocity has $abs(bold(v))<1$, so the gap to either null root is at least $(1-abs(bold(v))) abs(k)$. Small compact neighborhoods retain a uniform gap. Each scalar diagonal operator is strictly hyperbolic with respect to the same timelike normal. Repeated cones in different diagonal equations do not introduce a highest-order coupling.

The local quasilinear theorem for diagonal Leray-hyperbolic systems now applies to smooth data in the chosen gauge. The initial values for $g$ and its first normal derivative encode the geometric metric and second fundamental form after choosing lapse and shift and arranging $H=0$. The second normal derivative of $g$ is fixed by $R^H=S$ on the slice because $g^(0 0)!=0$. Prescribe the scalar and electromagnetic initial values and first normal derivatives, the velocity and density. The higher compatibility jets required at any finite differentiability order follow recursively from noncharacteristicity and the diagonal orders. Smooth compatible prolongations exist locally. The result gives a common local development and uniqueness in the smooth class with this fixed gauge. Its data dependence uses graded derivative estimates. No sharp Sobolev threshold for the combined system is asserted. #link("https://albert.ias.edu/entities/publication/10f4a37d-ea7d-459e-9d20-a4ca313db55f")[Leray, *Hyperbolic differential equations*.] #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, proof of Theorems 2.1 and 3.1.] 

#pagebreak()
= Recovering the unreduced field equations
The transported Einstein residual starts at zero and hence remains zero along $u$. The double divergence of the antisymmetric tensor $F^(a b)$ vanishes. Divergence of the reduced Maxwell equations therefore yields $square_g C=0$. Choose $C=0$ on the initial slice. The Maxwell Gauss constraint and the normal reduced equation give the vanishing normal derivative of $C$. Thus Maxwell evolves exactly with $dif F=0$ and $nabla_a F^(a b)=0$. All three matter stresses are conserved because the scalar obeys its covariant wave equation and the neutral dust obeys continuity and geodesic motion. Unit normalization propagates along geodesics.

With $R^H=S$, the Einstein residual is $frac(nabla_a H_b+nabla_b H_a-g_(a b) nabla_c H^c,2)$. Its vanishing divergence gives the homogeneous wave equation $square_g H_b+R_b^c H_c=0$ in the displayed curvature convention. With $H=0$ initially its spatial derivatives vanish. The four normal Einstein constraints give its zero normal derivative. Uniqueness of this linear wave equation yields $H=0$ and the full Einstein equations. The choice $C=0$ then becomes the Lorenz gauge. On a sufficiently short common slab the metric remains Lorentzian, the source inverse remains regular and positive dust remains single-stream. Prepared oscillator and potential labels satisfying the initial spatial contact equation can now be transported explicitly. That final source lift is a separate calculation.

= Smooth initial data outside the analytic class
On a flat spatial three-torus choose $k_(i j)=-h_(i j)$, initially normal dust, zero electric field and zero scalar normal velocity. Set $epsilon=1/8$, $kappa=lambda=1$, $A=epsilon sin x dif z$ and $phi=epsilon f(y)$ with
$ f(y)=cases(exp(-1/(sin(y/2))^2) &"when" y in.not 2pi bb(Z), 0 &"when" y in 2pi bb(Z)). $
This periodic bump is smooth, positive away from its flat zeros, and nonanalytic there. Put $B=epsilon cos x$ for the magnetic magnitude with orientation, and $rho=3-frac(B^2+epsilon^2 (f'(y))^2,2)$. All momenta vanish, the two Maxwell constraints hold, and total normal energy is exactly three. With $t=1/abs(sin(y/2))>=1$, one has $abs(f'(y))<=t^3 exp(-t^2)<1$. Hence $rho>=191/64$, $lambda B^2/rho<=1/191$, within the regular magnetic branch. At $y=pi$ the initial normal derivative of the scalar velocity equals $-1/(16e)$, and the densitized electric derivative in the $z$ direction is $sin(x)/8$. Both sectors evolve. Constant initial oscillator action and phase, with the current potential initially constant, realize these irrotational data.

The initial-data and symbol checks reproduce in the companion program. The proof’s analytic burden is the weighted hyperbolic theorem and the gauge subsidiary equations. The program does not time-integrate Einstein’s equations or furnish an equal-regularity estimate for arbitrary dust density and velocity.
