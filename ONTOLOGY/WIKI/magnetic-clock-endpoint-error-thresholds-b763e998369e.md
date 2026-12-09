# Sharp error thresholds for four increments and eight endpoint readings

> Generated from canonical ontology. Edit the owning canonical record, then run build-wiki explicitly.

[Wiki index](INDEX.md)

Stable ID: `urn:sys4ai:ontology:project:sys4ai-the-aether-flow:magnetic-clock-endpoint-error-thresholds`

Kind: instance. Lifecycle: **approved**. Fact classification: asserted.
Module: project (project-local). Source freshness: current.

For a pair of physical histories, how large must the reading errors be to make their measurements coincide? Let D be the largest corresponding true-increment difference in the four calibrated channels, and let e bound each endpoint error. The four measured increments can all coincide exactly when D≤4e. If corresponding true starts agree, all eight measured endpoints can coincide exactly when D≤2e. Midpoint constructions attain the respective bounds.

Canonical edit location: [ONTOLOGY/modules/project/articles/magnetized-affine-clock-comparison.jsonld#/@graph/10](<../../ONTOLOGY/modules/project/articles/magnetized-affine-clock-comparison.jsonld>) `/@graph/10`

## Scope and distinctions

Fix the two histories. Each endpoint error can vary independently in its calibrated nondimensional unit. Use an unwrapped phase, and impose common corresponding true starts for the eight-endpoint result. Across a family of histories the paper bounds D within an interval. These decimal enclosures do not give a single exact extremal D. Unequal per-channel tolerances call for the associated componentwise inequalities.

## Relationships


## Sources

- [Research/Problems/magnetized-affine-clock-comparison/results.json](<../../Research/Problems/magnetized-affine-clock-comparison/results.json>) `json:/results/10/statuses/scientific_review` SHA256 `78e0388d49815d18c4015c2d01a2a7771216c1cb6482b8661a0501c1813c9065` (current)
- [Research/Problems/magnetized-affine-clock-comparison/calculations/four-raw-readings.json](<../../Research/Problems/magnetized-affine-clock-comparison/calculations/four-raw-readings.json>) `json:/threshold_equal_eight_endpoints_with_identical_initial_true_values` SHA256 `6823301d10fccad63c5c1c6ec449c8a7b1731fef07f79aaad21b1555637577b9` (current)
- [Research/Problems/magnetized-affine-clock-comparison/calculations/four-raw-readings.json](<../../Research/Problems/magnetized-affine-clock-comparison/calculations/four-raw-readings.json>) `json:/threshold_equal_four_increments` SHA256 `6823301d10fccad63c5c1c6ec449c8a7b1731fef07f79aaad21b1555637577b9` (current)
- [Research/Problems/magnetized-affine-clock-comparison/note.typ](<../../Research/Problems/magnetized-affine-clock-comparison/note.typ>) `lines:199-213` SHA256 `be78b1025dd053d6b7f7ef1310158be2c4efd97acbaafbf32dfecf19a815f393` (current)

## Backlinks

