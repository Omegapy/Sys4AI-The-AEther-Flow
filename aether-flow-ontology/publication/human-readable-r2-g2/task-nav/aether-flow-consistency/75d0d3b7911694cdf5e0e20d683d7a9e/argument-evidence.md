# Argument and evidence for Gravitational Degrees of Freedom and Perturbative Consistency

Work `aether-flow-consistency`; edition `75d0d3b7911694cdf5e0e20d683d7a9e`.

This technical companion maps the current editorial additions to retained statements and scientific sources. The main text supplies the argument; use the exact existing correspondence for the previous mathematical obligations. These additions leave source and physical-recovery obligations unresolved.

Formal source files below locate precise hypotheses. Their inclusion is source inspection, with no new Lean execution, public theorem acceptance or broader physical correspondence. Current native build, observed dependencies and labels, independent reconstruction and fidelity, visual review and publication remain pending.

## task020-first-variation · C03

Cancel the order-zero background residual while keeping constants fixed. The component coefficient condition uses given jets; identifying the jets with geometric and matter first derivatives remains separate.

[Current source, lines 57–57](part-0001.typ) · [Retained starting point, line 55](../../../task-017/aether-flow-consistency/63290abb98fe280c72ca4d64b6d56195/part-0001.typ) · [Perturbations.lean](../../../../../lean/AEtherFlow/GRBenchmark/Perturbations.lean)

- [`first_order_metric_equation`, lines 40–43](../../../../../lean/AEtherFlow/GRBenchmark/Perturbations.lean); exact statement span `2601a350c152c6963e7d5cc28fd55efd7d35f8d60dddfb71766cdf486446a6d1`.

## task020-curved-reduction · C06

Connect trace reversal and harmonic reduction to the curvature term. Ricci-flatness and then Minkowski specialization have different effects. Retain the full differential proof obligation.

[Current source, lines 84–84](part-0001.typ) · [Retained starting point, line 80](../../../task-017/aether-flow-consistency/63290abb98fe280c72ca4d64b6d56195/part-0001.typ) · [Perturbations.lean](../../../../../lean/AEtherFlow/GRBenchmark/Perturbations.lean) · [FlatPerturbations.lean](../../../../../lean/AEtherFlow/GRBenchmark/FlatPerturbations.lean)

- [`trace_reverse_involutive`, lines 87–88](../../../../../lean/AEtherFlow/GRBenchmark/Perturbations.lean); exact statement span `fda454d0c74518b47f324cfd199e8a03de9bf86fd5d1149c1d0df749f5c8a897`.
- [`ricci_flat_wave_flat_limit`, lines 100–101](../../../../../lean/AEtherFlow/GRBenchmark/Perturbations.lean); exact statement span `191bcf14b5f969ba5a751ce5f7a1f30203f92b879f5ccbcc6e4631e11fd86e95`.
- [`residual_gauge_iff`, lines 76–78](../../../../../lean/AEtherFlow/GRBenchmark/FlatPerturbations.lean); exact statement span `e86ae63a3fa31569583c29bda8830fd369f972656492b00bbc1bd69621df69bb`.

## task020-nonzero-mode · C09

Fix a nonzero flat radiative mode with the residual null gauge shift. The time row and harmonic constraints leave a transverse trace-free matrix with two amplitudes. Zero modes, full-field reconstruction and public proof gates remain separate.

[Current source, lines 111–111](part-0001.typ) · [Retained starting point, line 105](../../../task-017/aether-flow-consistency/63290abb98fe280c72ca4d64b6d56195/part-0001.typ) · [FlatPerturbations.lean](../../../../../lean/AEtherFlow/GRBenchmark/FlatPerturbations.lean) · [TTModes.lean](../../../../../lean/AEtherFlow/GRBenchmark/TTModes.lean)

- [`harmonic_plane_wave_has_tt_representative`, lines 28–30](../../../../../lean/AEtherFlow/GRBenchmark/TTModes.lean); exact statement span `35720bdbcc1c1b55af468616a7fe8a38cfcb13328668992dd8adecf9edcf5511`.
- [`nonzero_harmonic_example`, lines 69–70](../../../../../lean/AEtherFlow/GRBenchmark/TTModes.lean); exact statement span `45c4fac3739df87602c9d688b78e0f95951c9e9eb4aa39cf55da16afd8ddb905`.

## task020-tt-energy · C15

