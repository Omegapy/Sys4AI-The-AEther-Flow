# Do two shear waves keep the same speed under strain?

At rest, any two transverse polarizations in this elastic material travel at the same wavefront speed. Stretch it slightly along one axis and the two shear speeds still agree along that axis. At every other wavefront normal, the shear polarized in the plane of the axis and the normal is faster than the shear polarized across that plane. A slight compression reverses the ordering. This comparison holds the elastic energy, density and material clock fixed. [Read the four-page note](note.pdf) · [Direction table and polarizations](direction-table.md)

The result establishes a limit on this proposed source of common geometry. At a strained state one shear sheet remains the null set of a Lorentzian quadratic. The other shear sheet and the compression sheet together form an irreducible quartic. A measurement along the axis alone would miss this difference. [Scientific finding and scope](scientific-finding.md)

## Follow the calculation

| To inspect | Open |
| --- | --- |
| Physical inputs, loading, the shared event and the two preparations | [Frozen source specification](source-spec.md) |
| Incremental equation, strain interval, table, characteristic factors and references | [Editable Typst article](note.typ) · [Bibliography](references.bib) |
| Exact stress derivative, independent energy derivative, rational comparisons and expected output | [Verification instructions](verification.md) · [Standalone Python program](verify.py) |
| What the three original derivations agreed on, their different strain bounds and who reviewed the PDF | [Scientific review and version record](review.md) |
| Final source, PDF, qualified toolchain and page observations | [Local delivery record](delivery.json) |
| Source-linked claims and their evidentiary status | [Research record](research-manifest.json) · [Results](results.json) · [Correspondence](correspondence.json) |

From the project root, run the exact calculation with the project interpreter.

```sh
.venv/bin/python -B Research/Problems/shear-prestrain/verify.py
```

The [preceding two-signal study](../two-signal-propagation/README.md) established the resting distinction between the compression cone and the shear cone. The present study asks whether that shear cone survives a change of the material state.
