# Does general relativity select an observer flow?

[Read the seven-page paper](note.pdf) or open the [editable Typst source](note.typ). A symmetry of flat vacuum rules out a universal metric-only observer on any admissible class containing that model and symmetry. On nondegenerate perfect-fluid regions, total stress picks the unique future observer who measures zero energy flux. Curvature picks the same observer on their common Einstein-solution domain. The two exact nonvacuum examples and a later comparison of inequivalent freely falling test fields show where each statement applies.

## Reading the paper

| Page | Argument |
| --- | --- |
| 1 | Defines the inputs, observer, isometry rule and comparison of chronologies. One null-coordinate boost gives the vacuum obstruction. |
| 2 | Derives the measured flux and signed projector. Identifies where Einstein’s equation connects a geometric line to the physical matter. |
| 3 | Checks every Einstein-equation component and the Cauchy property for a static closed fluid and an expanding radiation fluid. |
| 4 | Tests the supplied future ray, scalar-stress degeneracy, exact expanding dust, a pointwise tilted total stress, and both signs of the fluid gap. |
| 5 | Distinguishes two complete freely falling test fields on the same flat metric by their transverse derivatives. States the boundary and vorticity limits. |
| 6 | Compares the reverse GR result with the earlier assumed flow and clock construction. States the finite Lean theorem and its evidence history. |
| 7 | Identifies the shared literature and boost leads, distinct AI contributions, human mandate, and references. |

The [published bibliography](references.bib) contains the three external publications and the preceding local study cited in the note. The [claim map](claim-map.json) locates A1–A8 in the paper, identifies the supplied and later controls, and links the separately typed finite fixed-vector step. The [result register](results.json), [source correspondence](correspondence.json) and [research manifest](research-manifest.json) use the project’s source-linked research format.

## Reproduce the arithmetic and the proof

Run both commands from the **project root** with the project's Python 3.12 environment. Expected outputs include an arithmetic status of `passed`, followed in the second command by the theorem type, its three axioms and a successful fresh kernel replay.

```sh
.venv/bin/python -I -B Research/Problems/gr-observer-flow/verify.py
.venv/bin/python -I -B Research/Problems/gr-observer-flow/verify_lean.py
```

The [arithmetic replay](verify.py) uses only the standard library. With a copy of the study directory it can also run as `python3 -I -B verify.py` from that directory. It runs the two original derivations, both independent reviewers’ arithmetic, the manager’s dust and tilted-stress checks, and the director’s four precommitted power-law controls. It also runs the director’s subsequent exact polynomial test for the two geodesic fields. Every [program source and expected output digest](arithmetic/expected.json) is pinned. For the radiation candidate, the parsed value and sorted, two-space-indented JSON with a final newline reproduce the archive. Its original unsorted standard output has its own separately checked digest. The vacuum, smoothness, Cauchy and physical-scope arguments accompany the arithmetic in the paper.

The [Lean replay](verify_lean.py) uses the prepared Lean 4.34.0 compiler and mathlib revision `5ed2965256430c3649e86755f9576b54eca72435`. It compiles the [unchanged proof module](lean/AEtherFlow/GRBenchmark/VacuumObserverBoost.lean) under its original qualified name, runs `leanchecker --fresh AEtherFlow.GRBenchmark.VacuumObserverBoost`, and checks the [project audit entry](../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/ObserverSelection.lean) against the same temporary module. The exported theorem is `AEtherFlow.GRBenchmark.VacuumObserverBoost.noTimelikeFixedBoost`. Its source SHA-256 is `8b9e8c812665c2f99936aed5461bf1ac0133425e53e92c7f6951e6e9b2c7a336`. The project entry imports that module and prints the theorem and the logical axioms `Classical.choice`, `Quot.sound` and `propext`.

To reopen both qualified proof validators in a checkout retaining the original scientific evidence, run the following. The structural and typed checks read the full local evidence graph and can take several minutes.

```sh
.venv/bin/python -I -B Research/Problems/gr-observer-flow/verify_lean.py --records
```

The [qualified formal record](../../../Verification/aether-lean-typst-migration/TASK-20261129-6E0E3A36/work/kernel_candidate/native-boost-formal-check-r3b/formal-check.json) and [declaration locator](../../../Verification/aether-lean-typst-migration/TASK-20261129-6E0E3A36/work/kernel_candidate/leaves-v3b/declaration-locator.json) cover the real fixed-vector implication. The [scientific acceptance](../../../Verification/gr-observer-flow/TASK-20261129-6E0E3A36/manager/scientific-acceptance-inspection.json) records the independent scientific evidence for all eight article claims. The prior paper [Can a regular flow determine a spacetime light cone?](../flow-symmetry-conformal-geometry/note.pdf) proves the homogeneous obstruction on pages 1–2, treats flow boxes and constructs the clock-and-ruler metric on page 3, and compares equal-volume rulers on page 4. Its [editable Typst source](../flow-symmetry-conformal-geometry/note.typ) is available alongside the PDF.
