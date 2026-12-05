# A nonlinear law that agrees with every pure-magnetic linear optical test

The accepted magnetic-study recommendation selects one square-invariant optical comparison. A separate fourth-power control addresses a stronger identification question for later correspondence or revision assessment. Suppose one insists that both optical polarizations also agree with Maxwell on all purely magnetic backgrounds in the regular sector. Does that extra requirement determine the full constitutive law?

Consider the mixed matter density obtained by adding \(\gamma VY^4\) to the incremental theory, where \(Y=(F_{ab}\star F^{ab})/4\), \(V=\sqrt{-g}\), and \(\gamma>0\). With \([F]=L^{-2}\), \(\gamma\) has units \(L^{12}\). In an oriented orthonormal frame choose the convention \(Y=E\cdot B\); the fourth power is independent of orientation. On any background with \(Y=0\), the correction and its first two variations with respect to all fields, including the metric, vanish. Consequently the background equations, constraints and linearized matter, gravitational and optical equations agree there. A change to a regular affine chart preserves this statement. The rank certificate below gives a nonempty such chart around zero field.

At parallel nonzero \(E,B\), the displacement differs by \(4\gamma Y^3 B\), and the material-frame electromagnetic energy differs by \(3\gamma Y^4\). The Maxwell subsystem has a positive local energy symmetrizer where \(\lambda>12\gamma Y^2|E|^2\). Indeed \(L_{EE}=\lambda\mathbf1+12\gamma Y^2BB^\mathsf{T}\) is positive. The Schur complement of the electric block of the Hessian of the Hamiltonian in \((D,B)\) is \(-L_{BB}=\lambda\mathbf1-12\gamma Y^2 EE^\mathsf{T}\). The first-order Maxwell curl equations with this convex Hamiltonian therefore have real characteristic speeds there. This argument treats the electromagnetic subsystem.

For an explicit affine inverse, fix units \(\kappa=\lambda=\gamma=\mu=J^0=1\) and choose the rest frame \(\pi=\mathrm{diag}(-1,1,1,1)\) with \(E=B=s\) along the first axis. Keep the coordinate two-form and the current fixed while varying each of the ten independent symmetric entries of \(\pi\). The potential whose derivative gives the curvature input is
\[
 U=\mu\sqrt{-g(J,J)}+\frac{\lambda}{4V}\pi^{ac}\pi^{bd}F_{ab}F_{cd}
       -\frac{\gamma s^8}{V^3},\qquad g=V\pi^{-1}.
\]
The last term follows because the alternating coordinate contraction in \(VY\) is independent of \(\pi\). The factor of two relating the curvature momentum convention \(P=\pi/2\) to \(\pi\) does not affect invertibility. In the ten-entry basis the Hessian has the form \(A_0+s^2A_2+s^8A_8\). Direct second variation gives
\[
 \det A_0=-1/32768,\quad
 \|A_0^{-1}A_2\|_\infty=6,\quad
 \|A_0^{-1}A_8\|_\infty=126 .
\]
For \(0\le s\le 1/8\), the relative perturbation norm is at most \(786495/8388608<1\). This yields a locally invertible chart at every point on the segment connected to the zero-field branch. The program polarizes the second directional coefficients of \(V\), its inverse powers and \(g_{00}\) to obtain all ten entries in each direction. It checks the sample determinant independently. [Exact curvature calculation](verify.py)

At \(s=1/8\) the displacement shift is \(1/524288\) and the energy shift is \(3/16777216\). Both Maxwell divergences and the Einstein momentum constraints admit homogeneous parallel data with comoving neutral dust of density 1 and constant scalar. Choose unit spatial scale factors and isotropic initial expansion \(H\) separately in each theory through \(3H^2=\rho+e_{\rm EM}\). The marked fields and proper dust density agree; the gravitational constraint changes \(H^2\) by \(1/16777216\). The local convexity margin is \(65533/65536\). Magnetic flux and electric displacement supply regular homogeneous evolution while the chart remains invertible. Higher signal amplitude, finite electric bias or a specified additional principle would discriminate these laws. A finite list of successful linear tests at \(Y=0\) cannot resolve this alternative. This prospective calculation has its own scope and awaits independent scientific assessment.
