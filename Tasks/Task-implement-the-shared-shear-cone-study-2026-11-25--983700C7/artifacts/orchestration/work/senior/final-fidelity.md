# Final technical-fidelity review

**Passed, 25 November 2026, Mountain time.** The qualified eight-page article and the dated final reader account agree on the physical branches, the two constitutive variations and the geometric limit. The corrected reader fraction is printed correctly. Both new paper-relative directions lead to their intended scientific evidence. The verifier requires Python 3.10 or later and ran successfully with the project’s Python 3.12.13. [Two-page review](final-fidelity.pdf) · [Editable source](final-fidelity.typ)

I performed the review as `/root/shared_cone_manager/senior`, the distinct physics, mathematics and philosophy reviewer for `TASK-20261125-983700C7`, execution `EXEC-SHARED-SHEAR-CONE`, generation 1. I received the 76-item final input binding at revision 79. All 76 hashes matched. The same scientific reader produced the original first and the dated addendum. The first account preceded other assessors' opinions. For the final addendum, the reader recorded finishing the paper-only reconstruction at 23:26:40 MST before following the sources at 23:26:48. The reader and the scientific participants had inherited prior predictions. I received their evidence after their returns. [Final reader account](../../../../../../Verification/shared-shear-cone/TASK-20261125-983700C7/work/reader/final-reconstruction.md) · [Original reading](../../../../../../Verification/shared-shear-cone/TASK-20261125-983700C7/work/reader/reconstruction.pdf) · [Scientific synthesis](synthesis-r2.md)

## The printed longitudinal fraction

For a unit current wavefront normal $n$, the material covector is $F^{\mathsf T}n$, the current mass density is $\rho_0/J$, and the extra stiffness of the normal line above its transverse plane is $Jg''(J)$. Division gives

$$
c_L^2-c_T^2=\frac{J^2g''(J)}{\rho_0}.
$$

Here $J=\det F>0$ is dimensionless, the volume law has pressure units, and the quotient has squared-speed units. In the admitted open set $g''(J)>(K+\mu/3)/2>0$, so the longitudinal branch is separated above both shears. I inspected the exponent, both prime marks, the complete parenthesized argument, the fraction bar, and the subscript zero in both PDFs. I reproduced the original reader's 978 × 157 crop byte-for-byte from page 1 with scale 3.8 pixels per PDF point. Page 3 of the final article gives the same formula. This resolves the defective typography in the preserved first reader PDF. [Final paper equation](renders/final-fidelity-article-fraction.png) · [Final reader equation](../../../../../../Verification/shared-shear-cone/TASK-20261125-983700C7/work/reader/final-increment-crop.png) · [Original fidelity finding](fidelity.md)

## The two evidence directions

1. **Article p. 3.** I followed `../shear-prestrain/note.pdf` from the final note’s location. Page 2 of that four-page paper gives the two-sided strain interval, in-plane block and positive upper shifted root. Page 3 uses the product of the two shifted roots to derive the sign of the lower shift at each nonaxial normal. Its sign reverses between extension and compression. The axial degeneracy and oblique meridional volume coupling have the scope stated in the new article. [Prior proof, pp. 2–3](../../../../../../Research/Problems/shear-prestrain/note.pdf)
2. **Article p. 7.** The public `review.md` leads to the complete original stress and energy derivations, both editable sources and calculators, the energy author's comparison, and the separate physical and geometric comparisons. I resolved those destinations and recorded their hashes. The implemented article differs from the qualified prepress source by exactly the accepted two-hunk navigation patch. I rendered the eight final pages and the previous edition under the same profile. Only pp. 3 and 7 changed. The bibliography is byte-identical. [Final review index](../../../../../../Research/Problems/shared-shear-cone/review.md) · [Article diff](article-edits.patch) · [Qualified all-page observations](../../../../../../Verification/shared-shear-cone/TASK-20261125-983700C7/work/build/all-pages.json)

## Exact program and interpretation

