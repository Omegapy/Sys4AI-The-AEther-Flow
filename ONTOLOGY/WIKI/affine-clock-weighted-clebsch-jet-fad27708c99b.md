# The weighted Clebsch determinant at a represented zero

> Generated from canonical ontology. Edit the owning canonical record, then run build-wiki explicitly.

[Wiki index](INDEX.md)

Stable ID: `urn:sys4ai:ontology:project:sys4ai-the-aether-flow:affine-clock-weighted-clebsch-jet`

Kind: instance. Lifecycle: **approved**. Fact classification: asserted.
Module: project (project-local). Source freshness: current.

Which finite algebraic obstruction at a vorticity zero has a separate Lean proof? Let a and b be real triples, w≠0 a scalar and w(a×b)=0. For arbitrary derivatives dᵢ of the weight and arbitrary increments Aᵢ,Bᵢ of the two covectors, form the three columns dᵢ(a×b)+w(Aᵢ×b+a×Bᵢ). Their determinant vanishes. Each column is annihilated by a and b at the zero. If both covectors vanish then every column is zero.

Canonical edit location: [ONTOLOGY/modules/project/articles/affine-clock-lift-correspondence.jsonld#/@graph/4](<../../ONTOLOGY/modules/project/articles/affine-clock-lift-correspondence.jsonld>) `/@graph/4`

## Scope and distinctions

Use the oriented three-coordinate alternating product over the reals with all six increment triples free. The statement needs no Hessian symmetry. The exported theorem AEtherFlow.Finite.ClockLiftCorrespondence.weighted_clebsch_singular_at_zero matches the independently fixed type. The dependency audit lists propext, Classical.choice and Quot.sound. A separate fresh Lean 4.34.0 kernel run checked the compiled module. This implication supplies a necessary condition at a represented zero. Existence of smooth potentials, Einstein–dust realization and a clock-based measurement each require separate arguments.

## Relationships


## Sources

- [Research/Problems/affine-clock-lift-correspondence/lean/proof-evidence.json](<../../Research/Problems/affine-clock-lift-correspondence/lean/proof-evidence.json>) `json:/axiom_audit` SHA256 `af764e518b8309042a5404bd247bf184d8a86dc54aaff6f362f345fcdd546cd7` (current)
- [Research/Problems/affine-clock-lift-correspondence/calculations/expected.json](<../../Research/Problems/affine-clock-lift-correspondence/calculations/expected.json>) `json:/finite_product_rule` SHA256 `97398ea6167da07e808a98b0f8c39da363b9be0de9088232ac4ece2f41eee6d5` (current)
- [Research/Problems/affine-clock-lift-correspondence/lean/proof-evidence.json](<../../Research/Problems/affine-clock-lift-correspondence/lean/proof-evidence.json>) `json:/kernel_recheck` SHA256 `af764e518b8309042a5404bd247bf184d8a86dc54aaff6f362f345fcdd546cd7` (current)
- [Research/Problems/affine-clock-lift-correspondence/lean/proof-evidence.json](<../../Research/Problems/affine-clock-lift-correspondence/lean/proof-evidence.json>) `json:/target_match` SHA256 `af764e518b8309042a5404bd247bf184d8a86dc54aaff6f362f345fcdd546cd7` (current)
- [Research/Problems/affine-clock-lift-correspondence/note.typ](<../../Research/Problems/affine-clock-lift-correspondence/note.typ>) `lines:190-196` SHA256 `e80bce96c9882a621031d852702e30c06f879f39ce94fe5b574669ac9bb9f4ac` (current)
- [Research/Problems/affine-clock-lift-correspondence/lean/AEtherFlow/Finite/ClockLiftCorrespondence.lean](<../../Research/Problems/affine-clock-lift-correspondence/lean/AEtherFlow/Finite/ClockLiftCorrespondence.lean>) `lines:195-212` SHA256 `2e2a712cd8b1704f9eab7cf4788eee6f346768c7230eaf5700419df11a472f50` (current)

## Backlinks

