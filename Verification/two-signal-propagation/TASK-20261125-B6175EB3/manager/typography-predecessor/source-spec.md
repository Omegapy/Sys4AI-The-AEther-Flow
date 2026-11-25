# Source specification for compression and shear

**First checkpoint · 25 November 2026 · Open construction**

## What the two probes measure

Can two pulses in one material identify the same possible wavefront normals at a source event? Prepare one disturbance by an infinitesimal local change of volume and a second by transverse displacement at unchanged volume to first order. A compressional probe measures dilation. A shear probe measures transverse polarization, or the curl of displacement for a spatially varying plane disturbance. These protocols distinguish the two excitations before any speeds or elastic moduli are chosen. Both are collective disturbances of the same field.

Choose a connected material patch $U=(-T,T)\times B_R(0)$ with $T,R>0$. A reading from either protocol refers to the identical event $(t,X)$, where $X$ labels a material element and $t$ labels a slice. The event map for both probes is the identity on $U$. The target is the characteristic set of each physical branch of the equations linearized at homogeneous, unstrained rest. Compare every nonzero wavefront normal at every event, with both independent shear polarizations and the same choice of future. The outcome concerns these two probes in this one extension of the proposed source. It carries no direct physical identification of material space with general relativistic spacetime.

## One model and its flow

The prior Foundations manuscript supplies a smooth four-dimensional arena and leaves source evolution open. We choose a single homogeneous, isotropic elastic continuum. A compression and a change of shape have different energetic costs in such a medium. Both signal laws can therefore be extracted from one constitutive law and one kinetic term. The two Pauli pencils from the earlier review will check the cone comparison as analytic controls. They add no physical sectors to this construction.

Equip the patch with material time $t$, future transport $D_t=\partial_t$, and Euclidean reference slices with metric $h$, orientation, and flat spatial derivative $D$. Use Cartesian reference coordinates $X^A$, $A=1,2,3$, in the formulas below. Identify the relaxed material with an oriented Euclidean placement space of the same dimension. The placement is $y^i(t,X)=X^i+u^i(t,X)$, $i=1,2,3$. Components of displacement $u$ have units of length. Its velocity $v=\partial_t u$ has units of length per material time. The deformation gradient $F^i{}_A=\partial_A y^i$ has positive determinant. Transposition and traces use the two Euclidean metrics and their relaxed identification. The symmetric finite strain and its trace-free part are
\[
 E=(F^\mathsf{T}F-I)/2,\qquad E_0=E-\tfrac13(\operatorname{tr}E)I .
\]
Both are dimensionless. Let the reference mass density $\rho>0$ have units $M/L^3$. The bulk and shear moduli $K,\mu>0$ have pressure units $M/(LT^2)$, using $T$ here as the unit of time. All three coefficients are constant. Per unit reference volume, the stored and kinetic energies are
\[
 W(F)=\tfrac12 K(\operatorname{tr}E)^2+\mu\, E_0:E_0,\qquad
 T_{\rm kin}(v)=\tfrac12\rho\,v\cdot v .
\]
The colon denotes Euclidean double contraction. The nominal stress $P=\partial W/\partial F$ carries pressure units. The unforced source law is
\[
 \partial_t u=v,\qquad \rho\,\partial_t v_i=\partial_A P_{iA},\qquad F=I+Du.
\]
There is one displacement field. Strain and stress are functions of its gradient. We specify no independent polarization metrics or wave speeds. The integrals of these densities use reference spatial volume and material time.

Define $\Phi_{\rm src}^s$ on a smooth solution history by a time shift:
$(\Phi_{\rm src}^s u)(t,X)=u(t+s,X)$, with the same action on $v,F$. Formally a history on $I\times B$ is sent to one on $(I-s)\times B$; one may restrict both to a common subpatch. Here $I$ is any open time interval and $s\in\mathbb R$ has the units of $t$. Composing shifts adds their parameters, the zero shift is the identity, and $-s$ is the inverse on translated domains. Autonomy of the source law makes the shifted histories admissible. The shift labels change along the postulated material time. Clock coupling, proper time and an additional independent physical dimension would need further assumptions.

