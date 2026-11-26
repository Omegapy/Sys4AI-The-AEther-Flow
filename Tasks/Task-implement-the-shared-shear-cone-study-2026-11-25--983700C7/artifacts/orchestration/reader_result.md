# Independent reader’s final-edition addendum

I reconstructed the eight-page public article and checked the two evidence routes missing from my first reading. The local predecessor supplies the historical argument, and the project interpreter reproduces the reported calculations. The literal command in an unactivated shell selected an older, unsupported Python on this machine. [Final three-page reader report](final-reconstruction.pdf) · [Editable report](final-reconstruction.typ)

## Reading sequence and scope

I am the original reader, `/root/shared_cone_manager/reader`, assigned as `reader` to `TASK-20261125-983700C7`, execution `EXEC-SHARED-SHEAR-CONE`, generation 1, with the `physics-researcher` role. The final input handoff committed at Task revision 77 before the native follow-up. The reading baseline is `b1d29f2efdbb39d466aa09a3bde2fffc22c12f637d88be3214e3b0d83b2b4166`. The first independent reading was sealed at 22:18:00 MST on 25 November 2026. The new reading began at 2026-11-25T23:25:22-07:00. I examined all eight final rendered pages, the editable article and its bibliography, alongside my original first account and the graduate-level reader profile. The writing and review instruction versions are in [the initial exposure record](context.md).

I froze the article-only account at 2026-11-25T23:26:40-07:00, before the first supplementary source access at 2026-11-25T23:26:48-07:00. Its working Typst prefix was 8,611 bytes with SHA-256 `521720b4e5c41c13e2d89846168b8711a02c6d2c55faaed2d44e773816c2e628`. Typesetting inserted a missing multiplication space between J and g in an inline stiffness, and copyediting changed one sentence break. The displayed longitudinal increment was already explicitly grouped. Only the subsequent third page reports looking up the cited paths or running the verifier. I inspected the three final report pages and the separate equation crop. Handoff time was 2026-11-25T23:32:32-07:00.

The shared project history had disclosed the original expected formulas and the previous study’s result. The new assignment identified the source-navigation changes and the ambiguity in my first report. I preserved that report and the original article version record. The final reading preceded my later link checks. I used file existence and hashes to verify access to the current authors’ work without consulting rival or reviewer arguments to construct my reading.

## Reading results

1. **Pages 1–3.** The article supplies the field, clock, rulers, positive parameters, two energies, full resting calibration, different holding tractions and three-component incremental stresses. In the additive law, contraction of the cofactor derivative along a rank-one gradient eliminates its stress term. The remaining acoustic stiffness is scalar on a two-dimensional plane. The third branch is separated by a volume-law term. The final page 3 adds the predecessor’s relative path and pages for the old-law comparison.
2. **Pages 4–5.** The compatible determinant correction leaves bulk evolution invariant and furnishes a positive Hessian near rest. Continuity, an explicit defect bound and local symmetric-hyperbolic evolution justify the admitted states and readout interval. The rank-two projector and orthogonal preparation signals establish operational shear degeneracy. The mixture splits it under the specified nonzero axial strains. Changing only the calibrated volume energy preserves it.
3. **Pages 6–8.** The moving-frame frequency and reference covector follow from one phase form. A compatible placement preserves the flat representative’s zero curvature. A positive scalar calibrated by an independent density can produce Ricci curvature while keeping Weyl curvature zero. The source-level question concerns another genuinely independent field and dynamical structure beyond the conformal class. Page 7 adds the local replay command and adjacent review index. Page 8 certifies the connecting paths for the numerical example. The named PDE result, Sobolev embedding and conformal curvature laws are the declared mathematical prerequisites.

**Correction to my earlier report.** On page 3 of the scientific article, the current acoustic matrix acts with stiffness `q_T` on a unit transverse vector and `q_T + J g″(J)` on the normal. Division by `ρ₀/J` gives the squared-speed difference `J² g″(J) / ρ₀`. Page 1 of my addendum explicitly typesets `frac(J^2 g''(J),rho_0)`. I inspected the numerator’s J², both derivative marks, the complete parenthesized J, the fraction bar and the denominator ρ₀. [Equation crop](final-increment-crop.png)

