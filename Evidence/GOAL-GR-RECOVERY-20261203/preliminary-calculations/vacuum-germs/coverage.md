# Which vacuum metrics can positive dust approach?

The accepted first study establishes a calibrated, curved Kasner limit and a singularity of the original action at exact vacuum. This subsequent calculation asks two different questions. How many vacuum metrics can be approached? Can complete limiting affine and clock data identify the metric in each case? The first question admits a local construction in the real-analytic category. The second already fails for an explicit pair of flat limits. These are Project Director findings proposed for independent review.

## A local construction for real-analytic Ricci-flat germs

Take a time-oriented, four-dimensional real-analytic Ricci-flat metric near an interior event with zero cosmological constant. Choose an analytic spacelike hypersurface through the event, with unit future normal. Write \(h\) for its metric and \(k=-\tfrac12\partial_\tau h\) for its extrinsic curvature in Gaussian proper time. One may choose \(\operatorname{tr}_h k>0\) on a sufficiently small patch. Indeed, a graph in analytic normal coordinates with vanishing first derivative at the event stays spacelike locally. Its quadratic term prescribes its second fundamental form at that event, up to the chosen normal sign. Continuity preserves a strict trace sign on a smaller patch.

Keep \(h\) and perturb \(k\) to \(k_s=k+s h\) with \(s>0\) constant. Dust begins along the future normal. The momentum constraint is unchanged because \(D_j(-2s\delta^j_i)=0\). The Hamiltonian constraint is solved exactly by

\[
\kappa\rho_s=2s\,\operatorname{tr}_h k+3s^2 .
\]

This follows by subtracting the original vacuum constraint from \(R(h)+(\operatorname{tr} k_s)^2-\operatorname{tr}(k_s^2)=2\kappa\rho_s\). Thus the dust density is positive on the chosen initial patch and tends to zero. An already time-symmetric vacuum slice gives \(\kappa\rho_s=3s^2\).

To compare solutions on a common domain, use unit lapse and zero shift and let \(u=\partial_\tau\). In these coordinates the dust is geodesic. The evolution equations are

\[
\partial_\tau h_{ij}=-2k_{ij},\quad
\partial_\tau k_{ij}=R_{ij}(h)+(\operatorname{tr}k)k_{ij}
                -2k_i{}^\ell k_{\ell j}-\tfrac{\kappa\rho}{2}h_{ij},\qquad
\partial_\tau\rho=\rho\,\operatorname{tr}k .
\]

