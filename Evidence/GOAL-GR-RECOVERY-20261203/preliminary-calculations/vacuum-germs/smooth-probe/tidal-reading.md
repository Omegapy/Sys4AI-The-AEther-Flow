# What a dilute material laboratory changes in the tidal reading

The previous construction chose a vacuum slice with unit normal \(u\) along any prescribed timelike direction and added a small amount of comoving dust. At the marked event its leading gravitational effect can be calculated exactly without integrating either spacetime. It changes the electric part of the Riemann tensor, the relative acceleration measured by neighboring freely falling bodies. [Source preparation and smooth limit](test-body.md)

Let \(h\) and \(k=-\mathcal L_u h/2\) be the vacuum spatial metric and second fundamental form. In the positive-density family keep \(h\) and replace \(k\) with \(k_s=k+sh\). At launch \(\kappa\rho_s=2s\,\operatorname{tr}_h k+3s^2\). In the project curvature convention put \(E_{ij}=R(e_i,u,e_j,u)\). The contraction of the Gauss equation gives
\[
 E_{ij}={}^{(3)}R_{ij}+(\operatorname{tr}_h k)k_{ij}-k_i{}^a k_{aj}-{}^{(4)}R_{ij}.
\]
The spatial four-dimensional Ricci tensor vanishes in the reference vacuum and is \(\kappa\rho_s h_{ij}/2\) for the comoving pressureless matter at launch. Substituting \(k_s\) gives the exact tensor equality
\[
 E^{(s)}_{ij}-E^{(0)}_{ij}=s k_{ij}+\tfrac12s^2 h_{ij}.
\]
Thus the error after retaining the linear term has spatial operator norm \(s^2/2\), regardless of the spatial curvature and the chosen normal direction. Its trace is \(s\,\operatorname{tr}_h k+3s^2/2=\kappa\rho_s/2\). The electric Weyl change is exactly \(s(k_{ij}-(\operatorname{tr}_h k)h_{ij}/3)\). The magnetic Weyl reading at launch is unchanged: its Codazzi expression depends on the spatial curl of \(k\), and \(D(sh)=0\). These are initial-event observables. The time dependence of the tensor after launch requires the actual evolution.

For example choose the tangentially boosted Schwarzschild event of [the test-body check](verify.py), take mass \(M\) as the unit of length, and prescribe \(M k=\operatorname{diag}(1/8,1/16,3/16)\) in the marked spatial tetrad. The initial slice can have that second fundamental form without changing its normal at the marked event. The dimensionless parameter is \(\epsilon=sM\). At \(\epsilon=1/32\) the exact density is \(M^2\kappa\rho_s=27/1024\). In the radial, polar and boosted-azimuthal directions the new values of \(M^2E\) are \((-109,91,45)/2048\). Their sum \(27/2048\) measures the extra Ricci focusing. Before the dust was introduced the same three readings were \((-59,43,16)/1024\) and had zero trace. The calculation distinguishes the curvature of the vacuum target from the finite gravitational effect of the very matter used as a probe. [Exact tensor and marked-event checks](tidal_reading.py)
