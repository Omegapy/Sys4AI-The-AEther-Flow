# Which affine matter laws admit a real magnetic compression?

A weak magnetic field defines an axis along which a neutral oscillator material can be compressed. In the tested family of affine actions, every positive fraction of the direct coupling makes the axial continuum stiffness negative on the same weak interval. The incremental endpoint has positive inertia and a pressureless, longitudinal material response. A second law has that same material response and predicts a different optical travel time.

Read the complete single-part [paper](note.pdf). Its [editable Typst source](note.typ) and [APA bibliography](references.yml) are included. The [reader profile](reader-profile.json) gives the assumed preparation. The [claim map](claim-map.json) maps all fourteen printed scientific findings to the sections and underlying evidence. The project’s ordinary result registry uses lowercase forms of the same identifiers.

## Reproduce the calculations

Use Python with SymPy 1.14.0 and mpmath 1.3.0 available locally. From the article folder, run the following command.

```sh
python reproduce.py
```

The command executes six separate programs in temporary working directories and compares their JSON output with the supplied results. It exits with an error on a changed calculation. To repeat one calculation, give its name, for example `python reproduce.py displacement`.

| Calculation | What it checks |
| --- | --- |
| [Affine calculation](calculations/affine.py) | Seed Jacobian, full curvature Hessian, constrained matter block, weak interval and transverse optical response |
| [Displacement calculation](calculations/displacement.py) | Original material action, independent curvature and velocity variations, weak and stronger events, physical modes |
| [Synthesis checks](calculations/synthesis.py) | Density-derivative and relaxed-strain agreement, coefficient identities, multiple optical preparations and density observable |
| [Bernstein enclosure](calculations/interval-bernstein.py) | Exact rational sign certificates for a rectangle in the two constitutive parameters |
| [Numerical energy check](calculations/energy-reextremization.py) | Fixed-metric energy re-extremized as each material element changes stretch or velocity at the two declared interior preparations |
| [Second-edition controls](calculations/reduction-and-curl.py) | Four diagonal momentum equations, differentiation in the oscillator mass, an exact nondiagonal Legendre example, all three transverse Fourier operators and the fixed-action timing example |

Each script has an adjacent JSON file containing its reference output. The numerical energy check uses 62-digit arithmetic and finite-difference convergence. Its precision at two points does not establish an interval theorem.

## Formal companions

[MagneticNumerator.lean](lean/MagneticNumerator.lean) contains the coefficient bound and real numerator theorem. The theorem quantifies over two real parameters and the four displayed interval hypotheses. The separately developed [fixed-declaration proof](lean/AEtherFlow/Finite/MagneticCompression.lean) proves the same reduced numerator sign through its cubic expansion in the two endpoint weights. All three real results depend on propositional extensionality, classical choice and quotient soundness. [MaterialPoint.lean](lean/MaterialPoint.lean) checks exact signed arithmetic at the single prescribed preparation. The [source guide](sources.md) gives their origins and the distinct physical obligations. A prepared Lean 4.34.0 environment with the matching Mathlib checkout can run the portable checker.

```sh
python lean/replay.py --lean /path/to/bin/lean --lake-dir /path/to/prepared/project/.lake
```

## Rebuild the reading copy

In a local Typst 0.15.1 installation, supply the Libertinus Serif, New Computer Modern Math and DejaVu Sans Mono fonts listed in [composition.json](composition.json). With the fonts in one directory and the working directory set to this article folder, a reader can compile an offline copy.

```sh
typst compile --ignore-system-fonts --ignore-embedded-fonts --font-path /path/to/fonts note.typ local-reading.pdf
```

The native project delivery additionally binds the source, fonts, layout and page images to exact hashes. External submission and empirical validation are separate from this local edition.

The [signed native evidence](lean/proof-evidence.json) documents the independently qualified numerator theorem. The [typed result](lean/numerator-result.json) records that narrow mathematical claim. The [scientific registry](results.json) contains the fourteen article findings.
