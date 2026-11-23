# Argument and evidence for Relativistic Recovery and Operational Predictions

Work `aether-flow-relativistic-recovery`; edition `0d1eeb1ed747cbf9a51a972d862f5da6`.

This technical companion maps the current editorial additions to retained statements and scientific sources. The main text supplies the argument; use the exact existing correspondence for the previous mathematical obligations. These additions leave source and physical-recovery obligations unresolved.

Formal source files below locate precise hypotheses. Their inclusion is source inspection, with no new Lean execution, public theorem acceptance or broader physical correspondence. Current native build, observed dependencies and labels, independent reconstruction and fidelity, visual review and publication remain pending.

## task020-state-comparison · D29

Compare the same parameters and probe after transport along a supplied state equivalence. The inverse identities give both directions of admissibility and equality of the probe evaluations. Physical correspondence with an independent model still has to be shown.

[Current source, lines 54–54](part-0001.typ) · [Retained starting point, line 52](../../../task-017/aether-flow-relativistic-recovery/04cc5c97fbe1cbb857e01d5c821e6194/part-0001.typ) · [ModelIdentity.lean](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean)

- [`transport`, lines 24–24](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `52992143a13066af13e37a3df12f05486bd8ad8daee73f40a81829131c965290`.
- [`transport_admissible_iff`, lines 34–35](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `c80c526fa0e66331385ad2da1eddc0b11b9c17e0ba86f06c2e4b6714f1930da2`.
- [`transport_covers`, lines 42–44](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `a18c56c5fd3626673448f5cf77f837dc9f4f8f03c6de8a02b66dd689ca31461f`.
- [`transport_same_observation`, lines 47–49](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `1da69e6d1eeb4dd37ba3af3f28563ec8fe899a2634aaedd2910ca365042b9652`.
- [`transport_back_observation`, lines 52–54](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `79000e9cda2302f1f288502f1005c190875a2b4e1dae27176ad2fc83ad79f1b1`.
- [`observable_ranges_equal`, lines 92–94](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `018d023d0944195aa7989887dc8240ffa8e6f08dfd05036692850cb83c9eaf59`.
- [`transport_preserves_observable_range`, lines 104–106](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `a4fe3e19d44f5f9b7d91ce60ebf6b34439b29bd204532325d7b107d20ede5c64`.

## task020-weak-acceleration · D26

Relate differentiated weak metric data to the leading time-time connection and coordinate acceleration. Uniform remainder and motion bounds are inputs. Matching acceleration does not test the spatial metric or light law.

[Current source, lines 83–83](part-0001.typ) · [Retained starting point, line 79](../../../task-017/aether-flow-relativistic-recovery/04cc5c97fbe1cbb857e01d5c821e6194/part-0001.typ) · [WeakField.lean](../../../../../lean/AEtherFlow/GRBenchmark/WeakField.lean)

- [`coordinate_time_acceleration`, lines 88–91](../../../../../lean/AEtherFlow/GRBenchmark/WeakField.lean); exact statement span `00330bac83eb83176a1dc9f66adbf158de287ffa7e1dd44da9c3f1392511e330`.
- [`coordinate_time_remainder_bound`, lines 95–99](../../../../../lean/AEtherFlow/GRBenchmark/WeakField.lean); exact statement span `f4a2547d68e96c7bcf55df2a2f64812c1de4390f4fd01365dd09d74eff021d00`.

## task020-null-ray · D19

Use metric compatibility and the symmetric Hessian of the phase to obtain affine transport. A null cone alone does not supply the adopted Maxwell propagation law.

[Current source, lines 95–95](part-0001.typ) · [Retained starting point, line 89](../../../task-017/aether-flow-relativistic-recovery/04cc5c97fbe1cbb857e01d5c821e6194/part-0001.typ) · [GeometricOptics.lean](../../../../../lean/AEtherFlow/GRBenchmark/GeometricOptics.lean)

- [`null_symbol`, lines 8–12](../../../../../lean/AEtherFlow/GRBenchmark/GeometricOptics.lean); exact statement span `dec6f75eecdd945ac278b2d95f826dcb03a2cdf67aa0f00a129ddc37729cfcc8`.
- [`affine_transport_of_null_phase`, lines 21–27](../../../../../lean/AEtherFlow/GRBenchmark/GeometricOptics.lean); exact statement span `3339a2f47285766d0941bacbc80c5eee0a9978dbb86daed7a201f9ccabc006e9`.

## task020-killing-energy · G35

Use affine transport and the Killing equation to compare the same ray at two static observers. The common nonzero energy cancels at positive lapse; general time-dependent geometries require a different argument.

[Current source, lines 119–119](part-0001.typ) · [Retained starting point, line 111](../../../task-017/aether-flow-relativistic-recovery/04cc5c97fbe1cbb857e01d5c821e6194/part-0001.typ) · [StaticRedshift.lean](../../../../../lean/AEtherFlow/GRBenchmark/StaticRedshift.lean)

- [`frequency_ratio`, lines 9–10](../../../../../lean/AEtherFlow/GRBenchmark/StaticRedshift.lean); exact statement span `fb90108d65d75d0e5bd95a1fcb052e6e4fb5d728de0f8977103e5fdaa858cdd7`.
- [`weak_ratio_remainder`, lines 15–17](../../../../../lean/AEtherFlow/GRBenchmark/StaticRedshift.lean); exact statement span `ab1cba114b13df69911bc14d80a31968a72c848c88cc50f91972e7d2272c8aa3`.

## task020-crest-clock · R07

Differentiate the fixed comoving separation integral and then the equal phase labels. Positive scale factor, differentiable connecting family, proper-time endpoint clocks and nonzero received frequency govern the ratio.

[Current source, lines 171–171](part-0001.typ) · [Retained starting point, line 161](../../../task-017/aether-flow-relativistic-recovery/04cc5c97fbe1cbb857e01d5c821e6194/part-0001.typ) · [CosmologicalRedshift.lean](../../../../../lean/AEtherFlow/GRBenchmark/CosmologicalRedshift.lean)

- [`outgoing_radial_null_rate`, lines 17–19](../../../../../lean/AEtherFlow/GRBenchmark/CosmologicalRedshift.lean); exact statement span `ad6eb80537314a3d38cb5acac7ef192eded987e11b1b258b519f842e6b5ca44a`.
- [`radial_null_path_integral`, lines 31–36](../../../../../lean/AEtherFlow/GRBenchmark/CosmologicalRedshift.lean); exact statement span `59963902047f29a48a330a417bf3bdea5cb321ccf2fab69a68b478c65eaaee9e`.
- [`wavecrest_arrival_rate`, lines 45–49](../../../../../lean/AEtherFlow/GRBenchmark/CosmologicalRedshift.lean); exact statement span `5e416f3a370c8f9c8eb201cc39ea00fe00462bf4d4bc78411dba98c0a5800bd1`.
- [`comoving_frequency_ratio`, lines 77–84](../../../../../lean/AEtherFlow/GRBenchmark/CosmologicalRedshift.lean); exact statement span `16f14669ac0e88ceb48e736939f49016e0ec7852b31ddcc46b3c09f7c7066d56`.

## task020-local-clock · R08

Decompose a future increment in one normalized observer's Lorentzian tangent frame. Orthogonality and the positive time branch give the local lapse; no source clock or global slicing follows.

[Current source, lines 180–180](part-0001.typ) · [Retained starting point, line 168](../../../task-017/aether-flow-relativistic-recovery/04cc5c97fbe1cbb857e01d5c821e6194/part-0001.typ) · [RestProjectorModel.lean](../../../../../lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean) · [ProperTime.lean](../../../../../lean/AEtherFlow/GRBenchmark/ProperTime.lean)

- [`lapse_positive`, lines 17–18](../../../../../lean/AEtherFlow/GRBenchmark/ProperTime.lean); exact statement span `93ec70c229895b70bdc64fd1f562e3a7bca0ecfd5df842d942a5415cc6bf69ce`.
- [`lapse_sq`, lines 21–22](../../../../../lean/AEtherFlow/GRBenchmark/ProperTime.lean); exact statement span `29d0fc92f1418030f85a291bcd9405fddcfb5cb0faa1c7185eb35194326bc057`.

## task020-recovery-scope · R09

Separate solution examples, error-controlled approximations and class-wide physical correspondence. The benchmark supplies specific targets. The admissible source models, map and comparison remain to be established.

[Current source, lines 195–195](part-0001.typ) · [Retained starting point, line 181](../../../task-017/aether-flow-relativistic-recovery/04cc5c97fbe1cbb857e01d5c821e6194/part-0001.typ) · [ModelIdentity.lean](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean) · [LogicalScope.lean](../../../../../lean/AEtherFlow/Recovery/LogicalScope.lean)

- [`Correspondence`, lines 64–72](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `55ace6aa49f4cb4fe5a2a0c7b0ced3ba480335fec66b7773784233a0bd44c91a`.
- [`observable_ranges_equal`, lines 92–94](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean); exact statement span `018d023d0944195aa7989887dc8240ffa8e6f08dfd05036692850cb83c9eaf59`.
- [`counterexample_refutes`, lines 18–19](../../../../../lean/AEtherFlow/Recovery/LogicalScope.lean); exact statement span `5b52aa131233b4337003f341f8ef2913723d50c33f8889a01eb3e90a4251e027`.
- [`obstruction_excludes_success`, lines 55–58](../../../../../lean/AEtherFlow/Recovery/LogicalScope.lean); exact statement span `4064685743fd26016ce705dd110015e5332a84144757b1779537c792aee0dc67`.

## Exact local sources

- [Native APA bibliography](../../../../shared/bibliography.yml) · `28cb37b30a50ec7a5b78a0d4d0a1acc9850c42697c0949d03cd1f2edbfc97acf`
- [ModelIdentity.lean](../../../../../lean/AEtherFlow/Recovery/ModelIdentity.lean) · `931c7a4857985b384a50d460c29fe83a8a6cd6a190d4889cd32f07044ff726bb`
- [WeakField.lean](../../../../../lean/AEtherFlow/GRBenchmark/WeakField.lean) · `22992dedcc2f36c42d884d7411927ae6fc0187ba8aea26fa076c813a1db25d87`
- [GeometricOptics.lean](../../../../../lean/AEtherFlow/GRBenchmark/GeometricOptics.lean) · `aaed4020ce4123129c8f72beaa7094843251e12acdd1b4ad3dc050c5d62cc5c6`
- [StaticRedshift.lean](../../../../../lean/AEtherFlow/GRBenchmark/StaticRedshift.lean) · `1f0080446bd82f4d2e2766749beb45f1dfe40eb486e9059e526360ac2172665f`
- [CosmologicalRedshift.lean](../../../../../lean/AEtherFlow/GRBenchmark/CosmologicalRedshift.lean) · `0d23bb862c81268a4c166b56ea439e69335f17c91152da481114d43c1c847581`
- [RestProjectorModel.lean](../../../../../lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean) · `16e34c22234a67d023db015ff20b271036876e60e681a24226672a366a8c28f5`
- [ProperTime.lean](../../../../../lean/AEtherFlow/GRBenchmark/ProperTime.lean) · `d69e0f89135fe1e8e6f3595ef8a4e8b90c714470e61ef3b0d0aa1ce62d36b2ad`
- [LogicalScope.lean](../../../../../lean/AEtherFlow/Recovery/LogicalScope.lean) · `7908d495c4264891f77f16edbbae5d8c50a6f5279e35c48a36a8328e8dfd3ee2`

The source ontology, adopted GR benchmark and project coordination software are separate. The scope is an editorial treatment of the fixed-assumption audit and reported conditional benchmark work. No source law or scientific outcome was added.
