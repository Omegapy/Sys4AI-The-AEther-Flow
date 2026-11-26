# Physical comparison of the stress candidate

**Passed.** The [full physical assessment](comparison.typ) and [two-page PDF](comparison.pdf) compare the registered stress solution and the qualified eight-page article with the [previously sealed physical derivation](first.typ). The matched support treatment, independently prepared signals, short-time admissible domain, two material changes and geometric limits meet the physical criteria. No material objection remains. The [verdict](verdict.json) binds those findings to the exact source, PDF and candidate ID.

The source-only assessment was secured before either current solution was opened. This native instance then read its assigned stress solution and qualified article after its exact input rebind. No other first verdict, mathematical comparison, geometric comparison or reader reconstruction informed this disposition. The common native context exposed the proposed identities and historical controls before both stages.

I reopened all eight PDF pages and inspected the matching Typst. Their physics is identical to the registered source. The single source-line difference changes PDF author metadata. The separate [comparison checker](comparison_controls.py) compared the registered candidate’s nominal traction derivative against my [original rank-one Hessian code](physical_controls.py) in the material and laboratory frames. It matched all entries in 72 matrices in each frame and all 24 nominal stresses, with zero exact residual throughout. I also checked 18 signed uniaxial mixture differences across three positive material parameter triples. I separately reran the complete nominal-stress checker and observed its stated resting, deformed, volume and Doppler controls pass.

For a rerun from the project root, use the project Python with the two exact evaluator paths. The comparison script checks both input digests before importing them.

```sh
.venv/bin/python -B Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/physical/comparison_controls.py Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/physical/physical_controls.py Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/stress/stress_check.py
```

The article’s optional readout clarification is that a nonzero derivative of the profile distinguishes longitudinal dilation from a transverse null at the sampling event. The formula on page 5 already includes this dependence. The signed physical verdict applies to infinitesimal waves, independently supported backgrounds and stated short times.

## Versions and scope

- registered solution — `Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/first_stress.typ`, `d1e03b2f752a71894f386aa96196545839dd0df1d8cab54eb77ec6e07d3aa76d`
- qualified article source — `Verification/shared-shear-cone/TASK-20261125-983700C7/work/prepress/note.typ`, `724feb27b62b011ed358065494a0b208e86d13343ba4fa0d13c4a2aee86d3b6d`
- qualified article PDF — `Verification/shared-shear-cone/TASK-20261125-983700C7/work/prepress/note.pdf`, `0ee01519b0d41f933119240d7f67ac6eef6c3f35bab3aaa2bbd4f7ca0932d089`
- qualified delivery record — `Verification/shared-shear-cone/TASK-20261125-983700C7/work/prepress/delivery.json`, `6056766a45f1e70f91f89219b0eeaf8fa2dc1a817162946f289ae7a58dd54bfa`
- frozen comparison inputs — `Verification/shared-shear-cone/TASK-20261125-983700C7/manager/physical-candidate-comparison-inputs.json`, `8069d3d4232c0b33317feed19e33eda15988140cfb44509c8fe0d80a56309b2d`
- original physical first return — `Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/physical/first.typ`, `c494303a4a67c3baaafcc01938b7f70fa1d111ee9b52761c86b6407465826284`
- [comparison.typ](comparison.typ) — `38f696f34ad4070f5864c5724203aa0c9bc456b66466473607eb78a10ec132e9`
- [comparison.pdf](comparison.pdf) — `86b65e9ac011f341d658a3202e04407cb7d1f09734bf21ee74c4411866b6c8ae`
- [comparison_controls.py](comparison_controls.py) — `0573d573480787ccf59fe7b7f9f65c987ba14931d7a60981488ab5af97f8a9fd`
- [verdict.json](verdict.json) — `bd6731557ebeeb82607cb3ab9c41f7f6715785f833d25955b6569efc9cac5252`

The review used the role and complete scientific-writing chain recorded in the [first-return record](first.md). The first-comparison PDF was compiled with the same local Typst 0.15.1 and opened page by page. The bibliography check confirmed the cited Kato publication metadata and the published simple-shear and effective-field research contexts. [Kato’s publisher record](https://link.springer.com/article/10.1007/BF00280740) · [Chen, Chang and Qin](https://arxiv.org/abs/1704.03841) · [Barceló, Liberati and Visser](https://arxiv.org/abs/gr-qc/0111059)