Introduce the spatial derivatives \(D_{\ell ij}=\partial_\ell h_{ij}\) as unknowns. They satisfy \(\partial_\tau D_{\ell ij}=-2\partial_\ell k_{ij}\). The spatial Ricci tensor is analytic in \(h,h^{-1},D\) and linear in the first spatial derivatives of \(D\). This is a first-order analytic system solved for all normal derivatives. Its initial data are analytic jointly in position and \(s\). Treating \(s\) as one more tangential variable, with no derivatives in \(s\) on the right, the Cauchy–Kowalevskaya theorem yields one joint analytic solution near the marked data. A smaller product neighborhood gives a common spacetime patch for all sufficiently small \(s>0\) and convergence with derivatives of every finite order on its compact subsets. The physical sector uses positive \(s\). The parameter proof also uses the analytic coefficient functions on a neighborhood of zero. [Kowalevsky, 1875](https://doi.org/10.1515/crll.1875.80.1)

The auxiliary spatial derivatives retain their defining relation. Dust conservation follows from \(\partial_\tau(\rho\sqrt{\det h})=0\). For the remaining Einstein equations put \(E_{ab}=G_{ab}-\kappa\rho u_a u_b\). The spatial trace-reversed evolution equations imply \(E_{ij}=h_{ij}E_{00}\). The contracted Bianchi identity and dust conservation give a homogeneous first-order normal system for \(E_{00},E_{0i}\). The initial constraints set them to zero, and analytic uniqueness preserves zero. Positive initial density stays positive along each normal trajectory. At \(s=0\), uniqueness identifies the developed metric with the originally specified vacuum metric in its Gaussian coordinates. This construction uses analytic existence. Smooth Sobolev stability in this gauge would need a different argument. [Frittelli on constraint propagation](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.55.5992)

On every positive member set \(F=0,\ d\phi=0,\ \Gamma=\operatorname{LC}(g_s)\). Choose fixed \(I>0,\ \mu=m+\omega I\), \(\alpha=\omega\tau+\alpha_0\) with a common constant origin. The harmonic oscillator and potential in the [constant-action lift](../evolution-and-signals/controls.md) give \(\chi=\mu\,d\tau\). Set \(J^a=\sqrt{-g_s}\rho_s u^a/\mu\). The shifted Ricci input is \(K=\rho_s(g_s/2+u^\flat\otimes u^\flat)\), positive definite in the dust rest frame, and its affine momentum is \(\pi=\sqrt{-g_s}\,g_s^{-1}\). These are exact source solutions of the common zero-field affine law. As \(s\) tends to zero, \(K,J\) vanish, \(\Gamma\) converges, and the nondegenerate momentum converges to that of the selected vacuum metric. This establishes the proposed local approximation for real-analytic germs, with a preparation chosen for each target. The argument leaves the unchanged affine action singular at the endpoint.

## A Schwarzschild limit with an exact common slab

An independent explicit family tests the mechanism on a spherically symmetric tidal field. In units with central gravitational mass one, set

\[
M_\epsilon(r)=1+\epsilon r^3,\qquad
R(T,r)=\big[r^{3/2}-\tfrac32 T\sqrt{2M_\epsilon(r)}\big]^{2/3},\qquad
g=-dT^2+R_r^2\,dr^2+R^2d\Omega^2 .
\]

Choose \(4\le r\le6,\ |T|\le1,\ 0\le\epsilon\le1/512\) and an ordinary angular patch. The quantity in brackets exceeds or equals \(5\); its radial derivative exceeds \(3-\tfrac32(108/512)>0\). Thus \(R,R_r\) remain positive on a common slab. Direct coordinate computation of all sixteen Einstein components gives \(G_{TT}=(R\dot R^2)'/(R^2 R_r)\). The radial stress is proportional to \(\dot R^2+2R\ddot R\), and the angular stress to its radial derivative. Here \(R\dot R^2=2M_\epsilon\) and \(\dot R^2+2R\ddot R=0\). The dust has \(\kappa\rho=2M'_\epsilon/(R^2 R_r)>0\) for \(\epsilon>0\), and \(J^T=2M'_\epsilon\sin\theta/(\kappa\mu)\) is time independent. The same oscillator and connection lift applies. This choice of radial dust solution uses the marginally bound spherical family. [Bondi, 1947](https://doi.org/10.1093/mnras/107.5-6.410)

At \(\epsilon=0\), using \(R\) as a coordinate gives the radial metric \(-dT^2+(dR+\sqrt{2/R}\,dT)^2\). A radial time shift takes it to the static exterior Schwarzschild metric. Its curvature contraction is \(48/R^6\), equal to \(3/256\) at \(T=0,r=4\). This zero-density endpoint has a nonzero tidal field over an entire neighborhood.

## Identical complete affine limits with different metrics

Use the same marked spatial three-torus and proper-time coordinate for a pair of exact flat-slice dust families,

\[
g_{\epsilon,h}=-dT^2+a_\epsilon(T)^2h_{ij}dx^idx^j,\quad
a_\epsilon=(1+\epsilon T)^{2/3},\quad
\kappa\rho_\epsilon=\frac{4\epsilon^2}{3(1+\epsilon T)^2}.
\]

Take \(h_A=\operatorname{diag}(1,1,1)\) and \(h_B=\operatorname{diag}(4,1/4,1)\). In each case the Hubble rate obeys \(3H^2=\kappa\rho\) and \(2\dot H+3H^2=0\). The determinants of the two \(h\)'s agree, so the densitized number currents agree even before taking the limit. Use identical \(\theta,q,p,\phi,A\) and oriented material lines. The connections tend to the same zero connection in the common periodic affine atlas. The current and shifted curvature tend to zero in both cases, with all their spacetime derivatives on compact subslabs. The limiting physical source fields and clock calibration therefore coincide. The spatial metric limits differ. Unit-period rectangular tori have shortest closed spatial geodesic lengths \(1\) and \(1/2\) respectively.

For an operational test before the disappearance of matter, let a comoving emitter at \(x=0\) send a weak light pulse to a marked comoving reflector at \(x=L=1/8\) and back. Maxwell propagation on these conformally flat geometries gives \(\int_0^{T_{\rm echo}}dT/a_\epsilon=2L\sqrt{h_{xx}}\). The exact return time is

\[
T_{\rm echo}=\frac{(1+2\epsilon L\sqrt{h_{xx}}/3)^3-1}{\epsilon}.
\]

The two limiting oscillator-calibrated return times are \(1/4\) and \(1/2\). Thus the unique scaled Kasner metric obtained from its curvature and clock data cannot be generalized to every vacuum connection. The two flat metrics even have the same clock proper time on each comoving line. The test uses limits of operating material preparations and assumes ideal weak optical probes and a reflector.

The affine evolutions, the regularity of a limiting action, and the uniqueness of a geometry from its limiting data are separate mathematical questions. The analytic construction addresses local existence of approximating solutions. It leaves general smooth target data, prescribed external clock preparations, interfaces and global existence open. The flat example establishes failure of universal metric identification under the tested data. [Coordinate, constraint, curvature and echo calculation](verify.py) · [Exact output](result.json)
