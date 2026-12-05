# Inhomogeneous initial data and an axial light signal

These two controls prepare distinct checks for the later recovery study. The first constructs a genuinely inhomogeneous source of gravity in the regular incremental chart. The second tests a finite-wavelength signal on the positive-density family used by the vacuum study. Both concern the specified affine theory after adding its gravitational, material, and electromagnetic laws. They are Project Director calculations awaiting independent scientific assessment.

## Neutral dust with a nonuniform magnetic field

Use units with \(\kappa=\lambda=1\). On a three-torus with \(2\pi\)-periodic coordinates choose

\[
h_{ij}=\psi^4\delta_{ij},\quad \psi=1+\cos x/16,\qquad
k_{ij}=-h_{ij},\qquad A=(\sin x/16)\,dz,\quad E=0.
\]

Here \(k_{ij}\) denotes the extrinsic curvature. Initially the neutral dust moves along the future normal, and the scalar is constant with zero normal derivative. The globally defined potential gives \(F_{xz}=\cos x/16\). The Bianchi identity and both Maxwell divergences hold. The dust and electromagnetic momentum densities vanish. Since \(k^i{}_j=-\delta^i{}_j\), all three momentum constraints hold. Choose the dust energy density from the Hamiltonian constraint,

\[
2\rho={}^{(3)}R+6-B^2,\quad {}^{(3)}R=-8\psi^{-5}\psi'',\quad
B^2=\frac{\cos^2x}{256\psi^8}.
\]

Direct computation of the Ricci tensor of \(h\) verifies the curvature formula. The smooth dust density takes different values at \(x=0,\pi/2,\pi\), and stays above \(5/2\). Bounding \(\psi\) between \(15/16\) and \(17/16\) gives \(0\le B^2/\rho\le16777216/6795547267<1/100\). The initial data therefore lie strictly inside the regular zero-field-connected branch. Positive density and curvature-chart regularity persist for a sufficiently short smooth evolution on this compact slice. Small smooth changes of the conformal factor and magnetic potential give further constrained data by the same construction. This family has narrower scope than arbitrary Einstein–matter data. [Source chart and fold](../../../../Research/Problems/magnetized-affine-clock-comparison/note.typ) · [Constraint calculation](magnetized_torus_data.py) · [Exact results](magnetized-torus-data.json)

For the proposed evolution argument, use three spatial dimensions and smooth data, for instance Sobolev order \(s\ge6\). Choquet-Bruhat and Friedrich's Theorem 3.1 treats Einstein–Maxwell dust in wave and Lorenz gauges for \(s>3/2+2\), with a Riemannian initial metric of class \(H^s\), a potential of the indicated regularity, extrinsic curvature and velocity of class \(H^{s-1}\), and density of class \(H^{s-2}\). Their fixed charge-to-mass ratio can be zero. Here the magnetic potential and its electric data are smooth and the initial physical three-velocity is zero. Corollary 3.2 transfers a constrained solution to the full system. The massless scalar remains in its invariant constant sector. For other choices of units one must match the normalizations of their stress and density. Smooth local development precedes any crossing of dust trajectories. [Original theorem and corollary, Section 3.2](https://arxiv.org/pdf/gr-qc/0605096)

A local lift to the material variables requires more than matching stress. The neutral geodesic field \(u\) satisfies \(\iota_u d u^\flat=0\), so its vorticity two-form \(d u^\flat\) is Lie transported. The chosen normal velocity makes the initial pullback of that form vanish. Locally \(u^\flat=-d\tau\) throughout the smooth development. Fix an oscillator action \(I>0\), let \(\mu=m+\omega I\), and set \(\alpha=\omega\tau+\alpha_0\) with \(u(\alpha_0)=0\). Then

\[
 q=\sqrt{2I/\omega}\sin\alpha,\qquad
 p=\sqrt{2I\omega}\cos\alpha,\qquad
 J^a=\sqrt{-g}\,(\rho/\mu)u^a,\qquad
 \theta=\mu\tau-I(\alpha+\tfrac12\sin2\alpha).
\]

These fields give \(d\theta+p\,dq=-\mu u^\flat\), the two oscillator equations, and number conservation. The positive-density incremental curvature input is \(Y=\rho(g/2+u^\flat\otimes u^\flat)\); the source uses \(K=Y+\lambda T^M\) and \(\Gamma=\operatorname{LC}(g)\). The source Ricci data follow from the developed Einstein–matter solution. An initial connection with arbitrary independently prescribed normal derivatives need not satisfy this lift. The future proof must give both directions of the correspondence on its specified branch, state the equivalence of gauge choices, and identify the additional material phase data.

## A finite-wavelength prediction on the anisotropic dust slab

Take a positive-density, zero-background-field solution with metric

\[
 ds^2=-dT^2+a(T)^2dX^2+c(T)^2(dY^2+dZ^2).
\]

At linear amplitude a transverse Maxwell potential \(A_Y=f(k[X-\sigma(T)])\), with \(d\sigma/dT=1/a(T)\), solves all four source-free Maxwell equations for any smooth waveform \(f\) and \(k>0\). In fact the transverse area cancels from the reduced equation \(\partial_T(a\,\partial_T A_Y)-a^{-1}\partial_X^2 A_Y=0\). The wave covector is null and its raised vector is affinely geodesic, independently checked from the Christoffel symbols. Maxwell stress begins at quadratic amplitude around \(F=0\). Thus the wave with zero first-order perturbation of the other fields belongs to the linearized gravitating system. This calculation uses finite wavelength with no geometric-optics limit.

The frequency in proper time for a comoving receiver is \(k/a(T)\). The material oscillator supplies an independent proper-time phase rate \(\omega\) in this positive-density zero-field sector. In the curved family with \(u=T/T_\ast\), \(a=u^{-1/3}(1+\epsilon u)/(1+\epsilon)\), \(c=u^{2/3}\), take \(\epsilon=1/64\). A crest emitted at \(u=1\) and received at \(u=8\) by a comoving observer has received-to-emitted frequency ratio \(65/36\). Place the receiver at the corresponding finite coordinate separation \(\int_{T_\ast}^{8T_\ast}dT/a(T)\). The contraction along the propagation direction explains the blueshift. The calculation supplies a prospective test on an independently specified background. It assumes material observers of the declared kind and infinitesimal wave amplitude. Finite-amplitude backreaction, empirical accuracy, and observations by matter in exact vacuum remain outside this test. [Maxwell and geodesic calculation](axial_frequency_check.py) · [Exact results](axial-frequency.json)

Both scripts use Python 3.12, SymPy 1.14.0, and mpmath 1.3.0. Their standard outputs are preserved beside them.
