# Two observable scalars at the folded curvatures

The two local stationary branches on the allowed side of the proposed fold agree on \(K,J,\mu,F\) at each comparison. Do their reconstructed matter and electromagnetic fields differ in any coordinate-independent way? The dust particle density and one electromagnetic invariant both distinguish the branches. This comparison is pointwise. It does not posit two complete spacetime histories with identical source fields everywhere.

Use the normalization and fixed \(K_{33}\) perturbation of the [partial stationary action](revision.md). Set \(J^0=1,\ \mu=2,\ \lambda=1\), and use a running oscillator with this mass. Let \(Z=I+zH+y(K,z)\) be the reconstructed seed. At the fold \(y_z=0\), so every derivative with respect to \(z\) below uses the stated kernel \(H\). Write \(d=\det Z\), \(h=Z_{00}\). The exact seed laws give
\[
 g_{00}=-h^2/d,\qquad V=h^2/d^{3/2},\qquad
 n=\sqrt{-g(J,J)}/V=d/h.
\]
At \(Z=I\), \(n=1\) and \(\partial_z\log n=\operatorname{tr}H-H_{00}=1\). Hence the two nearby number densities satisfy \(n_\pm=1+z_\pm+O(k)\), where \(z_\pm=\pm\sqrt{-\sqrt2\,k/(42+30\sqrt2)}+O(k)\). The two densities are proper number per spatial volume in their own rest frames, so their distinction survives a simultaneous change of coordinates.

The covariant two-form is fixed and simple, so \(F\wedge F=0\) on both branches. At the critical seed also \(I_F=F_{ab}F^{ab}=0\). At a null field its metric variation is \(-2T^{ab}\delta g_{ab}\). Here \(T^{ab}=\beta l^al^b\), \(l=(1,0,0,1)\), and \(\beta=1+\sqrt2\). Differentiating the full seed metric gives \(\delta g_{00}=-2-2\sqrt2,\ \delta g_{03}=2+\sqrt2,\ \delta g_{33}=0\) along \(H\). Thus \(\delta g(l,l)=2\) and
\[
 (I_F)_\pm=-4(1+\sqrt2)\,z_\pm+O(k).
\]
For small negative \(k\), one reconstruction has an electrically dominated field, the other a magnetically dominated field. Both metrics remain Lorentzian near the common seed. The stationary variable distinguishes material and field values at the same prescribed curvature. A preparation traced along the specified regular family labels its incoming branch. Which complete histories realize these values is a separate question for the field equations and initial data. [Independent scalar calculation](check_scalars.py)
