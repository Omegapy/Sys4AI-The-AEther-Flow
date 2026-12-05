# Axial compression in the affine interpolation

The two existing affine actions agree when the magnetic field vanishes. Their predictions for compressing matter along a magnetic field differ. Does the instability of the direct law disappear when a small fraction of that law is mixed into the incremental one?

For every positive direct fraction in this interpolation, the calculation below gives a negative squared compression speed on the same interval of weak nonzero magnetic bias. It gives a positive speed squared for one intermediate mixture at larger bias. The result concerns a classical neutral current and a pure magnetic background. This is a preliminary calculation by the Project Director for independent study under the goal. Scientific acceptance and publication belong to the subsequent study. The definitions and endpoint checks come from the [magnetized clock study](../../../../Research/Problems/magnetized-affine-clock-comparison/note.typ).

## Varying the source

Use the original four-dimensional affine variables, fixed positive \(\kappa,\lambda,m,\omega\), and signature \((-+++)\). Write \(K_{ab}=R_{(ab)}(\Gamma)/\kappa-\phi_a\phi_b\), \(\mu=m+(p^2+\omega^2q^2)/2\), \(\chi=d\theta+p\,dq\), and \(F=dA\). On the positive-definite \(K\) chart with nonzero weight-one current \(J\), the dust density is \(L_0=-\mu^2 K(J,J)/(4\sqrt{\det K})\). Interpolate the affine densities at the same independent fields,

\[
L_\eta=(1-\eta)L_I+\eta L_D,\qquad 0\leq \eta\leq1,\qquad
S_\eta=\int (L_\eta+J^a\chi_a)\,d^4x .
\]

First vary \(\Gamma,\phi,A,\theta,J,q,p\) with compact support. Each derivative of \(L_\eta\) is the same weighted sum of the corresponding full derivatives of the two actions. In \(L_I\) the implicit stationary variable is evaluated on its chosen branch. In \(L_D\) the derivative includes the field dependence of the zero-field momentum inside the Maxwell term. With \(\pi^{ab}=2\,\partial L_\eta/\partial K_{ab}\), the connection equation is \(\nabla_c\pi^{ab}=\delta_c^{(a}\nabla_d\pi^{b)d}\). Its trace gives zero divergence in four dimensions. On a Lorentzian nondegenerate branch the torsion-free connection is Levi-Civita for \(g=\sqrt{-\det\pi}\,\pi^{-1}\). The remaining equations are

\[
\partial_a(\pi^{ab}\phi_b)=0,\qquad dF=0,\quad
\partial_a (L_\eta)_{F_{ab}}=0,\qquad
\partial_aJ^a=0,\quad \chi_a=-(L_\eta)_{J^a},
\]
\[
J^a\partial_a q=-(L_\eta)_\mu p,\qquad
J^a\partial_a p=(L_\eta)_\mu\omega^2q .
\]

These equations conserve oscillator action \(I=(\mu-m)/\omega\) along the current. The curvature definition gives \(G_{ab}=\kappa[T^\phi_{ab}+K_{ab}-g_{ab}\operatorname{tr}_g(K)/2]\). A regular Legendre transform \(U=(\pi/2):K-L_\eta\) supplies the mixed matter potential for stress and response.

## The common magnetic branch

At the event choose an orthonormal frame of the reconstructed metric with \(J\) at rest and \(F_{23}=B\). Let \(\rho=\mu n>0\) and \(b=\lambda B^2/\rho\). Use curvature entries \(X=2K/\rho\), written \((x_0,x_1,x_\perp,x_\perp)\) on the diagonal. Put \(z=b x_1\). The direct affine law is \(L_D=L_0(1+z)\). In the incremental law use its original stationary dust input \(Y\). Its map to \(K\) multiplies the axial entry by \(1-t\) and the other three diagonal entries by \(1+t\), where \(t=2\lambda B^2 Y_{11}/\rho^2\). Hence \(z=t(1-t)\). Choose the root \(0\leq t<1/2\) connected to zero field. The incremental density evaluated at \(K\) equals the direct density evaluated at \(Y\), since the Maxwell stress has zero trace against its own metric. Substitution gives

\[
\frac{L_\eta}{\rho}=-\frac{\sqrt{x_0/x_1}}{2x_\perp} f(z),\quad
f=(1-\eta)(1+t)^{3/2}\sqrt{1-t}+\eta(1+z).
\]

