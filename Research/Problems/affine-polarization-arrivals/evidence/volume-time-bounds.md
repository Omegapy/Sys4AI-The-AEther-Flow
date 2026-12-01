# Bounding the receiver intersections in volume time

The affine candidate enclosed four emissions specified by \(a-1\). The optics candidate integrated six emissions specified by the scalar displacement. This check uses the same initial data, physical ray laws and receiver definition. The integration variable and the series recurrence are independent of their programs. It was written after both initial candidates returned. The earlier Director calculation was sealed before the candidates returned.

Put \(y=\log a,\ z=\log b,\ dt=a^2b\,d\tau\) and \(p=\sqrt3/2\). Then \(\phi-\phi_*=p\tau\). The background equations give
\[
 y''=e^{4y+2z}+\tfrac14e^{2z},\qquad
 z''=e^{4y+2z}-\tfrac14e^{2z}
\]
with \(y=z=0,\ y'=1/2,\ z'=11/8\) at zero. The ordinary distance primitive \(G\) has derivative \(e^{y+z}\); the extraordinary primitive \(S\) has derivative \(e^{y+z}c\), where \(u=e^{-4y}/4\) and \(c^2=(1-u^2)/(1-u^2+4u)\). All primitives vanish at zero. For an emission time \(\tau_e<0\) the same receiver gives \(S(\tau_s)=S(\tau_e)-G(\tau_e)\), and \(\Delta=\tau_s/(-\tau_e)\).

## A common bound for the series tails

On the complex disk \(|\tau|\le1/16\), consider analytic pairs satisfying \(|y|\le1/20,\ |z|\le1/10\). The acceleration in either equation has magnitude below \(e^{2/5}+e^{1/5}/4<1.81\). Writing each solution as its initial linear term plus the integral of \((\tau-s)\) times its acceleration bounds the correction by \(1.81/512\). Both coordinates therefore remain inside the stated ball. In the supremum norm the acceleration map has Lipschitz constant at most \(6e^{2/5}+e^{1/5}/2<9.62\). The integral map contracts by a factor below \(9.62/512\), proving that its analytic fixed point exists throughout the disk. The numerical exponential bounds follow, for example, from the fourth-degree Taylor polynomial with tail at most \(x^5/[5!(1-x/6)]\) for \(0\le x\le2/5\).

On this disk \(|u|<0.306,\ |u-1/4|<0.056\). The denominator \(1-u^2+4u\) differs from \(31/16\) by less than \((4+0.306+0.25)0.056\). It and the numerator are nonzero. The branch that is positive at zero is analytic, with \(|c|<0.81\). The functions \(a,G,S/c(0)\) all have absolute value below two on the disk. By Cauchy's estimate the error after degree \(n\), at \(q=16|\tau|<1\), is at most \(2q^{n+1}/(1-q)\). The code uses \(n=32\). Factoring out \(c(0)=\sqrt{15/31}\) leaves rational Taylor coefficients.

On the real search interval \(|\tau|\le1/64\), \(a'=a y'>e^{-1/20}(1/2-1.81/64)>1/3\). Also \(G'=e^{y+z}>e^{-3/20}\). The bound \(c^2\ge(1-0.306^2)/(1+4\cdot0.306)\) gives \(S'>1/3\). The program brackets each crossing by monotonicity. Where function and target intervals overlap, the mean-value theorem with derivative lower bound \(1/3\) encloses the root. It rounds its final printed decimal endpoints outwards.

At each of the affine candidate's four emission coordinates, the new intervals for the emission offset, normalized delay, finite slope and arrival expansion all fall inside that candidate's intervals. Across the optics candidate's six samples, the largest distance between its printed normalized delay and either endpoint of the present enclosure is \(3.67\times10^{-14}\). At the further scalar offset \(\epsilon=0.01\), the interval is \([0.433531624623971144892,0.433531624623971144895]\). These checks test finite ray intersections. The physical status of the constitutive modes depends on the separate constrained source calculation.
