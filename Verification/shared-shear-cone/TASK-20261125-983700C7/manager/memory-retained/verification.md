# Reproducing the elastic controls

Run the following command from the folder containing this file. The standalone verifier uses exact fractions and the Python standard library. It contains the complete nominal-stress and directional-energy calculations and their test inputs. [Program](verify.py) · [Article, pp. 2–8](note.pdf)

```sh
python3 -B verify.py
```

The nominal route differentiates the reference traction and contracts its derivative on $p\otimes\xi$. It retains the initial stress of the quadratic Green-strain law and differentiates the additive law's cofactor minors. The energy route expands Green strain and the determinant, replacing one and two columns of $F$ to obtain the coefficients of $s$ and $s^2$ in $\det(F+sH)$. Polarization recovers every matrix entry from the second directional energy variation. In the current frame it applies the increment $H=(p\otimes n)F$ and divides energy curvature by $J$. Each route separately evaluates analytic derivatives of the logarithmic volume energy. [Original nominal route](../../../Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/stress/stress_check.py) · [Original energy route](../../../Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/energy/energy_check.py)

## Exact inputs and observations

Use $K=\mu=\rho_0=1$, $\epsilon=1/256$ and $\zeta_*=1$. The five gradients are the identity, axial extension and compression by $1\pm\epsilon$, simple shear $I+\epsilon e_1\otimes e_2$, and unequal stretch $\mathrm{diag}(1+\epsilon,1-\epsilon,1)$. Each uses the three Cartesian normals and the oblique normals $(3,4,0)/5$ and $(2,-1,2)/3$. The four laws are additive, old, mixture at $\eta=1/1024$, and additive with the quartic volume term. For each normal the material covector is $\xi=F^{\mathsf T}n$ and the current mass density is $\rho_c=\rho_0/J$.

| Check | Observed result |
| --- | --- |
| Independent full acoustic matrices | 100 material and 100 current $3\times3$ matrices, 1,800 entries in total, with exact residual zero. All 100 density conversions and 50 additive transverse-projector and longitudinal-mode checks passed. |
| Rest and admissibility | All four stresses vanished at rest and both derivations matched the full $9\times9$ resting tangent. Fifteen full determinant-adjusted Hessians agreed. Their largest squared Frobenius defect was $72352169/38654705664<1/16$. The straight-path bounds of p. 8 passed. |
| Axial squared-speed difference, in order $\eta=0,1/1024,1$ | Extension gave $0,\ 513/67108864,\ 513/65536$. Compression gave $0,\ -511/67108864,\ -511/65536$. The nominal holding tractions also matched both laws' axial formulas. |
| Quartic volume change at fixed axial extension | The shear shift was zero. The longitudinal squared-speed shift was $198147/1073741824$. |
| Oblique simple shear | Both transverse preparations had squared speed $1644553/1638400$. At unit profile slope their volume readouts were $0,0$, compared with $1$ for the longitudinal preparation. |
| Translating simple shear, $v=(1/8,-1/7,1/9)$ | The advection term for $(3,4,0)/5$ was $-11/280$. Material and lab characteristic polynomials agreed. On a second exactly null covector, omitting advection produced the nonzero residual $-857025/3211264$. |
| Outside-domain controls | At $F=I/2$ the old shear stiffness was $-7/8$. A separate trial with $J=2$, $K=1/3$, $\mu=1$ gave $g''=-1/12$, which fails the paper's sufficient volume-derivative condition. |

The delivered file has SHA-256 `9befaeb632731df0b7c6fb1b124dd224b1ebf9655ba7145e987a7c37d4619a55`. The implementation ran with Python 3.12.13 from the project root using `.venv/bin/python -B Research/Problems/shared-shear-cone/verify.py`, from this folder using the same interpreter with `-B verify.py`, and from a fresh directory containing only an exact copy of that file. All three returned exit code 0 with identical output. A separate run counted 474 calls to the nominal tangent and 2,109 to the energy curvature. Adding a squared-gradient term to the energy route in a disposable copy caused exit code 1 and located the first discrepancy at entry $(1,1)$ of the resting additive Hessian. [Commands, output, hashes and failure observation](../../../Verification/shared-shear-cone/TASK-20261125-983700C7/work/integrator/executions.json)

Two earlier cross-checks exercised the original archived programs over wider parameter sets. One compared 504 material and 504 current matrices and performed 252 transverse-projector checks. The other compared 120 full tangents, covering 9,720 entries, plus 720 material matrices and 240 current matrices with density conversions. These are separate runs with their own inputs. [Matrix comparison](../../../Verification/shared-shear-cone/TASK-20261125-983700C7/manager/exact-matrix-comparison.json) · [Full tangent comparison](../../../Verification/shared-shear-cone/TASK-20261125-983700C7/manager/full-tangent-readback.json)

Finite rational samples can expose a missing term, incorrect sign or erroneous change of frame. The proof for every normal in a genuine open deformation neighborhood uses the analytic tensor identities, uniform spectral bound and compatible evolution in the paper. The curvature conclusion uses the exact inverse-placement pullback and conformal invariance of the Weyl tensor. [Paper](note.pdf) · [Interpretation and limits](scientific-finding.md)
