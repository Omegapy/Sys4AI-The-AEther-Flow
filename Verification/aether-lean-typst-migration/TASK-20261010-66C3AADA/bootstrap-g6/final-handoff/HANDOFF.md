# Æther-Flow Lean and Typst migration handoff

The pinned Lean and native Typst workflow was observed under the selected macOS arm64 runtime. This handoff records qualified operation, local delivery and mathematical coverage separately.

## Lean and Typst migration

The [Lean workspace](../../../../../aether-flow-ontology/lean) pins Lean 4.34.0 and mathlib revision `5ed2965256430c3649e86755f9576b54eca72435`.
The [editable Typst papers](../../../../../aether-flow-ontology/publication) use Typst 0.15.1 with the [shared native APA bibliography](../../../../../aether-flow-ontology/publication/shared/bibliography.yml) and the [Lean and Typst writing adapter](../../../../../.agents/skills/communication-physics-writing/references/lean-typst-publication.md).
The [family record](../../../../../Research/manuscript-family.json) identifies all nine current reviewed local PDFs. The family contains 118 reviewed pages. The [projector paper and its source records](../../../../../Research/Problems/observer-rest-projector/migration-v2/research-manifest.json) carries the checked pilot and the separately delivered incomplete example. The [current editable pilot source](../../../../../Research/Problems/observer-rest-projector/migration-v2/exposition-final.typ) preserves the adopted-GR scope. The [source-boundary audit record](../../../../../Research/Problems/source-boundary-audit/migration-v2/research-manifest.json) keeps its unresolved research status. Project publication is local. Journal submission and external distribution require separate authorization.

| Canonical local PDF | Reviewed pages |
| --- | ---: |
| [aether_flow_ontology.pdf](../../../../../aether-flow-ontology/aether_flow_ontology.pdf) | 63 |
| [aether_flow_consistency.pdf](../../../../../aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_consistency.pdf) | 5 |
| [aether_flow_dynamics.pdf](../../../../../aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_dynamics.pdf) | 6 |
| [aether_flow_exact_closure_flagship_article.pdf](../../../../../aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_flagship_article.pdf) | 9 |
| [aether_flow_exact_closure_note.pdf](../../../../../aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_note.pdf) | 5 |
| [aether_flow_exact_closure_sequence_overview.pdf](../../../../../aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_sequence_overview.pdf) | 6 |
| [aether_flow_foundations.pdf](../../../../../aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_foundations.pdf) | 10 |
| [aether_flow_geometry.pdf](../../../../../aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_geometry.pdf) | 8 |
| [aether_flow_relativistic_recovery.pdf](../../../../../aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_relativistic_recovery.pdf) | 6 |

The [ten retained formal-reader observations](../../MANAGER-G6/retired-tex-source-qualification/final-current-cutover-observations-r2458.json) record 23 checked theorems from four proof packages
and 6 elaborated declarations with proof unverified.
The proof packages cover scoped logic, model transport, ordered projector algebra and its decomposition.
The projector identities use real bilinearity, positive `c` and `g(u,u) = -c²`.
The concrete two-dimensional witness establishes that those hypotheses are satisfiable.
The [claim-disposition map](../../../../../Research/lean-migration-map.json) gives the disposition of each source claim and identifies its exact evidence and next obligation.

### Remaining mathematical work

- Define the source-order object, its parameter domain, lawful source evolution and independent admissibility conditions. Establish model existence and justify a source-to-metric, clock or dynamics bridge before claiming reconstruction.
- The finite-basis tensor and inverse-metric bridge retains independently reviewed compile and replay evidence. Its public verification reached the 300-second deadline. The ordered algebraic projector and the finite-basis tensor correspondence have separate evidence.
- The Arena and ProperTime dependencies require complete structural exports. Actual attempts reached the 2,000,000,000-byte output limit and encountered a shared row larger than 8 MiB. CosmologicalRedshift also reached the output limit. LocalMeasurements completed its export and the installed reader refused an oversized row. The exact model-transport results remain conditional on their defined admissibility and observation maps.

## Local commands and recovery

- [physics-status-and-capabilities.md](../../../../../docs/physics-status-and-capabilities.md)
- [physics-builds-and-recovery.md](../../../../../docs/physics-builds-and-recovery.md)
- [sys4ai-runtime.md](../../../../../docs/sys4ai-runtime.md)

## Schemas, policies and reader settings

- [v2 research record schema](../../../../../tools/physics/schema/research-manifest-v2.json)
- [v2 publication artifact schema](../../../../../tools/physics/schema/artifact-manifest-v2.json)
- [typed record reader](../../../../../tools/physics/records_v2.py)
- [native delivery reader](../../../../../tools/physics/native_delivery.py)
- [research policy](../../../../../Policies/physics-research.md)
- [publication policy](../../../../../Policies/physics-publication.md)
- [memory corpus settings](../../../../../memory.yaml)
- [ontology source settings](../../../../../ontology.yaml)
- [Project app reading selection](../../../../../project-app.json)
- [pilot formal-status selection](../../../../../Research/formal-status.json)

## Observed acceptance evidence

The local reader checked the pilot PDF bytes, opened the titled Chrome viewer, and displayed both current Lean declarations and their linked Typst and Lean sources. Chrome automation could observe the opened tab and title. It could not inspect the generated Blob document directly. The independent [exact two-page review](../../work/G6-COMPANION-DELIVERY-WORKER/continuations/promote-final-companions/LAYOUT-REVIEW.json) covers the rendered content.

- [Current scientific correspondence for all nine papers](../final-foundations-notation/aggregate-source-review.json)
- [Canonical nine-paper edition](../../../../../Research/manuscript-family.json)
- [Family publication recovery journal](../../work/G6-FAMILY-DELIVERY-WORKER/notation-corrected-delivery/publications/5c047709d9fb9183b3d2b5ef80345a068d80eee6ba3e6a88c3053cffac567b75/journal-0021.json)
- [Current projector and incomplete-example records](../../../../../Research/Problems/observer-rest-projector/migration-v2/research-manifest.json)
- [Current source-boundary audit record](../../../../../Research/Problems/source-boundary-audit/migration-v2/research-manifest.json)
- [Current theorem and elaborated statement observations](../../MANAGER-G6/retired-tex-source-qualification/final-current-cutover-observations-r2458.json)
- [Final reindex and exact source lookup](../final-pilot-memory-lookup.json)
- [Final exact ontology and source lookup](../final-ontology-lookup.json)
- [Confined Project app observation](../final-pilot-browser-observation.json)
- [Isolated proof, publication and downstream invalidation](../final-pilot-freshness.json)
- [Forward requirement audit](../final-criterion-audit-evidence-v2.json)
- [Reverse change audit](../final-migration-reverse-audit.json)
- [Byte-level preservation of protected inputs](../final-original-preservation-r540.json)

## Tracking and distribution

The [approved requirements](../../../../../TRDs/trd_aether-flow-full-lean-4-and-typst-migration_2026-10-09.md) carry the original approval. The [Task record](../../../../../Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/TASK.md) records delivery evidence and the [implementation plan](../../../../../Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json) records implementation and preservation. At handoff the checkout was `main` at `919cb15d1c927c3c16f12bbab8bedf810aac76a7` with 0 staged paths. Distribution for this edition is local to the project.
