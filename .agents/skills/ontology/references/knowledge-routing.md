# Knowledge routing

Knowledge queries are read-only. For ordinary knowledge routing, select `knowledge QUERY --intent MODE`.
The [advanced query commands](commands.md#trusted-proposal-commands) cover
inference, proposals and advanced mixed results.

| Mode | Evidence read | Returned meaning |
| --- | --- | --- |
| `definition` | Canonical selected ontology and bindings | Definition, aliases, distinctions and lifecycle |
| `relationship` | Selected typed graph | Bounded directional relationships |
| `capability` | Capability/skill entities, relations and bindings | Installed skill source and constraints, without invocation |
| `current` | Exact permitted current governing sources | Current excerpts, recorded/current digests and discrepancies |
| `history` | Installed memory search/read or frozen packet interface | Eligible historical records or an explicit limitation |
| `mixed` | Ontology, current permitted sources, memory and existing sidecar | Separately typed semantic, current and historical evidence |

```bash
.venv/bin/python .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" knowledge 'Task approval' --intent current
.venv/bin/python .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" knowledge 'prior Task manager failures' --intent mixed
```

For current authority, follow the entity's explicit source bindings. Read exact
permitted current excerpts before combining history. A changed digest yields
`recorded_source_version_changed`. The current excerpt governs operational
rules. Version checks compare bytes. Inspect and report discrepancies between
the current rule and definition without inferring semantic agreement from a hash.

Mixed `source_type` values are `ontology`, `current_governance`,
`historical_memory` and `derived_association`. Keep each concept, record, file
or sidecar identity and SHA256 evidence. A definition establishes meaning, a
link associates evidence, and history records prior decisions. Verify events,
canonical assertions and current permission through their own evidence. Report missing history, stale evidence or unavailable memory without inventing
a result or provisioning a backend. Ontology remains usable.

Skill bindings report installed `SKILL.md` and freshness. Role bindings use
the exact `Roles/<name>/AGENTS.md` and `ROLE.md` pair. Use the role index for
navigation. Discovery performs no skill
invocation, role assignment, Task creation, document approval, installation of
execution gates or publication.

A frozen query requires global `--packet-file` and `--packet-sha256`. For frozen
mixed/history memory, also require `--memory-packet-file` and
`--memory-packet-sha256`. Keep memory frozen and current excerpts limited to
the exact documents in the ontology packet.

### Curator coordination

Curator proposes neither, memory, ontology or both from attributable evidence.
Preserve stable identities, lifecycle/replacement links and authored/inferred
provenance. Route a stale projection with no new knowledge only to compile/wiki or
its selected existing product owner. Resolve canonical/history changes before
recertifying and maintaining derived products. Keep failed required products
pending and disabled optional backends disabled. Recheck final source and
product-input digests after documentation or integration changes.
