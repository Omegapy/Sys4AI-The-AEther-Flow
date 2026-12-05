#set document(title: "A uniform energy for the differentiated metric block", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.85in, y: 0.69in), numbering: "1")
#set text(font: "Libertinus Serif", size: 10.7pt)
#set par(leading: 0.53em)
#text(size: 20pt, weight: "bold")[A uniform energy for the differentiated metric block]
#parbreak()
#text(size: 9.5pt)[Companion to the smooth neutral Einstein–Maxwell–scalar–dust Cauchy reduction]

The smooth evolution argument assigns different derivative orders to density and velocity. For nonzero spatial frequency the associated first-order principal part has a uniform positive energy. This calculation identifies where the timelike condition enters the estimate.

Use unknown weights $ell_j=(3,3,3,2,1)$ for metric, electromagnetic potential, scalar, dust velocity and density. Let $b_i=(0,1,1,1,0)$ be the equation weights and $m_i=ell_i-b_i$ the ordinary differential orders. In a first-order reduction of the normal jets use the quantities $lr(⟨D⟩)^(ell_j-1-h) partial_t^h u_j$ for $0<=h<m_j$, with $lr(⟨D⟩)$ the multiplier with symbol $sqrt(1+abs(k)^2)$. Global low frequencies are retained by this inhomogeneous multiplier. A term of spatial order $p$ and normal order $q$ in row $i$ then has normalized order
$ b_i+p-(ell_j-1-q)=p+q-ell_j+b_i+1. $
When a time derivative already reaches a lower-order field’s own evolution equation, first substitute that equation. In the transported Einstein row this replaces the second normal derivatives of $A,phi$ using their wave equations, and the normal derivatives of dust using transport. The Maxwell and scalar replacements add at most first derivatives of the metric. The strict derivative counts in the accompanying table therefore leave every off-diagonal term at order zero or lower.

For a unit spatial direction $n$ in a slice-normal orthonormal frame put $a=bold(v) dot n$. The normalized metric characteristic polynomial is $(z+a)(z^2-1)$. A choice of phases in the Fourier variables gives the companion matrix and eigenvector matrix
$ A=mat(0,1,0;0,0,1;a,1,-a), quad V=mat(1,1,1;-1,-a,1;1,a^2,1). $
Direct multiplication gives $A V=V op("diag") lr((-1,-a,1))$ and $det V=2(1-a^2)$. Thus $S=(V^(-1))^T V^(-1)$ is positive definite and $S A=A^T S$. Each entry of $V$ has magnitude at most one. Its largest singular value is at most three, so its smallest is at least $2(1-a^2)/9$. For $abs(bold(v))<=v_"max"<1$, the quadratic-form bound with the three-dimensional identity matrix $I_3$ is
$ frac(I_3,9) ≼ S ≼ frac(81 I_3,4(1-v_"max"^2)^2). $
The scalar and potential wave blocks have an ordinary positive wave energy. The geodesic and density principal blocks are single transport factors. Dust divergence in the density equation is lower order in these graded variables. Shared wave or transport speeds across the different equations therefore preserve a uniformly symmetrizable principal part.

The matrix depends smoothly on direction, timelike velocity and the local choice of smooth metric frame. On a compact physical patch the uniform gap persists. The graded initial regularities obtained from a common $H^sigma$ norm of these variables are $H^(sigma+2)$ for the metric, potential and scalar, $H^(sigma+1)$ for velocity and $H^sigma$ for density, supplemented by the normal derivatives appropriate to each order. The quasilinear Leray result supplies the smooth, high-regularity Cauchy step. This finite calculation checks its principal symbol and compatible derivative levels. An optimal low-regularity theorem or a uniform infinite-time bound would require further estimates. #link("https://albert.ias.edu/entities/publication/10f4a37d-ea7d-459e-9d20-a4ca313db55f")[Leray, *Hyperbolic differential equations*.] #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, §2.2.]
