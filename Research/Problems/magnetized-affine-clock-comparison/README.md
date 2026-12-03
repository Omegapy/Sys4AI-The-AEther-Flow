# Two affine laws for a gravitating clock and a returning light pulse

A comoving material clock and a scalar field are read at the same emission and return events. At twice the magnetic strength, the two proposed laws predict different fine-resolution measurements on constrained, homogeneous solutions. The direct law also has an unstable compressive mode at nonzero bias. The result is conditional on the supplied connection, matter and measurement laws. The original substrate and its untyped intrinsic order leave those laws open. [Read the paper](note.pdf)

The measured double ratio can coincide at 251/250 in preparation C with an absolute error of one ten-millionth per endpoint, even while the calibrated phase-only and scalar-only field ratios separate the two laws. This uses an explicit construction of the four perturbed readings. Marginal interval endpoints can come from incompatible histories, so overlapping Cartesian enclosures alone leave physical attainability undecided. The signed Lean result characterizes the full product of positive closed bands.

## Read the edition

Start with the one-part PDF and the neutral prerequisite profile. It requires tensor variation and local relativity. All project-specific source assumptions and both actions appear in the paper. The independent first reconstruction uses this pair alone. On 2 December 2026, the first edition was frozen for independent reading. The reader reconstructed its central results and identified six issues or checks. The separate technical referee requested a correction to the printed volume variation. The current delivery and correspondence records identify the edition and its review outcomes. [Delivery and review status](delivery.json) · [Claim correspondence](correspondence.json) · [First-review findings and corrections](edition-corrections.json) [Paper](note.pdf) · [Prerequisites](reader-profile.json) · [Reading order](reading-order.json)

The source map gives an inclusive statement span, proof span, supporting calculations, and the applicable signed evidence for C07-01 through C07-14. The lower-case identifiers link the same results in the project's research register. [Claim map](claim-map.json) · [Editable Typst](note.typ) · [Original and predecessor passages](evidence/portable-passages.json) · [Primary literature and exact locators](evidence/primary-sources.json)

## Reproduce the finite measurements

Run the following commands from the unpacked paper directory with Python 3.12. Run `python3 -I -B check-package.py` to check all component sizes and SHA-256 digests before reproducing a result. The first run recomputes both original preparations and their altered magnetic biases. The second runs every standard-library calculation, including the admissible physical counterexample to a converse Cartesian inference.

```sh
python3 -I -B verify.py --case geometry --case measurement --case bias
python3 -I -B verify.py
```

For preparation A, the incremental finite double ratio is enclosed by 0.99909728–1.00090354 and the direct ratio by 1.00863527–1.01047531. Reducing the lower bias to 1/64 while keeping the original instrument's settings makes the calculated intervals overlap. The exact midpoint construction for a common complete record depends on independent errors, matched true starting readings, and the specified calibrated units. The JSON files contain the rational bounds and the different distances, material rates and error conventions for all three preparations. [Calculation catalog and arguments](calculations/replays.json) · [Original prepared readings](calculations/geometry/numbers.json) · [Changed bias](calculations/preparations/candidate-bias-sweep.json) · [Four raw increments](calculations/four-raw-readings.json)

The symbolic tensor derivatives, finite-distance integrations, changed shear and source-line calibration also use SymPy 1.14.0 and mpmath 1.3.0. With those versions available to the selected Python, run the following command. Its results are checked against complete shipped outputs. [Observed replays](verification-runs.json)

```sh
python3 -I -B verify.py --group symbolic
```

## Check the finite Lean theorem

The qualified source is included byte for byte. The proof checks strict excess over an entire Cartesian product. Independent scientific and admissibility reviewers supplied the physical interpretation and a constrained model. The project import and paper import are two paths to the same four declarations. **Choose one import per Lean environment.** [Proof source](lean/AEtherFlow/GRBenchmark/MagneticEchoRatio.lean) · [Qualified import example](lean/UseQualified.lean) · [Project import example](lean/UseProject.lean) · [Tool versions and evidence](lean/evidence.json)

For a detached replay against the project's prepared Lean 4.34.0 and eight library directories, supply the path to that checkout. The driver authenticates the runtime, creates a new source/object directory, compiles the paper copy, runs a fresh kernel check, then loads the qualified import example and reports the three logical axioms.

```sh
python3 -I -B lean/verify_source.py --project-root /path/to/prepared/checkout --source lean/AEtherFlow/GRBenchmark/MagneticEchoRatio.lean
```

To check the project entry point in its own fresh directory, choose the actual file in that checkout. The qualified theorem's namespace is identical under both imports.

```sh
python3 -I -B lean/verify_source.py --project-root /path/to/prepared/checkout --source /path/to/prepared/checkout/aether-flow-ontology/lean/AEtherFlow/GRBenchmark/MagnetizedAffineClockComparison.lean --project-entry
```

A fresh Lake workspace can use the enclosed toolchain specification, dependency manifest and source tree under `lean/`. With Lean 4.34.0, Lake and the pinned Mathlib checkout available, compile the individual paper module, then open its import example. A new installation needs local caches or network access to obtain those external dependencies. The exact prepared-profile replay above includes the fresh-kernel and axiom checks. [Lake configuration](lean/lakefile.toml) · [Dependency revisions](lean/lake-manifest.json)

```sh
cd lean
lake exe cache get Mathlib.Basic.Real.Basic Mathlib.Algebra.Order.Field.Basic
lake build +AEtherFlow.GRBenchmark.MagneticEchoRatio
lake env lean UseQualified.lean
```

## Rebuild the PDF

The Typst source, APA bibliography and exact production font hashes accompany the edition. With the matching Typst 0.15.1 executable, choose a new output filename outside the reading directory. The script compares the rebuilt PDF's SHA-256 with the edition. To use external font files from the qualified profile, add `--fonts /path/to/qualified/fonts`. [Build profile](typeset-profile.json) · [Bibliography](references.yml) · [Qualified delivery](delivery.json)

```sh
python3 -I -B typeset.py --typst /path/to/typst --output ../magnetic-clock-reproduction.pdf
```

The calculations use theoretical initial data. The independent first scientific assessments, their two typesetting corrections and later controls have distinct source dates and scopes. The scientific decision, each edition’s independent reading and its technical review have separate dated records. [Source history](evidence/research-attribution.json) · [All files and digests](files.json)
