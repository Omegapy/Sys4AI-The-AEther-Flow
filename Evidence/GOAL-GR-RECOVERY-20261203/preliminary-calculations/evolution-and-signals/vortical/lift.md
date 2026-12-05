# A local lift for vortical dust

Which neutral dust histories can the incremental affine law represent when its material oscillator is free to carry different energies on different particles? The answer changes if its amplitude is fixed over the whole region. This preliminary argument by the Project Director gives a local construction and a constrained example for independent assessment. Velocity potentials for dust have a long history. The question here is whether the particular physical oscillator and mass law already present in the affine model supply the needed potentials. [Brown, Section 6.3](https://arxiv.org/pdf/gr-qc/9304026) · [Affine action and its variations](../../../../../Research/Problems/magnetized-affine-clock-comparison/note.typ)

## Constructing the material variables

Take a smooth positive-density target solution on the regular zero-field-connected incremental chart. Its neutral dust has a future-directed unit geodesic field \(u\). Work locally before trajectories cross. In coordinates \((\tau,y)\) transported with the flow, \(u=\partial_\tau\) and \(\tau\) measures proper time. The geodesic equation gives \(\iota_u du^\flat=0\), and \(u^\flat(u)=-1\) gives \({\cal L}_u u^\flat=0\). Consequently

\[
u^\flat=-d\tau+B(y).
\]

The spatial one-form \(B\) here describes the dust velocity. Suppose \(dB\) has rank two on the selected patch. Follow its one-dimensional kernel to obtain local coordinates \((X,Y,Z)\) in which the kernel is spanned by \(\partial_Z\). Then \(dB=s(X,Y)dX\wedge dY\). Closure removes dependence on \(Z\). Choose \(a\) with \(\partial_X a=s\). Set \(v=v_0+\varepsilon a\) and \(W=Y/\varepsilon\), so \(dv\wedge dW=dB\). With \(0<v_0<1/m\), shrink the patch or reduce the positive \(\varepsilon\) until \(0<v<1/m\). The form \(B-v\,dW\) is closed, hence locally \(B=dU+v\,dW\). All three labels \(U,v,W\) are advected. On a patch where \(dB\) vanishes identically the simpler construction takes \(v\) constant and \(B=dU\).

Put \(\mu=1/v,\ I=(\mu-m)/\omega>0\), and \(\alpha=\omega(\tau-U)\). Define

\[
q=\sqrt{2I/\omega}\sin\alpha,\quad
p=\sqrt{2I\omega}\cos\alpha,\quad
\theta=(m/\omega)\alpha-W-I\sin\alpha\cos\alpha .
\]

The identity \(p\,dq=I\,d\alpha+d(I\sin\alpha\cos\alpha)\) holds even when \(I\) varies between particles. It gives

\[
d\theta+p\,dq=(\mu/\omega)d\alpha-dW
               =\mu(d\tau-dU)-dW=-\mu u^\flat .
\]

The two oscillator equations follow from \(u(I)=0\) and \(u(\alpha)=\omega\). With \(J^a=\sqrt{-g}\,(\rho/\mu)u^a\), the target dust continuity equation yields \(\partial_aJ^a=0\). On the admitted branch the gravitational input and connection are \(Y=\rho(g/2+u^\flat\otimes u^\flat)\), \(K=Y+\lambda T^M\), and \(\Gamma=\operatorname{LC}(g)\). These identities lift the projected metric and matter data when the material labels are free. If the oscillator action is fixed throughout the patch, \(\chi=d\theta+p\,dq\) is closed and \(\mu\) is constant. The current equation would force \(du^\flat=0\). Vortical dust can therefore discriminate between the fixed-action and freely prepared source sectors.

## A constrained example with nonzero vorticity

Choose a flat spatial three-torus, \(\kappa=1\), \(F=0\), and constant scalar. Set \(k_{ij}=-\delta_{ij}\) and add the symmetric extrinsic-curvature components \(k_{xy}=k_{yx}=\cos x/8\). The Einstein constraints require normal energy and spatial momentum

\[
E=3-\cos^2x/64,\qquad S_y=-\sin x/8,\qquad S_x=S_z=0.
\]

Set the physical three-velocity to \(\beta_y=S_y/E\) and proper density to \(\rho=E(1-\beta_y^2)\). These dust fields give exactly \(E,S_i\). They are smooth, \(E\ge191/64\), and \(|\beta_y|\le8/191\). Smooth data of this type meet the regularity and timelike conditions of the local Einstein–dust result, and the constraints give its full Einstein development in the stated gauge. [Choquet-Bruhat and Friedrich, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/gr-qc/0605096)

The initial pullback of \(u^\flat\) is \(B=B_y(x)\,dy\), where \(B_y=\beta_y/\sqrt{1-\beta_y^2}\). At \(x=0\), \(B'_y=-8/191\). Thus the local flow has vorticity. In units with \(m=1\), an explicit local representative has \(W=y,\ U=-y/2,\ v=1/2+B_y\). The bound \(|B_y|<1/16\) ensures \(0<v<1\). The zero-field dust curvature input is positive definite and has a regular inverse for timelike \(u\) and \(\rho>0\). The fixed-action construction fails at the marked event. The varying-action construction supplies the required source clocks there and on its regular neighborhood.

The scalar labels are local. The construction leaves global single-valuedness, patches across changes of vorticity rank, vacuum, and independently prescribed phase or amplitude data open. Different choices of oscillator amplitude or phase can describe distinct material preparations with the same projected dust stress. The program checks the contact identity, oscillator evolution, Einstein constraints, uniform bounds and the nonzero vorticity. [Calculation](verify.py) · [Exact output](result.json)
