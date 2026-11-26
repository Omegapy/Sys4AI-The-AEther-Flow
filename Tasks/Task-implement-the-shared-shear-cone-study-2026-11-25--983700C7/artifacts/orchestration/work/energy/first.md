# Sealed first solution from energy curvature

The scientific first return is the six-page editable Typst argument and its matching direct PDF. Its calculation derives the incremental elastic matrices by twice varying the stored energies and polarizing the resulting quadratic form. A smooth null Lagrangian supplies a common positive symmetrizer near rest. The operational claims, geometry and remaining source question appear in sections 4–6. Section 7 ties the analytic bounds to concrete deformations.

| File | SHA-256 |
| --- | --- |
| [first.typ](first.typ) | `c22f10c88ce8e81ab088b7dc8cbf3d68acb72810f78c2f338ccc749468e7b0bf` |
| [first.pdf](first.pdf) | `ba3dae24568d2b4d91019acc695c54f036debc065a5a883daffc839122f0caea` |
| [references.bib](references.bib) | `10281a2bb2aebb1268e2c38770ba6946e38b4fd14070fc2302b11d1f4e443f6d` |
| [energy_check.py](energy_check.py) | `f6d2d80489bd9b9036eeff8c32c4510ef2ef29149ccacf968927641054f7f9af` |

Task `TASK-20261125-983700C7`, execution `EXEC-SHARED-SHEAR-CONE`, generation 1, scientific round 1. The producer is `/root/shared_cone_manager/energy`, assigned as the energy solver. The shared question and the baseline define the allowed constitutive families and the two earlier project studies provide the longitudinal and prestrain controls. The research is a fixed-assumption comparison of those supplied laws. This first account is ready for its assigned review.

## Independent route and exposure

The full-history native fork carried the project plan and portions of the approved requirements. I had seen the proposed additive tensors, mixed-law speed difference, geometric pullback and conformal restriction, and the earlier Green-strain uniaxial result. I treated these as hypotheses. The derivation, calculator and choices of stability inequalities were produced from the frozen inputs. I received no current sibling draft, independent calculator, reviewer verdict or author explanation. This is source-first work within the same model family, with disclosed exposure to the predictions.

For any incremental gradient, the independent code expands the Green strain and the determinant in the perturbation parameter using column multilinearity. It obtains stiffness from the curvature in each polarization, including the three off-diagonal entries. The article gives the closed tensors against which the independent program checks its results. Its proof applies to all normals on the open domain. Its exact rational examples are finite checks. Kernel formalization and experimental evidence have no role in this first return.

## Reproduce the calculation

From the project root, run the following command.

```sh
.venv/bin/python -B Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/energy/energy_check.py
```

With the calculator directory on the Python module path, call `energy_check.acoustic(F, xi, K, mu, law="add", eta=0, zeta=0)`. Pass F as three rows and xi as three components, using integers, Fraction values or rational strings. The return is a three-by-three tuple of Fractions in reference-volume stiffness units. Supported law values are `"add"`, `"old"` and `"mixture"`. The volume perturbation zeta applies to the additive law. Its default zero reproduces the nominal additive material. The mixing parameter eta weights the Green-strain law in the convex mixture. A current covector k requires xi = Fᵀk and division of the reference matrix by J. A squared phase-speed matrix for unit current normal k additionally divides by the current density ρ₀/J. To check the sufficient neighborhood, `domain_bound(F, K, mu, Z)` returns the exact greatest absolute row-sum departure in Eq. (12).

The project interpreter returned zero with status passed. The 81 resting augmented-Hessian entries agreed. The five certified row-sum bounds were 0, 7597/600000, 7603/600000, 1601/200000 and 9007/1000000 for rest, compression, extension, simple shear and unequal stretches. The required upper bound was 1/4. A one-part-per-million admixture gave opposite signed squared-speed differences on the two sides of rest. The volume-only extension gave a longitudinal shift of 1002001/250000000000. The independent current-projector, density, moving-frequency and adverse large-strain checks ran in the same invocation.

## Draft build and visual readback

Direct draft compilation used Typst 0.15.1 (9dfd3a08), `--ignore-system-fonts`, the supplied local font directory, `references.bib` and `first.typ`. The authoritative final delivery owner exercises its separate binding. All six final page renders were visually inspected at 1.25 times PDF resolution, or their exact inspected pixels were retained across recompilation. The renderer was PyMuPDF in the project interpreter. The recorded hashes identify the PNG bytes used for the observations.

