# Can a regular flow determine a spacetime light cone?

[Read the five-page paper](note.pdf) or open the [editable Typst source](note.typ). The intended reader is familiar with real linear algebra, tangent maps and smooth vector fields. Pages 1 and 2 specify the reconstruction and prove the homogeneous obstruction. Page 3 transports it through a flow box and derives the formula from a normalized clock covector, a positive spatial ruler on its kernel and a positive conversion speed. Page 4 checks what that ruler changes and which physical laws are missing. Page 5 identifies both formal statements, their scope and the independent checks. [Bibliography](references.bib)

## Reproduce the calculations

Run these commands from the project root with its Python 3.12 environment. The two arithmetic programs use the standard library and can also run outside this checkout.

```sh
.venv/bin/python -I -B Research/Problems/flow-symmetry-conformal-geometry/verify_weights.py
.venv/bin/python -I -B Research/Problems/flow-symmetry-conformal-geometry/verify_geometry.py
.venv/bin/python -I -B Research/Problems/flow-symmetry-conformal-geometry/verify_lean.py
```

The [entry-weight calculation](verify_weights.py) enumerates all 24 determinant permutations at every possible multiplier and tests a reciprocal stretch that preserves a Lorentz form. The [geometric calculation](verify_geometry.py) independently obtains the surviving rows, compares two equal-volume rulers and checks covariance under a change of basis that mixes time and spatial components. Both programs find zero surviving permutations at each of the six possible multipliers. The independent outputs, source hashes and local rerun are recorded in the [arithmetic receipt](../../../Verification/flow-symmetry-conformal-geometry/TASK-20261129-EE8ADC61/work/implement/sources-and-arithmetic.json).

The [Lean replay](verify_lean.py) uses the project's prepared Lean 4.34.0 compiler and locally installed mathlib revision `5ed2965256430c3649e86755f9576b54eca72435`. It checks the pinned source and tool digests, compiles the two [countermodel modules](lean/AEtherFlow/Countermodels/) in dependency order into a temporary search root, runs `leanchecker --fresh` on each module and checks the [project's audit entry](../../../aether-flow-ontology/lean/AEtherFlow/Source/RegularFlowConformal.lean). The entry prints both theorem types and their logical axioms. The article carries the unmodified, independently checked source under its original module names so that the local and project-side checks can share the same bytes.

| Lean module under `AEtherFlow.Countermodels` | Declaration | Source SHA-256 |
| --- | --- | --- |
| [RegularFlowConformal](lean/AEtherFlow/Countermodels/RegularFlowConformal.lean) | `noConformalNonzeroRows` | `18758a8cfea7341caf0a0c29311bd437c853e0457cc756411eed30b8eed6a7d6` |
| [RegularFlowRealMatrix](lean/AEtherFlow/Countermodels/RegularFlowRealMatrix.lean) | `noRealMatrixConformal` | `d3ebdd124f5016b29b8fd3213d22658539fef5591da5791f5b0a6ea774beaf55` |

The first declaration uses zero logical axioms. The direct real theorem uses `Classical.choice`, `Quot.sound` and `propext`. In the checkout retaining the research evidence, append `--records` to the Lean command to reopen the frozen targets, matched exported types, authenticated dependencies, kernel replays and independent domain reviews. The original qualified proof sources and build environments are linked from the [generic proof record](../../../Verification/aether-lean-typst-migration/TASK-20261129-EE8ADC61/work/implement/native-flow-generic-formal-r1/formal-check.json) and the [real proof record](../../../Verification/aether-lean-typst-migration/TASK-20261129-EE8ADC61/work/implement/native-flow-real-formal-r1/formal-check.json).

## Evidence and assumptions

The [scientific acceptance](../../../Verification/flow-symmetry-conformal-geometry/TASK-20261129-EE8ADC61/manager/accepted-scientific-result.json) covers the bounded forward obstruction and the augmented spatial-ruler construction. The two investigators received the diagonal witness in their common question. Two separate reviewers assessed their sealed derivations. Another agent prepared the Lean targets, separate proof authors implemented them, and the senior reconciled the original arguments and independent checks. A failed early real-library comparison and its independently authenticated support correction are preserved in the [real proof readback](../../../Verification/flow-symmetry-conformal-geometry/TASK-20261129-EE8ADC61/manager/real-kernel-readback-v2.json).

The flow box and augmented metric have reviewed mathematical arguments in the paper. Physical signal propagation, material clock calibration and gravitational dynamics require further laws. The human set the broad question about general relativity and authorized autonomous research. The Project Director selected this regular-flow study. The case study records the work performed on this question.

