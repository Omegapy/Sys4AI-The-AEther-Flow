# Geodesic material motion and a pair of distinguishable clock preparations

On the regular positive-density incremental branch the material source equations themselves give the motion of the clocks. This conclusion applies to a vortical flow and a spatially varying oscillator action. The argument needs the regular Legendre change of variables, a neutral conserved particle current, the canonical oscillator law, a timelike future normalization, and a torsion-free metric-compatible connection. These are selected source premises and branch results.

Write \(\ell=g(u,\cdot)\), \(u^a u_a=-1\), \(\mu=m+(p^2+\omega^2 q^2)/2>0\), and \(\chi=d\theta+p\,dq=-\mu\ell\). Stationarity gives \(u(q)=p\) and \(u(p)=-\omega^2q\). Hence \(u(\mu)=0\). In every spatial and temporal direction,
\[
 \iota_u d\chi=u(p)\,dq-u(q)\,dp=-d\mu,\qquad
 \iota_u d(-\mu\ell)=-d\mu-\mu\,\iota_u d\ell.
\]
It follows that \(\iota_u d\ell=0\). Metric compatibility, vanishing torsion and \(g(u,u)=-1\) turn this equation into \(u^a\nabla_a u_b=0\). Thus the source material accelerometer reads zero for this free neutral matter, even when the oscillator action is inhomogeneous. With \(I>0\), the oscillator phase accumulates at frequency \(\omega\) in proper time. These are timelike trajectories of matter carrying its own stress. A second freely intersecting particle species, universal motion of other materials and an operating material clock in empty vacuum require additional hypotheses. [Accepted regular source equations](../../../../../Research/Problems/affine-vacuum-coverage-and-scale/note.typ) · [Vortical source lift](../vortical/lift.md)

The same regular target geometry and dust stress can admit genuinely different material preparations. Take an irrotational smooth dust solution with \(\ell=-d\tau\), \(\rho>0\), constant scalar and a regular incremental curvature chart. Choose \(\tau=0\) at an ordinary marked event. For fixed \(m=\omega=1\) and either constant \(A=1\) or \(A=2\), choose
\[
 q=A\cos\tau,\quad p=-A\sin\tau,\quad
 \theta=\tau+(A^2/4)\sin(2\tau),\quad \mu=1+A^2/2,\quad
 J^a=\sqrt{-g}\,(\rho/\mu)u^a .
\]
In each preparation \(\chi=\mu\,d\tau\). Number conservation follows from dust mass conservation and the constancy of \(\mu\). The curvature seed \(Y=\rho(g/2+\ell\otimes\ell)\), the magnetic shift when present, the recovered metric and connection, and the stress \(\rho\ell\otimes\ell\) all agree. A nonempty example is the exact positive-density Kasner–dust family of the vacuum study on any compact slab away from \(T=0\).

| Measured or derived quantity at the marked event | First preparation | Second preparation |
| --- | --- | --- |
| Calibrated displacement \(q\) | 1 | 2 |
| Oscillator action \(I\) | \(1/2\) | \(2\) |
| Effective particle mass \(\mu\) | \(3/2\) | \(3\) |
| Proper particle count per unit volume | \(2\rho/3\) | \(\rho/3\) |
| Proper-time tick frequency | 1 | 1 |

A common diffeomorphism acting on the marked event preserves each scalar value. Constant shifts of \(\theta\), electromagnetic gauge transformations and oscillator phase rotations preserving the fixed Hamiltonian preserve \(I,\mu\) and proper particle density. If the target retains only \(g,\rho,u,F,\phi\), it loses these distinctions. A target also recording the calibrated oscillator amplitude or the number of carriers can distinguish the preparations. This identifies a concrete failure of injectivity for the reduced Einstein–matter target while preserving the equations for projected matter motion. [Symbolic checks](verify.py) · [Exact results](result.json)
