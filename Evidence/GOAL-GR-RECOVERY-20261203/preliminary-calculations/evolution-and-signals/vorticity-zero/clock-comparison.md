# Reading a zero of material rotation with clocks

In the rotating Einstein–dust preparation, nearby clocks can probe the gradient of the rotation at its zero. The measurement uses comparisons between neighboring geodesic observers. Carry Einstein's local light-signal synchronization around a closed material path. Its net proper-time offset on the starting worldline is \(H=\oint B\) because unit, freely falling observers have \(u^\flat=-d\tau+B\), with \(B\) independent of proper time. Initial clock offsets add an exact one-form and leave this reading invariant. The observable concerns the limit of neighboring comparisons along a fixed path. The material time unit and the spatial calibration of the initial flat torus are specified independently. [Clock comparison convention](../mixed-cauchy-data/clock-loop.md) · [Minguzzi, *Simultaneity and generalized connections in general relativity*](https://arxiv.org/abs/gr-qc/0204063)

In the normalized initial flat spatial chart, let \(H_i(c,r)\) be the positively oriented offset on a square of side \(2r\), centered at \(c\), with normal along \(e_i\). Use the same material curves as time evolves and take the proper-time differences on each initial worldline. With \(X=\operatorname{curl}B\), the initial derivative \(J_{ij}=\partial_jX_i(0)\) has the centered estimator
\[
 \widehat J_{ij}(r)=\frac{H_i(r e_j,r)-H_i(-r e_j,r)}{8r^3}.
\]
The target has \(B=\epsilon\sin z\,(\sin y\,dx-\sin x\,dy)/f\), where \(f=\sqrt{D^2-|P|^2}\) and \(\epsilon=1/8\). On the central plane normal to any coordinate axis the restriction of \(B\) has zero circulation. All off-diagonal entries of the estimator therefore vanish at every tested radius. At \(x=r\), the two \(y\)-directed edges give \(H_x(r e_x,r)=2\epsilon\sin^2r\int_{-r}^r f(r,t,r)^{-1}\,dt\). The analogous \(y\) offset is equal. At \(z=r\), all four edges contribute with the opposite orientation and together give twice the negative of this value. Reflection reverses each centered offset. Thus
\[
 \widehat J(r)=a(r)\operatorname{diag}(1,1,-2),\qquad
 a(r)=\epsilon\left(\frac{\sin r}{r}\right)^2
         \frac1{2r}\int_{-r}^{r}\frac{dt}{f(r,t,r)}.
\]
At \(r=1/8\) the slopes are \(0.0414501,0.0414501,-0.0829002\). The signed proper-time offsets are predictions of a specified GR target and its two-label extension. The original one-oscillator material law excludes the limiting invertible derivative at the zero. The clock comparison was independent of the magnetic compression criterion used to select the original incremental coupling. [Target equations and extension](local-lift.md) · [Boundary integral replay](clock_plaquettes.py)

For \(0<r\le1/4\), \(D\ge 3-\epsilon^2 r^6/2\), \(|P|^2\le2\epsilon^2r^4\) on these edges, and \(2<f\le3\). Consequently \(9-f^2\le5\epsilon^2r^4\) and \(0\le f^{-1}-1/3\le\epsilon^2 r^4/6\). Using \(\sin r/r\ge1-r^2/6\) gives
\[
 \left|a(r)-\frac1{24}\right|\le\frac{r^2}{72}.
\]
This error bound holds for the displayed smooth preparation. To interpret finite observations of a different flow, suppose the needed third spatial derivatives of \(X\) have magnitudes bounded by an independently established \(K\) on the sampled neighborhood and each measured \(H_i\) has absolute error at most \(\delta\). Stokes' theorem and the centered difference express each entry as three successive uniform averages of \(\partial_j X_i\), one along \(e_j\) and one along each tangent to the square. In one coordinate a centered average differs from its central value by at most \(r^2\sup|f''|/6\). Applying this estimate to the three averages gives
\[
 \|\widehat J_{\rm measured}-J\|_2\le\frac32 K r^2+\frac{3\delta}{4r^3}.
\]
At an independently located zero, a measured smallest singular value above this bound certifies an invertible derivative. The derivative bound, clock errors and location of the zero are assumptions of that finite-resolution inference. The calculation supplies theoretical readings for smooth clocks, signals and dust. Empirical validation requires measured data.
