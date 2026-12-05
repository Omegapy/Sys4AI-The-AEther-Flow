# Identical finite clock readings with different rotation at the marked event

Consider the neighboring-clock protocol on the flat initial torus. The two preparations below give exactly the same ideal offsets on every measured square at any prescribed finite list of positive radii. Both have a known rotation zero at the origin. One has an invertible derivative of rotation there. The other admits the original oscillator lift on a neighborhood of that event. This challenges inference at the marked event when the only assumptions on the competing dust data are smoothness, the constraints and the stated timing protocol.

## Two constrained preparations

Use \(\kappa=1\), zero electromagnetic field, constant scalar and \(0<|\eta|\le1/8\). Write the original second fundamental form as \(k=-I+L\). The only nonzero entries of \(L\) and their symmetric partners are \(L_{xz}=\eta\sin y(1-\cos z)\) and \(L_{yz}=-\eta\sin x(1-\cos z)\). The normal energy and momentum are \(D=3-L_{xz}^2-L_{yz}^2\) and \(P=\eta\sin z\,(\sin y,-\sin x,0)\). The initial dust velocity form is \(B=P/\sqrt{D^2-|P|^2}\) in the Euclidean chart. Its curl \(X\) vanishes at the origin and \(DX(0)=(\eta/3)\operatorname{diag}(1,1,-2)\). [Rotating preparation and earlier calculations](../../preliminary-calculations/evolution-and-signals/vorticity-zero/local-lift.md)

Let \(r_{\min}\) be the smallest sampled radius. Choose \(0<s<\min(r_{\min},1/8)\) and set \(\widetilde k=-I+\chi_s L\). The radial cutoff \(\chi_s\) vanishes for distances \(R\le s/2\) and equals one for \(R\ge s\). One explicit construction starts with a ramp in \(R/s\) that rises linearly from zero to one on \([5/8,7/8]\). Convolution in that variable with a smooth nonnegative kernel of unit integral supported in \((-1/8,1/8)\) gives \(|\nabla\chi_s|\le4/s\). The cutoff is constant near the origin and outside this single torus chart.

The modified constraints give
\[
\widetilde D=3-\chi_s^2(L_{xz}^2+L_{yz}^2)\ge23/8,\qquad
\widetilde P=\chi_s P+L\nabla\chi_s .
\]
Inside \(R\le s\), the inequalities \(|P|\le|\eta|R^2/2\) and \(\|L\|_2\le|\eta|R^3/2\) give \(|\widetilde P|\le5|\eta|s^2/2\). Outside the ball \(|P|\le\sqrt2|\eta|\). Thus \(\widetilde v=\widetilde P/\widetilde D\) is strictly subluminal and \(\widetilde\rho=\widetilde D-|\widetilde P|^2/\widetilde D>0\). Both preparations satisfy the Einstein–dust constraints, including the matter assignments. Smooth local development gives the geodesic dust tube for a sufficiently short time. In the inner ball the changed data agree with homogeneous flat-slice dust. There \(\widetilde B=0\), \(D\widetilde X(0)=0\), and spatially constant initial oscillator data and current potential provide a local original lift. [Local evolution and inverse branch](../../../../Research/Problems/affine-incremental-cauchy-evolution/note.pdf)

## Equality on every sampled edge

The ideal neighboring-clock offset on a material loop is \(\oint B\). Use the same initial coordinate labels, independent spatial calibration, proper-time unit and loop orientations for both preparations. Each square has normal \(e_i\), center \(\pm r e_j\) and side \(2r\). Every edge lies on a coordinate axis or stays at distance at least \(r\) from the origin. Counting repeated edges, 12 of the 72 edges lie on an axis and the other 60 avoid the changed ball. On all three axes \(L=P=0\), so \(\widetilde P=0\) there as well. On all other sampled edges the original and modified data agree. The two line integrals therefore coincide edge by edge, for each radius and both signs of \(\eta\). A finite list allows a single cutoff below its smallest radius. [Exact symbolic replay](finite-loop-challenge.py)

## The independent information needed for a finite inference

In this centered family the \(zz\) estimator is \(-2a(r)\), with \(|a(r)|\ge|\eta|(\sin r/r)^2/3\). If \(K\) bounds the absolute third coordinate derivatives of \(\widetilde X\) on the averaging region, the centered-difference and face-average errors give \(|\widehat J_{zz}-\partial_z\widetilde X_z(0)|\le Kr^2/2\). The competitor's central derivative is zero. At \(|\eta|=r=1/8\), it must therefore obey
\[
K\ \ge\ {4|\eta|\over 3r^2}\left({\sin r\over r}\right)^2
\ \ge\ {146689\over13824}\ >10.61 .
\]
This is a bound in the normalized spatial coordinates. An independent upper derivative bound below that value would exclude the constructed competitor at this radius. More generally, a calibrated smoothness bound and timing and location errors enter the finite test for an invertible derivative. [Face averages and the error estimate](../../preliminary-calculations/evolution-and-signals/vorticity-zero/clock-comparison.md)

The comparison addresses the derivative at the marked event. Representability of the modified data across the full cutoff annulus or the entire loop network is a separate question. The protocol uses the limit of neighboring signal exchanges. Finite flight times along single light rays and actual experimental measurements require their own data.