The crop comes directly from page 1 of the reader PDF at 3.8 pixels per PDF point. Its rectangle is `[177.48, 638.828857421875, 434.52, 679.8036499023438]` in PDF points and its dimensions are 978 × 157 pixels.

## Navigation and replay after the reading

**Historical proof.** From the article’s folder I opened `../shear-prestrain/note.pdf`, pages 2–3. Page 2 gives a two-sided admitted interval, the azimuthal eigenvalue and the separated in-plane roots. Page 3 computes the product of those roots, giving the sign of the in-plane shear shift and its axial zeros. Its table and projector calculation cover the oblique dilation caveat. This resolves my first account’s predecessor-source question.

**Checker.** My working directory was `Research/Problems/shared-shear-cone`. The initial plain `python3 -B verify.py` in an unactivated shell selected `/usr/bin/python3` (Python 3.9.6) and exited 1 at line 52 with `TypeError: zip() takes no keyword arguments`. The unchanged program first line declares Python 3.10+. Its neighboring `verification.md`, lines 23–25, identifies the tested 3.12.13 project interpreter and gives its explicit command. In a fresh shell opened in the same folder, I ran the following.

```sh
source ../../../.venv/bin/activate
python3 -B verify.py
```

Python 3.12.13 ran the printed command with exit 0 at 2026-11-25T23:29:18-0700. The direct invocation `../../../.venv/bin/python -B verify.py` from that folder also exited 0 at 2026-11-25T23:29:28-0700. These two complete stdout streams were byte-identical with SHA-256 `5d47365037559f6673f76f1f5b78f2560f428b5a3661cbebe16d46a69c93451a`, and both stderr streams were empty. The PDF alone does not state the version minimum. An older default requires selecting a supported Python before running the one-line command. The local instructions and installed interpreter supported recovery without revising a physical premise. The verified controls gave the following output.

```text
Nominal stress vs energy curvature: 100 material and 100 current 3x3 matrices; 1800 entries, exact residual 0.
Density conversions: 100; transverse projectors and longitudinal eigenvectors: 50.
Rest: 4 zero stresses and full 9x9 Hessians. Common domain: 15 full adjusted Hessians; maximum squared Frobenius defect 72352169/38654705664 < 1/16.
Axial squared-speed splits (eta = 0, 1/1024, 1):
  extension: 0, 513/67108864, 513/65536
  compression: 0, -511/67108864, -511/65536
Volume quartic at fixed extension: shear shift 0; longitudinal squared-speed shift 198147/1073741824.
Oblique simple shear: common squared speed 1644553/1638400; first volume readouts 0, 0, 1 at unit profile slope.
Moving frame: oblique advection -11/280; both characteristics agree; null-trial residual without advection -857025/3211264.
Outside the certified domain: old shear stiffness -7/8; separate volume derivative -1/12.
All exact controls passed.
```

**Derivation and review records.** From the neighboring `review.md`, lines 7–10, I resolved the two independently authored derivations and the mathematical, physical and geometric comparison destinations as regular local files, then checked their SHA-256 values. I checked navigation and version identity. The assigned technical reviewer and Task owner retain responsibility for the scientific and delivery judgments recorded there. At the time of that access, final links on line 24 for this cover, subsequent final technical fidelity and final delivery were prospective. The derivations and comparison destinations named below were present.

## Versions inspected

