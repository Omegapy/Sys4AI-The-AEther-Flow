# Chronology, clock readings and the scale of a vacuum spacetime

[Open the complete research article](note.pdf). The eleven-page paper is written for a mathematical relativity reader. For a first reading, use the [prerequisites](reader-profile.json) and read the paper in printed order. Each example supplies its metric, clock and marking. The paper explains the source proposal and the finite theorem without assuming knowledge of earlier studies or Lean.

Two smooth, connected, time-oriented four-dimensional Lorentzian domains of signature (−+++) satisfy the vacuum equation with zero cosmological constant. Both are past and future distinguishing. One specified bijection preserves and reflects the full chronological relation, identifies the entire future timelike ideal-clock path and its ordered reading events, and compares exact positive durations in common units with c = 1. For a freely falling source clock, three consecutive matches fix that map as an isometry. Two consecutive matches suffice when the image also falls freely. The arbitrary-placement criterion on page 4 assumes free fall on both sides. On a source with curvature somewhere, two matches on any timelike path with disjoint interiors suffice, even if both clocks accelerate. In the curved example on page 6 the intervals [0, 1] and [(√2−1)/2, √2/2] both match and share their one unit-scale crossing. The metrics differ even locally. On one complete Minkowski spacetime the central clock and all its light echoes can instead remain fixed while the ordering assigned to two spacelike events changes.

## Find a result

The [claim map](claim-map.json) pairs C01–C11 with the eleven public result IDs c01–c11. Each entry gives the paper page, explanatory and proof passages, assumptions, a runnable check, its observed output and exact source evidence. The [current scientific inventory](evidence/claims-r2.json) is the original corrected register, SHA-256 `916b276859fb6c094fb52be4717767ba07c7dc7b8f6aa470116b42900489b3e2`. The internal senior paper's page 11 originally pointed to the earlier synthesis and superseded inventory. Its [historical pointer record](evidence/historical-pointer.json) identifies that version. The two public entry points above lead to the current science.

The [scientific provenance](verification.md) records the proposed hypotheses, independent first challenges, changed samples and proof attempts. The [five prior-study locators](evidence/prior-studies.json) give exact source excerpts, original PDF hashes and revision-specific links. The [reading order](reading-order.json) lists the supporting files in order of use. The [inventory](files.json) covers every other file in this directory.

## Reproduce the arithmetic

From this reading folder run the commands below. These checks use Python 3.9 or newer with assertions enabled. They also work from another directory when given the path to the script.

```sh
python3 -I -B verify.py --preflight
python3 -I -B verify.py
```

The first command checks the recorded bytes and SHA-256 of the package. The second runs seven standard-library programs, compares every byte of their output with the versioned observations and prints principal values. The [calculation index](arithmetic/replays.json) lists the author, source digest and exact output of each program. To read an individual calculation, for example, run `python3 -I -B arithmetic/programs/finite-list-kasner.py` and compare it with [the expected output](arithmetic/expected/finite-list-kasner.json). The [detached-run receipts](verification-runs.json) identify the versions and observations for the shipped programs.

Three supplementary tensor and accelerometer calculations use SymPy. In a Python environment with SymPy 1.14.0 already available, run `python3 -I -B verify.py --symbolic`. The standard-library calculation of the plane-wave curvature derivative and the exact Kasner contractions are in the default command.

## Recheck the finite theorem

The [actual Lean module](lean/AEtherFlow/GRBenchmark/VacuumClockRigidity.lean) contains `AEtherFlow.GRBenchmark.VacuumClockRigidity.centered_clock_data_determine_jet`. Its SHA-256 is `ca4461cb38c99348bcec31a9241d418fd7a8a4aceaceca8f54065ebc10a5f0be`. The [Lean evidence](lean/evidence.json) records the module, public declaration, trust inputs and the two originally assigned domain judgments. The original project module is `aether-flow-ontology/lean/AEtherFlow/GRBenchmark/VacuumClockRigidity.lean`.

With a matching prepared project checkout, run the following from a detached copy of this edition. Replace the checkout argument with its real path. Python 3.11+ is required for the prepared-runtime driver. It verifies the selected native Lean runtime and eight pinned package-library trees, compiles this file afresh, runs the kernel rechecker and imports the theorem in a new consumer.

```sh
python3 -I -B verify_lean.py --project-root /path/to/prepared/checkout
python3 -I -B verify_lean.py --project-root /path/to/prepared/checkout --records
```

The second command also requires the original qualified evidence archive in that checkout. Its two validators recheck the frozen research record and declaration. The theorem fixes a finite midpoint value and derivatives from its stated real hypotheses. The chronology theorem, vacuum field-equation argument, sample existence, global propagation and clock interpretation have their own support in the article.

## Rebuild the paper

The [editable Typst source](note.typ), [native bibliography](references.yml) and [reproduction profile](typeset-profile.json) identify the edition. Use the selected version of Typst (0.15.1), fixed creation epoch 1791590400, empty package directories and the recorded font faces. With the matching native binary and font directory available, run the following from the paper directory.

```sh
python3 -B typeset.py --typst /path/to/typst --fonts /path/to/fonts --output ../reproduced-clock.pdf
```

The output must be a new file outside this folder. Omitting `--fonts` uses the corresponding compiler's embedded fonts. The driver compares the PDF bytes with this edition in either mode. The [delivery record](delivery.json) identifies the qualified build and the rendered pages the author inspected.

In the third reader package, the [claim map](claim-map.json) points to the curvature arguments on [page 5](note.pdf#page=5), [page 6](note.pdf#page=6), and [page 7](note.pdf#page=7). It credits the scientific senior who computed the Kasner curvature on [page 9](note.pdf#page=9). The [returning reader’s signed second-edition account](evidence/second-reader-r2.json) records the navigation finding.

The second edition introduced the [attributed first-round findings and repairs](edition-corrections.json), the [original geometry calculation](arithmetic/historical/geometry-r1.py), and its [first observed output](arithmetic/historical/geometry-r1.json). The [direct regression](arithmetic/programs/rational-curvature.py) compares 256 components per field and interior event against the analytical constant-curvature tensor, including a nonflat control. The [scientific result register](results.json) and [writer's correspondence](correspondence.json) distinguish the accepted source mathematics, finite proof and author-produced mapping from the independent readers’ and reviewers’ decisions on each edition.
