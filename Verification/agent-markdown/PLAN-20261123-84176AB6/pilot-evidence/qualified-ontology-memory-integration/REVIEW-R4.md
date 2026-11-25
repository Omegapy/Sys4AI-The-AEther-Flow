# Ontology Memory integration candidate review

**Revision required.** The released evidence supports the three factual amendments in principle. The current text leaves material ambiguity about which state the adapter may change, how it builds the query list, when a frozen error propagates, and who selects eligible records and checks current versions.

## Exact review inputs

| Frozen input | SHA-256 |
| --- | --- |
| `release.json` | `b41e706df944b24676ae9819519190d4b1ad5e747e488c77adb1d5b484f4eaed` |
| `BASELINE.md` | `7b0a6b260b3e086d4e5af650e218acc238910901057fd4ba3467081478d6d98b` |
| `candidate-memory-integration.md` | `def3961a599ba80c034785c8e7a0afeefc59eb050ccf8c45e7fe799e03cb5617` |
| `.agents/skills/ontology/references/memory-integration.md` | `9fe98edb75d3deb2d57b01faf1d0c648db3572c737f51b8507393de5d20f13f7` |
| `.agents/skills/ontology/SKILL.md` | `6b8c22d082031a46c7cf702f6e40f4ea33537c8dad2e3bd08cfd91614676f4a7` |
| `.agents/skills/ontology/scripts/ontology_memory.py` | `05bb68de9c00034bb0fb843c5b28a3e4607fc253873479144c3e945410c27a8a` |
| `.agents/skills/ontology/tests/test_query_memory.py` | `5183a44bdf8c50891b77734ac100df3b47a2b68bb0a759ebf80b40d0876e1871` |
| `adapter-failures.json` | `c1cb6e5500f7a292cc5809dffb1fb33a45df86a005da0ca8222b2dbc1a9a8c63` |
| `installed-memory-tests.txt` | `d83be89eb2acdf9ca145cb8d4b66fb84a6fbe584c8708a828a04ed82edd40410` |
| `.agents/skills/memory/scripts/memory_search.py` | `e0371fc09358720efa919bf0bcb38d1e4429f6a872c8041f97375a64ef16362c` |
| `.agents/skills/memory/scripts/memory_packet.py` | `719633b9a956f1dc3cc662798a9d8ff3d1bea57b63ee63a58d181bda1f50b9b4` |
| `.agents/skills/ontology/scripts/ontology_knowledge.py` | `4279ef831859aa7890ad2c23cc6405b33b33878bfb76c8971ac5c73100d082af` |

The candidate release verifies the bytes of every retained context source against the frozen baseline. Candidate and note line numbers below refer to these versions.

## Baseline to candidate

| Baseline decision | Candidate lines | Fidelity finding |
| --- | --- | --- |
| 1. Caller, root and owner | 3–8, 21, 34–35, 44–46 | Preserves the Ontology owner and selected-project caller. Restore the installed-store-only and no-change conditions. The parent skill still separates discovery, retrieval, current authority and derived writes. |
| 2. Installed interfaces | 3–7, 35–37 | Preserves all named APIs, selected package path, separate Python process and frozen delegate. Interpreter arguments, child environment and JSON transport were supporting implementation evidence in the baseline. |
| 3. Identity, mode and ordinary outcomes | 12–13, 23–28 | Matching IDs and deterministic lexical mode are present. The owner evidence supports distinct ordinary and hard branches and retained results. Narrow the soft branch wording to the actual transport and loaded-config cases. |
| 4. Frozen search | 6–7, 28–30, 46 | Correct delegate and explicit no-live-fallback rule. Clarify absent packet versus a supplied rejected reference and the adapter's nonempty-reference guard. |
| 5. Query expansion | 13–15 | Total maximum of eight and the categories of vocabulary are present. Restore original-query retention and restrict candidate labels and aliases to resolved approved matches. |
| 6. Historical eligibility | 15–21 | Preserves corpus and lifecycle ownership, evidence-driven qualification, historical-only status, draft/child exclusion, no-match status and authority distinction. Restore a direct freshness guard and make both accepted diagnostic branches conditional on active state. |
| 7. Search provenance and limits | 18–21 | Preserves disclosed provenance and limits. The released Memory source supplies note hash and source references. The exact effective result-limit field remains open. |
| 8. Explicit record selection and build | 34–37, 44–45 | Explicit derived build and appropriate historical-list source. Restore canonical Memory path arguments and apply qualification to both selection branches. |
| 9. Association request and result | 37–39 | Preserves repeated flag, exact detection and all three outcomes. Say the builder detects when no flag is supplied. The strongest-tier ranking behavior remains exact implementation evidence. |
| 10. Sidecar provenance and deterministic write | 34–35, 41–42 | Preserves explicit publication of deterministic derived output, exact destination, record/source versions, snapshot, status and provenance. The baseline's race checks and helper/evidence hash inventory are implementation details. |
| 11. Current sidecar read and stale limits | 34–35, 41–43 | Preserves ownership digest, stale-withholding and explicit rebuild. Name current record and ontology snapshot checks directly. |
| 12. Canonical authority and recovery | 44–46 | Preserve the no-insertion duty and state that the two publication operations have separate grants. Memory recovery and Task frozen-input rules are retained. Canonical proposal, preview and recovery duties remain on the parent skill's publication route. |

