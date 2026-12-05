#set document(title: "A finite affine fold for a null electromagnetic field", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.85in, y: 0.75in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.58em)
#set heading(numbering: none)

#text(size: 20pt, weight: "bold")[A finite affine fold for a null electromagnetic field]
#parbreak()
#text(size: 10pt)[Æther-Flow GR recovery programme · Preliminary calculation for independent assessment]

Two electromagnetic scalar invariants vanish for a plane-wave field of every amplitude. Can their smallness certify that the incremental affine law has an invertible source map? A neutral material current supplies a preferred rest frame and a density. The light-wave energy measured in that frame controls the answer.

= The source variable that is inverted
Use the regular incremental law of the vacuum and magnetic studies. At an event fix the nonzero particle current density, positive effective mass $mu$, covariant electromagnetic two-form $F$, and coupling $lambda>0$. In a dust rest tetrad let $G=op("diag")(-1,1,1,1)$, $e=(1,0,0,0)^T$, and let $rho>0$ be the rest density at the reference event. The seed curvature there is $Y=frac(rho,2) I$. Use $Z=2Y/rho$ and write the metric and normalized prescribed curvature as
$ g(Z)=frac(Z_(0 0) Z-2 (Z e)(Z e)^T, det Z), quad
 cal(K)(Z)=Z+frac(2 lambda,rho) T(g(Z),F). $
Here $T=F g^(-1) F^T-g tr(F g^(-1) F^T g^(-1))/4$ is the Maxwell stress. The density $rho$ in this normalization is fixed at the base point while $Z$ varies. Holding the source current fixed allows the derived rest density to change. The vacuum study gives this seed metric from the source density. The only general background invoked from the affine variational literature is the use of a regular Legendre chart. #link("https://arxiv.org/abs/gr-qc/0406088")[Kijowski and Werpachowski.]

For an arbitrary symmetric increment $H=delta Z$, write $h=H_(0 0)$. At $Z=I$, the seed derivative is
$ delta g=(h-tr H)G+H-2(H e e^T+e e^T H-h e e^T). $
The last group, including $H$, changes the signs of the $00$ and $0i$ components of $H$ and preserves its spatial block. In the Frobenius norm this gives $norm(delta g)_F <= (1+2 sqrt(3)) norm(H)_F$.

= A sufficient neighborhood for general fields
Put $S=abs(bold(E)_u)^2+abs(bold(B)_u)^2$ in the dust rest tetrad and $beta=lambda S/rho$. The Euclidean operator norm satisfies $norm(F)_"op"^2<=S$ since the two singular values of each skew block occur in equal pairs. Also $norm(F)_F^2=2S$ and $abs(F_(a b) F^(a b))<=2S$. Differentiating $T$ gives three terms. Varying the inverse between the two $F$ factors costs at most $S norm(delta g)_F$. Varying the metric multiplying the trace costs at most $S norm(delta g)_F/2$. Varying the trace costs at most $sqrt(2) S norm(delta g)_F$, using $norm(F G F^T)_F<=sqrt(2) S$ and $norm(G)_F=2$. Thus
$ norm(D cal(K)-I)_"op" <= 2(1+2 sqrt(3))(3/2+sqrt(2)) beta < 27 beta quad (beta>0). $
Every $beta<1/27$ gives a smooth local inverse and inverse norm at most $1/(1-27 beta)$, including arbitrary angles between $bold(E)_u$ and $bold(B)_u$. At zero field the derivative is the identity. The bound concerns this pointwise algebraic map. Smooth time evolution, caustics and material data impose their own conditions.

#pagebreak()
= An exact test on nonzero null fields
Take perpendicular electric and magnetic fields of equal rest magnitude $a$, with the energy travelling along axis 3. Write $F=a F_(star)$, where the independent nonzero entries of $F_(star)$ are $F_(0 1)=-1$ and $F_(1 3)=-1$. Both electromagnetic scalar invariants vanish and $F_(star) G F_(star)^T=l l^T$, $l=(-1,0,0,1)^T$. Now $beta=2 lambda a^2/rho$ and $cal(K)=Z+beta T(g(Z),F_(star))$. Differentiate all ten symmetric seed components at fixed $F_(star)$. The independent-component order is $00,01,02,03,11,12,13,22,23,33$. Exact calculation gives
$ det D cal(K)=(1+2 beta)(1+2 beta-beta^2). $
One nine-dimensional minor, with coordinate $22$ omitted in both rows and columns, equals $(1+2 beta)^2$. The branch along this preparation is locally regular for $0<=beta<1+sqrt(2)$. At $beta_c=1+sqrt(2)$ its rank drops by one although $Y$ is positive definite and $cal(K)(I)=I+beta_c l l^T$ is also positive definite.

The singularity is a fold. Put $r=sqrt(2)$. Use a symmetric kernel direction with $H_(0 0)=3+2r$, $H_(0 3)=-2-r$, $H_(1 1)=1+r$, $H_(2 2)=-1-r$, $H_(3 3)=1$, all other independent components zero. A left null covector in the coordinate order above is $w=(1+r,0,0,2+2r,0,0,0,2+r,0,1)$. Direct substitution in the full rational stress gives
$ w dot D^2 cal(K)[H,H]=-60-42 sqrt(2). $
Indeed, nine independent components can be used as local coordinates by the inverse function theorem. Fixing these coordinates leaves a scalar map of the kernel coordinate with zero first derivative and the displayed nonzero second derivative up to normalization. Its image has two local preimages on one side of the critical value. These are local constitutive values. Coincidence of complete spacetime histories would need a separate construction.

