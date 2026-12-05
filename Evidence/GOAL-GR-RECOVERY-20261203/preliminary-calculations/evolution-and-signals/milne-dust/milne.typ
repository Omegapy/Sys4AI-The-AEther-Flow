#set document(title: "Positive-density oscillator dust near a Milne spacetime", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.87in, y: 0.75in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.58em)
#set heading(numbering: none)
#text(size: 21pt, weight: "bold")[Positive-density oscillator dust near a Milne spacetime]
#parbreak()
#text(size: 10pt)[Æther-Flow GR recovery programme · Preliminary source and theorem check]

The cited stability theorem of Fajman, Ofner and Wyatt concerns dust on compact negatively curved spatial slices near a Milne spacetime. It has no magnetic or dynamical scalar matter. This note tests whether its hypotheses can be realized by the original affine oscillator. A smooth family of inhomogeneous, strictly positive densities does satisfy them. In this sector the material clock and velocity potential lift through every finite future time.

= Fitting the theorem’s hypotheses
Use the normalization $kappa=1$ and cosmological constant zero. Let the spatial manifold be closed, connected, orientable, of dimension three, with an Einstein metric $gamma$ satisfying $op("Ric")(gamma)=-(2/9)gamma$. At background proper time one, take $h_0=gamma/9$, $k_0=-h_0$. Its initial scalar curvature is $-6$. Theorem 1.2 requires constrained data sufficiently close to $(h_0,k_0,0,0)$ in $H^6 times H^5 times H^4 times H^5$ for the metric, extrinsic curvature, dust density and spatial velocity. Its conclusion is future completeness and a constant-mean-curvature foliation of the Einstein–dust development. The zero in the theorem’s background density is distinct from each positive source preparation used here. #link("https://doi.org/10.1007/s00205-024-02030-7")[Fajman, Ofner and Wyatt, Theorem 1.2 and §4.]

Take a fixed nonconstant smooth eigenfunction $f$ on $(M,h_0)$, $Delta_0 f=-lambda f$, $lambda>0$, normalized by $abs(f)<=1$. For small $s>0$ put
$ sigma=s+s^2 f, quad h_s=e^(2sigma)h_0, quad k_s=-h_s, quad u_0=n. $
The mean curvature is $-3$ and the momentum constraint vanishes identically. Number conservation evolves the rest density. The Hamiltonian constraint fixes its initial value $rho_s$ via
$ 2rho_s=6+e^(-2sigma) lr((-6+4s^2 lambda f-2s^4 abs(nabla_0 f)^2)). $
The leading terms are $rho_s=6s+s^2[(6+2lambda)f-6]+O(s^3)$, uniformly on the compact slice. The coefficient varies in space, so the density is genuinely inhomogeneous for small positive $s$. Smooth dependence places the data arbitrarily near the theorem’s reference data in the required norms. The expanding sign of the second fundamental form and the background topology match the theorem.

For a quantitative positivity margin let $C=max abs(nabla_0 f)^2$ and choose
$ s <= min lr((1/4,1/(4(1+lambda)),(1/(4(1+C)))^(1/3))). $
Then $3s/4<=sigma<=5s/4$. Since $e^x>=1+x$, we have $1-e^(-2sigma)>=12s/13$. The possibly negative density terms are bounded below by $-s/2$ and $-s/4$. Together these give $rho_s >= 105s/52>0$. The theorem’s small Sobolev ball can require an even smaller $s$.

#pagebreak()
= From the target development back to the oscillator
The geometric initial data are constant-mean-curvature. The stability theorem uses spatial harmonic gauge for its estimates. A change of spatial coordinates does not change the constraints or positivity. Relative to the negative Einstein reference, the identity map is harmonic at $s=0$. The linearized harmonic-map operator there has the energy of a covariant derivative plus a positive Ricci-curvature contribution from the negative target. It has no kernel on the closed slice. Elliptic inversion near the identity gives a nearby spatial harmonic representative. Fixed smooth data preserve smallness under this reparametrization.

Fix a finite spacetime slab in the future development. Dust continuity along each timelike geodesic gives $rho=rho_s exp(-integral op("div")(u) dif T)$, so strict positivity persists to every finite event in the smooth solution. The geodesic equation and unit normalization give $iota_u dif u^♭=0$ and $cal(L)_u dif u^♭=0$. The initial velocity is normal to the Cauchy surface, so the pullback of $u^♭$ and of $dif u^♭$ to the slice vanishes. The remaining normal component of the two-form vanishes by contraction with $u$. Transport gives $dif u^♭=0$ throughout the development. The time interval times the Cauchy slice retracts to that slice, so the periods of the closed one-form $u^♭$ all vanish. Consequently there is a single global proper-time potential $u^♭=-dif T$ with $T=0$ on the initial slice.

Choose a constant oscillator action $I>0$, a positive frequency $omega$ and rest mass $m>0$. With $mu=m+omega I$ and $alpha=omega T$, use
$ q=sqrt(frac(2I,omega)) sin alpha, quad p=sqrt(2I omega) cos alpha, quad theta=m T-I sin alpha cos alpha. $
Then $dif theta+p dif q=mu dif T=-mu u^♭$, and the oscillator advances in dust proper time. The density current $J=sqrt(-det g)(rho/mu)u$ obeys number conservation. With constant scalar and zero electromagnetic field, the incremental source has $cal(K)=rho(g/2+u^♭ ⊗ u^♭)$ and $Gamma=op("LC")(g)$. In a dust orthonormal frame the curvature input is $rho bb(1)_4/2$, positive at every finite event. The usual zero-field inverse therefore recovers the same Lorentzian metric and all material equations.

Future completeness here is imported for one small, expanding Einstein–dust class, followed by a global lift of the specified irrotational preparations. The result provides an exact nonlinear example on which the oscillator remains calibrated. It supplies no uniform lower bound on density at infinite time. The original affine vacuum boundary, the flat torus with nonzero helicity, magnetic perturbations and evolving scalar data require their own arguments. The qualified local Cauchy result for Einstein–Maxwell dust has separate hypotheses. #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, §3.]
