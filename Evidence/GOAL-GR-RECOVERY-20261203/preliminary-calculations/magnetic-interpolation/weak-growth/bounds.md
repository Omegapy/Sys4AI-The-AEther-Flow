# How fast does the weak-bias compression grow?

For a direct affine fraction \(0<\eta\leq1\) and a magnetic bias \(0<b=\lambda B^2/\rho\leq1/8\), the frozen longitudinal growth rate obeys
\[
 \frac{b\sqrt{\eta}}{2\sqrt{2}} |k_{\rm phys}| < \Gamma
 < \frac{\sqrt{3}}{2}\,b\sqrt{\eta}\,|k_{\rm phys}|.
\]
The wave number is measured in the local orthonormal rest frame, with \(c=1\). This quantitative bound tests whether an unstable physical wavelength fits inside a declared continuum regime. It is a preliminary deduction for independent scientific review. [Field equations and constrained perturbation](../derivation.md)

Use \(f,D=f-2zf',M=f-zf'\) from the common regular branch. Let \(H=N/\eta\) be the quadratic Bernstein polynomial in the sign calculation, and set
\[
 S=z\,\partial_z\log b
 =1+\frac{zf'}{4f}+\frac{3z(f'+2zf'')}{4D}.
\]
Since \(-c_\parallel^2=(\partial_z\log e_\rho)/(\partial_z\log b)\) and \(b=z f^{1/4}D^{-3/4}\), the normalized rate is
\[
 \frac{-c_\parallel^2}{\eta b^2}=\frac{H\sqrt D}{2M f^{3/2} S}.
\]
On this interval \(z\leq b\leq1/8\) and \(1\leq P\leq5/4\). The explicit derivatives give \(1\le f'\le5/4\) and \(0\le f''\le68921/23552<3\). Integration starting at \(f(0)=1\) gives \(1\le f\le37/32\). Also \(11/16\le D\le1\); the upper bound follows from the endpoint formulas for \(D\). Since \(M'=-zf''\), one has \(D\le M\le1\). Thus \(1\le S\le1847/1408\).

The two nonconstant Bernstein coefficients decrease with \(P\); at \(P=5/4\) they equal \(493/736\) and \(9851/11776\). The third coefficient is 1, so \(493/736\le H\le1\). Substituting these bounds, using \(\sqrt D\ge D\) and \(f^{3/2}\le f^2\), puts the normalized rate squared between \(7635584/58156489>1/8\) and \(8/11<3/4\). Taking the square root proves the claim. [Coefficient derivatives](../axial-transition/transition.md) · [Checked constants](verify.py)

If the homogeneous background varies at a rate \(\Omega\) and the allowed physical wave numbers fill an interval up to \(K\), then \(K>2\sqrt2\,\Omega/(b\sqrt\eta)\) suffices for some frozen mode to grow faster than \(\Omega\). Such a mode requires \(K>2\Omega/(\sqrt3\,b\sqrt\eta)\). The thresholds diverge as the direct fraction or the bias tends to zero. The original classical continuum allows arbitrarily large wave numbers. An effective theory with a physical cutoff requires its own comparison. These estimates describe the principal growth on the weak branch; a finite-time nonlinear growth bound requires control of lower-order terms and background variation.
