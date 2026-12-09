# Real matrix congruence obstruction for the diagonal stretch

> Generated from canonical ontology. Edit the owning canonical record, then run build-wiki explicitly.

[Wiki index](INDEX.md)

Stable ID: `urn:sys4ai:ontology:project:sys4ai-the-aether-flow:regular-flow-real-matrix-congruence`

Kind: instance. Lifecycle: **approved**. Fact classification: asserted.
Module: project (project-local). Source freshness: current.

What does the literal real-matrix theorem exclude, and how does it use the finite result? For D = diag(1,2,2,1/4), no nonsingular real 4 × 4 matrix G satisfies DᵀGD = λG for any real λ. Nonsingularity supplies a nonzero entry in each row. Multiplying the entry equations by sixteen and using kᵢ = 4dᵢ and μ = 16λ reduces them to the generic contradiction. The Lean declaration is AEtherFlow.Countermodels.RegularFlowRealMatrix.noRealMatrixConformal.

Canonical edit location: [ONTOLOGY/modules/project/articles/flow-symmetry-conformal-geometry.jsonld#/@graph/6](<../../ONTOLOGY/modules/project/articles/flow-symmetry-conformal-geometry.jsonld>) `/@graph/6`

## Scope and distinctions

G is a real matrix indexed by Fin 4 with det G ≠ 0. Its symmetry, signature and the sign of λ are unrestricted. The reduction uses the real embedding of natural numbers, cancellation at a nonzero real entry, and the correspondence between the four matrix indices and the four row labels. The identity witnesses nonsingularity alone. The matrix supported only at the time–time entry witnesses congruence at λ = 1 when nonsingularity is dropped. The checked real dependency closure uses classical choice, quotient soundness and propositional extensionality. The theorem's conclusion concerns a fixed real matrix equation.

## Relationships


## Sources

- [Research/Problems/flow-symmetry-conformal-geometry/results.json](<../../Research/Problems/flow-symmetry-conformal-geometry/results.json>) `json:/results/6` SHA256 `928833258bc08b705f8cb89b8f6cea80fc4b150b6c5a3a6c44690f77b60a44f4` (current)
- [Research/Problems/flow-symmetry-conformal-geometry/lean/AEtherFlow/Countermodels/RegularFlowRealMatrix.lean](<../../Research/Problems/flow-symmetry-conformal-geometry/lean/AEtherFlow/Countermodels/RegularFlowRealMatrix.lean>) `lines:28-40` SHA256 `d3ebdd124f5016b29b8fd3213d22658539fef5591da5791f5b0a6ea774beaf55` (current)
- [Research/Problems/flow-symmetry-conformal-geometry/lean/AEtherFlow/Countermodels/RegularFlowRealMatrix.lean](<../../Research/Problems/flow-symmetry-conformal-geometry/lean/AEtherFlow/Countermodels/RegularFlowRealMatrix.lean>) `lines:45-82` SHA256 `d3ebdd124f5016b29b8fd3213d22658539fef5591da5791f5b0a6ea774beaf55` (current)
- [Research/Problems/flow-symmetry-conformal-geometry/note.typ](<../../Research/Problems/flow-symmetry-conformal-geometry/note.typ>) `lines:74-80` SHA256 `8a8a12675a0b5df4974cc647ad6420c9c2d20648c03926248bf6838766789186` (current)

## Backlinks

