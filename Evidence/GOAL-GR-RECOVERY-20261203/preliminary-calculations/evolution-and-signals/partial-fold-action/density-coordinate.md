# A covariant one-scalar revision using proper particle density

At the proposed finite-density fold, the two stationary reconstructions of the same local affine inputs have different proper particle densities. That distinction permits an intrinsic choice for the one extra source variable. The number of carriers per proper volume can label the lost curvature response, with no preferred tensor component. This is a preliminary local revision for independent assessment.

For positive seed \(Y\), timelike nonzero current density \(J\) and positive effective mass \(\mu\), set \(D=\sqrt{\det Y}\), \(W=Y(J,J)\) and \(s=\mu^2W/(4D)\). The original seed gives \(\sqrt{-g_0(J,J)}=2s/\mu\) and \(\sqrt{-\det g_0}=s^2/D\). Its proper number density therefore has the affine expression
\[
 n(Y,J,\mu)=\frac{8\det Y}{\mu^3 Y(J,J)} .
\]
The determinant and denominator both have density weight two; \(n\) is a scalar. This formula requires no independently supplied metric. [Original seed and matter laws](../../../../../Research/Problems/affine-vacuum-coverage-and-scale/note.typ)

## The changed variational prescription

Introduce an independent positive scalar \(\nu\) with the prospective physical meaning of carrier number per proper volume. At fixed \(K,J,\mu,F,\nu\), stationarize the same smooth auxiliary density \(\mathcal F(Y,K,J,\mu,F)\) over the nine-dimensional hypersurface \(n(Y,J,\mu)=\nu\). Write the constrained critical value as \(\mathcal L_\nu\) on the chosen local branch. Equivalently solve
\[
 d_Y\mathcal F-\ell\,d_Y n=0,\qquad n(Y,J,\mu)-\nu=0
\]
for \(Y,\ell\). At an original stationary point \(\ell=0\) and the derivative in \((Y,\ell)\) is the bordered matrix \(\left(\begin{smallmatrix}M&-dn\\ dn^\top&0\end{smallmatrix}\right)\), where \(M=d_Y^2\mathcal F\). At a simple fold with \(\ker M=\mathbb R H\), this matrix is invertible exactly when \(dn[H]\ne0\). Indeed, its kernel equations give \(Mv=\sigma dn,\ dn[v]=0\). Pairing with \(H\) forces \(\sigma=0\), then \(v\) is proportional to \(H\) and the last equation gives \(v=0\). If \(dn[H]=0\), the pair \((H,0)\) already lies in its kernel.

The implicit function theorem gives a smooth constrained critical value near an invertible border. Differentiating the constraint gives \(\partial_\nu\mathcal L_\nu=\ell\). Vary \(\nu\) freely in the action with the original \(J^a\chi_a\) term. Its equation sets \(\ell=0\); the full seed equations and each original field variation of the smooth auxiliary action follow. Parameter derivatives induced by holding \(\nu\) fixed also have coefficient \(\ell\) and vanish on shell. Thus the revised action retains the directed material current and oscillator, adds one algebraic material scalar, and follows smooth solutions of the auxiliary equations locally across this projection failure.

## A positive and a negative control

In the explicit null-field normalization \(J^0=1,\mu=2,\rho=2\), \(n=\det Y/Y_{00}\). At \(Y=I\), \(dn[H]=\operatorname{tr}H-H_{00}=1\). The bordered determinant is exactly \(-3/8-\sqrt2/4\). In the measured coordinate \(\nu\), the mixed derivative for changing \(K_{33}\) is \(\sqrt2/2\) and the third derivative at the fold is \(42+30\sqrt2\), inherited from the earlier normalization \(dn[H]=1\). The two branches at fixed original inputs separate in measured number density to first order in their square-root splitting. [Fixed-input branch readings](observable-branches.md) · [Cubic calculation](revision.md)

For the same nonzero simple two-form \(F\), a competing choice \(\nu'=F_{ab}({}^\star F)^{ab}\) vanishes for every nearby Lorentzian seed metric because \(F\wedge F=0\). Its bordered matrix is singular. This supplies a concrete rejection test for the idea that an arbitrary additional scalar resolves the fold. The density choice itself fails wherever it ceases to be defined or is tangent to the degenerate direction. In particular its original formula has no value at \(J=0\). Vacuum therefore keeps its separate revision and its own physical scale questions. A single scalar valid at every branch singularity or experimental access to the two sheets would require additional evidence. [Bordered-matrix replay](check_density_coordinate.py)
