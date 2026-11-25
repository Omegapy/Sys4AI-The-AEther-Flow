# Mathematical first assessment

**Pass for the frozen four-page draft.** At homogeneous unstrained rest, the specified energy gives one longitudinal wavefront cone and one different cone shared by both transverse polarizations. For every event of the material patch and every allowed \(K=bK_*\), \(1/2\leq b\leq2\), the two cones are disjoint after removing the zero covector. The strict sign is supplied by \(K+\mu/3>0\). The exact delivered argument needs no scientific correction.

## Independent calculation from the source law

The reference and placement Euclidean metrics define transpose, trace and shear. Material time defines inertia and the common future. A displacement changing local volume and a transverse displacement with a curl are distinguishable before their laws are calculated. Both readouts use the identity on \(U=(-T,T)\times B_R(0)\). The autonomous history translation obeys \(\Phi^{s_1}\Phi^{s_2}=\Phi^{s_1+s_2}\) on the appropriate translated intervals. These assumptions equip the smooth arena with a constitutive theory. A volume-preserving anisotropic stretch of a slice can leave its time direction and volume fixed while changing its Euclidean metric. Thus the material model includes geometric information beyond those two data.

At \(u=v=0\), \(F=I\) gives positive Jacobian, zero strain and zero nominal stress. Smooth zero data satisfy the equations. To extract the symbol by a different route, fix a spatial covector \(\xi\), use the supplied spatial metric to identify its vector, and take a rank-one perturbation \(F(s)=I+s\,a\otimes\xi\). Set \(S=\mathrm{sym}(a\otimes\xi)\). Then
\[
 E(s)=sS+\tfrac12 s^2|a|^2\,\xi\otimes\xi,\qquad
 S:S=\tfrac12\bigl(|a|^2|\xi|^2+(a\cdot\xi)^2\bigr).
\]
The second derivative of the scalar energy along this path is
\[
 \left.\frac{d^2W}{ds^2}\right|_{0}
 =\mu|a|^2|\xi|^2+(K+\mu/3)(a\cdot\xi)^2 .
\]
Polarizing this expression in \(a\) recovers the whole acoustic tensor \(A(\xi)=\mu|\xi|^2 I+(K+\mu/3)\xi\xi^\top\). This retains the derivative coupling of the three displacement components. Direct differentiation of \(P=F\mathcal C(E)\), with \(\mathcal C(Z)=K\,\mathrm{tr}(Z)I+2\mu\,\mathrm{dev}(Z)\), gives the same operator since \(DP_I[G]=\mathcal C(\mathrm{sym}\,G)\).

For \(k=(-\omega,\xi)\), inertia subtracts \(\rho\omega^2 I\) from \(A\). If \(\xi\ne0\), the line parallel to \(\xi\) and its perpendicular two-plane exhaust the physical polarization space. They give squared speeds \(c_L^2=(K+4\mu/3)/\rho\) and \(c_T^2=\mu/\rho\), respectively. There are two time roots per polarization and \(\det(A-\rho\omega^2 I)=\rho^3q_Lq_T^2\) with \(q_j=-\omega^2+c_j^2|\xi|^2\). Both future sheets use \(-k(\partial_t)>0\). At \(\xi=0\) the matrix is invertible unless the entire covector vanishes. The factors have units of inverse material time squared. The gradient compatibility of \(F\) leaves three displacement coordinates and their velocities as Cauchy data. Introducing nine independent gradient entries for the evolution proof adds no physical wavefront branch.

At \((0,0)\) take \(\omega=c_T|\xi|\). The shear form vanishes and the longitudinal form is \((bK_*+\mu/3)|\xi|^2/\rho>0\). Conversely both forms vanishing implies \(\xi=0\) and then \(\omega=0\). This covers every direction, both time sheets, and the entire declared parameter interval. Replacing \(K\) changes the constitutive law within the family. The zero-stress state remains a solution for each member. The common map of events transports both forms under chart changes. A smooth local change of field basis conjugates the symbol, with derivatives of the basis entering at lower order. The nonzero-root distinction therefore survives both reparametrizations. Setting \(K=-\mu/3\) would make the factors equal but gives negative stored energy for a nonzero pure dilation near rest. The frozen positive-energy class excludes that case on a constitutive ground independent of the desired conclusion.

## Evolution, approximation and controls