Explain the Legendre sign change from the reduced TT density. Quadratic positivity is conditional on the flat reduction and fixed positive coefficients, and gives no general stability result.

[Current source, lines 149–149](part-0001.typ) · [Retained starting point, line 141](../../../task-017/aether-flow-consistency/63290abb98fe280c72ca4d64b6d56195/part-0001.typ) · [TTAction.lean](../../../../../lean/AEtherFlow/GRBenchmark/TTAction.lean) · [ADM.lean](../../../../../lean/AEtherFlow/GRBenchmark/ADM.lean)

- [`coordinate_measure`, lines 24–26](../../../../../lean/AEtherFlow/GRBenchmark/TTAction.lean); exact statement span `6b767c3da960e63d3a559d97a0bbe1473c7b60cce35b570fd6728f9be9484fc2`.
- [`legendre_density`, lines 35–37](../../../../../lean/AEtherFlow/GRBenchmark/TTAction.lean); exact statement span `40a2cb3b4b672ce87741ea63514d3c2b4731f36d1ac38a8c6f78b3651da0720a`.
- [`nonnegative_energy`, lines 66–69](../../../../../lean/AEtherFlow/GRBenchmark/TTAction.lean); exact statement span `f351fc015cfe5ddbdf663084c2f5ab7eab353bfbdec3de98f9318dd2a20c167b`.
- [`conditional_count_arithmetic`, lines 48–51](../../../../../lean/AEtherFlow/GRBenchmark/ADM.lean); exact statement span `a7c8cf836f303be8c8221b27293a3a5eea92c7275b9f68be91b647d3457aabab`.

## task020-dispersion · C17

Explain the reduced variation and both directions of scalar residual cancellation. Only a nonzero amplitude gives the implication to the massless relation. This calculation presupposes the tensor reduction.

[Current source, lines 159–159](part-0001.typ) · [Retained starting point, line 149](../../../task-017/aether-flow-consistency/63290abb98fe280c72ca4d64b6d56195/part-0001.typ) · [TTDispersion.lean](../../../../../lean/AEtherFlow/GRBenchmark/TTDispersion.lean)

- [`mode_residual_iff`, lines 27–28](../../../../../lean/AEtherFlow/GRBenchmark/TTDispersion.lean); exact statement span `8f511c7857d1308fe73040154c1661bd33069b4b161f45b4d1875a8a638d1d35`.
- [`finite_wavenumber_frequency_nonzero`, lines 37–39](../../../../../lean/AEtherFlow/GRBenchmark/TTDispersion.lean); exact statement span `257e879ccc1b4d5be91f0abe49c59ed6ef3ab6b55031128cc1765c900d569b7d`.

## Exact local sources

- [Native APA bibliography](../../../../shared/bibliography.yml) · `28cb37b30a50ec7a5b78a0d4d0a1acc9850c42697c0949d03cd1f2edbfc97acf`
- [Perturbations.lean](../../../../../lean/AEtherFlow/GRBenchmark/Perturbations.lean) · `9e70eee33a554be9e9851d036cafac89e7388fd7c12418e0e28660fc5576d522`
- [FlatPerturbations.lean](../../../../../lean/AEtherFlow/GRBenchmark/FlatPerturbations.lean) · `d85e8dd1c43bf1511f3cec58d545570de52fecb76593612517ce6284c07f8381`
- [TTModes.lean](../../../../../lean/AEtherFlow/GRBenchmark/TTModes.lean) · `5b5d86d14d68d4fd445b13c056c4a1e34cbb6875367d37deb72ed71c31356121`
- [TTAction.lean](../../../../../lean/AEtherFlow/GRBenchmark/TTAction.lean) · `f484b6a95e5d495bada029be0bb12cd9e54aa4b013fd38681ff29f8509c010df`
- [ADM.lean](../../../../../lean/AEtherFlow/GRBenchmark/ADM.lean) · `34101422844632b19c647ec8f201886d51a313e9a3f65a723f1d124d62ec84e6`
- [TTDispersion.lean](../../../../../lean/AEtherFlow/GRBenchmark/TTDispersion.lean) · `3f09f4a38e420df6d123cac37ce9a6b7061fd6d5bff968cdd13812165efe7c1e`

The source ontology, adopted GR benchmark and project coordination software are separate. The scope is an editorial treatment of the fixed-assumption audit and reported conditional benchmark work. No source law or scientific outcome was added.
