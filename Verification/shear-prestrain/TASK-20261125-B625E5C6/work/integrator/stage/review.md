# Scientific review of the prestrain result

The mathematical and physical assessors both accepted the four-page primary candidate on its stated interval. Each had already sealed a derivation from the fixed energy and common question. The later comparisons checked the same Typst source and PDF. A separate senior reviewer reconciled the interval choices and recommended carrying the article forward byte-for-byte. The Task manager accepted that version under `scientific_acceptance`. [Senior synthesis](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/science_synthesis.md) · [Checked candidate delivery](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/prepress_result.json)

## How the comparisons were made

The primary author differentiated $P(F)=FS(F)$. The mathematical assessor began with the second variation of the scalar energy on a rank-one perturbation, polarized the result and derived the spectrum. The physical assessor reconstructed the compatible wave experiment, including support forces, polarization and dilation. The independent energy calculation recovered the prestress contribution from the second variation of the Green strain. A direct comparison of the original stress and energy programs then gave identical full matrices on all 36 coefficient-determining inputs. [Frozen source and question history](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/first-return-index.json) · [Exact comparison](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/cross-calculation.json)

All three native authors used the same model and reasoning setting, the same source, and the earlier resting result. Their inherited project context included expectations about axial equality and oblique volume mixing. The frozen question supplied neither the candidate matrix nor a factorization. The two assessors preserved their first returns before receiving the primary candidate. Each then wrote its comparison without consulting the other's verdict. The separation establishes distinct derivation and implementation routes within that shared context. [Common question](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/question.md) · [Comparison record](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/comparison-inspection.json)

| Reviewed object | SHA-256 |
| --- | --- |
| [Primary first derivation](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/first_primary.md) | `8284a18f12164a86de0e697c679ac530c2c84f8035f2db528042e2bdfc9410e5` |
| [Mathematical first derivation](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/first_math.md) | `10260f89dd533d71484639ab93e318e0d05235c67b94b19821a3aaec58f454b6` |
| [Physical first derivation](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/first_physical.md) | `860958e5d5294639db6accf001d305e9a86d5af1ba614cec9bbed509faad7fa5` |
| [Reviewed Typst source](note.typ) | `82af461fb0c1aeb8ce67be9adc3cd11cb6a285006fbdd06eacde3a4d67f5b8c8` |
| [Reviewed four-page PDF](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/work/prepress/note.pdf) | `10f16ce91d8c90fa030751c9a176d16f20fa10ba959a8cd5272a9f5668ab8e95` |
| [Mathematical comparison](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/comparison_math.md) | `f7d49f65d7a8fc8ae84c829918948bb5ffca345ee03b8755abb96bc3c35d1c8e` |
| [Physical comparison](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/comparison_physical.md) | `c60b2f113885c80b0fd295971d6a7cb94e0535e8ae060039e2b2b44bc48941ca` |
| [Senior adjudication](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/science_synthesis.md) | `128ff006c3429d799f002d9b9535a85b7db04b0a559660107fbb98f23a97f1b5` |

## What the senior reviewer resolved

The three authors used different sufficient radii for $d=\lambda^2-1$. Let $a=K+\mu/3$, $\ell=K-2\mu/3$, $L=a+\mu$, $m=\min(\mu,a)$ and $C=L/2+\mu+2a$. Each independent derivation applied its own estimate consistently.

| Derivation | Sufficient radius for $\lvert d\rvert$ |
| --- | --- |
| Primary, used for the article and its scientific finding | $\min(1/2,\ m/[4(L/2+3\max(3K,2\mu))])$ |
| Mathematical first assessment | $\min(1/2,\ m/[4(5\lvert\ell\rvert+6\mu)])$ |
| Physical first assessment | $\min(1/2,\ \mu/(2C),\ a/(4C))$ |

At $K=5/3,\mu=1$, the physical radius is $1/13$ and the primary radius is $1/66$. The original physical assessor's $\lambda=0.99,1.01$ examples lie inside the first radius but outside the second. The assessor and senior repeated ten physical checks at $\lambda=400/401,401/400$ inside both. The mathematical assessor's near-rest probes lie inside their assigned intervals. The wider acoustic window suggested in the requirements guarantees a positive lower bound and a gap. The nonlinear local-evolution argument in the article uses the primary window. [Bound comparison](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/analytical-readback.md) · [Senior reruns](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/work/senior/verification.json)

The determinant, the sign in each direction and the exclusion of an additional quadratic factor agreed across approaches. The physical check of the roots also identifies the zero-dilation azimuthal mode and the two volume-carrying oblique meridional modes. Page 3's speed-conversion factor $5/\sqrt{9/\lambda^2+16}$ belongs to its displayed oblique normal. The general conversion is $1/|F_0^{-\mathsf T}n|$. Neither assessor requested a change to the candidate equations. No material scientific objection remained when the manager accepted the synthesis. [Exact-version dispositions](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/work/senior/dispositions.json)

The evidence supports an analytic and computational result for this supported elastic family. The local PDF review checked readability, the direction table, equations, references and version identity on all four pages. The original study used no material measurements, independent matter sectors or formal proof checker. [Candidate page observations](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/work/prepress/all-pages.json) · [Scientific finding](scientific-finding.md)
