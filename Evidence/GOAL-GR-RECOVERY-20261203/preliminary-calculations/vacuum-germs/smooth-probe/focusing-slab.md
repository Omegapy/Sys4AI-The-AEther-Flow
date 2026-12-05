# Tidal acceleration over a finite interval in a dilute material laboratory

The dust used to probe a vacuum spacetime has its own gravity. How large is the error if an observer uses finite dust density and treats the resulting tidal reading as a vacuum measurement? For one exact anisotropic family, all three tidal eigenvalues have a uniform quadratic error after the first density correction. For a smooth vacuum germ, the trace has a finite-interval estimate as long as the density-regular evolution stays in its controlled range. These are prospective correspondence calculations. They use the original regular source at every positive density. [Initial tensor measurement](tidal-reading.md) · [Smooth source preparations](test-body.md)

## A full tensor example

Choose curvature convention \(E_{ij}=R(e_i,u,e_j,u)\) and second fundamental form \(k=-\mathcal L_u h/2\). At proper time zero, choose a flat slice and contracting Kasner eigenvalues \(k_{ii}=H p_i\) with \(H>0\) and \(p=(-1/3,2/3,2/3)\) in orthonormal coordinates. Keep the spatial metric fixed and add \(s h\) to \(k\). Put \(t=H\tau,\ \epsilon=s/H\), and normalize initial comoving volume to one. The dust is initially normal, the scalar is constant and the Maxwell field vanishes. The Hamiltonian constraint gives \(\kappa\rho(0)=H^2(2\epsilon+3\epsilon^2)\). For positive \(\epsilon\) the conserved dust current and a freely falling running oscillator realize the zero-field affine branch. The limiting Kasner spacetime has nonzero Weyl curvature.