I read both code paths. The nominal route contracts the derivative of the physical first Piola stress. The independent energy route expands the Green strain and determinant, then polarizes its second variation on displacement, including cross terms. The old-law prestress survives in both. The public file calculates its current energy curvature on the transformed gradient and converts both mass and stiffness. I ran the released program from the project root, directly from the note's folder, after activating its environment in that folder, and as the only file in a clean directory. All four supported runs returned identical output, SHA-256 `5d47365037559f6673f76f1f5b78f2560f428b5a3661cbebe16d46a69c93451a`. [Released verifier](../../../../../../Research/Problems/shared-shear-cone/verify.py) · [Reproduction guide](../../../../../../Research/Problems/shared-shear-cone/verification.md) · [Run and link checks](final-fidelity-readback.json)

At $K=\mu=\rho_0=1$ and strain increment $1/256$, the verifier matched 100 material plus 100 current matrices, 1,800 exact entries, 100 density conversions and 50 full projector/longitudinal checks. The low-admixture axial squared-speed differences were $513/67108864$ and $-511/67108864$. The quartic change at fixed extension gave zero shear shift and longitudinal shift $198147/1073741824$. The moving null trial detected missing advection. In separate outside-domain tests the old shear stiffness was $-7/8$ and the additive volume derivative was $-1/12$. The latter fails the sufficient gap condition. The five-state path estimates, full-state neighborhood and curvature obstruction have their separate analytic arguments in the paper. [Article, pp. 3–8](../../../../../../Research/Problems/shared-shear-cone/note.pdf)

The unactivated system Python on this Mac was 3.9.6 and exited 1 at `zip(..., strict=True)`. The program and local reading guide declare Python 3.10 or later. On the supported project Python 3.12.13 the printed `python3 -B verify.py` succeeded after environment activation. From the note directory, `../../../.venv/bin/python -B verify.py` gives the same result directly. The older interpreter limitation is disclosed in the final reader account. [Reader’s run](../../../../../../Verification/shared-shear-cone/TASK-20261125-983700C7/work/reader/final-reconstruction.pdf) · [Local instructions](../../../../../../Research/Problems/shared-shear-cone/README.md)

## Edition and disposition

| Reviewed item | SHA-256 |
| --- | --- |
| Final article source | `e54c5abf715ffdc7550d664082e539ccf179b71703896931340ccde409fe782d` |
| Qualified final article PDF | `dc4f5dbf70647910180b24ce3eb9d18658a096c0701a708321abe65131a38a2d` |
| Article bibliography | `ec60769fba9eb9cfa72039f9f2093e648b70b778f59cca8a6acea952768d4bd4` |
| Dated reader source | `7b71211243aadaabc097c49b071b8170f8638a742f8c6e848ab196f29551ca6c` |
| Dated reader PDF | `c17269b322ec4787e5377173238440bd5774f86aa8a6fc19ac46840af83d3ae9` |
| Original reader crop reproduced from the dated PDF | `5ce5f4b06c6dd0fe65ff503caa7c724c9e6ae0c52fb3c2ffd52580fa8b32bc57` |
| Standalone dual-route verifier | `9befaeb632731df0b7c6fb1b124dd224b1ebf9655ba7145e987a7c37d4619a55` |

I inspected all eight article pages and all three final reader pages. The four new board checkpoints and the senior snapshot had zero pending material items. No scientific or reader defect remains at these versions. The claims concern local compatible elastic waves on the admitted states. The cone admits a flat representative and all its smooth positive rescalings have zero Weyl tensor. A second field, an independently calibrated physical density, and source dynamics for a different conformal class remain open. The work provides analytical derivations and finite exact computation. Its record carries no experimental or new formal-kernel verification. The publication owner completes its delivery record after this handoff. [Final reading package](../../../../../../Verification/shared-shear-cone/TASK-20261125-983700C7/work/build/stage-result.json) · [Final assessment](board-final-fidelity-disposition.json) · [Four checks and exact evidence](final-fidelity-readback.json)