| Page | Observation | Render SHA-256 |
| ---: | --- | --- |
| 1 | Resting data, both energy laws and Hessian fit with resolved citations. | `eb4cc1e8b35e5c154adb81c203adfd48e41884858881dbc2eaf5e77b4f3b9f21` |
| 2 | The cofactors, rank-one outer products, polynomial, equation numbers and all three branch definitions are legible. | `e3646244cdc8839dd191e128fb107b35bfaa4662050df25a9d101c681c1f7a01` |
| 3 | The augmented energy, strict norm inequality, time bound and Cauchy hypotheses fit within the text block. | `a6926035d0159cdadb6e8aa020aa4722c0b1ff9cc77752ba12578af915087f21` |
| 4 | The density conversion, projector, two characteristic factors and signed mixture result display cleanly. | `b1e7e0e1c4821be9759a71de001d9ad25b2d57c9eba59e3c46b1196a80eb5e69` |
| 5 | The moving line element, frequency shift, conformal factor and curvature example display within the margins. | `30aa96d00faef65a819add05b28c19f35daf203e5a8631471139aff208954e4a` |
| 6 | The exact-control table and bibliography display within the page with visible fraction bars, DOI strings and page number. | `fce818cb21fb05ce1ac64a922c8fb90ecdb2bc8742c17412417ba11871968358` |

## Bound reads

The technical-writing sequence comprised the complete communication parent, the pinned original physics-writing specialization, the project Lean/Typst adapter, the pinned human-readable successor and the applicable authoring and review packet. The source question, material controls and exact assignment restrictions governed the resulting calculation. Included project memory was confined to the manager's versioned packet. The four dated collaboration read receipts are adjacent to this file under the energy assignment.

| Path | SHA-256 |
| --- | --- |
| `SOUL.md` | `ee4109fff6b218fd2005afc3151cc02120f32fbf96a228b7a009df303de23148` |
| `Roles/physics-mathematics-researcher/AGENTS.md` | `b590530fb22adb5adf924ad392b70a96a65132378ff6a8cb9b724b451a7f1c43` |
| `Roles/physics-mathematics-researcher/ROLE.md` | `8aa91cd7eac369a99368ee8e13b9a5390ebbed1819061ce082bc462d0e3bad21` |
| `SPECS.md` | `a13c292c793179599e8a5b1b9facdab3211ad392af3679db42fb3301db966dfd` |
| `Policies/physics-research.md` | `7bcb0f4306e8769a495705360cb598e4806d0dc61dd65e50d627ef1932cc1ddd` |
| `Policies/physics-publication.md` | `c00502e3d030900acf6f1a238f646537ad39c3ec903c7eaee6bf18617e78311c` |
| `Policies/agent-markdown.md` | `86f38a63c65c22fd008236bbd218febebbd4296c1663a1ae0b7fa63d7af9a147` |
| `.agents/skills/collaborate/SKILL.md` | `3fed8d8e86b52d3796f460ae1b11905b487046061e56e8a9f8a5ffbe70a7fc77` |
| `.agents/skills/communication/SKILL.md` | `02823c1f944f1a923bc1c0311adaca1ca9de60e355c454faa51fe9db35214cda` |
| `.agents/skills/communication-physics-writing/SKILL.md` | `867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87` |
| `.agents/skills/communication-physics-writing/references/lean-typst-publication.md` | `dc09793361d7dc7787eeb019718beabe3796bda513a35cd29530abb8b5aabc8d` |
| `.agents/skills/communication-physics-writing/references/human-readable-v2.md` | `e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c` |
| `.agents/skills/communication-physics-writing/references/human-readable-packets-v2.md` | `4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c` |
| `docs/physics-workflow.md` | `b02636303716c1cc84f81773e903e715ae6dc86182dcf49f766f36cd8fcbece5` |
| `Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/board_policy.json` | `d0d7b6438f279353c22cf8b768aaf6ced454094f467cc9753af72a764f91074e` |
| `Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/frozen_memory.json` | `e802705dd2c2621dde767b2f6f6b5eee06a3dd1f9b9822c0d692cc3c30cc1208` |
| `Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/baseline_0818917bf44949e61f00637e0cd9385b2c943229edbdfeaa5d3ef259caeacbc3.json` | `0818917bf44949e61f00637e0cd9385b2c943229edbdfeaa5d3ef259caeacbc3` |
| `Verification/shared-shear-cone/TASK-20261125-983700C7/manager/question.md` | `6c18962d0efaec6d2198aeef559822548195c10163fa85555e6acfdbf4e374de` |