In Bianchi I, dust conservation fixes \(\rho V=\rho(0)\), and the spatial Einstein equations give \(V''=3\kappa\rho(0)/(2H^2)\), where a prime denotes \(d/dt\). The initial expansion is \(V'(0)=-(1+3\epsilon)\). Directional expansion rates in units of \(H\) obey
\[
 V=1-(1+3\epsilon)t+\tfrac34(2\epsilon+3\epsilon^2)t^2,\qquad
 h_i=\frac{V'/3+1/3-p_i}{V}.
\]
Indeed \(h_i'+(V'/V)h_i=\kappa\rho/(2H^2)\) and \(((\sum h_i)^2-\sum h_i^2)/2=\kappa\rho/H^2\). Integrate \(a_i'/a_i=h_i\) with \(a_i(0)=1\). The comoving orthonormal spatial axes \(e_i=a_i^{-1}\partial_i\) are parallel along the observer. Their dimensionless tidal readings are \(E_i/H^2=-h_i'-h_i^2\).

On \(0\le t\le1/2,\ 0\le\epsilon\le1/16\), write each reading as
\[
 \frac{E_i}{H^2}=\frac{p_i(1-p_i)}{(1-t)^2}+\epsilon L_i(t)+r_i(t,\epsilon).
\]

| Direction | First correction \(L_i(t)\) | Uniform remainder |
| --- | --- | --- |
| \(p_i=-1/3\) | \((3t^2-6t-1)/(3(1-t)^3)\) | \(\lvert r_i\rvert\le38\epsilon^2\) |
| Each \(p_i=2/3\) direction | \(2/(3(1-t)^3)\) | \(\lvert r_i\rvert\le29\epsilon^2\) |

The trace has a smaller remainder. Throughout the same rectangle,
\[
 0\le\frac{\operatorname{tr}E}{H^2}-\frac{\epsilon}{1-t}
 \le\frac{120}{13}\epsilon^2 .
\]
At \(t=1/2,\epsilon=1/16\), the exact trace is \(280/1769\) and the first-order prediction is \(1/8\). Vacuum has zero trace throughout, even though its three directional readings are nonzero. This comparison uses the same initial worldline, orthonormal axes and elapsed observer proper time at every density.

The bounds follow from rational operations on a closed rectangle. Here \(V\ge13/32\). After multiplying \(r_i/\epsilon^2\) by \(V^2(1-t)^3\), the expression is polynomial. Mapping the rectangle to a unit square and bounding its Bernstein coefficients gives intervals \([-49/64,1/2]\) and \([226981/524288,7/12]\) for the longitudinal and transverse polynomials. The tensor-product Bernstein basis has nonnegative entries summing to one. Bounding the trace polynomial after multiplication by \(V(1-t)\) gives the stated positive remainder. The exact calculation checks the evolution and constraints, both equal transverse eigenvalues, the linear coefficients and the intervals. [Rational interval and field-equation replay](focusing_slab.py)

## The trace for a smooth vacuum germ

For the smooth localized family \(k_\epsilon=k+(\epsilon/L_*)h\), fix a length \(L_*>0\), a marked event with \(K=\operatorname{tr}_h k>0\), and its initially normal material worldline. Use proper time along each member. Let \(I_\epsilon(\tau)\) be the integral of its expansion \(\vartheta_\epsilon=\nabla_a u_\epsilon^a\) up to \(\tau\). Einstein's dust equation and conservation give the exact identity
\[
 \operatorname{tr}E_\epsilon(\tau)=
 \left(\frac{\epsilon K}{L_*}+\frac{3\epsilon^2}{2L_*^2}\right)e^{-I_\epsilon(\tau)} .
\]
The same initial hypersurface and limiting vacuum geodesic congruence fix \(I_0\). This congruence is part of the marked preparation. Local control is required before caustics, on a time slab where the metric, velocity and enough spatial derivatives stay uniformly bounded.

The short-slab stability estimate can be taken one derivative below the available smooth bounds. Write the density-regular, prolonged equations in a common wave chart as \(U_t=A^i(U)\partial_i U+F(U)\), including a geodesic velocity at zero density. The difference \(D=U_\epsilon-U_0\) satisfies \(D_t=A^i(U_\epsilon)\partial_iD+B_\epsilon D\). Here \(B_\epsilon\) uses the first derivatives of \(A,F\) along the segment between the two states and one derivative of \(U_0\). Shrink the patch or interval to keep these segments in the smooth domain. A compact state range with uniform timelike gap bounds the smooth spectral symmetrizer. On a common interval the higher smooth norms bound the coefficients in the linear energy estimate, so \(\sup_\tau\|D\|_{H^r}\le C\|D(0)\|_{H^r}=O(\epsilon)\) at a fixed lower order \(r\) high enough for \(C^1\) embedding. The constants depend on the chosen data and interval. Gronwall's inequality for the material trajectories, including their proper-time parametrization, then gives \(\sup|\vartheta_\epsilon(x_\epsilon)-\vartheta_0(x_0)|\le D_*\,\epsilon\). This argument uses smooth data with spare derivatives and a uniformly regular metric–dust evolution through zero density. [Reduction and marked vacuum preparation](test-body.md) · [Disconzi and Shao, linear estimates and Theorems 2.4–2.6](https://arxiv.org/pdf/2308.09851)

If \(\tau\le T,\ |I_0|\le B_*,\ 0\le\epsilon\le\epsilon_*\), the exponential mean-value bound now gives
\[
 \left|\operatorname{tr}E_\epsilon(\tau)-\frac{\epsilon K}{L_*}e^{-I_0(\tau)}\right|
 \le\epsilon^2 e^{B_*+TD_*\epsilon_*}
 \left(\frac{|K|TD_*}{L_*}+\frac{3}{2L_*^2}\right).
\]
This estimates the finite-density effect on the Ricci trace in terms of data-dependent stability constants. The explicit Kasner family supplies numerical constants for every directional reading. In both calculations the source's original action remains singular at exact zero density.