At fixed \(J,F\), an adapted frame for any positive \(K\) can first orthogonalize its restriction to \(\ker F\) starting with \(J\), then diagonalize the transverse plane. Both \(L_\eta/L_0\) and \(L_D/L_0\) are scalars. In the original frame with \(J\parallel e_0\) and \(F_{23}=B\), this gives \(L_\eta/\rho=-X_{00}f(z)/(2\sqrt{\det X})\) also for off-diagonal \(X\), with \(z=b(X_{11}-X_{01}^2/X_{00})\). This formula is used for the curvature Hessian at fixed current. The current equations above determine its material response.

Let \(D=f-2zf'\), \(M=f-zf'\), where primes denote \(z\)-derivatives. At the target momentum \(\pi=\operatorname{diag}(-1,1,1,1)\) the stationary equations give

\[
x_0=x_\perp=f^{3/4}D^{-1/4},\qquad
x_1=D^{3/4} f^{-1/4},\qquad b=z f^{1/4}D^{-3/4}.
\]

To check full local invertibility, set \(P=\sqrt{(1+t)/(1-t)}\). Then \(1\le P<\sqrt3\), \(z=2(P^2-1)/(P^2+1)^2\), \(f'=(1-\eta)P+\eta>0\), and \(f''=(1-\eta)(P^2+1)^3/[4P(3-P^2)]\ge0\). Both endpoints give \(0<D\le1\), with \(D_I=4P/(P^2+1)^2\) and \(D_D=1-z\). The mixture preserves these inequalities. Reflections of the coordinate axes separate the six curvature shears. Dividing their second derivatives by \(L_\eta/\rho<0\) gives \(D/(f x_0x_1)\) for the \(01\) shear and \(1/(x_i x_j)\) for the other five. The transverse trace-free diagonal direction has the same sign. In the remaining three-dimensional diagonal block the determinant has the sign of

\[
2f^2-2zff'-z^2(f')^2+3z^2ff''.
\]

