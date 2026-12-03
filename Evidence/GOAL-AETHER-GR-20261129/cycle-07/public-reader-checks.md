# Checking the six published papers from Git

A fresh clone of the Æther-Flow repository supplied 286 files for the first six papers at commit `9ffd317c87a6cd07172a39df55a67d5ab7fb786c`. The ten published calculation runs reproduced their recorded outputs, and each paper's editable manuscript and bibliography regenerated the identical PDF. The separate proof check below reads its seven proof files directly from this Git commit. A reader can check the mathematics without the project’s original Task ledgers. [Remote replay of the calculations and PDFs](six-papers-from-fresh-remote.json) · [Exact compiler settings and PDF hashes](six-paper-detached-typesets.json)

## Rebuild the seven finite proofs

Use Python 3, Git, the publicly pinned Lean 4.34.0 distribution including `leanchecker`, and built upstream libraries from the published Lake dependency manifest. The script checks every upstream package’s Git revision and searches its compiled library directory. In an empty directory it first tests that importing a project module fails. Then it exports the seven Lean sources from Git, compiles them in dependency order, runs a fresh kernel check on every compiled module, and imports all seven in a new consumer that reports the named declarations and their axioms. The regular-flow row argument builds using Lean core alone. The six other declarations use the selected upstream libraries. [Pinned toolchain](../../../aether-flow-ontology/lean/lean-toolchain) · [Dependency revisions](../../../aether-flow-ontology/lean/lake-manifest.json)

From the repository root with its public Lake packages prepared, use the following command.

```sh
python3 -I -B Evidence/GOAL-AETHER-GR-20261129/cycle-07/public-paper-proofs.py \
  --repo . --packages aether-flow-ontology/lean/.lake/packages
```

If the pinned compiler is outside the command search path, add `--lean /path/to/lean`. The script asks the launcher for the actual toolchain prefix and uses its sibling checker. To read a bare clone, set `--repo` to its path and point `--packages` to the separate upstream library build. The check uses the same Lean kernel implementation across the papers. Independent scientific assessment of the physical hypotheses remains an additional source of evidence. [Public-source proof checker](public-paper-proofs.py) · [Observed declarations, package revisions and axioms](public-paper-proofs.json)

## Check the calculations and cited assumptions

The six study directories below are relative to `Research/Problems/`. Run each entry point with Python 3.12. The extended symbolic runs used SymPy 1.14.0. The Git replay record gives the SHA-256 of each observed output.

| Study directory | Public calculation entry points |
|---|---|
| `flow-symmetry-conformal-geometry` | `verify_geometry.py` and `verify_weights.py` |
| `gr-observer-flow` | `verify.py` |
| `affine-scalar-rank-crossing` | `verify.py` |
| `affine-polarization-arrivals` | `verify.py` and `verify.py --symbolic` |
| `affine-clock-display-detuning` | `verify.py` and `verify.py --extended` |
| `vacuum-chronology-clock-rigidity` | `verify.py` and `verify.py --symbolic` |

The six result registers cite 282 distinct source passages when counted within each paper. At the selected commit, 253 can be read from their cited Git paths. The supplement supplies the other 29 with their exact text, line boundaries, result IDs and digest. The following command tested all 282 using the Git objects and the two supplemental files.

```sh
python3 -I -B Evidence/GOAL-AETHER-GR-20261129/cycle-07/campaign-claim-sources.py \
  --verify-passages Evidence/GOAL-AETHER-GR-20261129/cycle-07/campaign-claim-sources.json
```

The full scientific review history has a different publication footprint. Three claim inventories and three first-reader accounts have byte-identical copies under other public paths. The path inventory records both the registered and public locations, along with any evidence versions requiring the prepared project archive. [Source passage supplement](campaign-claim-sources.json) · [Public evidence paths](six-paper-public-evidence-paths.json)
