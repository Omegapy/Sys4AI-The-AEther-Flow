# Shear speed, polarization and volume by wavefront direction

Choose the fixed deformation axis $e_1$ and a unit material wavefront normal $n$. For a nonaxial normal, let $e_r$ point along the component of $n$ perpendicular to $e_1$. The plane of $e_1,e_r$ contains the normal. Write $A$ for the azimuthal shear polarized along $e_1\times e_r$, $M$ for the in-plane branch connected to resting shear, and $P$ for the compression-connected branch. The table orders the positive **phase speeds** at the same material event and indicates the first-order volume response of each eigenpolarization. A nonzero response refers to the coupling coefficient of a pulse with nonzero local profile derivative.

| Background | Oriented wavefront normal | Wavefront speeds | Shear polarization and volume | Compression polarization and volume |
| --- | --- | --- | --- | --- |
| Rest | Any $n$ | $A=M<P$ | Any two independent vectors in $n^\perp$. Both have zero volume response. | Along $n$, nonzero dilation. |
| Either nonzero strain | Parallel or antiparallel to $e_1$ | $A=M<P$ | The common shear eigenspace is $e_1^\perp$. Every shear vector in it has zero volume response. | Axial, nonzero dilation. |
| Extension | Perpendicular to $e_1$ | $A<M<P$ | $A$ lies across the plane and $M$ points along $e_1$. Both are volume-free. | Along $n$, nonzero dilation. |
| Compression | Perpendicular to $e_1$ | $M<A<P$ | The same two eigenlines are volume-free. | Along $n$, nonzero dilation. |
| Extension | Oblique, $0<n_1^2<1$ | $A<M<P$ | $A$ is volume-free. $M$ lies in the plane and carries dilation. | In-plane upper eigenline, nonzero dilation. |
| Compression | Oblique, $0<n_1^2<1$ | $M<A<P$ | $A$ is volume-free. $M$ lies in the plane and carries dilation. | In-plane upper eigenline, nonzero dilation. |

Here $d=\lambda^2-1$ is positive in extension and negative in compression. The table holds for the near-rest interval on page 2 of the [note](note.pdf), with arbitrary fixed $K,\mu,\rho>0$. At rest and on the strained axis, oriented displacement readouts can distinguish two prepared vectors even though the wave equation gives them a common speed.

## Why this covers every normal

Let $q$ be the azimuthal acoustic stiffness. The in-plane stiffnesses are $q+t_-$ and $q+t_+$, where the uniform gap from compression gives $t_+>0$. For unit $n$, the determinant of the in-plane block after subtraction of $qI$ gives

$$
t_-t_+=\mu\,(K+\mu/3)\,d(1-n_1^2).
$$

The squared shear-speed difference is $t_-/\rho$. Its sign is thus fixed at every nonaxial normal. For $n\perp e_1$ the difference is exactly $\mu d/\rho$. Rotations about any chosen normal at rest enforce transverse equality. At nonzero strain all rotations about an axial normal survive. At a perpendicular normal the surviving proper rotations are the identity and the half-turn about that normal. At an oblique normal only the identity survives. The root product establishes strict splitting in both nonaxial cases. [Primary derivation, equations (3)–(5)](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/first_primary.md)

For a rank-one displacement gradient $p\otimes n$, the first-order volume change is $\delta J=\lambda p\cdot F_0^{-\mathsf T}n$. At the equator any superposition of the two shear polarizations is volume-free, so resolving which speed was excited requires a displacement readout. At oblique incidence a zero-volume preparation in the meridional plane superposes its two eigenmodes. The azimuthal preparation selects the one volume-free eigenmode. A change to current coordinates transforms both normals by $F_0^{-\mathsf T}$ and multiplies both phase speeds by $1/|F_0^{-\mathsf T}n|$. Their ordering is preserved. Pulse trajectories require the group velocity of the relevant branch. [Wavefront and volume calculation](note.pdf) · [Physical assessment](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/first_physical.md)
