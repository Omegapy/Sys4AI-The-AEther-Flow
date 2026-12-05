# Which initial connection derivatives can represent a metric development?

A source solution of the incremental law determines a metric from its symmetric Ricci tensor, current, effective mass and covariant electromagnetic field on the chosen regular branch. A proposed initial connection and its normal derivative contain more information than this algebraic reconstruction uses. The following finite test distinguishes a constraint-compatible curvature input from an initial connection jet that can actually evolve. It is a Director calculation for independent examination.

## Reading and reconstructing the data on a slice

In coordinates \((t,x^i)\) adapted to a spacelike slice, use the project conventions \(K_{ab}=R_{(ab)}(\Gamma)/\kappa-\partial_a\phi\,\partial_b\phi\) and \(\mathsf{k}_{ij}=-(\mathcal L_n h)_{ij}/2\) for the spatial second fundamental form. From \(\Gamma,\partial_t\Gamma\) and the spatial variations of \(\Gamma|_\Sigma\), form the symmetric Ricci tensor on the slice. With \(J,\mu,F,d\phi\) recover the regular seed, metric \(g\) and volume density \(V=\sqrt{-\det g}\). The induced metric is \(h_{ij}=g_{ij}\). If \(n_\alpha=-N_\ell\,\partial_\alpha t\) is the future unit normal, compatibility gives
\[
 \mathsf{k}_{ij}=g(n,\nabla_i\partial_j)=n_\alpha\Gamma^\alpha{}_{ij}=-N_\ell\Gamma^0{}_{ij}.
\]
The dust velocity is \(u=J/\sqrt{-g(J,J)}\), the proper particle density is \(\sqrt{-g(J,J)}/V\), and the mass density is \(\rho=\mu\sqrt{-g(J,J)}/V\). Reading \(F,d\phi,q,p,\theta\) gives the electromagnetic data, scalar Cauchy data, and the chosen clock preparation. The Einstein constraints, Gauss laws and the initial clock contact condition can then be tested.

Conversely take constraint-compatible metric and matter initial data on a regular branch and fix gauges. In a chart with flat reference connection set lapse \(N_\ell=1\), shift \(0\), and \(A_0=0\) on the slice. With \(\Pi=n\phi,\ E_i=F_{i\alpha}n^\alpha\), the initial time derivatives are
\[
 \partial_t g_{ij}=-2\mathsf{k}_{ij},\quad
 \partial_t g_{00}=2\operatorname{tr}_h\mathsf{k},\quad
 \partial_t g_{0i}=h_{i\ell}h^{jk}\,{}^h\Gamma^\ell{}_{jk},
 \qquad \partial_t\phi=\Pi,\quad
 \partial_t A_i=-E_i,\quad \partial_t A_0=h^{ij}\partial_i A_j .
\]
The middle two metric identities enforce the initial wave-coordinate condition. The last imposes the reduced electromagnetic gauge. Compute the Levi-Civita \(\Gamma\) from this metric one-jet. Solve the ten reduced Einstein wave equations on the slice for \(\partial_t^2g_{ab}\), using \(g^{00}\ne0\) and the specified stress. Differentiating the Levi-Civita formula now supplies \(\partial_t\Gamma\). This uses finitely many spatial derivatives of the prescribed data and the reduced field equations at the slice. If a complete normal connection jet is declared as source data in that same gauge, compare it component by component with this lift. With the matter normal data and gauges matched, equality is necessary for development and sufficient on the class where the metric Cauchy theorem, gauge propagation, material lift and regular inverse have been established. This construction defines a class in the space of constrained data; it places no open-set assertion on unconstrained independent connection jets. [Affine definitions and variations](../../../../../Research/Problems/affine-magnetic-compression-selection/note.typ) · [Prospective Cauchy estimates](../../../preliminary-calculations/evolution-and-signals/first-order-cauchy/reduction.md)

## A curvature component missed by all ten symmetric Ricci entries

Write \(W^\alpha{}_{bc}=\delta(\partial_t\Gamma^\alpha{}_{bc})\), with \(W^\alpha{}_{bc}=W^\alpha{}_{cb}\), and hold the connection and its spatial derivatives fixed. The linear variation of the symmetric Ricci tensor is
\[
 \delta R_{(bc)}=W^0{}_{bc}-\tfrac12
 \bigl(\delta_b^0 W^\alpha{}_{c\alpha}+\delta_c^0 W^\alpha{}_{b\alpha}\bigr).
\]
There are forty independent entries of \(W\) and ten outputs. The map has rank ten. In particular let \(W^1{}_{22}=\eta\ne0\) be its only nonzero entry. It is realized by adding \(C^1{}_{22}=\eta t\) to any smooth torsion-free connection in this chart. The full Ricci tensor on \(t=0\) is unchanged.

For a nonempty reference solution use spatially flat, positive-density Einstein dust with scalar constant and \(F=0\). In harmonic time take \(a=(1-\tfrac32 Ht)^{-2/3}\), \(ds^2=-a^6dt^2+a^2\delta_{ij}dx^idx^j\), and \(\rho=3H^2/(\kappa a^3)\), \(H>0\). Proper time is \(\tau=t/(1-\tfrac32Ht)\). A constant positive oscillator action gives a running affine preparation. At \(t=0\), \(g=\operatorname{diag}(-1,1,1,1)\), \(\mathsf{k}_{ij}=-H\delta_{ij}\), and the regular seed is \(Y=(\rho/2)I_4\). The flat reference gauge holds because \(\sqrt{-g}\,g^{00}=-1\). The normal jet change leaves every quantity in the algebraic reconstruction and all six target constraints on the slice fixed.

At this marked event the full curvature varies by \(\delta R_{1202}=\eta\) and \(\delta R_{2102}=0\). A Levi-Civita curvature must obey \(R_{1202}+R_{2102}=0\). The perturbed jet violates this tensor identity for the reconstructed metric. It cannot be an initial jet of any regular source solution in which stationarity makes this same connection Levi-Civita. This obstruction is local and invariant under simultaneous changes of coordinates. It rejects treating the thirty-dimensional kernel of the contraction as a set of automatically free physical data. It leaves the compatible source class intact. [Exact substitution and rank calculation](verify.py)
