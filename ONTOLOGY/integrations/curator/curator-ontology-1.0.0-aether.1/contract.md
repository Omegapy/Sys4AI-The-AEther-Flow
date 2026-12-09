# Curator ontology integration, Aether Flow edition

Edition `curator-ontology-1.0.0-aether.1` is a project-local edition of the depot recipe
`curator-ontology-1.0.0`. It describes the Curator after PLAN-20261207-5EC9300C:
Curator work runs only as a stage of the project commit workflow. The `curate`
skill keeps five functions: validate, log-register, log-list, log-summary and
log-query. Only log-register writes, and it writes registry metadata only.

The ontology owner script renders the depot edition's three reserved files:
`ONTOLOGY/modules/project/curator.jsonld`, `ONTOLOGY/bindings/curator.jsonld` and
`ONTOLOGY/modules/project/curator-competency.json`. IDs keep the `curator-` suffix,
and records keep the depot edition's shapes. This edition cites no session file.
The curate and logs routes name the persisted `improvement-maintenance` role.

Select this edition with `"edition": "curator-ontology-1.0.0-aether.1"` in the integration-preview
selection. Publish and recover use the depot edition's exact integration grant,
four targets, commit order and recovery.

The operation adds this edition's source allowlist entries to `ontology.yaml` and
removes the retired sources that `migration.json` lists. It changes no other
configuration value.

The first publication of this edition may replace files that no integration
receipt owns. `migration.json` names each target's exact current digest and the
owner evidence that produced it: a completed ordinary ontology publication or the
completed project setup record. The owner script accepts this evidence only until
a completed receipt of this edition exists.

`ontology_integration.py` pins this manifest's SHA-256, so any change to these
files needs a reviewed code change. The depot recipe under
`reference-assets/ONTOLOGY-depo/` stays unchanged; project setup and Template
updates keep using it.
