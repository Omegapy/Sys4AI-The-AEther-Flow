# Ontology operating references R2 recheck

The standards API resolves its five R1 holds. The Commands guide restores specific diagnostics and the full final-input recheck. One material hold remains on the standards-worker recertification trigger. [R1 review](REVIEW.md#remaining-holds)

## Remaining hold

**Commands, line 57.** The baseline requires recertifying the existing standards worker “if its inputs changed.” R2 ties the trigger to the worker again and specifies “if its certified inputs changed.” The frozen sources give no basis for limiting the trigger to already certified inputs. That qualifier can exclude a changed worker input that the baseline covers. Restore “if its inputs changed.” R2 already restores the duty to recheck **all final inputs** after documentation changes. Canonical sources and historical memory disposition still come first, with applicable worker recertification and memory projection and index maintenance before the required rebuilds. Missing scope and failed dependencies stay pending. [Baseline commands](baseline/.agents/skills/ontology/references/commands.md), [R1 commands](previous/.agents/skills/ontology/references/commands.md), [R2 commands](candidate/.agents/skills/ontology/references/commands.md)

## Resolved wording holds

| R1 finding | R2 disposition |
| --- | --- |
| Read diagnostics | Missing configuration and unsafe or unavailable sources again receive specific diagnostics. The refusal of implicit repair carries forward. [R2 commands](candidate/.agents/skills/ontology/references/commands.md) |
| SHACL validation mode | `validate` runs pySHACL with inference, JS, imports and advanced executable extensions disabled. The exact guarded `shapes` and `triples` options and distinct outcomes carry forward. [R2 standards API](candidate/.agents/skills/ontology/references/standards.md) |
| Generated membership lists | The generated lists preserve every member and its order. Deterministic named cells, identical suffix sharing within one call and first/rest validation carry forward. [R2 standards API](candidate/.agents/skills/ontology/references/standards.md) |
| Selected query graphs | FROM and FROM NAMED again use only already selected local graph IDs. Clause removal before in-memory execution still prevents retrieval. [R2 standards API](candidate/.agents/skills/ontology/references/standards.md) |
| Query result normalization and order | `query` normalizes unordered SELECT bindings and graph results and preserves explicit ORDER BY result order, with SPARQL's unspecified tie order. [R2 standards API](candidate/.agents/skills/ontology/references/standards.md) |
| Preview input and result | `overrides` accepts exact bytes for selected core or extension files and their companion locks. The API marks the returned result `context.preview = true`. [R2 standards API](candidate/.agents/skills/ontology/references/standards.md) |

## Static verification

All 13 frozen source digests and the target digest and byte-count bindings matched. The three versions have the same six ordered headings, ten full links and 192 ordered inline-code spans. All four fenced examples are byte-identical. The CLI query defaults through Explorer rollback, the SHACL authoring-default paragraph and the standards API's export through proof-scope text also match byte for byte. The R1-to-R2 diff is confined to the reviewed clauses. Runtime behavior and matched-reader cost are outside this source recheck. [Release](release.json), [Interface binding](interfaces.json)

| Candidate | Bytes | R2 SHA-256 |
| --- | ---: | --- |
| Ontology commands | 20,764 | `daeaa4c86132711093698cf1a2594df00c7a2e5047c25e3b92bedf87a532533d` |
| Optional standards and inference API | 7,233 | `5a637288235740967bd10412686d0eaf0d48d6a6517d4599bb05942bbcd1c17c` |
