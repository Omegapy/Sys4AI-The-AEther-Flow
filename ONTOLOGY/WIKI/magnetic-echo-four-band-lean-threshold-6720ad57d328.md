# The Lean threshold for four positive echo-reading bands

> Generated from canonical ontology. Edit the owning canonical record, then run build-wiki explicitly.

[Wiki index](INDEX.md)

Stable ID: `urn:sys4ai:ontology:project:sys4ai-the-aether-flow:magnetic-echo-four-band-lean-threshold`

Kind: instance. Lifecycle: **approved**. Fact classification: asserted.
Module: project (project-local). Source freshness: current.

When does every combination of four allowed increments give a double ratio strictly above k? Write low-field phase and scalar as a,s and high-field phase and scalar as b,t. For all (a,s,b,t) in their four positive closed bands, bs/(ta)>k exactly when k·t_hi·a_hi<b_lo·s_lo. Lean verifies this strict arithmetic equivalence in AEtherFlow.GRBenchmark.MagneticEchoRatio.robust_threshold_iff_corner, including the adverse corner.

Canonical edit location: [ONTOLOGY/modules/project/articles/magnetized-affine-clock-comparison.jsonld#/@graph/12](<../../ONTOLOGY/modules/project/articles/magnetized-affine-clock-comparison.jsonld>) `/@graph/12`

## Scope and distinctions

All four real intervals are nonempty and closed with positive lower ends. The threshold k is nonnegative. Necessity uses the corner belonging to the Cartesian product. A universal product bound passes to every physically realized subset. A failed product bound can mix unattainable endpoints from different histories. The coupled-distance example has every physical ratio at least 0.99936024 while a covering box contains a ratio at most 0.25025011. Field equations, stability, optical paths and the physical enclosures have separate analytic and computational support.

## Relationships


## Sources

- [Research/Problems/magnetized-affine-clock-comparison/calculations/correlated-echo-readings.json](<../../Research/Problems/magnetized-affine-clock-comparison/calculations/correlated-echo-readings.json>) `json:/approximate_bounds` SHA256 `13d994475e6da3ad47d0ca4e50a4c8bbdd076e79ac430d1d8201b793d3952339` (current)
- [Research/Problems/magnetized-affine-clock-comparison/results.json](<../../Research/Problems/magnetized-affine-clock-comparison/results.json>) `json:/results/12/statuses/scientific_review` SHA256 `78e0388d49815d18c4015c2d01a2a7771216c1cb6482b8661a0501c1813c9065` (current)
- [Research/Problems/magnetized-affine-clock-comparison/lean/evidence.json](<../../Research/Problems/magnetized-affine-clock-comparison/lean/evidence.json>) `json:/theorem` SHA256 `0463f824c7909324b0241c1bd5bbaea1cf4da92d5c2dd4b1ae250857d9136aed` (current)
- [Research/Problems/magnetized-affine-clock-comparison/note.typ](<../../Research/Problems/magnetized-affine-clock-comparison/note.typ>) `lines:236-248` SHA256 `be78b1025dd053d6b7f7ef1310158be2c4efd97acbaafbf32dfecf19a815f393` (current)
- [Research/Problems/magnetized-affine-clock-comparison/note.typ](<../../Research/Problems/magnetized-affine-clock-comparison/note.typ>) `lines:269-271` SHA256 `be78b1025dd053d6b7f7ef1310158be2c4efd97acbaafbf32dfecf19a815f393` (current)
- [Research/Problems/magnetized-affine-clock-comparison/lean/AEtherFlow/GRBenchmark/MagneticEchoRatio.lean](<../../Research/Problems/magnetized-affine-clock-comparison/lean/AEtherFlow/GRBenchmark/MagneticEchoRatio.lean>) `lines:8-46` SHA256 `c2872335c9b90e598690c3fa3d240ec87362d1b95279244d7e7a82758c61191e` (current)

## Backlinks

