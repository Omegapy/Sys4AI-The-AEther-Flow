# Scalar waves through a change of Ricci rank in affine gravity

Read [the nine sections and references](note.pdf), then use the [claim map](claim-map.json) to locate the five scientific statements and the finite theorem. This revised package includes the article, the guide you are reading, the [editable Typst source](note.typ), its [bibliography](references.bib), and the actual programs and data used below. All Markdown links in this guide refer to files or directories inside the paper folder.

On the stated expanding affine Einstein–scalar branch, Ricci has ranks 4, 3 and 4 at the two controls and intervening event. The scalar-gradient Hessian at fixed connection vanishes at the event. Solving the gravitational constraints leaves a positive finite weight for the scalar wave. For the crossing-normalized `k = 2` modes, the conformal accelerations are −7 and 0. The intrinsic spatial curvature and its scalar-clock derivative have pairs (16, −16) and (0, 16). The scientific result depends on the added affine law and its Lorentzian branch.

## Run the arithmetic

Open a terminal in the same folder as `note.pdf`. Python 3.12 or later with the standard library suffices for this command.

```sh
python3 -I -B verify.py
```

The [driver](verify.py) checks the five programs and baseline data against their [file hashes](arithmetic/replays.json), then runs each calculation in its own Python process. Integers, booleans, rational strings and decimal strings must match exactly. For binary floating results the absolute or relative tolerance is `2e-12`. Each program also checks its own identities and numerical error bounds. The driver reports whether raw stdout matched byte for byte, and prints the two crossing accelerations and both transfer columns.

| Reproduction source | What to look for |
| --- | --- |
| [Affine calculation](arithmetic/affine.py) | Determinant derivatives, mixed and Schur blocks, crossing accelerations and canonical evolution. |
| [Cosmological calculation](arithmetic/cosmology.py) | Full Hessian, constrained scalar data and transfer at 128 and 256 integration steps. |
| [Independent affine review](arithmetic/review-affine.py) | Non-orthogonal matrix controls and the potential-to-canonical data map of Section 7.1. |
| [Independent cosmological review](arithmetic/review-cosmology.py) | A separate coordinate chart and longitudinal-gauge evolution. |
| [Intrinsic-curvature calculation](arithmetic/intrinsic-curvature.py) | Rational Taylor coefficients for the scalar-slice curvature, reconstruction of both transfer columns and truncation differences. |

Run any individual source with `python3 -I -B arithmetic/FILENAME.py`. Unrounded results are in [arithmetic/expected](arithmetic/expected). The transfer entries are ordered `X, X′, Y, Y′`. The curvature convention uses `hᵢⱼ = a² exp(2ℛ) δᵢⱼ` throughout. At the event, longitudinal data `(Φ, dΦ/dt)` are (1/4, −3/2) for X and (1/4, −1/2) for Y.

## Run the finite proof

The [local theorem](lean/AEtherFlow/GRBenchmark/AffineScalarRank.lean) restores each of ten real components after two applications of the normalized curvature response. Its SHA-256 is `15697bdc282a49b9895599ada8cc699bfe7f30b7e675b421a557710676d7ee5a`. The [public launcher](verify_lean.py), [fixed proof driver](lean/verify_source.py) and [evidence index](lean/evidence.json) travel with it. The proof requires a prepared project checkout containing Lean 4.34.0, the selected runtime profile and eight compiled Mathlib package-library directories.

When running the paper in its normal project location, use

```sh
python3 -I -B verify_lean.py
```

From a detached copy, pass the prepared checkout explicitly. Replace the sample argument with its actual path.

```sh
python3 -I -B verify_lean.py --project-root /path/to/prepared/checkout
```

The program checks the included proof and driver, builds a new object in temporary storage, runs the fresh kernel checker and reports the three logical axioms, `Classical.choice`, `Quot.sound` and `propext`. For the historical structural export, exact frozen statement and independent domain opinions, add `--records` to the same command. This option needs the complete matching archive in addition to the prepared tools.

## Read the claim map and edit the manuscript

Each row of the [claim map](claim-map.json) has a section, a page, a human-readable claim, and package-relative files under `local_reader_support`. The section headings locate the argument in [note.pdf](note.pdf) and the saved line spans locate it in [note.typ](note.typ). The [scientific results register](results.json), [correspondence record](correspondence.json) and [research manifest](research-manifest.json) preserve the typed project records. References with project-root paths such as `Tasks/...` and `Verification/...` identify archived versions. Resolve those paths from a matching full project checkout. The local numerical data, programs and proof are usable directly from this folder.

The article was typeset with Typst 0.15.1 (9dfd3a08) and Libertinus Serif. Keep `note.typ` and `references.bib` together. For a personal layout proof, choose a separate output file.

```sh
typst compile --font-path /path/to/the/project-fonts note.typ local-preview.pdf
```

In the prepared project, the supplied font directory is `.sys4ai/physics/runtime/typst-assets-0.15.1/files/fonts` from its root. The [composition](composition.json) and [labels](labels.json) identify the typesetting inputs. The project copy of the theorem is at `aether-flow-ontology/lean/AEtherFlow/GRBenchmark/AffineScalarRank.lean` within that checkout and is byte-identical to the linked local source.

## Scientific and verification history

The human selected the mandate and resumed the research. The two AI solvers shared the proposed crossing, model settings and literature. They used affine and cosmological derivations. Separate assigned reviewers tested both, including the longitudinal gauge. The senior evolved the intrinsic curvature directly. The director’s independent numerical and algebraic comparisons were prepared before candidate inspection.

Both initial solver builds needed a noncomputability correction. For the separately commissioned ten-component proof, the first version added three generated equations and a library instance. The second removed the generated equations but required five unfrozen library declarations. The third still required two unfrozen instance aliases. The fourth matched all 6,025 imported declarations reached by the proof. Scientific and nonvacuity reviews independently tested how the normalized map represents the curvature derivative. The linear spacetime equations, constraint reduction and experimental interpretation have separate analytic evidence.

In the full archive, the scientific acceptance is `Verification/affine-scalar-rank-crossing/TASK-20261130-7486616B/manager/accepted-scientific-result.json`, the four proof versions are documented in `Verification/affine-scalar-rank-crossing/TASK-20261130-7486616B/work/kernel/proof-handoff.json`, and the shared first-build diagnostics are recorded in `Evidence/GOAL-AETHER-GR-20261129/cycle-03/correlated-first-compile-errors.json`. The revised working PDF and its page images are bound by `Verification/aether-lean-typst-migration/TASK-20261130-7486616B/work/implement/edition-2/build-return.json`. These archive items document the provenance of the local outputs.

Open questions include the choice of the original source dynamics, a material clock, a detector or electromagnetic coupling, and general nonlinear evolution outside the tested branch.
