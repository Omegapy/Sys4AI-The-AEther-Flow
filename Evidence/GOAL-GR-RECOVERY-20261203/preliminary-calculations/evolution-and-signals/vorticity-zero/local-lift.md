# A local obstruction at an isolated zero of dust vorticity

Which smooth Einstein–dust preparations lie beyond the one-oscillator affine law even with freely chosen, spatially varying clocks? The answer includes a class with positive density, a nonsingular gravitational inverse, and a regular dust flow. The obstruction involves the first variation of vorticity at a point where the vorticity vanishes. One added pair of transported material labels removes this particular obstruction and represents every smooth local material velocity one-form. This is a preliminary Project Director calculation for independent assessment.

## What a single oscillator requires

Write \(u^\flat=-d\tau+B\) in proper-time flow coordinates of geodesic, unit, single-stream dust. The pullback \(B\) is a one-form on a small initial spatial patch. The source requires \(B=-(d\theta+p\,dq)/\mu\) on that patch, where \(\mu=m+(p^2+\omega^2q^2)/2,\ m,\omega>0\). Regard the right side first as a one-form \(\alpha\) on the three-dimensional space of possible \((\theta,q,p)\). Its exterior derivative obeys
\[
 \mu^2 d\alpha=(p\,dp+\omega^2q\,dq)\wedge d\theta +(p^2-\mu)\,dp\wedge dq .
\]
It has rank two everywhere. Vanishing of its first two coefficients requires \(p=q=0\), where the last coefficient is \(-m\). This reasoning includes a clock whose amplitude vanishes.

A closed two-form of constant rank two on a three-dimensional patch has coordinates in which it is \(da\wedge db\). To see this, straighten its nonzero kernel vector field, use coordinates transverse to its flow, and write the form as \(f(x,y)\,dx\wedge dy\). Closure makes the coefficient independent of the kernel coordinate. Integrating \(f\) with respect to \(x\) produces the first potential and one can choose \(y\) as the second. Pulling these potentials back along the material fields shows that any original source preparation requires \(dB=da_0\wedge db_0\) with two smooth single-valued functions on a neighborhood of the event.

This condition is locally sufficient on a regular gravitational branch when clock preparations are free. If \(dB=da_0\wedge db_0\), set \(v=v_*+\delta a_0,\ W=b_0/\delta\) and shrink the patch until \(0<v<1/m\). Then \(B-v\,dW=dU_0\) locally. With \(I=(1/v-m)/\omega,\ \alpha_1=\omega(\tau-U_0)\), take \(q=\sqrt{2I/\omega}\sin\alpha_1,\ p=\sqrt{2I\omega}\cos\alpha_1,\ \theta=(m/\omega)\alpha_1-W-I\sin\alpha_1\cos\alpha_1\). Transport \(U_0,v,W\) with the flow. The resulting material fields satisfy the oscillator and contact equations. This criterion concerns freely chosen preparations. An independently prescribed \(q,p,\theta\) must satisfy their own contact equation. [Prepared clock calculation](../prepared-data-lift/prepared.typ) · [Constant-rank construction](../vortical/lift.md)

## A rotating target that violates the criterion

Choose any positive volume form on the spatial patch and define \(X\) by \(\iota_X{\rm vol}=dB\). Where \(dB=da_0\wedge db_0\), both \(X(a_0)\) and \(X(b_0)\) vanish. At a zero of \(X\), differentiating either identity puts the image of \(DX\) in the kernel of the corresponding differential. If either differential is nonzero, \(DX\) has rank at most two. If both differentials vanish, differentiating their wedge gives \(DX=0\). Consequently an invertible \(DX\) at a zero excludes every smooth one-oscillator lift in that neighborhood. Nonsingularity at a zero is invariant under a change in the spatial volume form or coordinates. A transverse change of initial slice along the geodesic dust changes \(B\) by an exact time shift, leaving the transported two-form unchanged.

