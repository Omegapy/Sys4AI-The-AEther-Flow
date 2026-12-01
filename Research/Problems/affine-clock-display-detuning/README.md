# Two material clocks at one light arrival

One receiver carries two moving spring displays and reads them on arrival of a light front. On the specified expanding dust solution, the minimally coupled displays both count 128 upward crossings. Coupling their internal rates differently to the rolling scalar gives 125 and 131. These predictions cover every admitted independent spring detuning, starting phase, fixed mark and stop error. The study also gives an explicit larger-error setting that changes the second prediction. [Read the complete paper](note.pdf)

## Reading order

1. Open the [one-part paper](note.pdf). Sections 1–4 establish the physical inputs, common gravitational solution and first optical reception. Sections 5–7 derive the moving dial, its complete count and the timing limit. Sections 8–10 explain which ticks track proper time, what the finite theorem proves and what remains open for the original source proposal. The paper introduces all project-specific terms. Its [reader profile](reader-profile.json) lists the assumed graduate-level background.
2. Use the [claim map](claim-map.json) to locate any of the eleven scientific results by printed page, section, exact [Typst source](note.typ) passage and portable calculation. The [scientific verification guide](verification.md) explains the contributions, qualifications and computer checks. The [author's response](reader-findings.json) records each first-edition finding and the amended locations. The journal [references](references.bib) are also printed in the paper.
3. The [reading manifest](reading-order.json) lists the reading and verification material. The [file inventory](files.json) gives the SHA-256 and byte count of every other distributed file. Its own digest is in the separately frozen edition descriptor.

## Reproduce the counts

The following commands run in the article directory. Python 3.11 or later is sufficient for the file preflight, arithmetic certificates and numerical checks. The scripts locate their inputs relative to themselves, so an absolute path to the script also works from another directory.

```sh
python3 -I -B verify.py --preflight
python3 -I -B verify.py
python3 -I -B verify.py --extended
```

The default run compares seven original programs with their recorded outputs and checks a genuinely detuned upward crossing for each display. The extended run executes all fourteen programs, including volume integration, independent reviews, the 405 sampled histories and the Director's separate enclosure. Integer and rational data are compared exactly. Floating numerical diagnostics use the tolerances in the [driver](verify.py). The [calculation index](arithmetic/replays.json) pairs every program with its inputs, expected result and attribution. The [original timing program](arithmetic/programs/timing.py) checks the continuum inequalities and the two tested tolerances. For a detuned display, a rising event lies in each integer-centered window. On one minimally coupled trajectory, the same fixed mark gives zero and two ticks in different open one-turn intervals. The [program](arithmetic/programs/turns.py) and its [original observations](arithmetic/expected/turns.json) reproduce this example. A separate [reader calculation](arithmetic/reader_arithmetic.py) reproduces the printed integral bounds using 96-term rational intervals. Run it with `python3 -I -B arithmetic/reader_arithmetic.py`.

## Rebuild the print

A detached print uses the [UTF-8 source](note.typ), the [native APA bibliography](references.bib) and Typst 0.15.1 with its bundled fonts.

```sh
typst compile --ignore-system-fonts --root . note.typ reproduced.pdf
```

The [delivery record](delivery.json) identifies the exact official local print, qualified toolchain and all-page inspection. It also distinguishes the completed scientific assessment of the result from the first-edition findings and the assessment requested for this corrected edition.

## Recheck the finite theorem

The [public source](lean/AEtherFlow/GRBenchmark/AffineClockDisplay.lean) and the project module have SHA-256 `db8fd05ba63f8116bfe646686f5b229e90dcbc360b22b9ccc2f4de748174dcde`. The import is `AEtherFlow.GRBenchmark.AffineClockDisplay` and the declaration is `AEtherFlow.GRBenchmark.AffineClockDisplay.detuned_energy_forces_and_readout`. The seven real parameters are the fundamental frequency, detuning, carrier and display displacements, their two momenta, and the physical mark, in that order.

The [replay driver](verify_lean.py) takes a separate prepared project checkout. It needs the authenticated Apple Silicon macOS native profile, Lean 4.34.0 commit `293d5d0c0c3f3dded4688b3ccd6a33939ac5102b`, Mathlib revision `5ed2965256430c3649e86755f9576b54eca72435`, and all eight compiled package library trees selected by that profile. On that environment it compiles the local source in an empty temporary module tree, runs the kernel with its fresh option, imports the resulting object and verifies the reported axioms. [Proof and runtime record](lean/evidence.json)

```sh
python3 -I -B verify_lean.py --project-root /path/to/prepared-checkout
```

A deeper audit also needs the original formal record and every original file it references, including the three raw structural exports and qualified runtime. Use the matching project's configured Python environment. The optional [archive manifest](evidence/archive-prerequisites.json) identifies the external exports by path, size and digest. These dependencies are separate from the standard-library calculations and from fresh proof compilation.

```sh
/path/to/prepared-checkout/.venv/bin/python -I -B verify_lean.py --project-root /path/to/prepared-checkout --records
```
