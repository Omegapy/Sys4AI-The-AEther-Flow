# Local Cauchy evolution and a curvature fold in an incremental affine gravity model

The [article](note.pdf) develops a local initial-value theory for an explicit affine action coupled to a neutral material current, an electromagnetic field and a massless scalar. It also gives a separate smooth solution that encounters a finite degeneracy in the curvature variables. The scope and outstanding questions are set out in the final section.

The article forms one complete reading part. Open [the reader profile](reader-profile.json) and [reading order](reading-order.json) for the assumed mathematical background. The [editable Typst manuscript](note.typ) and [bibliography](references.bib) rebuild the paper. A Typst 0.15.1 installation with Libertinus Serif can compile it using `typst compile note.typ note.pdf`.

## Finite calculations

The seven [calculation programs and expected outputs](calculations/) use Python with SymPy 1.14.0 and mpmath 1.3.0. In a prepared installation, run `python -I -B reproduce.py` from this directory. An offline uv environment with both packages cached also supports

```sh
uv run --offline --no-project --with sympy==1.14.0 --with mpmath==1.3.0 python -I -B reproduce.py
```

The runner launches each program in a fresh process and compares every parsed output with its corresponding reference. The witnesses use different normalizations where indicated. See [sources and conventions](sources.md) for the argument each one tests.

The seventh [symbolic check](calculations/fold_normalization.py) reproduces the fixed-field stress derivative, the two projected fold derivatives, the rotating seed bounds and the exact time differentials. The public runner includes this check and compares it with the [expected output](calculations/fold-normalization-results.json). The [edition corrections](edition-corrections.json) identify the affected arguments.

## Lean companion

The [editable Lean 4 module](lean/AEtherFlow/Finite/CauchyEvolution.lean) defines the five-component operator and proves `AEtherFlow.Finite.CauchyEvolution.augmented_cubic`. Compile it in a Lean 4.34.0 environment with the Mathlib revision stated in [sources and conventions](sources.md). With the matching dependencies installed, `lake env lean /absolute/path/to/CauchyEvolution.lean` elaborates the source. The polynomial has arbitrary real coefficients. The statements on timelike separation, the full differential system and nonlinear evolution are developed in the paper.
