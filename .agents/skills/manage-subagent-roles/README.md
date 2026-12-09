# Manage sub-agent roles skill

Director uses this local skill to discover, validate, select, create and use reusable roles.
Each live `Roles/` definition has authoritative `AGENTS.md` and `ROLE.md` pair.

## Contents

| Path | Use |
| --- | --- |
| `SKILL.md` | Operating modes and authority. |
| `agents/openai.yaml` | Codex display and invocation metadata. |
| `scripts/role_catalog.py` | List, validate, show and create bundles. Regenerate navigation or run an explicit legacy transition. |
| `references/role-schema.md` | Role format, operation routes and partial-publication recovery. |
| `assets/role-bundle/` | Templates for new pairs. |
| `tests/test_role_catalog.py` | Catalog and project contract checks. |
| `README.md` | Purpose and project scope. |

## Project scope

Codex discovers `.agents/skills/manage-subagent-roles/`.
Root `ROLE.md` requires Director to use it before selecting, creating or spawning role-based child.

- Discover physical `Roles/` directory; reject lowercase `roles/` aliases.
  Its generated `INDEX.md` contains relative links, digests and invalid-role findings.
  List, show and validate report missing or stale index without repair.
  Authorized `reindex --format json` route publishes it.
- Read legacy `sub-agent-roles/` only for explicit `transition-preview` or authorized `transition-apply --preview-file FILE --confirmed`.
  Bind exact source and destination hashes, reject collisions, preserve legacy bytes and references, and recover through `Roles/.transition.json`.
  If valid new pair commits before index publication fails, preserve committed pair and recover through `reindex`.
  Recovery completes index publication for that same pair.
- Use `case-rename-preview` and confirmed `case-rename-apply --preview-file FILE --confirmed` to move `roles/` to `Roles/`.
  Both hops refuse overwrite.
  Receipt at `.sys4ai/roles-case-rename.json` binds complete original tree and directory identity.
  Rename preserves custom files, empty directories, `INDEX.md` and `.transition.json` bytes.
  Reindex after rename.
  Recover with same preview.
  Completed replay preserves later authorized edits.
  This scope excludes writes to Template updater ownership, setup receipts and historical Task records.
- Children launch from project root.
  Supply both selected role paths and require both reads before work, because nested instructions may lie outside Codex discovery.
  All role-based children inherit Director's exact model and reasoning effort.
  Role selection sets instructions and scope only.
