# Finite timing bounds for locating a rotation zero and testing its rank

> Generated from canonical ontology. Edit the owning canonical record, then run build-wiki explicitly.

[Wiki index](INDEX.md)

Stable ID: `urn:sys4ai:ontology:project:sys4ai-the-aether-flow:affine-clock-rotation-zero-resolution`

Kind: instance. Lifecycle: **approved**. Fact classification: asserted.
Module: project (project-local). Source freshness: current.

Under what conditions can a finite clock array locate a rotation zero and certify that the original clock cannot lift through it? Let A estimate the rotation derivative at the proposed center and Z the rotation there. Let s be the smallest singular value of A, ε_J and ε_X the derivative and center error bounds, and V_R a bound on derivative variation over a closed search ball of radius R. If s>ε_J+V_R and ‖Z‖+ε_X≤(s−ε_J−V_R)R, contraction gives one zero in the ball, displaced by at most (‖Z‖+ε_X)/(s−ε_J−V_R). The true derivative there has smallest singular value at least s−ε_J−V_R. Its positive margin excludes the original local lift.

Canonical edit location: [ONTOLOGY/modules/project/articles/affine-clock-lift-correspondence.jsonld#/@graph/8](<../../ONTOLOGY/modules/project/articles/affine-clock-lift-correspondence.jsonld>) `/@graph/8`

## Scope and distinctions

Use a calibrated spatial chart, independent uniform componentwise second- and third-derivative bounds over the full cube swept by the averaging faces, and a validated per-loop error bound. A separately known nearby zero can instead use its own location and derivative-variation bounds. For |η|=1/8, R=1/32 and δ=10⁻⁸ in normalized units, the rank lower bounds are 0.04038 at r=1/16 and 0.03749 at r=1/8. The corresponding zero-distance upper bounds are 0.001232 and 0.010161. Both zero controls have no positive rank margin. The enclosures concern synthetic constrained data. A physical measurement needs independent geometry, smoothness and timing evidence. Invertibility away from a zero does not exclude a smooth representation.

## Relationships


## Sources

- [Research/Problems/affine-clock-lift-correspondence/calculations/interval-certificate.json](<../../Research/Problems/affine-clock-lift-correspondence/calculations/interval-certificate.json>) `json:/printed_table` SHA256 `2585504d9c7be12ec69bed878899495c5ccc05ba279079a3a579ee35531c1d00` (current)
- [Research/Problems/affine-clock-lift-correspondence/calculations/interval-certificate.json](<../../Research/Problems/affine-clock-lift-correspondence/calculations/interval-certificate.json>) `json:/rational_certificates` SHA256 `2585504d9c7be12ec69bed878899495c5ccc05ba279079a3a579ee35531c1d00` (current)
- [Research/Problems/affine-clock-lift-correspondence/note.typ](<../../Research/Problems/affine-clock-lift-correspondence/note.typ>) `lines:149-162` SHA256 `e80bce96c9882a621031d852702e30c06f879f39ce94fe5b574669ac9bb9f4ac` (current)
- [Research/Problems/affine-clock-lift-correspondence/note.typ](<../../Research/Problems/affine-clock-lift-correspondence/note.typ>) `lines:165-184` SHA256 `e80bce96c9882a621031d852702e30c06f879f39ce94fe5b574669ac9bb9f4ac` (current)
- [Research/Problems/affine-clock-lift-correspondence/reproduce.py](<../../Research/Problems/affine-clock-lift-correspondence/reproduce.py>) `lines:35-57` SHA256 `294c4eef78e9d661d9b0cf37aa9876bdd2235315d9f3805c3d074e8e9ac16a0b` (current)

## Backlinks