## Admission, equivalences and physical costs

Test histories smooth near $F=I$, with $\det F>0$ and independently chosen smooth displacement and velocity data at $t=0$. Data may be obtained by restricting compactly supported disturbances on all of $\mathbb R^3$ to the patch. Infer local propagation before any lateral boundary can influence the chosen events. If gradient data are used, require $F-I=Du$ initially. The proposed witness is $u=v=0$, $F=I$ everywhere. The extended calculation must check the full force law, data, constraints and validity of the local disturbance problem.

| ID | Status and input | Physical use and dependency |
| --- | --- | --- |
| A0 | Inherited smooth four-dimensional arena | Supplies points, smooth fields and coordinate charts. The benchmark's metric and action play no part in this choice. |
| A1 | Added slicing, reference rest frame, calibrated units for $t,X$, Euclidean slice and placement structures | Supply kinetic norm, strain, rotation symmetry and comparison of directions. Depend on A0. |
| A2 | Added material displacement, event readout and autonomous history shift | Distinguish dilation and transverse response on common events. Depend on A1. |
| A3 | Added positive inertia and independent positive bulk and shear energy costs | Specify the local balance law. Depend on A1 and A2. Positivity of each material response is an energetic premise and does not prescribe a cone equality. |
| D1 | To be derived | The physical characteristic covectors, their multiplicities and the result of their comparison depend on A1–A3 and admission. |
| U1 | Open | The origin of A1–A3 in a more primitive source, an operational spacetime four-volume calibration, clock behavior and universal propagation. |

Arbitrary coordinate changes transform both probes, their common event map and all the added structures together. Changing spatial bases transforms field and tensor components consistently. Constant rigid rotations of the placement leave $W$ invariant. The model has no local field gauge redundancy. Rigid displacements describe global motions. A time-dependent basis introduces derivative terms through the chain rule. A simultaneous change of coordinates cannot identify different events for the two branches. The inputs exceed a single flow vector and volume: a determinant-one spatial stretch that preserves these sparse data generally changes $h$. Only the rotations preserve a fixed oriented Euclidean metric in an orthonormal spatial frame. The Euclidean structure and the constitutive law are physical costs of this example.

## Predeclared change and stopping rule

Freeze positive $\rho,\mu,K_*$ and vary **only** the bulk modulus through $K=bK_*$, with $1/2\le b\le 2$ and primary value $b=1$. Bulk compression can be made more or less costly at fixed resistance to shape change. This varies the constitutive theory within one family. Hold fixed the coordinate and readout conventions, density, shear modulus, unstressed rest state, domain and class of small perturbations. Test the base first and then readmit the rest state for each frozen $b$. Keep any adverse result. The family is chosen for its independent physical meaning; the calculation need not be blind to what textbook elasticity suggests.

Linear strain disturbances have $|Du|\ll1$ on an exactly homogeneous background. The calculation must identify the terms dropped in taking the linear limit. This continuum law specifies no microscopic spacing or dispersion. An application to a material with microstructure would require wavelengths large compared with its microscopic scale, inside the homogeneous region. Compare the continuum characteristics in this regime. If equality fails, retain an event and a covector selecting only one branch, and establish how far the result extends. If equality holds, isolate the induced conformal structure and test any independent scale datum. The research stops at the two-sector conclusion justified by this source.

The approved requirements, live-source comparison, and original question are available in the project record. [Approved requirements](../../../TRDs/trd_two-signal-propagation-in-one-local-ther-flow-source-model_2026-11-25.md) · [Frozen question](../../../Verification/two-signal-propagation/TASK-20261125-B6175EB3/manager/question.md) · [Source versions](../../../Verification/two-signal-propagation/TASK-20261125-B6175EB3/manager/baseline.json)
