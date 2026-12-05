# A common clock and connection on two curved vacuum limits

The calibrated Kasner example gives a unique metric because its curvature singles out one line of parallel symmetric forms. Is the same inference valid for every curved vacuum? This preliminary calculation by the Project Director gives a pair with nonzero tidal curvature, identical limiting affine and clock fields, and different limiting tidal readings. It also identifies one extra datum that would restore uniqueness in a nonflat Ricci-flat region.

## The pair

On a four-dimensional patch around \(u=\pi/4\) choose common coordinates \(u,v,x,y\), orientation, units and time function \(T=(u+v)/\sqrt2\). Put

\[
 g=-2\,du\,dv+\cos^2 u\,dx^2+\cosh^2 u\,dy^2,\quad
 \ell=du,\quad
 g_C=Cg+2C(C-1)\ell\otimes\ell,\qquad C>0 .
\]

The base metric is an exact plane gravitational wave in Rosen coordinates. Its two transverse factors satisfy \(a''/a=-1\) and \(b''/b=1\), so their contributions to \(R_{uu}\) cancel. The covector \(\ell\) is parallel and null. Hence the connection of \(g\) is torsion-free and compatible with each nondegenerate Lorentzian \(g_C\). All the \(g_C\) have that same Levi-Civita connection, the same mixed curvature tensor and zero Ricci tensor. Direct calculation checks every connection and Ricci component. The use of exact plane waves to study relative accelerations goes back to Bondi, Pirani and Robinson. [Original plane-wave paper](https://doi.org/10.1098/rspa.1959.0124)

Every member has \(g_C^{-1}(dT,dT)=-1\). Its future proper-time congruence is \(U_C=-g_C^{-1}dT\), with \(U_C^u=1/(\sqrt2 C)\). The congruence is geodesic. In the fixed clock units the mixed tidal operator \(E^a{}_b=R^a{}_{cbd}U_C^cU_C^d\) has transverse eigenvalues \(1/(2C^2)\) and \(-1/(2C^2)\). The scalar \(\operatorname{tr}(E^2)\) equals \(1/2\) at \(C=1\) and \(1/32\) at \(C=2\). These different invariant readings exclude an isometry that also preserves the specified clock.

## Positive-density source families

With normal \(U_C\), the trace of the extrinsic curvature of a \(T\)-slice is \((\tan u-\tanh u)/(\sqrt2 C)\), strictly positive on the chosen patch. Apply the [local analytic constrained deformation](../coverage.md) to each metric on the same level set of \(T\). Gaussian proper time for each congruence is the common clock \(T\), up to a shared origin. Pull each developed family back to the original chart using its own vacuum normal-coordinate map, fixed throughout that family's variation. Shrink to the common neighborhood. This gives positive-density, zero-field affine solutions approaching \(g_1\) and \(g_2\).

Choose the same constant \(\mu=m+\omega I>m\), oscillator phase \(\omega T+\alpha_0\), and potential \(\theta\) in both families. The limiting \(\theta,q,p\) germs coincide, including \(\chi=\mu\,dT\). The densities and currents tend to zero. Both limits have the same connection on an open neighborhood, the same zero \(K\), constant scalar, pure-gauge electromagnetic potential, orientation and time calibration. The limit of the reconstructed metric is different. The predicted tidal readings concern limits of material preparations, with a specified normalization of their proper time.

The prepared velocity vectors \(U_1,U_2\) differ. If the direction approached by \(J\) is retained as separate boundary data, the inputs in this example are distinguishable. The original current at the limit is the same zero density in both. A surviving scalar clock specifies the time orientation and duration yet need not supply this separate vector direction.

## When one surviving direction suffices

Suppose a connected four-dimensional region has nonzero curvature somewhere. Let two Lorentzian Ricci-flat metrics share a torsion-free connection. At one point suppose they share a timelike material line, a covector \(\chi\), and the positive mass calibration \(\mu\), with the limiting relation \(\chi=-\mu g(U,\cdot)\) for each metric. The line and \(\chi(U)=\mu\) select the same unit vector \(U\). Thus their parallel symmetric difference \(S\) annihilates \(U\).

The kernel of a parallel tensor has constant rank and is parallel. A subspace containing a timelike vector is nondegenerate for a Lorentz form, since its orthogonal complement is positive definite. If this kernel were proper, it and its nonzero orthogonal complement would be complementary nondegenerate parallel distributions. The torsion-free connection makes both integrable. In local product coordinates, commuting coordinate vectors from opposite distributions have a covariant derivative in both distributions and hence zero. Metric compatibility then makes each factor metric independent of the other factor's coordinates. Both factors are Ricci-flat because their product is. Each has dimension at most three, where the Ricci tensor determines the Riemann tensor. Every such product patch would be flat, contrary to the assumed curvature. The kernel must fill the region, so the two metrics coincide.

This conditional uniqueness requires the common timelike line and its dual calibration. The plane-wave pair tests precisely the case in which the line is lost. The flat torus pair in the companion note tests the need for the nonflat assumption. Other sources of metric identification may exist. The coordinate arithmetic has been replayed separately from the analytic existence and local product arguments. [Exact calculation](verify.py) · [Recorded output](result.json)
