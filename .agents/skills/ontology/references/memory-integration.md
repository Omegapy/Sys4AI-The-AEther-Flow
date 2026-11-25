# Memory integration

Ontology owns this adapter. Use only the selected project's installed
`.agents/skills/memory/scripts/` package in a separate Python process. Call
`memory_core.load_config`, `load_record`, `load_records` and `memory_search.search`.
Frozen `memory_search.search(packet=...)` delegates to `memory_packet.search_packet`.
Preserve the Memory store, schema, configuration, capture setting, corpus,
records, publisher and backend.

## History

Require matching project IDs. Request and report deterministic lexical
retrieval without backend startup or certification. Keep the original query
first, add resolved approved concept labels, aliases and one-hop related
vocabulary, then deduplicate and cap the total at eight.

Require active memory rows. Accept zero evidence diagnostics or supported
history with only informational diagnostics. Mark the latter `historical_only`
and report `verified_current` separately. Follow Memory corpus and lifecycle rules.
Exclude drafts, excluded child content and stale evidence without supported
history. Report record IDs, note/source hashes, limits, match routes and
limitations. Available retrieval without eligible matches returns
`no_matching_historical_evidence`. Verify current authority separately.

Absent installation or configuration, loaded ID mismatch, OS launch failure,
timeout and other handled ordinary Memory errors stop expansion with an
unavailable limitation. Keep independent Ontology results and return any
eligible history already collected as `ok` with that limitation. A structured
Memory error propagates as `memory_<code>` for `excluded_source`, `unsafe_path`,
`project_identity` or `symlink_path`, or with a nonempty supplied packet
reference. Invalid JSON or a failed response without a structured error yields
`memory_interface_failed`. Use the exact Memory packet path and digest for
frozen history. Frozen Ontology without a supplied Memory packet reports
unavailable before lookup. Never fall back to live data in a frozen query.

## Derived links

Explicitly run `link-memory` to build or refresh the deterministic
`.sys4ai/ontology/links/memory-records.json`. Repeat `--record` for exact canonical
Memory paths. With none, the adapter lists accessible historical records.
Both selections require active, qualified records. Repeat `--concept` to
request associations. Otherwise the builder detects exact labels and aliases
in each record. A single match yields `derived_association`, several yield
`ambiguous` with candidate IDs, and none yields `unmatched`.

Retain record/source versions, Ontology snapshot, status and provenance.
Readers check ownership digest, current record and other bound Memory input
versions, and current Ontology snapshot. Withhold stale associations after
changed or hand-edited inputs. Preserve canonical concepts and memory-v1
records. Never insert `ontology_refs`. Memory and Ontology publication are
separately granted operations. Follow existing Memory recovery and Task
frozen-input rules.
