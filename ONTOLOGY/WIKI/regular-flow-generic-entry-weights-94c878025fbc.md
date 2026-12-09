# Finite row-weight theorem and its Lean assumptions

> Generated from canonical ontology. Edit the owning canonical record, then run build-wiki explicitly.

[Wiki index](INDEX.md)

Stable ID: `urn:sys4ai:ontology:project:sys4ai-the-aether-flow:regular-flow-generic-entry-weights`

Kind: instance. Lifecycle: **approved**. Fact classification: asserted.
Module: project (project-local). Source freshness: current.

What does the generic Lean theorem prove about a four-row array? For k = (4,8,8,1), any nonzero entry fixes the common multiplier μ to the embedded weight kᵢkⱼ. The four rows have no common weight. The theorem AEtherFlow.Countermodels.RegularFlowConformal.noConformalNonzeroRows therefore rules out the entrywise scaling identity in an array with at least one nonzero entry in every row. Its checked export contained 127 declarations, of which 95 were reachable from the theorem, with zero logical axioms.

Canonical edit location: [ONTOLOGY/modules/project/articles/flow-symmetry-conformal-geometry.jsonld#/@graph/5](<../../ONTOLOGY/modules/project/articles/flow-symmetry-conformal-geometry.jsonld>) `/@graph/5`

## Scope and distinctions

Supply a scalar type with a chosen zero, a binary operation m and an injective map ι from the natural numbers. At each nonzero final factor v, m(a,v) = m(b,v) implies a = b. For all i,j the scaling hypothesis is m(ι(kᵢkⱼ),Hᵢⱼ) = m(μ,Hᵢⱼ), with the same μ for all four rows. The zero-axiom count belongs to the generic theorem's checked export. The separate theorem about literal real matrices has its own dependency closure. This result verifies a finite algebraic step. The smooth flow-box and metric constructions have written proofs.

## Relationships


## Sources

- [Research/Problems/flow-symmetry-conformal-geometry/results.json](<../../Research/Problems/flow-symmetry-conformal-geometry/results.json>) `json:/results/5` SHA256 `928833258bc08b705f8cb89b8f6cea80fc4b150b6c5a3a6c44690f77b60a44f4` (current)
- [Research/Problems/flow-symmetry-conformal-geometry/lean/AEtherFlow/Countermodels/RegularFlowConformal.lean](<../../Research/Problems/flow-symmetry-conformal-geometry/lean/AEtherFlow/Countermodels/RegularFlowConformal.lean>) `lines:11-33` SHA256 `18758a8cfea7341caf0a0c29311bd437c853e0457cc756411eed30b8eed6a7d6` (current)
- [Research/Problems/flow-symmetry-conformal-geometry/README.md](<../../Research/Problems/flow-symmetry-conformal-geometry/README.md>) `lines:19-24` SHA256 `900167c6cb1e29357b41eeb18719ea5ec395430a295a9bd1a75f17300963b748` (current)
- [Research/Problems/flow-symmetry-conformal-geometry/note.typ](<../../Research/Problems/flow-symmetry-conformal-geometry/note.typ>) `lines:70-76` SHA256 `8a8a12675a0b5df4974cc647ad6420c9c2d20648c03926248bf6838766789186` (current)

## Backlinks

