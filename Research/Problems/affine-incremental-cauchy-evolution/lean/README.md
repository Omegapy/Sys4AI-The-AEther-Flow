# Replaying the finite Cauchy symbol

The editable [Lean module](AEtherFlow/Finite/CauchyEvolution.lean) proves `AEtherFlow.Finite.CauchyEvolution.augmented_cubic` for arbitrary real coefficients. The article gives the mathematical statement, the shifted image and its two-dimensional recurrence in section 7.1. The broader PDE argument uses a geometric root separation that must be established separately.

Use Lean 4.34.0 and Mathlib revision `5ed2965256430c3649e86755f9576b54eca72435`. In an existing Lake environment with those dependencies, set the path to this `lean` directory and check the delivered source.

```sh
article_lean=/absolute/path/to/affine-incremental-cauchy-evolution/lean
lake env lean -R "$article_lean" "$article_lean/AEtherFlow/Finite/CauchyEvolution.lean"
```

The source prints `propext`, `Classical.choice` and `Quot.sound`. The pinned library also reports that its imported `Mathlib.Data.Real.Basic` module is a deprecated alias. The [formal evidence](proof-evidence.json) binds the exact theorem export, its frozen question and the official fresh-kernel replay. The [typed result](augmented-cubic-result.json) describes the scope checked against that question. The portable and central project copies have identical source bytes and declare the same theorem. Select one copy in any single Lean environment.
