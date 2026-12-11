---
{
  "applicability": [
    "Editing any file under .agents/skills/collaborate/, including Compact English rewrites of its entry files.",
    "Diagnosing collaborate health status unavailable with COLLAB_PACKAGE_VERSION."
  ],
  "claim": {
    "level": "accepted_design",
    "summary": "Collaborate health compares every file of the collaborate package with the package inventory in control_records/collaboration-installation.json. Any mismatch, including a form-only rewrite of SKILL.md or README.md, reports COLLAB_PACKAGE_VERSION and turns Task collaboration off. A change that edits a collaborate package file must renew the record through collaboration_install.renew_installation in the same change, then run collaborate health."
  },
  "confidence": "high",
  "created": "2026-12-10T03:31:42.277510+00:00",
  "id": "MEM-20261210-EF2ACEFB",
  "lifecycle": {
    "reason": "Commit 4aef11f011 renewed control_records/collaboration-installation.json, the file that MEM-20261210-EF2ACEFB cites at lines 5-7. Every renewal rewrites that file, so the note looked unsupported each time someone followed it. The successor keeps the lesson and cites the archived copy of the same bytes, which no renewal overwrites.",
    "superseded_by": "MEM-20261211-F6D6813D",
    "supersedes": []
  },
  "limitations": [
    "Design-level evidence: the source commit retains no health receipt; the before and after health results are stated only in its commit message.",
    "The renewal's source_refs cite a plan file that is not tracked in Git, so a fresh clone cannot recheck that reference."
  ],
  "modified": "2026-12-11T02:21:27.079632+00:00",
  "origin": {
    "execution_id": null,
    "generation": null,
    "role": null,
    "task_id": null,
    "task_path": null
  },
  "project_id": "sys4ai-the-aether-flow",
  "publication": {
    "actor_id": "/root",
    "actor_kind": "director",
    "approved_at": "2026-12-11T02:21:27.079632+00:00",
    "operation_id": "MEMOP-collaboration-renewal-note-rebind-20261210"
  },
  "schema_version": 1,
  "sources": [
    {
      "kind": "design",
      "locator": "lines:5-7",
      "path": "control_records/collaboration-installation.json",
      "sha256": "fb5202c98ba042237822c59b950c9c8042d71e31ef0c9eab38bb04020e42fe7c"
    },
    {
      "kind": "design",
      "locator": "lines:63-79",
      "path": ".agents/skills/collaborate/scripts/collaboration_install.py",
      "sha256": "cbe79cfc7f6635b9a1dfbdf37b2b3b21a1b57d611fefdc90743785dea8a958be"
    },
    {
      "kind": "design",
      "locator": "lines:102-117",
      "path": ".agents/skills/collaborate/scripts/collaboration_install.py",
      "sha256": "cbe79cfc7f6635b9a1dfbdf37b2b3b21a1b57d611fefdc90743785dea8a958be"
    },
    {
      "kind": "design",
      "locator": "lines:187-199",
      "path": ".agents/skills/collaborate/scripts/collaboration_install.py",
      "sha256": "cbe79cfc7f6635b9a1dfbdf37b2b3b21a1b57d611fefdc90743785dea8a958be"
    },
    {
      "kind": "design",
      "locator": "lines:222-225",
      "path": ".agents/skills/collaborate/scripts/collaboration_install.py",
      "sha256": "cbe79cfc7f6635b9a1dfbdf37b2b3b21a1b57d611fefdc90743785dea8a958be"
    },
    {
      "kind": "design",
      "locator": "lines:43-49",
      "path": ".agents/skills/collaborate/tests/test_installation.py",
      "sha256": "a99a81cff82fa1194d117db63730681004e2d81f59d78d443dadcf5988ea08b0"
    },
    {
      "kind": "design",
      "locator": "lines:112-121",
      "path": ".agents/skills/collaborate/references/commands.md",
      "sha256": "1d146697f925bbdde694bbbba33348555f290be526876198dbc689e23dbd26c7"
    }
  ],
  "state": "superseded",
  "title": "Renew the collaboration installation record whenever a collaborate package file changes",
  "type": "lesson"
}
---
## Observation and evidence

Collaborate health reads the reviewed package inventory from `control_records/collaboration-installation.json` and compares it with the digest of every package file. A mismatch adds `COLLAB_PACKAGE_VERSION`; any diagnostic sets `enabled` false and status `unavailable`. The installation test shows that a one-line edit to a package file disables collaboration. Commit 306ec0604b rewrote the collaborate SKILL.md and README.md in Compact English without renewing the record, so Task collaboration and its default habit were off from that commit until f2bdbf1b61 renewed the record.

## Lesson and applicability

Treat every file under `.agents/skills/collaborate/` as pinned. When a change edits one, including a form-only rewrite, call `collaboration_install.renew_installation` in the same change. It needs the exact previous inventory, current `source_refs` and `preserved_inventory` digests, and a ready assessment, and it archives the predecessor record. Then run `collaborate.py health` and expect status `enabled` with no diagnostics. The health section of `references/commands.md` documents the check, not this renewal duty.

## Improvement disposition

Use as contextual recall before editing the collaborate package and when health reports `COLLAB_PACKAGE_VERSION`. A future change could add the renewal duty to `references/commands.md` or make the rewrite workflow check collaborate health.

## Validation and follow-up

After renewal, `collaborate.py --project-root ROOT health` must report `enabled`. Cite tracked files only in `source_refs` so a fresh clone can recheck them.
