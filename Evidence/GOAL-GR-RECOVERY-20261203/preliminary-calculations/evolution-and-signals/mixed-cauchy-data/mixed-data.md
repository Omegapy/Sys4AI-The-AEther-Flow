# A mixed open set of initial data for the incremental law

The Einstein constraints can be solved pointwise for the energy and velocity of neutral dust when one is free to prepare the material. This gives an open set within the constraint surface that contains rotation, a changing scalar and electromagnetic energy flux at the same event. It supplies initial data for the prospective local evolution argument. The proof of that evolution is a separate obligation.

Use zero cosmological constant, signature \((-+++)\), \(\kappa=\lambda=1\), \(K_{ij}=-\mathcal L_n h_{ij}/2\), and \(j_i=-T(n,\partial_i)\). Given \(h,K,\phi,\Pi=n\phi,E,B\), let
\[
 D=\tfrac12(R_h+(\operatorname{tr}K)^2-|K|^2)-e_\phi-e_F,\qquad
 P_i=\nabla^j K_{ji}-\nabla_i\operatorname{tr}K-j^\phi_i-j^F_i .
\]
Here \(e_\phi=(\Pi^2+|d\phi|^2)/2,\ j^\phi=-\Pi\,d\phi,\ e_F=(|E|^2+|B|^2)/2,\ j^F=E\times B\). Suppose the neutral Maxwell Gauss laws hold and \(D>|P|_h\). Set \(v=P^\sharp/D\), \(W=(1-|v|^2)^{-1/2}\), \(u=W(n+v)\) and \(\rho=D-|P|^2/D\). These formulas are the unique future timelike dust completion because \(\rho W^2=D\) and \(\rho W^2 v_i=P_i\). Substitution satisfies all four Einstein constraints. Where \(D>|P|\), projection back to the freely chosen data is a smooth inverse with the corresponding loss of derivatives of \(h\) and \(K\). Divergence-free Maxwell data can be varied as closed spatial flux two-forms using the volume form of the new \(h\). A closed magnetic flux is locally exact.

## A configuration with four simultaneous effects

Take a flat periodic slice with coordinates \(x,y,z\). Set \(K=-I\) except for \(K_{xy}=K_{yx}=\cos(x)/8\). Write \(\epsilon=1/8\), choose \(E=\epsilon(\partial_x+\partial_y)\), \(B=\epsilon\cos(x)\,\partial_y\), \(\phi=\epsilon\sin y\) and \(\Pi=\epsilon\). Both electromagnetic divergences vanish, and the magnetic field comes from the periodic potential \(A=-\epsilon\sin(x)\,dz\). The geometric energy is \(3-\epsilon^2\cos^2x\). The geometric momentum is \(-\epsilon\sin(x)\,dy\). Subtraction gives
\[
 D=3-\epsilon^2\cos^2x-\tfrac12\epsilon^2(3+\cos^2y+\cos^2x),\quad
 P=(-\epsilon\sin x+\epsilon^2\cos y)\,dy-\epsilon^2\cos x\,dz .
\]
On the entire slice \(D\ge377/128,\ |P|\le20/128\), so \(|v|\le 20/377=:q\) and \(\rho\ge(377/128)(1-q^2)>0\). With \(\mathcal E_u=T^F(u,u)\), the normal-frame Maxwell stress gives \(\mathcal E_u\le e_F(1+q)/(1-q)\): its energy flux has magnitude at most \(e_F\), and its spatial stress evaluated twice on \(v\) is \(e_F|v|^2-(E\cdot v)^2-(B\cdot v)^2\). Hence
\[
 \frac{|E_u|^2+|B_u|^2}{\rho}=\frac{2\mathcal E_u}{\rho}
 \le \frac{2262}{127449}<\frac1{27}.
\]
This uses the dust frame required by the proposed mixed-field inverse bound. At \(x=y=0\), \(E\cdot B\) and the \(z\) component of \(E\times B\) both equal \(1/64\), while the scalar has nonzero normal and tangential derivatives. The spatial pullback of \(u^\flat\) is \(U_i=P_i/\sqrt{D^2-|P|^2}\). At that event \(U_x=0\) identically and
\[
 (D^2-|P|^2)^{3/2}(dU)_{xy}=-\epsilon(D^2-P_z^2)<0.
\]
Thus the same state carries both field effects, scalar flux and dust vorticity. The spatial two-form \(dU\) has rank two on a sufficiently small patch. The existing free-oscillator local construction there gives a positive-action material preparation. Independently prescribed oscillators must satisfy their own initial contact condition.

On a smaller compact patch these inequalities and the nonzero marked component persist under small perturbations of the free data that preserve the two Maxwell Gauss constraints. For these pointwise assertions one may use \(C^3\) control of \(h\), \(C^2\) of \(K,\phi\), and \(C^1\) of the remaining data, or a stronger smooth topology for a Cauchy theorem. The example therefore occupies an open part of the freely prepared constrained target class. Its periodic geometry supplies a convenient seed for the **local** oscillator construction. The claimed observables and existence interval still depend on proving the projected evolution, gauge propagation and the chosen source branch.

[Exact arithmetic check](verify.py) · [Recorded values](result.json) · [Free material lift](../vortical/lift.md) · [Initial clock compatibility](../prepared-data-lift/prepared.typ) · [Proposed mixed-field inverse bound](../crossed-field-chart/chart.typ) · [Prospective local evolution argument](../smooth-scalar-evolution/evolution.typ)
