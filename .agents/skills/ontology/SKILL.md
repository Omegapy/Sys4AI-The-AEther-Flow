---
name: ontology
description: Retrieve project-local meanings, typed relationships, capabilities and exact source provenance; explicitly build projections or publish reviewed ontology changes through current scoped authority.
---

# Ontology

What project's terms mean, how they relate and which source says so.
It describes. Current instructions, Tasks and permissions rule; stale meaning overrides none of them.

## Command

`scripts/ontology.py --project-root ROOT`, one root, with specialized `ontology.yaml` ([syntax](references/commands.md)):

| Purpose | Routes |
| --- | --- |
| Look up | `health`, `term`, `search`, `read`, `neighbors`, `path`, `capability`, `knowledge`, `validate`; [Explorer](references/explorer-operations.md) with `explore --open` |
| Build | `compile`, `build-wiki`, `link-memory`, `freeze-packet` ([memory](references/memory-integration.md), [Task](references/task-integration.md)) |
| Propose | `proposal-save`, `proposal-show`, `proposal-validate`, `proposal-decide` ([generation](references/proposal-generation.md)) |
| Publish | proposal, `preview`, grant, `publish` or `proposal-publish`; after partial result, `recover` that operation ([contract](../../../reference-assets/ONTOLOGY-depo/publication-and-recovery.md)) |

Look-up routes write nothing. `advanced-health` comes before any use of advanced profile.

## When to publish, and who approves

When user or commit review asks for new or changed meaning, relationship or provenance, reviewed against its source.
Current Director, or confirmed Task manager with exact permitted scope, under current ontology grant; memory grant is no ontology grant.
Others return proposal and evidence.

## What script checks

Project identity and locked imports, sources and their hashes, graph and competency questions, previewed bytes, grant.
It reports stale or missing source, ambiguous label and truncated walk.

## What you judge

- Rule in force: open its governing source.
- Ambiguous label: choose among candidates by their sources.
  `term Task` tells Task from TRD, plan, native goal and conversation.
- Found capability is candidate; its own skill says whether you may use it.
- Prepared request, fixture or captured candidate is no publication.
  Propose once and revise twice at most; stop on unchanged failure.
- Enabled, installed, certified, guarded and exercised are five different states.
- Shared vocabulary changes only in its source collection, with review of module versions and Template distribution; nothing enters another product unless user selected it.
  Leave locked imported core IDs, retired systems and child projects' content alone; keep project's own customizations.