At \(t=0\) the kinetic matrix is positive and both physical branch equations have real frequencies. For the full equations, \(N(H)=((\mathrm{tr}H)^2-\mathrm{tr}(H^2))/2\) with \(H=F-I\) has stress \((\mathrm{tr}H)I-H^\top\). Its divergence is zero for \(H=Du\) by equality of mixed derivatives. Adding \(\mu N\) to the energy in the first-order reduction gives the rest Hessian
\[
 (K+2\mu/3)(\mathrm{tr}G)^2+
 \mu\|\mathrm{dev\,sym}\,G\|^2+\mu\|\mathrm{skew}\,G\|^2 .
\]
This is positive even on infinitesimal rotations. Smoothness preserves positivity locally. Multiplying the gradient evolution by this Hessian at the current \(F\) makes the velocity-gradient spatial couplings transposes, with positive time matrix \(\mathrm{diag}(\rho I,D^2W_{\rm aux}(F))\). Compatibility propagates because \(\partial_t(F-I-Du)=0\). The stated integer \(H^s\) regularity with \(s\ge3\) exceeds \(3/2+1\). Local interior evolution follows for compatible data near rest. The proof gives a finite-time neighborhood, with large-strain behavior open. The paper uses the standard symmetric-hyperbolic criterion in its proper setting. [Geroch, sections 3–4](https://arxiv.org/html/gr-qc/9602055)

Expanding \((I+H)\mathcal C(\mathrm{sym}\,H+H^\top H/2)\) gives two quadratic remainder terms and one cubic term. Their norm is bounded by \(\max(3K,2\mu)(3\|H\|^2+\|H\|^3)/2\). A product-rule differentiation bounds each directional derivative by the stated \(\max(3K,2\mu)(3\eta+3\eta^2/2)\|\partial_A H\|\) when \(\|H\|\le\eta\). These absolute bounds allow cancellation of the leading force. The linearized coefficients are constant on the entire rest background. Continuum use for a hypothetical microscopic realization requires a wavelength larger than its microscopic length and a region large enough to exclude lateral influence. The model supplies no measured microscopic length, detector dynamics, or calibrated physical clock.

In the supplied two-by-two control the determinant is \(k_0^2-k_3^2-(a^2k_1^2+k_2^2)\). The negative determinant at \((1,1,0,0)\) is zero for both identical flat trial pencils, and is \(a^2-1\) for the modified pencil. The controls test the cone comparison algorithm. The elastic result uses its own admitted rest state and full three-by-three symbol. A common Lorentzian cone would be needed before using a physical four-volume to calibrate a shared metric. That premise fails for these probes. An outer speed bound, individual branch conformal structures, a separate underlying spacetime and other signal species remain distinct questions. The single proposed continuation, splitting of the shear polarizations about a homogeneous uniaxial prestrain, would require evaluating the elastic Hessian at that new admitted background. The characteristic and field-redefinition method agrees with the approach in the cited primary paper. [Barceló, Liberati and Visser, sections II–IV](https://arxiv.org/html/gr-qc/0111059)

## Computation and version checks

I wrote a separate exact rational check of the rank-one energy argument. It differentiates the specified quartic energy directly at \(F=I\), with all sample gradients of positive determinant. For \(\rho=2,\mu=8,K_*=6,\xi=(2,3,6)\), setting \(\omega=14\) puts both independent transverse amplitudes \((3,-2,0)\) and \((12,18,-13)\) in the kernel. On the longitudinal line, \(q_L\) equals \(833/6,637/3,1078/3\) at \(b=1/2,1,2\), respectively. The analytic rank-one calculation proves the continuous family result. These three off-axis observations check its implementation. I also reran the supplied verification program independently. It passed the 162 stiffness-coefficient checks, 5,488-tuple determinant identity, energy, transformation and Pauli checks. [Independent calculation](rank_one_check.py)

I inspected each historical declaration against the scope of the present derivation. The arena witness is discharged here by the explicit regular patch and rest solution. The Lorentz-geometry constructor and its orientation theorem supply no data to the characteristic factorization or material future. Neither the unequal-proper-times result nor the reparameterized-duration theorem enters the elastic source, which compares normals at identical events and evaluates no clock integral. The historical five type-and-axiom obligations retain their prior status. The mathematical support here is analytic and exact executable algebra. I claim no new Lean kernel check.

| Frozen object | SHA-256 |
| --- | --- |
| Common baseline | c4867e18e9f91cc6c77ae1cf2e1bd47eb1f74f58c4c12ce413bc23060650a23e |
| Source specification | c836d233dac95e130d87542d51bc7a5b2182b7fc6b59c0e04ef3c38fb82a88bd |
| Editable final paper | eb48cef5eea5a7a1fb401880534f784ec62368ffaba184c3b4b66f7ba1eaa343 |
| Final four-page PDF | d26fb99d1c4714f529168b2e9f2904897e60da6e3f6ca1f61625cccd6c494a6e |
| Author verification program | 57ae7b97e6a7355341ca60594cd914ce08d77c6fac03660994841e9b0de3767d |
| Independent rank-one check | c23f35da39e5a6c49a1edfa6514c35aec1f8b046beff74b6a1f36fc613211a5c |

All 27 scientific and governance inputs matched the registered packet digests. I matched the delivered PDF to the PDF named in the all-page record and inspected each of the four bound page images. The ball argument, the sector form arguments, the Sobolev-space domain and the Pauli pencil argument display at the correct level. The page-four bibliography shows the dated Geroch entry. The note visibly identifies its draft status and scope. I did not rerun the compiler.

This is the mathematical solver's first assessment for round 1 of TASK-20261125-B6175EB3. The native instances share a model, effort, source packet, manuscript and build evidence. The inherited manager history already contained the proposed result and rendered pages. My rank-one calculation was independent of the peer solver and its verdict. I accessed no peer candidate. The review establishes mathematical consistency within the stated model. An empirical identification of that model with spacetime is still open.

