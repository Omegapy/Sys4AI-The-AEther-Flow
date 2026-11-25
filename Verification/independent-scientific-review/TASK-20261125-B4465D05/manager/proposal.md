# Can two source signals define one local spacetime metric?

Test whether **two independently specified signal laws and an independently calibrated volume density determine a common local Lorentzian metric**. Two signals can disagree on which events can communicate. That gives the proposed common geometry a physical failure condition. The test ends at one local metric or a scoped reason the construction fails. It would extend the current source, whose smooth arena and unspecified evolution supply neither signal laws nor calibration. [What the current source supplies](claim-matrix.md) · [Fixed-input diagnostics](evidence/reconstruction-tests.md)

## Proposed inputs

Work on a connected coordinate neighborhood $U$ of the source four-manifold. Identify each candidate effective event with the same point of $U$. This identification is an added local bridge. Choose an admissible class with a typed source state, equations or constitutive rules for **two distinguishable probes**, allowed state transformations, regularity conditions and a procedure for extracting their signals. Declare this class before testing agreement. A restriction saying that both probes see the same metric would assume the claim under test.

A concrete first target is two complex two-component fields $\psi_i$. At principal order their first-order equations have smooth symbols $A_i(x,k)$, linear in each real covector $k$ and valued in Hermitian $2\times2$ matrices. In the proposed regular class the linear map from $T_x^*U$ to that four-real-dimensional matrix space is an isomorphism. The matrices multiply the principal derivatives in the wave equations. The characteristic covectors satisfy $\det A_i(x,k)=0$. Lower-order terms, sources, and detector response require separate specification if the experiment uses amplitudes. The proposed test uses local wavefronts in a justified short-wavelength regime. Require a common future branch and track all supported polarizations and propagation directions. Distinct cones for the two species or a physical polarization splitting outside the assumed simple symbol would be observable limitations.

Supply a smooth positive volume density $\mu$ over the same patch in fourth-power length units. For example, an independently predicted event count density $\nu$ and a calibrated conversion $\ell^4$ per count give $\mu=\ell^4\nu$. Specify what is counted, why the count has a smooth positive limit and how the length standard is fixed independently of the candidate clock. In local coordinates $x^0=ct$, all four coordinate differences have length units. Changing units must change the density and inferred interval consistently. The direction chosen as future places clocks on a branch. It does not set the reading of a clock.

## Proposed comparison

1. For each species form the contravariant quadratic form $q_i(k)=-\det A_i(x,k)$. On the regular class it has signature $(-+++)$. Check that the wavefronts of the *independently derived* signal laws yield its characteristic cone. Test smoothness, hyperbolicity, coincidence of the two cones, and consistency of the future sheets. Coincident real null cones of nondegenerate Lorentz forms in four dimensions determine the same conformal class. When the sign convention is fixed the proportionality factor is positive.
2. Invert a smooth representative, say $q_1$, to obtain a covariant metric $h$. Its absolute volume density is $dV_h$. A candidate with the required physical scale is
   $$
     g=\left(\frac{\mu}{dV_h}\right)^{1/2}h .
   $$
   Both densities transform alike. For $h\mapsto f h$ with $f>0$, $dV_h\mapsto f^2dV_h$ in four dimensions. The expression is therefore independent of that choice and $dV_g=\mu$. This explains why a single endpoint clock calibration would leave room for a spatially varying multiplier while a calibrated density at each point removes it.
3. Check naturality under a simultaneous diffeomorphism of the source state, both signal symbols, the branch and the density. Under an internal frame change $A\mapsto B A B^\dagger$, the determinant gains the positive multiplier $|\det B|^2$ for invertible $B$. It is exactly invariant for $SL(2,\mathbb C)$ and for unitary frames. Positive rescaling of the principal equation leaves its wavefronts unchanged. Interchanging the two probes must return the same $g$. Compare only up to pullback of the entire input configuration.

The symbol coefficients already carry information comparable to a set of local frames. If they were obtained by inserting a chosen metric, the calculation would recover that supplied geometry. A source account must show where the coefficients come from without inserting a benchmark light cone, borrowing its clock, or defining one species by transport of the other. The same requirement applies to the density.

## A nonempty kinematic example and a possible failure

On a coordinate ball of real four-space, set
$$
 A_1(k)=A_2(k)=k_0 I+k_1\sigma_1+k_2\sigma_2+k_3\sigma_3 ,
$$
where the $\sigma_j$ are the Pauli matrices. Choose the branch containing $dx^0$, and the coordinate volume density in calibrated length units. Then $-\det A_i=-k_0^2+k_1^2+k_2^2+k_3^2$. This gives an explicit regular trial input and the flat metric. Copying a single symbol is sufficient to check nonemptiness of the kinematic input class. It cannot answer the cross-species question. The outstanding physical witness is one independently defined source state that produces two signal laws and a calibrated density, with identifiable test signals for both species.

There is a discriminating test if the declared source laws admit it. Let the second law change the coefficient of $k_1\sigma_1$ to a positive $\lambda\ne1$ while the first law and event identification are held fixed. At $k=(1,1,0,0)$, $q_1=0$ and $q_2=\lambda^2-1\ne0$. A common cone is impossible on that state. Such an unconstrained pencil is an immediate kinematic counterexample to the claim for *all* pairs. Whether it belongs to a physically motivated class is precisely what the proposed source law must decide before the experiment. A degeneracy, a missing future branch, inequivalent results under a change of representation, or failure of density calibration would invalidate the corresponding step.

**Stop and record the result at the claimed level.** An admissible mismatch rejects a single local metric for that class. A common, correctly calibrated cone across its stated domain would support local kinematics under the listed additional premises. If independently generated symbols and density cannot be exhibited, record the physical reconstruction as unresolved even if all the algebra works.

For an admitted timelike future observer with trajectory $\gamma$, the *proposed* ideal-clock reading is $c^{-1}\int\sqrt{-g(\dot\gamma,\dot\gamma)}\,d\lambda$. To treat that number as measured seconds, define an observer and a physical periodic process coupled to this geometry, justify the conversion $c$, and compare clocks carried along different histories. A clock discrepancy would test that coupling. Einstein dynamics, free fall, universal matter or light coupling, global spacetime and the human experience of time require additional independent arguments. This review supplies the test design and its analytic controls. [Clock comparison](evidence/reconstruction-tests.md) · [Comparison with the single-signal proposal](disagreements.md)

