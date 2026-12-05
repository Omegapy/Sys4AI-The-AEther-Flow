# A finite signal between the same two dust observers

The earlier axial pulse calculation prescribed the emission and reception times and placed the receiver accordingly. A different comparison keeps the two material observers fixed across the family. This choice changes the first correction to the received frequency. The following calculation is a prospective test for the correspondence study.

Let \(x=T/T_*\) and \(\epsilon=\beta T_*\). Normalize the longitudinal scale factor at emission,
\[
 a(x)=x^{-1/3}\frac{1+\epsilon x}{1+\epsilon},\qquad a(1)=1.
\]
Take the same comoving worldlines for each \(\epsilon\), with their physical separation at emission fixed to \(45T_*/4\) in units \(c=1\). Emit one axial transverse crest at \(x=1\). The exact Maxwell solution at linear amplitude has phase \(k[X-\int dT/a]\). Its comoving frequency is \(k/a\). Integrating that phase to the receiver gives an implicit arrival time \(y(\epsilon)\) and a frequency ratio \(R\),
\[
 I(y,\epsilon)=\int_1^y f(s,\epsilon)\,ds=45/4,\qquad
 f(s,\epsilon)=\frac{(1+\epsilon)s^{1/3}}{1+\epsilon s},\qquad
 R(\epsilon)=f(y(\epsilon),\epsilon).
\]
The equations hold at finite wavelength. The dust oscillators of the positive-density model tick in proper time. The zero-density comparison uses their limiting calibration. Fleury, Pitrou and Uzan derive the general Bianchi I null-geodesic frequency law in Section IV. Here the finite waveform and source lift supply separate checks on its axial specialization. [Primary geodesic calculation](https://arxiv.org/pdf/1410.8473) · [Wave and material model](../controls.md)

For \(0\leq\epsilon\leq 1/64\) the unique arrival lies in \([8,9]\). At 8 the integral is at most its vacuum value. At 9 it exceeds \((65/73)(3/4)(18-1)>45/4\). The integrand stays positive. With both observers fixed, increasing the matter parameter delays reception because \(f_\epsilon=s^{1/3}(1-s)/(1+\epsilon s)^2<0\) for \(s>1\).

At zero density \(y(0)=8\), \(R(0)=2\), and differentiating the fixed-distance equation gives
\[
 y'(0)=\frac{\int_1^8 s^{1/3}(s-1)\,ds}{2}=\frac{1209}{56},\qquad
 R'(0)=\frac{y'(0)}{12}-14=-\frac{2733}{224}.
\]
The first-order expression has a uniform error bound,
\[
 \left|R(\epsilon)-2+\frac{2733}{224}\epsilon\right|\leq400\,\epsilon^2,\qquad 0\leq\epsilon\leq1/64 .
\]
To check the bound, use \(f\ge130/73\) at the arrival, \(s^{1/3}<21/10\) up to \(s=9\), and \(\int_1^9(s-1)\,ds=32\). The first two partial derivatives of the distance satisfy \(|I_\epsilon|\le(21/10)32\) and \(|I_{\epsilon\epsilon}|\le 2(9)(21/10)32\). At the arrival, direct differentiation gives \(|f_y|<1/8\), \(|f_\epsilon|\le(21/10)8\), \(|f_{yy}|<1/90\), \(|f_{y\epsilon}|<10/3\) and \(|f_{\epsilon\epsilon}|<303\). Two implicit differentiations yield \(|y'|<38\) and \(|y''|<1600\). Two derivatives of \(R=f(y,\epsilon)\) now give \(|R''|<800\). The accompanying program checks every numerical inequality with rational arithmetic.

At \(\epsilon=1/64\) the crest arrives between \(8.34097002T_*\) and \(8.34097003T_*\). The received-to-emitted frequency ratio lies between \(1.82222170\) and \(1.82222171\). To certify the result, set \(s=u^3\), bound \(1/(1+\epsilon u^3)\) using consecutive even and odd geometric sums, integrate both polynomials and bisect between rational endpoints. The ratio increases with \(u\) on the bracket since \(2\epsilon u^3<1\). The earlier value \(65/36\) instead applies to an arrival prescribed at \(8T_*\), with a different receiver separation. These are test-field predictions on an exact family. The estimates concern variation in the family’s density parameter. Finite-amplitude backreaction and empirical validation remain open. [Rational verification](verify.py) · [Enclosed values](result.json)
