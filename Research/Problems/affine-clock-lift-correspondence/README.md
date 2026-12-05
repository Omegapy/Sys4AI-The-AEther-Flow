# Which rotating Einstein dust flows can carry an affine clock?

The [paper](note.pdf) gives the local correspondence, its two preparation classes, the constrained rotating example and the neighboring-clock test. The [editable Typst source](note.typ) and [bibliography](references.bib) accompany the PDF. The [source guide](sources.md) locates the analytic and formal evidence for each argument.

## Reproduce the calculations

Run the following command from this directory using Python 3.12. The default calculation uses only the standard library.

```sh
python3 -I -B reproduce.py
```

Two independent interval programs run at both radii, for negative, zero and positive curvature perturbations. The program also checks oscillator coordinates, physical reslicing, the torus example, edge integrals, the matched cutoff and the numerical zero-location bounds. The original four signed cases remain in [expected.json](calculations/expected.json). The six recalculated cases and the rounded article table are in [interval-certificate.json](calculations/interval-certificate.json). Section 10.1 prints the rational bounds, their field names and the derivation used to obtain them. Regenerate that file's contents with `python3 -I -B reproduce.py --certificate`. The oriented trigonometric quadrature uses an explicit floating-point tolerance.

For the optional symbolic derivation, run `python3 -I -B reproduce.py --symbolic` with SymPy 1.14.0 and mpmath 1.3.0 available in that interpreter. The project's cached environment also supports the following command.

```sh
uv run --offline --no-project --with sympy==1.14.0 --with mpmath==1.3.0 python -I -B reproduce.py --symbolic
```

## Recheck the finite theorem

The [portable Lean 4 source](lean/AEtherFlow/Finite/ClockLiftCorrespondence.lean) proves the real-coordinate determinant statement in section 11. From this directory in a prepared Æther-Flow checkout, run the following command.

```sh
python3 -I -B lean/replay.py ../../..
```

The check compares the two delivered source copies, builds the module in a temporary directory and imports its theorem against the frozen proposition. A declaration query prints the dependency axioms. A separate fresh kernel process rechecks the compiled object. The project uses Lean 4.34.0 and mathlib revision `5ed2965256430c3649e86755f9576b54eca72435`. [Formal evidence](lean/proof-evidence.json)

The article's results use an explicitly added affine action on a regular material tube. The numerical clock readings are theoretical predictions. The original independent reader and technical referee passed the revised 12-page edition. The Task manager approved local delivery. The qualified receipt links their reports, the nine research results and the separate finite theorem. [Local delivery](delivery.json) · [Research results](results.json) · [Finite correspondence](lean/weighted-jet-correspondence.json)
