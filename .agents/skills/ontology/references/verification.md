# Verification and competency checks

Run the standard-library structural and competency checks on the selected root.

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python .agents/skills/ontology/scripts/check_ontology.py --project-root "$PWD"
```

Source equivalents are `SKILLS-depo/ontology/scripts/check_ontology.py` and
`SKILLS-depo/ontology/tests`. The command returns nonzero if either check fails
and reports exact configuration, module, canonical/source and helper versions.
If unsafe or unparseable inputs prevent graph loading, report competency
execution unavailable. That result cannot count as an empty pass. No
hosted CI, external service, LLM or new workflow provider is required.

Each selected module owns a manifest-declared `competency.json`. Project
extensions may add exact local files through `ontology.yaml`'s
`competency_files` array while preserving the shared core. Schema is
`{"schema_version":1,"questions":[...]}`. Give each question `id`, `intent`,
`query` and one or more observable expectations: `expected_ids`,
`expected_terms`, `expected_relations` (subject/predicate/object objects),
`expected_sources`, `expected_status` or `absent_ids`. Compare actual results.
Truncation fails the question. An LLM opinion supplies no pass evidence.

Core cases test meanings and operational distinctions. Project cases test
installed skill/role bindings and factual registry links. Structural negatives
cover unsafe paths/contexts, duplicate IDs, dangling targets, vocabulary
ambiguity, metadata/provenance, domain/range, cardinality and declared
acyclicity. Query tests cover determinism, byte/timestamp preservation, graph
bounds, source freshness, generated links, real memory interfaces and Task
artifact compatibility. Verify native dispatch with an actual observation
separate from synthetic fixtures.

## Advanced acceptance

Explicitly prepare and certify the selected standards environment before
running the complete suite, which includes actual standards workers.

```text
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" profile-setup standards --provision
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s .agents/skills/ontology/tests -v
```

The setup installs only its pinned standards environment. Profile enablement,
semantic package/model preparation and index builds need separate selection.
The core checker needs none. A missing backend leaves advanced acceptance
incomplete. The authoring workbench command is retired. Its old HTTP fixture now holds
at `workbench_retired` during construction.

| Test | Scope and evidence limit |
| --- | --- |
| `test_advanced_standards.py` | Actual worker confinement, RDF datasets, PROV-O provenance, interchange, SPARQL, SHACL, finite rules, proof replay, conflicts, cancellation, limits and stale inputs. |
| `test_guarded_dispatch.py` | Every declared owning-helper boundary, all eight action families and changes inside existing locks. Fixture native receipts are synthetic. Setup needs exact installed adapter evidence plus a separate current real native authorizer. |
| `test_proposals.py`, `test_advanced_publication.py`, `test_generation_contract.py` | Durable revisions, semantic impact, finding-directed refinement, exact approval, rejection and partial recovery. |
| `test_workbench_security.py` | Retains assertions for the HTTP service, browser cookie isolation, conflicts, read-only sessions and authority/source limits. Current fixture setup stops at `workbench_retired` before those assertions. Actual browser operation and native generation require separate observations beyond HTTP fixtures or prewritten candidates. |

The opt-in actual-model packet check copies an existing prepared local semantic
runtime to a disposable project without downloading or enabling a runtime.

```text
SYS4AI_SEMANTIC_ACCEPTANCE_ROOT="$PWD" PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s .agents/skills/ontology/tests -p test_semantic_packet.py -v
```

It registers identical captured vectors through the existing Task artifact
interface and checks frozen queries invoke no live model.
`test_advanced_memory.py` uses actual inference and the memory v1 reader in an
advanced mixed query. It preserves distinctions among definitions, historical
memory, inferences and proposals. Tests preserve host process module identities
after switching to installed fixture packages.

Release evidence binds current exact source/root/Template versions, actual
backend and native/browser observations, exact adoption and publication receipts,
and protected before/after state. Report supported-host and cooperative dispatch limits.
Record distinct evidence for core tests, installed scope, enabled profiles,
valid guards, actual execution and preserved canonical history.
