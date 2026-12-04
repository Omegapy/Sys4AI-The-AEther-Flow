# The vacuum limit of affine oscillator dust

An exact family of material solutions loses all particle current while retaining finite tidal curvature. On its marked Kasner endpoint, the parallel connection fixes a line of metrics. A calibrated limiting clock covector selects one metric on that line. The original affine action has no regular variation at the empty configuration. A changed action also admits a frozen oscillator as a prescribed vacuum label.

**Start with the paper.** [Read the single-part PDF](note.pdf) or [open the editable Typst source](note.typ). Sections 2–5 establish the action and its boundary. Sections 6–9 give the full solution, the Kasner limit and the conditions that fix its scale. Sections 10–11 give the changed equations and the tilted and frozen preparations. The [professional reader profile](reader-profile.json) lists the prerequisites.

## Reproduce the calculations

From a detached copy of this folder, run the following command with Python 3.10 or newer.

```sh
python3 -I -B reproduce.py
```

The driver runs all five bundled programs and checks their standard output byte for byte. The last line should read `5 exact outputs reproduced`. The [replay index](calculations/replays.json) lists each expected file with its digest and purpose. The family calculation gives the dimensionless curvature coefficient `64/27`. The three-ray slope test gives `-5/192`. The tilted preparation gives normalization residuals `-175/36` and `0`, curvature squared `3/4` in the scaled metric, and a frozen oscillator residual per particle of `2`. The printed figures are the `changed_tilt` entry in [family-and-scale.json](calculations/family-and-scale.json) from [family-and-scale.py](calculations/family-and-scale.py). The independent [frozen-oscillator program](calculations/frozen-oscillator.py) names its earlier geometry preparation `earlier_geometry_preparation`. Its scale is 2, its effective mass is 3/2, its old-metric residual is −27/4, and its frozen residual is 1. The [replay index](calculations/replays.json) retains the original labelled source and output versions. These are exact modeled values in the paper's units.

The typographic source uses native Typst, a local APA bibliography, Libertinus Serif and New Computer Modern Math. With Typst 0.15.1 and those fonts available, `typst compile note.typ replay.pdf` builds a personal reading copy. The project-qualified build and page observations are identified in [the delivery record](delivery.json). Arithmetic replay works without Typst or the parent project.

## Scientific evidence

The [claim map](claim-map.json) connects all ten accepted scientific statements to PDF sections, editable passages, calculations, original evidence and limitations. The [source notes](sources.md) give the primary equations used. The [result register](results.json) and [research manifest](research-manifest.json) use the project's native research format. Their archival references resolve from the full project root. The paper and calculation programs carry the scientific reading and replay path when this folder travels alone.

## Replay the finite proof

With Lean 4.34.0 on the command path, run the optional isolated replay.

```sh
python3 -I -B lean/replay.py
```

A path to the pinned executable can be supplied using `--lean /absolute/path/to/lean`. Keep its sibling `leanchecker` available. The helper compiles the [qualified source](lean/AEtherFlow/Finite/ThreeBoosts.lean) in a temporary directory, imports its actual module, prints the theorem’s axiom report and runs a fresh kernel check. It requires the Lean core library and uses no mathlib or network connection.

Section 8 and [the typed finite evidence](lean/proof-evidence.json) identify the checked implication in both directions for ten symmetric entries, under the two explicit scalar laws and the specified three real boosts. The installed policy permits `propext`. The checked theorem used zero axioms. Edition 1 had the approved target type. This second edition adds the signed target, qualified proof, independent scientific and nonvacuity judgments and offline replay. The broader result CAL4 still requires the analytic Kasner curvature, parallel transport and surviving calibrated covector to choose one scale. There is no operating material clock at zero flux. General positive-density approximation of arbitrary vacuum metrics, global clocks and empirical calibration remain open.

The [edition corrections](edition-corrections.json) give each first-review finding, its disposition, and the source and page where the revision can be checked.
