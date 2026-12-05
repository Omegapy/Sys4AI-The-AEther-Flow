# Preliminary GR recovery calculations

The magnetic calculation tests the family proposed in the research brief. An arbitrarily small direct-law fraction gives a negative squared axial compression speed throughout the common interval \(0<\lambda B^2/\rho\le 1/8\). On the same branch, one intermediate mixture has a positive squared speed at a larger bias. The [derivation](magnetic-interpolation/derivation.md) includes the full curvature chart, the constrained perturbation, and the exact sign calculation.

![Squared compression speeds at weak magnetic bias and the change of sign for a one-eighth direct-law mixture at larger bias.](magnetic-interpolation/figure/axial-compression.png)

The symbolic checks and the Lean proof have different scopes. Lean verifies the sign of the displayed algebraic expression across its parameter interval. The connection to the physical mode uses the source and constraint equations. The original five symbolic checks and the two formal statements replayed in fresh directories. Each additional control below also has a detached replay. [Symbolic replay index](control-index.json) · [Formal source and replay](magnetic-interpolation/formal/control-index.json) · [Figure source](magnetic-interpolation/figure/plot.py)

An [oblique propagation check](magnetic-interpolation/incremental-survivor/modes.md) tests the surviving incremental endpoint. It exhibits both transverse photon polarizations and explains the one-derivative difference between velocity and density in pressureless dust.

The [evolution and signal controls](evolution-and-signals/controls.md) give smooth inhomogeneous Einstein–Maxwell dust data on a torus and a finite-wavelength light prediction on an anisotropic, matter-supported solution. The light frequency increases by a factor of \(65/36\) for the stated emitter, receiver, and times.

A [local construction for vortical dust](evolution-and-signals/vortical/lift.md) shows how a spatially varying oscillator amplitude can represent a rotating material flow. Exact initial data pass the Einstein constraints and rule out a spatially constant oscillator amplitude for the same flow.

A [vacuum approximation study](vacuum-germs/coverage.md) gives a local analytic construction, an exact Schwarzschild exterior limit, and two flat limiting spacetimes with identical source and clock data but different light-return times.

A [curved vacuum comparison](vacuum-germs/plane-wave/metric-identification.md) gives a second failure of metric identification. Two plane-wave limits share the connection and material clock covector but give different tidal readings. The note identifies the extra timelike direction that would restore uniqueness on a connected nonflat Ricci-flat region.

Hall and Lonie had already identified the parallel-null exception \(g'=\varphi g+\alpha\ell\otimes\ell\) for vacuum plane waves. Their equation (8) and the discussion on pages 5–7 establish the geometric precedent. The calculation here chooses the constants to preserve a single full oscillator clock germ, constructs the proposed positive-dust approaches, and evaluates their different calibrated tidal readings. Specifying a common light cone supplies additional information absent from the vanishing background electromagnetic field. [Hall and Lonie, *The principle of equivalence and projective structure in space-times*](https://arxiv.org/pdf/gr-qc/0703104)

These calculations are preliminary contributions by the Project Director. The vacuum study has its own accepted result. Independent scientific assessment of the coupling and evolution claims belongs to the subsequent studies.
