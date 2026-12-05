# The density revision at two magnetic boundaries

Is proper particle count a suitable extra scalar whenever the original curvature inverse fails? Two pure magnetic preparations give different answers. They also demonstrate why the rank of the prescribed curvature and the rank of the constitutive derivative need to be recorded separately. This is a preliminary test of the [one-scalar revision](density-coordinate.md).

Use the same positive seed \(Y=I\), \(\rho=2,\ \mu=2,\ J^0=1,\ \lambda=1\), and put the magnetic field along spatial axis 3 with zero electric field in the rest frame. Write \(b=\lambda B^2/\rho\). At fixed current, effective mass and covariant field, differentiation in all ten symmetric components yields
\[
 K_*=\operatorname{diag}(1+b,1+b,1+b,1-b),\qquad
 \det D_Y\mathcal K=(1-b)^2(1+b)^7(1-2b).
\]
The original density readout has derivative \(dn[U]=U_{11}+U_{22}+U_{33}\). Use the stationary Hessian \(M=-(DP_0)^\top D_Y\mathcal K\) in dual independent-entry coordinates.

| Magnetic bias | Full constitutive derivative | Response that is lost | Result after retaining count |
| --- | --- | --- | --- |
| \(1/2\) | Rank 9 | A normalized kernel element has diagonal entries \((-1/3,-1/3,-1/3,1)\). | \(dn[H]=1/3\). The bordered matrix has determinant \(-729/8192\) and rank 11. |
| \(1\) | Rank 8 | The independent \(13\) and \(23\) shear entries span the kernel. | Both count derivatives vanish. The bordered matrix has rank 9 of 11. |

At \(b=1/2\), \(K_*\) itself remains positive definite. At \(b=1\) it has rank three and thus reaches the boundary of the original positive-\(K\) domain. The strong-field result delimits any proposed extension to that boundary. It supplies no interior failure claim for every positive-\(K\) state. The underlying seed stays positive definite and its Lorentzian metric is regular at both preparations.

Rotating the transverse plane by \(\pi\) fixes the material current, the pure magnetic two-form and the background seed. It sends both kernel shears to their negatives. The differential of any smooth rotationally invariant scalar readout of these local data consequently vanishes on the entire shear kernel. No collection of such scalar readings can restore linear sensitivity in those two directions at that event. A local complement retaining the two shear components instead has an invertible \(12\)-dimensional bordered matrix with determinant \(16\). Their intrinsic description is a transverse directional response; component names presume a frame. This distinction restricts the class of repairs under test to representations of the same smooth stationary action with otherwise fixed fields.

## A physical preparation for the boundary

A smooth Einstein–matter solution attains each prescribed bias. In a locally rotationally symmetric Bianchi I metric \(ds^2=-dt^2+A^2(dx^2+dy^2)+C^2dz^2\), take comoving neutral dust, a constant scalar and \(F=B_0\,dx\wedge dy\). Maxwell’s equations and dust conservation give \(B=B_0/A^2\) and \(\rho=M/(A^2 C)\), with \(M>0\). Put \(e=\lambda B^2/2,\ H_A=\dot A/A,\ H_C=\dot C/C\). The pressures are \((e,e,-e)\). The spatial Einstein equations become
\[
 \dot H_A=(\kappa e-3H_A^2)/2,\qquad
 \dot H_C=-\kappa e-\dot H_A-H_A^2-H_AH_C-H_C^2 .
\]
For \({\cal H}=H_A^2+2H_AH_C-\kappa(\rho+e)\), these equations give \(\dot{\cal H}=-(2H_A+H_C){\cal H}\). The momentum constraint holds since both fluxes vanish. At \(A=C=1,\rho=2,\ H_A=H_C=\sqrt{\kappa(2+b)/3}\), the constraint holds and \(\dot b=(H_C-2H_A)b\ne0\). Each marked value is crossed locally in finite proper time with smooth positive density. An irrotational running oscillator is obtained from constant positive oscillator action and phase \(\omega t\) with the current potential fixed by its contact equation. These are separate local preparations. Both compare a regular target spacetime with a singular source representation. [Symbolic matrices and field-equation check](check_magnetic_boundaries.py)