It is positive because \(0\le zf'/f<1/2\). These ten directions give a regular Legendre chart. The incremental action itself is differentiable on a neighborhood in the full fields at each such point by the implicit function theorem for its original ten-component map, whose determinant at pure magnetic bias \(t\) is \((1-2t)(1-t)^2(1+t)^7\). The direct expression is smooth for positive \(K\). Across this branch \(b\) increases with \(z\).

## Compression at fixed oscillator action

In the material rest frame write the energy \(e=\rho h(b)\). Substitution in the transform gives \(h=(3x_0+x_1)/4\). Differentiation at fixed \(B\), or direct use of the stationary equations, yields

\[
r=e_\rho=h-bh'=\frac{M}{(fD)^{1/4}}>0,\qquad
c_\parallel^2=\frac{\rho e_{\rho\rho}}{e_\rho}
              =-\frac{d\log r/dz}{d\log b/dz}.
\]

An axial velocity keeps the magnetic two-form purely magnetic in the moving material frame. With fixed oscillator action \(p\,dq\) is locally exact. Number conservation and the curl of the current equation then give the principal equations \(\partial_0\delta\rho+\rho\partial_1\delta v=0\) and \(e_\rho\partial_0\delta v+e_{\rho\rho}\partial_1\delta\rho=0\). The oscillator phase can respond through \(u^a\partial_a\alpha=\omega r\). The transverse Maxwell excitation has only its \(23\) component on this subspace. Its divergence vanishes for dependence on time and axial position. Rotations about the flux and the parity-even constitutive laws exclude an induced longitudinal electric excitation at a purely magnetic background. Constant scalar data give a consistent sector.

Differentiation gives \(d\log r/dz=zN/(2MfD)\) and

\[
N=(f')^2(f-zf')-ff''(f-3zf'),\qquad
\frac{d\log b}{dz}=\frac1z+\frac{f'}{4f}+\frac{3(f'+2zf'')}{4D}>0 .
\]

For \(\eta>0\), express \(N/\eta\) as the quadratic \(B_0(1-\eta)^2+2B_1\eta(1-\eta)+\eta^2\), where

\[
B_0=\frac{3P^4-4P^2-3}{2(P^2-3)},\qquad
B_1=\frac{P^6+9P^4-21P^2-5}{8P(P^2-3)} .
\]

On \(1\le P\le5/4\), the two denominators are negative. Each numerator is nondecreasing in \(P^2\) and remains negative at \(P=5/4\). Both coefficients are therefore positive throughout the interval. Since \(f\ge1\) and \(D\le1\), \(b\ge z\). The increasing function \(z(P)\) reaches \(288/1681>1/8\) at \(P=5/4\). Thus \(0<b\le1/8\) is a common range with \(c_\parallel^2<0\) for every \(0<\eta\le1\). The incremental endpoint has \(r=1\) and \(c_\parallel^2=0\). An independent series evaluation of the stationary transform gives \(c_\parallel^2=-\eta b^2/2+3\eta b^3/2+O(\eta b^4)\) at zero bias and recovers both exact endpoints through degree four.

There is a finite countercheck to extending this sign over the whole connected branch. At \(\eta=1/8,\ P=7/5\) one obtains \(b\simeq0.31748\) and \(c_\parallel^2=1027860/3045792371>0\). This single axial mode provides no stability verdict for other directions or backgrounds.

## Gravity and wavelengths

Homogeneous Bianchi I data can realize each of the weak biases. Take unit initial scales and isotropic initial expansion \(H>0\) with \(3H^2=\kappa e\). Number and flux conservation give \(\rho\) inversely proportional to the volume and \(B\) inversely proportional to the transverse area. The stresses are \(p_\parallel=\rho e_\rho-e\) and \(p_\perp=p_\parallel+B e_B\). The spatial Einstein equations then form a smooth local ordinary differential system. Energy conservation propagates the Hamiltonian constraint. The spatial momentum constraints hold by homogeneity and zero rest-frame energy flux. The potential and oscillator equations supply the time-dependent material phase.

One can perturb the initial Einstein constraints explicitly. In an axial Fourier mode \(k\ne0\), fix the coordinate magnetic flux and choose arbitrary proper density and velocity amplitudes \(\delta\rho,\delta v\). Give the transverse metric components equal variations \(\delta h_{22}=\delta h_{33}=\sigma\) and set the other components to zero. Set \(\delta k^i{}_j=\operatorname{diag}(d,-d/2,-d/2)\) for the mixed **extrinsic curvature** on this slice. The Hamiltonian and longitudinal momentum constraints are solved by

\[
\sigma=\frac{\kappa e_\rho\delta\rho}{k^2+\kappa B e_B},
\qquad d=\frac{\kappa\rho e_\rho\delta v}{ik}.
\]

Here \(\delta{}^{(3)}R=2k^2\sigma\), \(\delta B=-B\sigma\), and the longitudinal momentum density is \(\rho e_\rho\delta v\). The two transverse momentum constraints and both Maxwell divergence constraints are satisfied. Indeed \(B e_B>0\) at nonzero bias by the stationary equations. The first spatial derivatives of the metric and the extrinsic curvature amplitudes go to zero as \(1/|k|\) with the matter amplitudes fixed. This realizes the physical compression in the constrained principal system. The model posits a continuum with no ultraviolet cutoff. Its frozen growth rate is \(|k|\sqrt{-c_\parallel^2}\), which can exceed the inverse background variation time for each fixed positive bias and mixture. A stipulated effective-theory cutoff would require a separate comparison with that rate. No finite-wavelength nonlinear growth law follows from this principal-symbol calculation.

The surviving endpoint still requires a separate assessment of freely moving dust, the gauge-reduced electromagnetic and gravitational modes in other directions, and nonlinear evolution before stream crossing. The criterion used here is a physical requirement of real compression characteristics for admitted inhomogeneous continuum data. Its conditional exclusion concerns this one family and normalization.

## Replaying the calculation

The scripts use Python 3.12 and SymPy 1.14.0 with mpmath 1.3.0. Each writes the corresponding JSON file's contents to standard output.

- [Taylor coefficients of the stationary mixture](weak_magnetic_interpolation.py) and [recorded output](weak-magnetic-interpolation.json)
- [Exact parameter reduction and sign certificate](exact_magnetic_slice.py) and [recorded output](exact-magnetic-slice.json)
- [Full curvature Hessian and constrained initial perturbations](magnetic_chart_and_constraints.py) and [recorded output](magnetic-chart-and-constraints.json)
