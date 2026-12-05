# Sources, conventions and reproducibility

## Scientific origin

The physical motivation comes from the programme’s [GR recovery brief](../../gr-recovery-brief.md). Its bare geometric starting point leaves the action and matter sector underspecified. The preceding [constitutive study](../affine-magnetic-compression-selection/note.pdf) supplies the incremental affine law. The present study takes up its initial-value question with the scalar field and neutral material clocks included. In the article the ten-component curvature input is the symmetric Ricci tensor divided by the gravitational coupling with the scalar-gradient tensor subtracted. The weak witness is on a flat three-torus. The fold witness uses a separate local potential chart in an anisotropic spacetime.

[The accepted scientific sources](source-evidence.json) identify the two independent derivations, their current reports, the synthesis, the checked formal declaration and the exact frozen input. The portable source of the affine derivation has SHA-256 `e09fbc2ac2185b1daf6638dfd4a60cee67db8dfacfa02d7a331c62829631a459`. The current initial-value derivation has SHA-256 `5baa08fd792e83b1755521c1174055dd93fc948afba9a82b36211c4e8b5eaeb0`. Its Maxwell field has coefficient `−1/C` on the time differential and its material proper-time increment is `γ⁻¹ dt`. The synthesis supplies the illustrated crossing with scale factors 1 and 2 and a nonstationary scalar.

## Published mathematics

- Kijowski and Werpachowski describe the relation between affine and metric variational principles. Their result provides background for the constitutive construction. [Universality of affine formulation in General Relativity theory](https://doi.org/10.1016/S0034-4877%2807%2980001-2)
- Disconzi and Shao supply the quasilinear Cauchy theorem used in section 8. In their notation A1–A4 control coefficients, characteristic roots and eigenspaces. Theorems 2.4–2.6 give local solutions, a continuation criterion and continuous dependence on a common short interval. The article identifies each hypothesis in its derivative-augmented first-order system. [Strongly hyperbolic quasilinear systems revisited](https://arxiv.org/abs/2308.09851)
- Choquet-Bruhat and Friedrich’s Theorem 3.1 and Corollary 3.2 give a charged dust comparison at constant charge-to-mass ratio. The neutral specialization with constant scalar is the comparison relevant here. [Motion of isolated bodies](https://arxiv.org/abs/gr-qc/0605096)

## Finite checks

The [portable runner](reproduce.py) runs and compares all seven [programs](calculations/) with its companion JSON result. It requires SymPy 1.14.0 and mpmath 1.3.0. All quantities except program control and serialization are symbolic or exact rational arithmetic.

| Program | Mathematical scope |
| --- | --- |
| `affine_checks.py` | Constitutive derivative and fold, an affine-first symbol calculation, rotating data and a crossing control. |
| `cauchy_checks.py` | An independent null fold, tilted wave symbol, mixed data and a separately normalized crossing witness. |
| `senior_checks.py` | Full-Ricci and lifted metric normal-jet ranks, a separate symbol test, and the paper’s explicit crossing rate with scale factors 1 and 2. |
| `normal_jets.py` | Exact ranks of the unrestricted and metric-lifted normal-jet maps, including the four normal wave-gauge conditions. |
| `shared_density.py` | All 316 basis states in one oblique principal symbol. Copies of its single density intertwine the two operators. Replacing the normal coupling with transverse forcing gives a nonzero polynomial residual. |
| `differentials.py` | Both Maxwell invariants, closure and divergence, dust normalization and proper-time pullback for variable positive scale factors. An alternate grouping fails these controls. |
| `fold_normalization.py` | Ten unit coordinate perturbations with symbolic Maxwell amplitude, both projected fold derivatives, the rotating torus energy bound, the transverse crossing and the two time one-forms. |

The independent technical referee wrote the seventh control while checking the original paper. The public runner compares its results with [its exact expected values](calculations/fold-normalization-results.json). The [edition record](edition-corrections.json) identifies the original reader and technical findings that led to these additions.

The arbitrary-coefficient result in section 7.1 is in the [editable Lean module](lean/AEtherFlow/Finite/CauchyEvolution.lean). Its SHA-256 is `c80c71d6655c4ae8fd4fb5215204c45b44f69a4fd0cecd4f3d7e27fad7a2ffad`. The independently fixed elaborated type of `AEtherFlow.Finite.CauchyEvolution.augmented_cubic` has SHA-256 `22c9be3814da9b40559a70a3070e2585f4b55842288c7137f62daf353269bd50`. The check used Lean 4.34.0 at revision `293d5d0c0c3f3dded4688b3ccd6a33939ac5102b` and Mathlib at revision `5ed2965256430c3649e86755f9576b54eca72435`. The source imports the historical `Mathlib.Data.Real.Basic` alias retained by that version. The pinned compiler emits its deprecation notice.

The explicit spatial dot product is the usual Euclidean coordinate contraction; it has no metric hypothesis. A shifted state has zero density and spatial component parallel to the chosen triple. The action of the original symbol on its two remaining wave coordinates yields the recurrence. The polynomial also holds for a zero covector or repeated roots. The proof’s foundational dependencies are `propext`, `Classical.choice` and `Quot.sound`. The timelike root gap, smooth spectral projectors, gauge propagation, nonlinear evolution and constitutive fold each have their own arguments. [Claim locations and evidence](claim-map.json)
