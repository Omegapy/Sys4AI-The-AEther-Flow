# Checking the strain bound suggested in the requirements

The primary candidate uses a conservative interval that makes the nonlinear symmetrizer positive as well as separating the three acoustic eigenvalues into their two resting groups. The requirements also propose a larger interval for the linear acoustic estimates. These statements can be checked separately.

Put \(d=\lambda^2-1\), \(\alpha=K-2\mu/3\), \(\beta=K+\mu/3\), and \(\gamma=\beta+\mu\). For a unit material normal, the prestress scalar is \(d(\alpha+2\mu n_1^2)/2\). Its magnitude is bounded by \(\gamma |d|/2\) because \(\alpha=\gamma-2\mu\) and \(|\alpha|\leq\gamma\). The positive rank-one term in the derived acoustic matrix and the coefficient \(\mu F_0F_0^T\) then give
\[
 Q(n)\succeq [\mu-(\mu+\gamma/2)|d|]I .
\]
Thus \(|d|\leq\mu/(\gamma+2\mu)\) gives a uniform lower bound \(\mu/2\).

Subtract the azimuthal eigenvalue from the in-plane block. The resulting matrix is \(R=\mu d\,e_1e_1^T+\beta vv^T\), with \(v=F_0n\) in the meridional plane. When \(d\geq0\), the upper eigenvalue is at least \(\beta |v|^2\geq\beta\), and the lower is at most \(\mu d\) by testing a unit vector orthogonal to \(v\). The compression-connected stiffness therefore exceeds both shear stiffnesses by at least \(\beta-\mu d\). When \(d<0\), the smaller in-plane shift is nonpositive and the upper is at least \(\beta |v|^2-\mu |d|\geq\beta-\gamma |d|\). On both sides, \(|d|\leq\beta/(2\gamma)\) leaves a compression gap of at least \(\beta/2\). The two conditions recover the proposed acoustic window. The near-rest nonlinear argument and pulse examples in the primary manuscript use its separately stated, sufficient interval.

A one-percent compression can already fall outside the stable regime for a large bulk-to-shear ratio. At \(K=100\mu\), \(\lambda=99/100\), either axial shear stiffness is \(\mu+\gamma d/2=-31\mu/3750\). This is an instability diagnostic. The [direct energy and stress comparison](cross-calculation.json) reproduces it by independently differentiating the two first-return programs.

For nonzero prestrain, the proper simultaneous reference and placement rotations preserving the background send the axial line to itself. A rotation fixing an oriented axial normal is any rotation about that axis. A rotation fixing an oblique normal is the identity. At an equatorial normal there is also a half-turn about that normal. It reverses both transverse basis vectors and places no equality constraint on their two stiffnesses. At rest every normal has the full planar rotation symmetry in its transverse plane. This accounts for the symmetry claims in the directional table.