| File or exact destination | SHA-256 |
| --- | --- |
| [Final assignment packet](../../manager/reader-final-edition-inputs.json) | `e11a92a05bfef0f81934e8419f94266cdd18a379a7a2a75f40b86ded46d5d59c` |
| [Final reading brief](../../manager/final-reading-brief.md) | `ccc0375c3c86fd3d0ca48cad0d5d1de8323c7a84511cb18b1a569818e7a67fac` |
| [Reader profile](../../manager/reader-profile.json) | `20509c145873186312fdd132f59eb1185862e0e27ff370b2a3dbddabc019a83d` |
| [Final scientific source](../../../../../Research/Problems/shared-shear-cone/note.typ) | `e54c5abf715ffdc7550d664082e539ccf179b71703896931340ccde409fe782d` |
| [Final article PDF, eight pages](../../../../../Research/Problems/shared-shear-cone/note.pdf) | `dc4f5dbf70647910180b24ce3eb9d18658a096c0701a708321abe65131a38a2d` |
| [Bibliography](../../../../../Research/Problems/shared-shear-cone/references.bib) | `ec60769fba9eb9cfa72039f9f2093e648b70b778f59cca8a6acea952768d4bd4` |
| [Original first account](reconstruction.md) | `c7e4625e0d63b0aa774a686e4c9aedd3bcf5922d985671835d13578fd8ee6d20` |
| [Original first-account PDF](reconstruction.pdf) | `db7c1a75816b3d82b0445f6ee99ecc8d1eaa23c53ca61797eaded9b1c05d6a8e` |
| [Older uniaxial article, pages 2–3](../../../../../Research/Problems/shear-prestrain/note.pdf) | `10f16ce91d8c90fa030751c9a176d16f20fa10ba959a8cd5272a9f5668ab8e95` |
| [Standalone program](../../../../../Research/Problems/shared-shear-cone/verify.py) | `9befaeb632731df0b7c6fb1b124dd224b1ebf9655ba7145e987a7c37d4619a55` |
| [Replay instructions](../../../../../Research/Problems/shared-shear-cone/verification.md) | `25dac876bad2ec161a66b36f17d5cbe461e1793a503b912aab2d3b0d78c284de` |
| [Review index](../../../../../Research/Problems/shared-shear-cone/review.md) | `8ce1790c9c705975b12f776a63ae6bfc146ae0c2915ddc68fbd900f9132df08a` |
| [Stress derivation](../../../../../Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/stress/first.pdf) | `1007b54dcd46cf3d5b9450640a077fbfb1464566b7d58776927181065f22e900` |
| [Physical comparison](../../../../../Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/physical/comparison.pdf) | `86b65e9ac011f341d658a3202e04407cb7d1f09734bf21ee74c4411866b6c8ae` |
| [Energy derivation](../../../../../Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/energy/first.pdf) | `ba3dae24568d2b4d91019acc695c54f036debc065a5a883daffc839122f0caea` |
| [Mathematical comparison](../../../../../Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/energy/comparison.pdf) | `7cc6c139ad4017646c574e75876d8416f32c47644963440a1c641977ddb3aabf` |
| [Geometric comparison](../../../../../Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7/artifacts/orchestration/work/geometry/comparison.pdf) | `ec976738fedd64f1ed24bba1ac16355764dd9beacbb946f9fc13ca3fefcd732d` |
| [Final reader report, Typst](final-reconstruction.typ) | `7b71211243aadaabc097c49b071b8170f8638a742f8c6e848ab196f29551ca6c` |
| [Final reader report, three-page PDF](final-reconstruction.pdf) | `c17269b322ec4787e5377173238440bd5774f86aa8a6fc19ac46840af83d3ae9` |
| [Rendered longitudinal increment](final-increment-crop.png) | `5ce5f4b06c6dd0fe65ff503caa7c724c9e6ae0c52fb3c2ffd52580fa8b32bc57` |

Four fresh board observations returned zero unread items and zero remaining. The first attempted start read returned `COLLAB_STALE` during a Task revision change. Reopening the bound board produced the successful start receipt.

- [final-start](checkpoint-final-start.json) `d446d03a5895820ce7f49053218a8fcd504da4749526c6fb2db06591ae9ad1ca`
- [final-interface](checkpoint-final-interface.json) `57a8ffb2b253aebd004daf1482d946d78b60c7b8aa5f8442381b469e8e55a9a3`
- [final-candidate](checkpoint-final-candidate.json) `67eb14dea40eeb0693ce82f76b2c1e01a0f1490a222374ae8a6c1ebe2cd18a22`
- [final-handoff](checkpoint-final-handoff.json) `a96da075bd8e85582f1be01de96094c15363e5a200f263702f2ca4009f2070c1`
