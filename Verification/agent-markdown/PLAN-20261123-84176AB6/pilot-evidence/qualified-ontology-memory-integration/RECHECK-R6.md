# Ontology Memory integration R6 recheck

**Pass for the six affected clauses.** R6 resolves all six R4 findings against the unchanged baseline and adapter. The three factual amendments remain within the released owner evidence.

| Exact input | SHA-256 |
| --- | --- |
| `release.json` | `5d0c78687469a6052aad23502a32165c185c769888de8dfa11e9243ee5abb89f` |
| `memory-integration-r6.md` | `4dd46f743e9b430cfbd24ef536f39a25b939d56e360a3e4fc69662f744b85b1b` |
| `REVIEW-R4.md` | `46cc61c5ab7027f1fc01bfa059db66152c419379b298bf59192dfe6c4deecc57` |
| `candidate-memory-integration.md` | `def3961a599ba80c034785c8e7a0afeefc59eb050ccf8c45e7fe799e03cb5617` |
| `BASELINE.md` | `7b0a6b260b3e086d4e5af650e218acc238910901057fd4ba3467081478d6d98b` |
| `.agents/skills/ontology/scripts/ontology_memory.py` | `05bb68de9c00034bb0fb843c5b28a3e4607fc253873479144c3e945410c27a8a` |
| `adapter-failures.json` | `c1cb6e5500f7a292cc5809dffb1fb33a45df86a005da0ca8222b2dbc1a9a8c63` |

## Affected clauses

| R4 finding | R6 lines | Resolution and evidence |
| --- | --- | --- |
| Adapter boundary | 3–8, 12–13 | The selected installed package is exclusive, and its store, schema, configuration, capture setting, corpus, records, publisher and backend are protected. The same public read interfaces run in a separate Python process. The owner keeps matching identity and lexical retrieval without backend startup or certification. Baseline 1–3 and adapter `_installed`. |
| Query scope and order | 13–15 | The original query stays first. Resolved approved concept labels, aliases and one-hop vocabulary extend the list. Deduplication and the total cap of eight apply to the assembled list. Baseline 5 and adapter `expand_query`. |
| Active and freshness gates | 17–23 | Every retained row must be active. The qualification branches are zero diagnostics or supported history with only informational diagnostics. The latter is `historical_only`, with `verified_current` reported separately. The exclusions, provenance, eligible no-match outcome and independent authority check stay explicit. Packet creation and validation retain their existing owner requirements. Baseline 6–7 and adapter `qualified_history`/`search_memory`. The four reported eligibility cases support this bounded amendment. |
| Failure and frozen boundaries | 25–34 | Soft failures distinguish loaded ID mismatch and launch/timeout from structured hard errors and invalid process responses. They stop expansion and preserve independent Ontology results plus eligible partial `ok` history with the limitation. No supplied packet at the frozen Ontology boundary is unavailable before Memory lookup. A structured error with a nonempty supplied packet reference propagates as `memory_<code>` and exact path/digest binding remains required. The no-live-fallback rule also covers a rejected selector. Baseline 3–4, adapter `_installed`/`search_memory`, and the reported missing/rejected packet and process outcomes. |
| Flag values, actor and default | 38–44 | Repeated `--record` takes exact canonical Memory paths. With no flag, the adapter asks for accessible historical records. Both selections use the active and qualification gates. The builder detects exact labels and aliases when the caller supplies no `--concept`, and the three existing association outcomes remain explicit. Baseline 8–9 and adapter `_installed`, `memory_inputs` and `link_memory`. |
| Exact verification and write effects | 38–39, 46–52 | The derived build and refresh remain explicit. Current record versions, other bound Memory input versions, current Ontology snapshot and ownership digest determine sidecar freshness. Stale links stay withheld. The build preserves canonical concepts and memory-v1 records, prohibits `ontology_refs` insertion, and retains separate publication grants and existing Memory recovery and Task frozen-input restrictions. Baseline 10–12 and adapter `link_memory`/`read_links`. |

## Markdown and verification scope

The original `# Memory integration` heading and each inherited inline-code literal are exact. `## History` replaces an R4 heading that was only in the staged candidate. `## Derived links` remains ordinary Markdown. The previously verified ontology skill points to the canonical reference without a fragment. R6 adds no Markdown link destination, and the exact package and sidecar paths retain their selected-project root context. The original `memory-v1` spelling is restored.

The recheck verified all released hashes, displayed R6 and the prior review, and compared the exact R4-to-R6 diff against retained owner evidence. Earlier limits concerning the external result envelope, ranking tiers, CLI parser and broader source bindings retain their prior evidence status. This finding applies to the six affected clauses in the exact R6 bytes.
