# Polarized light fronts across a Ricci rank change in affine gravity

Two affine source laws reproduce the same expanding magnetized spacetime. A single comoving receiver can distinguish them by the order in which the leading fronts of two polarizations intersect its worldline. This local calculation uses a rolling scalar of specified normalization to label emission and reception. The complete argument, hypotheses, finite error bound and physical limits are in the [paper](note.pdf). Edition R3 corrects the fixed-coordinate Maxwell stress in section 7 and retains the two optical sheets, calibrated arrival coefficients and finite interval.

## Reading order

1. Open the [one-part paper](note.pdf). Sections 1–3 define the two actions and the shared solution. Sections 4–7 identify their constrained physical modes and the possibility of amplitude exchange. Sections 8–10 derive the two reception events, establish the interval and explain clock calibration. Sections 11–12 state the finite formal proof and the limits for the original ontology. The [reader profile](reader-profile.json) gives the assumed background.
2. To locate a finding, use the [claim map](claim-map.json). Each of the ten accepted claims names a printed section and page, an exact passage in the [editable source](note.typ), its premises, its limits and a package-relative calculation or proof. The six works cited in the paper appear in its reference list and [bibliography](references.bib).
3. To inspect the calculations, run the commands below. The [program index](arithmetic/replays.json) pairs each producer's unchanged script with its expected output and identifies the producer's purpose. The R3 index retains the eleven original programs and adds seven controls released after the R2 reading. The [volume-time enclosure derivation](evidence/volume-time-bounds.md) explains the analytic tail and inversion bounds used for the finite samples.
4. The [signed scientific clarification](evidence/stress/clarification.pdf) derives the complete covariant plus stress. Its [editable source](evidence/stress/clarification.typ), [scientific disposition](evidence/stress/scientific-disposition.json) and [author response to findings F1–F6](reader-findings.json) identify the corrected scientific scope. The optional volume-time proof uses analytic fixed points, a holomorphic square-root branch and Cauchy estimates. The real-interval inequality on page 9 uses ordinary real calculus.
5. For the evidence history, open the [research and verification guide](verification.md). The [file inventory](files.json) lists the package-relative role and SHA-256 of every other distributed file. The frozen edition descriptor held by the study owner additionally authenticates the inventory itself.

## Arithmetic replay

Python 3.11 or later runs the ordinary computations with the standard library. The driver finds its inputs relative to its own path. The following commands are shown in the extracted study folder. An absolute path to the script works from any other directory.

```sh
python3 -I -B verify.py
```

The ten standard-library programs check the affine variation, four degree-28 certified emissions, the optical constraint system, the independent proper-time enclosures and the improved analytic error bound, together with the director's degree-32 volume-time enclosures. The new controls also cover the reader’s fixed-curvature coefficients, scalar and derivative bounds and the senior’s 504 rational stress cases. The driver separately checks an on-shell oblique field, two nonzero off-shell determinants, and the failure obtained by changing its frequency or permittivity. It also checks the full-interval deficit against rational coefficient bounds. The endpoint interval has lower and upper values 0.433531624623971144892 and 0.433531624623971144895.

With SymPy 1.14.0 available in the selected interpreter, include the eight symbolic checks. These cover the transport and receiver jets, the two-chart curvature response, the director’s prior ray and stress work and four full fixed-coordinate variations from the manager, director and technical reviewer. With the pinned package already cached in uv, the second command supplies that environment offline.

```sh
python3 -I -B verify.py --symbolic
uv run --offline --with sympy==1.14.0 python -I -B verify.py --symbolic
```

The driver verifies each program and expected-file digest. It compares rational numbers, high-precision decimal strings, metadata and symbolic expressions exactly as parsed JSON. Only the original binary64 proper-time RK4 example values permit relative tolerance 5 × 10⁻⁸ and absolute tolerance 2 × 10⁻⁹. Subtractions and divisions in the reported high-order residuals magnify floating-point noise. The finite guaranteed bounds come from rational estimates and outward-rounded enclosures.

## Rebuild the paper

The PDF is ready to read offline. An ordinary editable print needs the [Typst source](note.typ), the [bibliography](references.bib) and a native Typst executable. The following was tested with Typst 0.15.1, using its bundled fonts and an otherwise empty source directory.

```sh
typst compile --ignore-system-fonts --root . note.typ reproduced.pdf
```

The research archive retains the qualified build with its exact staged fonts, runtime selection, argument arrays, diagnostics, PDF, label query and rendered pages. That record authenticates the delivered print. The ordinary command reproduces the readable article using the stated local Typst environment.

## Replay the Lean statement

The [portable proof](lean/AEtherFlow/GRBenchmark/AffineMagneticOptics.lean) has SHA-256 `11e80653d039491687365c4b31d668d7b2f953439297d8fcbdb9183910b035b3`. The original protected run compiled `AEtherFlow.GRBenchmark.MagneticWaveSymbol`. The published checkout and portable copy use the module `AEtherFlow.GRBenchmark.AffineMagneticOptics`. Its declaration remains `AEtherFlow.GRBenchmark.MagneticWaveSymbol.electricSymbol_factorization`. The four real binders are frequency, two components of the spatial covector and axial relative permittivity, in that order.

The [Lean driver](verify_lean.py) and its [source checker](lean/verify_source.py) compile a fresh object under the public import, run the fresh kernel, import the resulting module, and check the three reported axioms. Supply an authenticated project checkout with the selected Lean 4.34.0 compiler and checker, pinned runtime selection and eight prepared library directories. The checked native toolchain targets Apple Silicon macOS. The selected Lean commit is `293d5d0c0c3f3dded4688b3ccd6a33939ac5102b` and the Mathlib revision is `5ed2965256430c3649e86755f9576b54eca72435`. The [runtime verification](verification-runs.json) identifies the pinned file inventory and the prepared library subtrees. The public source driver verifies the profile, runtime selection, binaries and proof input before using those preauthenticated libraries. The portable [proof references](lean/evidence.json) identify the qualified source, target and scientific judgments. Compilation emits two advisory local-instance linter messages from the preserved producer source.

```sh
python3 -I -B verify_lean.py --project-root /path/to/prepared-checkout
```

To audit the complete historical proof record as well, use the checkout's configured Python environment and the matching curated research archive, including its original raw declaration exports. The [archive requirements](evidence/historical-archive.json) list the large external files and their SHA-256 digests. Both formal-validation interfaces use that same underlying record and runtime.

```sh
/path/to/prepared-checkout/.venv/bin/python -I -B verify_lean.py --project-root /path/to/prepared-checkout --records
```