= Constrained initial data realizing both regimes
Choose a flat spatial patch, extrinsic curvature $k_(i j)=-h_("exp") thin h_(i j)$, constant scalar, and $kappa=lambda=rho=1$. In its slice-normal frame choose $bold(E)=a_(n) thin e_(1)$, $bold(B)=a_(n) thin e_(2)$, and dust three-velocity $-s e_3$, $0<s<1$. Set $Gamma^2=1/(1-s^2)$, $a_n^2=s Gamma^2$, $3h_"exp"^2=Gamma^2+a_n^2$. Uniform fields satisfy the Maxwell constraints. Dust momentum $-s Gamma^2$ cancels electromagnetic momentum $a_n^2$. The expansion enforces the Hamiltonian constraint. A local Maxwell potential exists. A constant nonzero initial oscillator displacement, zero momentum and $theta_0=mu Gamma s z$ satisfy the initial spatial contact equation.

Boosting the null stress into the dust frame gives $beta=frac(2s,(1-s)^2)$. At $s=1/128$ this is $256/16129<1/27$. At $s=sqrt(2)-1$ the same constraint family gives exactly $beta_c$, $a_n^2=1/2$ and $h_"exp"^2=(2+sqrt(2))/6$. In the general local existence theory these data use the neutral, constant-scalar specialization. The explicit evolution on the next page also follows by an ordinary differential equation. #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, Theorem 3.1 and Corollary 3.2.]

#pagebreak()
= A smooth gravitational solution crosses the fold
Use the locally rotationally symmetric metric
$ dif s^2=-dif t^2+A(t)^2 (dif x^2+dif y^2)+C(t)^2 dif z^2 $
with $A=C=1$ initially and positive scale factors. Keep the covariant spatial dust momentum $u_z=-w$ fixed, $w>0$. Then $Gamma=sqrt(1+w^2/C^2)$ and $s=w/(C Gamma)$. The field
$ F=a_0 lr((dif z-frac(dif t,C))) ∧ dif x $
has equal slice-normal electric and magnetic magnitudes $a_0/(A C)$ at all times. Closure and the source-free Maxwell equations follow directly since $F_(3 1)=a_0$ and $sqrt(-det g) thin F^(0 1)=a_0$ are constant. The spatial Killing momenta give the geodesic dust motion. Particle conservation gives $rho=M/(A^2 C Gamma)$ for constant $M>0$. Choose $M w=lambda a_0^2$, which cancels the two normal momenta for all times.

Set $H_A=dot(A)/A$, $H_C=dot(C)/C$. The total normal energy is $epsilon=rho/(1-s)$, the longitudinal pressure is $p_z=s epsilon$, and the two transverse pressures vanish. The spatial Einstein equations give the smooth local system
$ dot(H)_A=-(3 H_A^2+kappa p_z)/2, quad
 dot(H)_C=-dot(H)_A-H_A^2-H_C^2-H_A H_C. $
These equations with $dot(A)=A H_A$ and $dot(C)=C H_C$ have a unique local solution while $A,C>0$. Energy conservation gives $dot(epsilon)+(2H_A+H_C)epsilon+H_C p_z=0$. The Hamiltonian residual $cal(H)=H_A^2+2H_A H_C-kappa epsilon$ obeys $dot(cal(H))=-(2H_A+H_C)cal(H)$. Both momentum and Hamiltonian constraints are therefore preserved.

Throughout this solution the dust-frame bias is $beta=frac(2s,(1-s)^2)$. Since $dot(s)=-H_(C) thin s(1-s^2)$,
$ dot(beta)=-H_(C) thin lr((1+s))^2 beta. $
At the critical event this becomes $-2 H_(C) thin lr((1+sqrt(2)))$. Choose negative initial $H_A=H_C$ with the magnitude fixed on page 2. The smooth target passes forward from the zero-field-connected regular branch through the rank-nine fold. Its density, metric and matter are finite there. The determinant changes sign with nonzero derivative. Starting with positive expansion reverses the direction.

The associated oscillator also stays regular. Set $tau=integral^t Gamma(t') dif t' + w z$, so $dif tau=-u^flat$ and $u(tau)=1$. Write $q=Q cos(omega tau)$, $p=-omega Q sin(omega tau)$ with $Q>0$, $theta=mu tau-integral^(tau) thin p(xi)^2 dif xi$. These give $dif theta+p dif q=-mu u^flat$ and the two per-particle oscillator equations. The source lift uses $J=sqrt(-det g) thin frac(rho,mu) u$ and the Levi-Civita connection on the regular side. At the fold a single smooth inverse on an open neighborhood of the original curvature variables fails. The explicit trajectory still has smooth metric momentum. A formulation that takes the metric momentum as an independent field can follow this solution across the event. That additional field changes the source premises.

#text(size: 9pt)[The companion verify.py differentiates all ten symmetric components in two ways. It checks the minor, null vectors, second variation, constrained preparations, crossing rate, energy conservation and Hamiltonian propagation with SymPy 1.14.0.]