## Candidate to baseline

| Candidate clause | Original or new basis |
| --- | --- |
| 1, 10 and 32 | Line 1 preserves the exact original heading. The other headings organize existing material. |
| 3–8 | Note 3–9, Ontology `SKILL.md` 8 and 14, adapter `_installed`. Ownership wording does not preserve the complete original restraint. The new owner source `memory_search.search` verifies the packet delegate. |
| 12–13 | Note 11–13, Ontology `SKILL.md` 12 and 20, adapter `_installed` and `search_memory`. The owner search routes live `lexical` without the backend branch and packet search reports `frozen-lexical`. |
| 13–15 | Note 18–20 and adapter `expand_query`. Deduplication applies to the assembled query list. The original wording requires resolved vocabulary. |
| 15–21 | Note 20–25, Ontology `SKILL.md` 8 and 12, adapter `qualified_history` and `search_memory`, Memory `rank_documents`. Informational qualifications and `historical_only` come from the released diagnostic amendment. The authority sentence follows the scope owner and historical row output. |
| 23–30 | Note 13–16 with owner-supported amendment. Adapter `_installed` and `search_memory` classify ordinary, hard and partial outcomes. Memory `search`, packet `load_packet`/`search_packet` and Ontology `knowledge` establish the packet, failure and mixed-query boundaries. |
| 34–37 | Note 27–30 and 36–40, Ontology `SKILL.md` 14, adapter `memory_inputs` and `link_memory`. The released listing amendment reflects `load_records(..., historical=True)` and the adapter's active/qualified filter. |
| 37–39 | Note 29–32 and adapter `link_memory`. Status literals and candidate IDs are existing behavior. No supplied owner disposition changes the ranking rule. |
| 41–43 | Note 36–40 and adapter `memory_inputs`, `link_memory` and `read_links`. Exact per-record current versions and current snapshot are the comparison basis. |
| 44–46 | Note 33–34 and 41–42, Ontology `SKILL.md` 14–16. The original prohibits insertion, and the scope owner retains separate publication effects. |

## Owner-backed factual amendments

- **Diagnostic qualification.** `ontology_memory.py` 84–89 and 110–122 admit a `memory` row only when active and qualified. Qualification accepts no diagnostics, or `historical_support == 'supported'` and all severities `info`. The adapter emits `historical_only` for admitted rows with diagnostics and copies the supplied `verified_current` value separately. `adapter-failures.json` reports all four qualification examples, including the unsupported informational and unresolved cases. `memory_search.py` 67–113 shows how the row receives evidence, diagnostics, source references and note hash. `memory_packet.py` 87–162 and 185–220 independently require diagnostics-free canonical Memory records at packet build and validation. Candidate 16–21 accurately adds the informational branch and historical label, subject to the explicit active-state and freshness wording below. It grants no broader frozen-packet selection permission.
- **Ordinary, hard and partial outcomes.** `_installed` at `ontology_memory.py` 12–61 classifies missing installation/config, loaded-config ID mismatch, OS launch failure, timeout and other handled structured Memory rejection as soft in `search_memory`. It raises prefixed codes for the four named security/identity errors and `memory_interface_failed` for invalid JSON or failed exit without a structured error. `search_memory` 103–128 stops expansion on the first soft outcome and returns partial `ok` history when it has retained matches, with the limitation. `ontology_knowledge.py` 111–147 combines soft results with independently available current/definition rows. A raised search error propagates because `knowledge` does not catch it. Its catch is for `read_links`. The supplied adapter receipt supports the named failure classifications with an actual adapter and fixture subprocess responses where stated. The partial-result distinction follows the released source. Candidate 23–28 recognizes these branches, with precision fixes below.
- **Frozen outcomes.** `memory_search.py` 116–126 selects `search_packet` for any non-`None` selector. `memory_packet.py` 53–57, 185–230 and 256–264 requires a path/hash reference, checks exact bytes and inputs, and searches the frozen documents. A `None` selector at a frozen ontology boundary yields unavailable before lookup. A supplied nonempty reference rejected with a structured Memory error propagates `memory_<code>`. Config/installation/identity checks may still stop first with their soft outcomes, and the adapter's truthiness guard leaves a supplied falsey malformed value such as an empty mapping on the ordinary structured-error branch. It still goes through Memory packet validation and cannot fall back to live search. The supplied adapter receipt observes both real missing and real rejected packet branches. The installed-test log reports a frozen test that excludes new live records. Candidate 28–30 preserves no fallback but currently conflates missing with inexact and overgeneralizes the hard-rejection trigger.
- **Accessible historical list.** `_installed` calls `load_records(..., historical=True)` and `memory_inputs` captures accessible historical inputs, including versions of records excluded from associations. `link_memory` 145–194 applies active and evidence qualification after both the explicit-path and default-list branches. The supplied installed test for a new excluded record, config and helper changes passed. Candidate 35–37 correctly changes the default source from an active list to a historical list, but its current grammar ties the active/qualified gate only to the default branch.