This case occurs on actual constrained data. Set \(\kappa=1\), take a unit flat spatial three-torus, constant scalar, zero Maxwell field, and a second fundamental form with diagonal entries \(-1\). Its only off-diagonal components and their symmetric partners are
\[
 k_{xz}=\epsilon\sin y(1-\cos z),\qquad k_{yz}=-\epsilon\sin x(1-\cos z),\qquad \epsilon=1/8 .
\]
The Hamiltonian and momentum constraints give normal dust energy and momentum
\[
 D=3-k_{xz}^2-k_{yz}^2,\qquad
 P=(\epsilon\sin y\sin z,-\epsilon\sin x\sin z,0).
\]
With spatial velocity \(P/D\) and proper density \(D-|P|^2/D\), the dust realizes these four constraints exactly. Here \(D\ge23/8\) and \(|P/D|^2\le2/529\). The two Maxwell constraints hold. These smooth compact, strictly timelike data admit a local Einstein–dust development before caustics. The zero-field affine seed is algebraically regular for positive density. [Choquet-Bruhat and Friedrich, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/gr-qc/0605096)

On the initial slice \(B=P/\sqrt{D^2-|P|^2}\). At the origin \(P\) and its first derivative vanish, \(D=3\), and direct differentiation yields
\[
 X(0)=0,\qquad DX(0)=\tfrac1{24}\operatorname{diag}(1,1,-2),\qquad
 \det DX(0)=-1/6912.
\]
An arbitrarily small neighborhood containing this marked event cannot carry a smooth original lift. Patches avoiding zeros where \(dB\) has constant rank retain their local lifts. The negative result persists under small \(C^1\) perturbations of \(X\). Its zero has nonzero local degree, and on a small compact ball the derivative stays close to its invertible value. Small perturbations preserve a zero inside that ball and keep its derivative invertible. This yields a relatively open set in a sufficiently strong topology of constrained data, for example smooth data with \(C^4\) control on the spatial metric and \(C^3\) on its second fundamental form in the dust-only case. The conclusion uses a local zero and does not require nonzero total helicity or a compact topology. [Exact constraint and jet replay](verify.py)

## A limited revision with an explicit lift

Add two material labels \(\ell,\sigma\) with the term \(J^a\ell\,\partial_a\sigma\) in the action. Their field equations and number conservation give \(u(\sigma)=u(\ell)=0\). The current contact gains \(\ell\,d\sigma\). The new term transports material circulation without changing the oscillator energy, adding a metric stress at fixed density current, or altering the geodesic equation on the regular branch. Advected labels are familiar from independent variational formulations of fluids. The changed premise here is adding one pair to the specific affine oscillator source. [Brown, *Action functionals for relativistic perfect fluids*](https://arxiv.org/pdf/gr-qc/9304026)

For an arbitrary smooth \(B=B_xdx+B_ydy+B_zdz\) in a local coordinate box, use \(W=x,\ \sigma=y\) and choose \(U_0=\int_{z_*}^zB_z(x,y,\zeta)d\zeta+C(x,y)\). Set \(v=B_x-\partial_x U_0,\ L=B_y-\partial_yU_0\). Choose the \(x\)-derivative of \(C\) at the marked point and shrink the box so \(0<v<1/m\). This proves \(B=dU_0+v\,dW+L\,d\sigma\), including at the isolated zero. Transport these functions along the dust and choose the same oscillator as above together with \(\ell=-L/v\). Since \(p\,dq=I\,d\alpha_1+d(I\sin\alpha_1\cos\alpha_1)\), one obtains exactly
\[
 d\theta+p\,dq+\ell\,d\sigma
 =\mu(d\tau-dU_0)-dW-(L/v)d\sigma=-\mu u^\flat .
\]
At fixed positive \(\mu=1/v\) along each trajectory, \(J^a=\sqrt{-g}(\rho/\mu)u^a\) has zero divergence. The two new equations preserve geodesic motion because \(\iota_u d(\ell\,d\sigma)=0\). The added pair suffices for all smooth local velocity one-forms with a freely prepared running clock. The explicit zero proves that omitting it from this class of extensions loses target data. It supplies an observable comparison in terms of the spatial variation of material rotation. Global single-valuedness, fixed clock readings, and failure of the gravitational inverse remain separate limitations. [Independent global helicity example](../dust-helicity/helicity.md)
