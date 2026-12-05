# Propagation of the normal Einstein and Maxwell constraints

Suppose the positive-density incremental branch is regular and its matter satisfies the covariant scalar, Maxwell and oscillator-dust equations. The metric-compatible connection is Levi-Civita. The scalar wave equation and the Maxwell equations imply conservation of their separate neutral stresses. For the dust, number conservation and \(u(\mu)=0\) give \(\nabla_a(\rho u^a)=0\). The clock and current equations imply \(u^a\nabla_a u_b=0\). Together these identities conserve \(T_{ab}\). [Source derivation of material motion](../material-motion/motion.md)

Choose local unit lapse and zero shift for the constraint calculation. Write \(g=-dt^2+h\), \(k_{ij}=-\partial_t h_{ij}/2\), \(k=h^{ij}k_{ij}\), and \(E_{ab}=G_{ab}-\kappa T_{ab}\). With this convention the Hamiltonian and momentum residuals are
\[
 H=2E_{00}={}^{(3)}R+k^2-k_{ij}k^{ij}-2\kappa T_{00},\qquad
 M_i=-E_{0i}=D_j k^j{}_i-D_i k-\kappa S_i,\qquad S_i=-T_{0i}.
\]
Assume the spatial trace-reversed evolution equations \(E_{ij}-h_{ij}E^a{}_a/2=0\). In three spatial dimensions taking the trace gives \(E_{ij}=h_{ij}H/2\). The contracted Bianchi identity gives \(\nabla_a E^{ab}=0\). Its time and spatial components reduce to
\[
 \partial_t H=2kH-2D_iM^i,\qquad
 \partial_t M_i=k M_i-\tfrac12 D_iH .
\]
In spatial normal coordinates at each event, the six free components of \(k_{ij}\) give \(\Gamma^0{}_{ij}=-k_{ij}\), \(\Gamma^i{}_{0j}=-k^i{}_j\) and \(\partial_t M^i=h^{ij}\partial_t M_j+2k^{ij}M_j\). Substituting these expressions verifies all four divergence identities. Spatial covariance extends the formulas to other slice coordinates.

On a compact slice without boundary let \(\mathcal E=\int(H^2+4M_iM^i)\,dV_h\). Using \(\partial_t dV_h=-k\,dV_h\), differentiation gives
\[
 \frac{d\mathcal E}{dt}=\int\bigl(3kH^2+4kM_iM^i+8k^{ij}M_iM_j-4D_i(HM^i)\bigr)\,dV_h .
\]
The divergence integrates to zero. With bounded second fundamental form, \(|\mathcal E'|\le(3\|k\|_\infty+2\|k^i{}_j\|_{\mathrm{op},\infty})\mathcal E\). Initial vanishing therefore propagates by Grönwall's inequality. The compact periodic examples in the evolution controls have this boundary condition. A finite patch requires the appropriate domain of dependence or control of boundary flux.

For Maxwell write the two spacetime two-forms \(F=B+dt\wedge e\) and \(\lambda *F=D+dt\wedge a\), where \(B,D\) are spatial two-forms and \(e,a\) are spatial one-forms. Their evolution equations are \(\partial_tB=d_\Sigma e\) and \(\partial_tD=d_\Sigma a\). Both spatial three-form constraints propagate because \(d_\Sigma^2=0\). These identities allow an inhomogeneous metric as its Hodge star is already included in \(D,a\).

This argument supplies a subsidiary energy estimate for a sufficiently regular smooth development. Local existence of the metric and matter on the invariant constant-scalar sector uses the wave-gauge and Lorenz-gauge Einstein–Maxwell–dust system at zero charge-to-mass ratio. Theorem 3.1 and Corollary 3.2 of Choquet-Bruhat and Friedrich give the separate existence and constraint result at the stated Sobolev threshold. The Gaussian calculation here makes no claim of a same-regularity, well-posed synchronous evolution system or of extension through caustics. It remains a preliminary contribution for independent review. [Primary existence theorem](https://arxiv.org/pdf/gr-qc/0605096) · [Initial data](../controls.md) · [Symbolic verification](verify.py) · [Results](result.json)