## Required wording changes

- **3–8, adapter boundary.** Naming Memory as owner leaves out the adapter's affirmative duty to use the selected installed store only and preserve its schema, configuration, capture setting, corpus, records, publisher and backend choice. Restore both conditions from note 3–9. The existing parent skill forbids several mutations, and the reference itself carried the full boundary.
- **13–15, query scope and order.** “Deduplicate the original query first” instructs a change to the original query rather than to the expanded list. “Approved concept labels” also omits resolution against the original query. Keep the original query first, append resolved approved labels, aliases and one-hop related vocabulary, then deduplicate query strings and cap the total at eight. This preserves the rule in note 18–19 and `expand_query`.
- **16–21, active and freshness gates.** Make `active` an explicit prerequisite for both diagnostic branches. Name supported historical evidence as the condition for informational diagnostics. Preserve that stale or otherwise unqualified evidence cannot count as verified, and retain the supplied freshness/verification distinction for admitted historical-only rows. The current authority statement covers a separate duty.
- **23–30, failure and frozen boundaries.** Name OS launch failure or timeout and loaded-config ID mismatch in the soft branch. Keep previously collected eligible history with its limitation and `ok` status. State the unavailable frozen branch as no packet supplied, so a supplied inexact reference still follows its applicable reported-error branch. Limit hard packet-rejection wording to the structured rejection of a nonempty supplied reference. Keep the existing no-live-fallback rule.
- **35–38, flag values, actor and default.** Restore exact canonical Memory paths as repeated `--record` values. With none, the adapter lists accessible historical records. Require active and qualified records in either case. With no `--concept`, the builder detects exact labels or aliases in each record. The current parallel imperatives leave the default detection actor and trigger unclear.
- **41–46, exact verification and write effects.** “Current Memory and Ontology versions” can refer to installed software versions. Name current record and other bound Memory input versions and the current ontology snapshot. Keep the adapter's original prohibition on inserting `ontology_refs` in `memory-v1` records without implying a duty to repair preexisting fields. State that Memory publication and ontology publication are separately granted operations, so the derived build does not read as a direction to exercise either canonical grant.

## Interfaces, evidence limits and stop

- All original inline-code literals occur exactly in the candidate. The original level-one title is exact and the two level-two headings add navigation. Neither file contains a relative Markdown link. Ontology `SKILL.md` 14 still points at `references/memory-integration.md` from the skill directory without a heading anchor. The code-spelled package and sidecar paths match the released source and refer to the selected project root. The prose term `memory-v1` becomes “Memory v1” at candidate 44. Restore the original spelling with the no-insertion duty. The released files establish no parser dependency on that prose spelling and no unsafe local link change.
- `memory_search.rank_documents` now resolves the baseline's source-hash field question at the row level. `ontology_knowledge.knowledge` passes the selected bound to an unreleased `envelope` implementation, so the returned effective result-limit field remains unverified. Keep the original disclosure duty. Exact CLI option parsing, explicit lexical match tiers, broader line-locator bindings and generated-output owner behavior remain outside this release.
- The two supplied read-only evidence files report 15 passing installed tests and bounded adapter outcomes. This review verified frozen bytes and inspected implementation and reported evidence. The exact current candidate still needs an affected-clause recheck after revision. Stop at this review and its verified digest.
