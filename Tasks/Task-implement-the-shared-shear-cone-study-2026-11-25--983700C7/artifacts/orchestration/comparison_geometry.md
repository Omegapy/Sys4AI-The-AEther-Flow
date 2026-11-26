# Geometric review of the energy candidate and the qualified article

The formal verdict on `candidate_energy` is **passed**. The qualified primary edition is scientifically supported. The one editorial clarification applies to the energy candidate's example units in §7. Both calculators and the independent geometric cross-check passed. The three-page [scientific comparison](comparison.pdf) gives the reasons and the scope of both dispositions. [Editable source](comparison.typ) · [Machine-readable verdict](verdict.json)

## Exact inputs and exposure

This is the first comparison by `/root/shared_cone_manager/geometry`, the original geometric reviewer, for `TASK-20261125-983700C7` and `EXEC-SHARED-SHEAR-CONE`, generation 1, science round 1. The manager bound this packet at revision 45. The reviewer checked the packet digest and all 32 context-item digests against current bytes and verified the context against the canonical assignment. The source-only [first assessment](first.md) records the inherited predictions, prior control, administrative exposure and exact work produced before the two current editions were opened. This comparison used those sealed holdings and the two newly authorized editions and their calculators. I preserved the verdict before reading any other verdict, reviewer comparison, solver comparison or reader report.

| Input | SHA-256 |
| --- | --- |
| `geometry-candidate-comparison-inputs.json` (manager) | `1c18a4ab333de9ffd331a0cadcb0a657107817e9742d4b6a269bbd0686599d02` |
| `first_energy.typ` (orchestration) | `c22f10c88ce8e81ab088b7dc8cbf3d68acb72810f78c2f338ccc749468e7b0bf` |
| `first.pdf` (energy) | `ba3dae24568d2b4d91019acc695c54f036debc065a5a883daffc839122f0caea` |
| `note.typ` (prepress) | `724feb27b62b011ed358065494a0b208e86d13343ba4fa0d13c4a2aee86d3b6d` |
| `note.pdf` (prepress) | `0ee01519b0d41f933119240d7f67ac6eef6c3f35bab3aaa2bbd4f7ca0932d089` |
| `first.typ` (geometry) | `46e6f240ff31e3587a16fce81c34493415acae912e51be8c79543be2844413f7` |
| `first.pdf` (geometry) | `aa6f101929bbb371625c760210888361eb022f6da7943ea99024a0db0250406e` |
| `first.md` (geometry) | `a490be2562673eb58ec677e74ab6d942c6082d088ee59a90df09ec540471d2c9` |

## Edition-specific disposition

- **Energy, §§1–7.** The energy derivative, branch classification, certified open set, admissible short-time evolution, constitutive controls, material and current characteristics, conformal obstruction and source limits pass. The program explicitly normalizes its separate rational moving example to unit shear speed after the table uses a different density. Stating that unit normalization beside the example in §7 would aid reproduction. This is a nonblocking editorial clarification.
- **Qualified primary, pp. 1–8.** The nominal-stress derivation and geometric conclusions agree with the independent source-only derivation. The pullback covers smooth compatible motion. A translating background realizes the tested Doppler shift. I found no scientific objection requiring a change to this edition.
- **Independent controls.** The peer calculators agree on all 40 additional full matrices. Their pointwise domain and density tests pass. Separate exact residuals detect a missing convective shift and use of the wrong spatial transpose. The all-direction result and nonzero-Weyl obstruction rest on the analytic arguments. These checks assess mathematical consistency and do not constitute formal kernel verification or physical measurement.

Run the cross-check from the project root using the project interpreter and the reviewer’s script. Its default path locates both exact supplied calculators from the participant work directory. The [recorded output](comparison-checks.json) preserves the full fractions.

```sh
.venv/bin/python -B Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/geometry/comparison-checks.py
```

The project Typst 0.15.1 compiler produced the review PDF from the single source with `--ignore-system-fonts --creation-timestamp 0`. I rendered and inspected all three pages at 85 dpi, including the matrices on p. 1, moving-frame and curvature formulas on p. 2, and disposition and arithmetic on p. 3.

| File | SHA-256 |
| --- | --- |
| [comparison.typ](comparison.typ) | `7ea122d36cec0367fb07a10545803cf513b398557137dbdf99967845c4d3d5f8` |
| [comparison.pdf](comparison.pdf) | `ec976738fedd64f1ed24bba1ac16355764dd9beacbb946f9fc13ca3fefcd732d` |
| [comparison-checks.py](comparison-checks.py) | `29ea89dd8a0c6f24864b67a28e43899396c20fcfd73216f70d2885c3bdc493cb` |
| [comparison-checks.json](comparison-checks.json) | `5e366ace3bf7bfe461edeeeb5e5ed0e2df5ed55f36a0aee02bf3e65d062c67fc` |
