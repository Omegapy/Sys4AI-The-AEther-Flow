#set document(title: "A local evolution with dust, light and a varying scalar", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.84in, y: 0.7in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.57em)
#set heading(numbering: none)
#let display(body) = block(inset: (x: 7pt), above: 0.55em, below: 0.55em, body)
#text(size: 21pt, weight: "bold")[A local evolution with dust, light and a varying scalar]
#parbreak()
#text(size: 10pt)[Æther-Flow GR recovery programme · Preliminary calculation for independent review]

The incremental affine law reduces on its regular branch to Einstein gravity with a free massless scalar, neutral Maxwell field and pressureless oscillator dust. A local existence theorem for Einstein–Maxwell dust covers the invariant constant-scalar sector. A separate argument gives analytic developments with a genuinely evolving scalar. It also produces an explicit positive-density family that lifts to the original material fields.

= A first-order analytic evolution
Use Gaussian coordinates $g=-dif t^2+h$, with $k_(i j)=-partial_t h_(i j)/2$ and $K=tr_h k$. Let $D$ be the connection of $h$, $h_d=det h$, $E=T_(0 0)$, $S_(i j)=T_(i j)$ and $S=h^(i j) S_(i j)$. Use unit Maxwell coupling and take $kappa=1$ for the explicit data. Spatial trace-reversed Einstein evolution is
#display($ partial_t h_(i j)=-2 k_(i j), quad partial_t k_(i j)=R^(h)_(i j)+K k_(i j)-2k_(i l) k^l_j-kappa S_(i j)+frac(kappa,2)h_(i j) lr((S-E)). $)
For the scalar use $Pi=partial_t phi$ and $s_i=partial_i phi$. Then $partial_t phi=Pi$, $partial_t s_i=partial_i Pi$ and $partial_t Pi=D^i s_i+K Pi$. For Maxwell take $e_i=F_(i 0)$ and $cal(E)^i=sqrt(h_d)h^(i j)e_j$. Raising spatial indices with $h$ gives
#display($ partial_t F_(i j)=-partial_i e_j+partial_j e_i, quad partial_t cal(E)^i=partial_j lr((sqrt(h_d)F^(i j))). $)
These equations evolve arbitrary analytic electric and magnetic initial fields satisfying the Gauss constraints. The magnetic two-form can be represented by a global potential on the example below.

For dust write $w_i=u_i$, $W=sqrt(1+h^(i j)w_i w_j)$, $v^i=h^(i j)w_j/W$ and $N=sqrt(h_d)rho W$. Geodesic motion and rest-mass conservation give
#display($ partial_t w_i+v^j partial_j w_i=(W/2)(partial_i h_(j l))v^j v^l, quad partial_t N=-partial_i lr((N v^i)). $)
The matter stress is the sum of $rho u_a u_b$, $phi_a phi_b-g_(a b)phi_c phi^c/2$ and $F_(a c)F_b^c-g_(a b)F_(c d)F^(c d)/4$. Thus its projections depend algebraically on the evolved variables.

Introduce $d_(l i j)=partial_l h_(i j)$ and evolve $partial_t d_(l i j)=-2partial_l k_(i j)$. Spatial Ricci curvature then involves at most one derivative of $d$. The reduction constraints $d-partial h$ and $s-partial phi$ have zero time derivative. Every right side is analytic in the variables and their first spatial derivatives where $h$ is positive definite. Each time derivative on the left has coefficient one. The analytic Cauchy theorem gives a unique local analytic solution in the chosen coordinates for analytic initial data. Analytic uniqueness glues overlapping neighborhoods. Compactness gives a common, possibly short, time interval on a torus. #link("https://www.degruyterbrill.com/document/doi/10.1515/9783112342428-001/html")[Kowalevsky, “Zur Theorie der partiellen Differentialgleichungen” (1875).]

#pagebreak()
= Constraint propagation and the physical domain
Both Maxwell Gauss constraints propagate because spatial exterior differentiation squares to zero and the divergence of an antisymmetric density vanishes. The scalar, neutral Maxwell field and geodesic dust each conserve stress on their equations. Let $H=2(G_(0 0)-kappa T_(0 0))$ and $M_i=-(G_(0 i)-kappa T_(0 i))$. On the spatial trace-reversed equations the contracted Bianchi identity gives
#display($ partial_t H=2K H-2D_i M^i, quad partial_t M_i=K M_i-D_i H/2. $)
This homogeneous analytic system with vanishing initial data has the zero solution. A separate compact-slice energy estimate gives the same conclusion for smooth solutions. The metric stays positive on spatial slices, the density remains positive and dust trajectories stay single-stream after shrinking the interval. This argument gives analytic existence and uniqueness in fixed Gaussian coordinates. Stability for an independently varying scalar in Sobolev norms needs another estimate. The smooth constant-scalar case has a separate wave-gauge theorem. #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, Theorem 3.1 and Corollary 3.2.]

= A constrained torus with two evolving fields
Give each angle period $2pi$. Initially take $h_(i j)=delta_(i j)$, $k_(i j)=-delta_(i j)$, $w_i=Pi=e_i=0$,
#display($ phi=epsilon sin y, quad A=epsilon sin x dif z, quad rho=3-epsilon^2 (cos^2 x + cos^2 y)/2, quad epsilon=1/8. $)
The two spatial form constraints hold. The scalar gradient and magnetic field energies add to $epsilon^2(cos^2 x+cos^2 y)/2$ and all momentum densities vanish. Total normal energy is three, as required by the Hamiltonian constraint. Density is at least $191/64$. Ampère and scalar evolution give $partial_t cal(E)^z=epsilon sin x$ and $partial_t Pi=-epsilon sin y$. At points with nonzero sine these sectors both evolve immediately. The calculation also checks the four initial time derivatives of the Einstein constraints by differentiating both geometric and matter terms.

Rotate the initial orthonormal frame into the local magnetic direction where the field is nonzero. The bias $b=abs(B)^2/rho$ is at most $1/191$. The incremental inverse has normalized determinant $(1-2b)(1-b)^2(1+b)^7$. Its zero-field value is one. Both the inverse and its positive curvature input remain regular for sufficiently short time by openness and compactness. Thus a ten-dimensional affine chart exists on this development even as an electric component grows.

Initially normal dust stays normal in the Gaussian chart by geodesic uniqueness. Fix one action $I>0$, let $mu=m+omega I$ and $alpha=omega t$. Taking $q=sqrt(frac(2I,omega)) sin alpha$, $p=sqrt(2I omega)cos alpha$ and $theta=m t-I sin alpha cos alpha$ gives $dif theta+p dif q=mu dif t=-mu u^♭$. The current is $J=sqrt(-det g)(rho/mu)u$. In temporal gauge the potential is $A_i lr((t))=A_i lr((0))-integral_0^t e_i lr((s)) dif s$. The connection is Levi-Civita. Trace-reversed Einstein equations give the affine input $cal(K)=op("Ric")/kappa-dif phi ⊗ dif phi=rho(g/2+u^♭ ⊗ u^♭)+T^M$. Thus the example lifts with its time-dependent scalar, metric and electromagnetic field. Its initial preparation and the adopted incremental action are physical premises.
