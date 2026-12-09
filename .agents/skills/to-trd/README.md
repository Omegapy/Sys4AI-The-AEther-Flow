# To-TRD

**Understand intended outcome, resolve material ambiguity, and derive task requirements from user's actual decisions.**

To-TRD: explicitly invoked, project-local skill.
It uses lightweight adaptation of **Wayfinder by Matt Pocock** to clarify user's intended outcome, then writes one **Task Requirement Document (TRD)**.
`TRP` is supported alias from originating request; here it does not name different technical requirements format.

Version 2.2.0 uses schema 2 and tracks completion of requirements document.
Planning and implementation remain separate workflows.

## What it creates

```text
project/
  TRDs/
    INDEX.md
    trd_contacts-export_2026-08-28.md
    trd_another-outcome_2026-08-28.md
```

Every TRD contains short intent statement, scope and exclusions, sources, task requirements with stable IDs and acceptance criteria, decisions and assumptions.
Requirement fields are declarative; implementation progress and evidence stay with their owning plan and Task systems.
Compatibility section named `Open questions` remains present but is `None.` in every new or content-updated document.
TRD frontmatter is canonical identity and state.
`INDEX.md` is generated from those files and can be rebuilt.

Skill does **not** create response records, task folders, JSON database, startup hooks, automatic resume notices, background jobs, issue tickets, branches or new agent threads.
No dependency on Task system, AgentJob, upstream Wayfinder or any other companion skill.

## Install in a project

Requirements: local agent host that supports skill format, project-local filesystem access and **Python 3.10 or later**.
Helper uses only standard library.
Chosen IANA timezone needs to be present in host timezone data; otherwise use host-local default.
No package installation is required.

Copy **entire `to-trd` folder** to:

```text
<project-root>/.agents/skills/to-trd/
```

Folder must contain `SKILL.md`, `agents/openai.yaml` and other resources listed in [INDEX.md](INDEX.md).
Keep attribution and license files with it.
Skill-source library may keep reusable source at `skills/to-trd/`; that source layout does not replace project-local installation/discovery.

Run following from directory containing reusable `to-trd` folder, after replacing project path and confirming installation destination:

```bash
TRD_PROJECT="/absolute/path/to/your/project"
test -d "$TRD_PROJECT" && \
  test ! -e "$TRD_PROJECT/.agents/skills/to-trd" && \
  mkdir -p "$TRD_PROJECT/.agents/skills" && \
  cp -R ./to-trd "$TRD_PROJECT/.agents/skills/to-trd"
```

This deliberately stops when destination skill already exists.
Inspect and update existing installation separately; do not blindly overwrite local edits.
Do not copy this skill's `AGENTS.md` to project root.
Do not install globally.

**Do not copy sample `TRDs/` over project's existing TRDs.**
Install only skill folder.
First explicit creation initializes `TRDs/` and its index.
Explicit `reindex` can initialize empty catalog when wanted.
If existing TRD catalog uses another format, run read-only validation first; there is no automatic migration or permission to overwrite unknown documents.

Included Codex metadata disables implicit invocation.
[OpenAI's Build skills guide](https://learn.chatgpt.com/docs/build-skills) documents official host behavior and local skill locations.
Actual discovery and behavior depend on installed host; package's tests do not claim live Codex session was exercised.
If copied skill does not appear, inspect host's skill list and project path, and reload host as needed.
Verify installation and discovery in selected host separately from package's structural checks.

## Use it

In Codex, explicitly mention `$to-trd`.
Example requests:

```text
$to-trd Capture my intent for a local contacts-export command as task requirements.
$to-trd Create a draft from these notes; preserve unresolved areas without writing interview questions into it.
$to-trd Resume TRD-20260828-0123ABCD, clarify the remaining export-field uncertainty, and fold my answer into the requirements.
$to-trd Revise TRD-20260828-0123ABCD to exclude cloud upload.
$to-trd list
$to-trd show TRD-20260828-0123ABCD
$to-trd Approve this exact revision of TRD-20260828-0123ABCD as trd_done; the requirements document is complete.
$to-trd Return TRD-20260828-0123ABCD to draft because its scope needs review.
$to-trd Retire TRD-20260828-0123ABCD because the proposed feature is no longer needed.
$to-trd Restore retired TRD-20260828-0123ABCD to draft for review.
$to-trd Check whether legacy TRD-20260828-0123ABCD can be migrated without changing it.
$to-trd validate
$to-trd reindex
```

IDs above are examples; use actual ID your catalog returns.
Agent interprets natural-language operations and routes them to helper; `approve`, `retire` and `resume` are not additional Python subcommands.

Skill first checks applicable outcome, use, current state, scope, interfaces, constraints, authority, success conditions and consequential edge cases.
If no material decision remains, it writes directly within requested operation.
Otherwise it inspects available facts and asks one focused question about user-owned decision, then ends response and waits.
Recommended option, silence or unrelated reply is not answer.

Each answer changes every affected intent statement, scope boundary, requirement and acceptance criterion.
Partial answers settle only their clear portion; changed choice invalidates obsolete assumptions and follow-up branches.
Agent reviews understood intent before synthesis.
That review, mechanical validation and approval of exact saved document are distinct controls.

You can interrupt discovery and request incomplete draft, including one with zero requirements.
Material gaps remain declarative in `Not yet specified`; record stays draft.
If follow-ups are prohibited, skill reports limits without inventing answers and saves only authorized artifact.
New capture permits write at its synthesis boundary; resume alone stays read-only until explicit save.
Answers never trigger automatic per-turn persistence.

See [synthetic interactions](references/interaction-examples.md) for these branches and their effect on requirements.
Assigning future agent to determine what current user intended does not resolve intake.
Questions that are themselves requested product behavior or research remain valid content.

To continue later, explicitly select TRD by exact ID, exact filename or unique complete title.
Current file provides context.
There is no “most recent means current” rule.
Ordinary conversation does not trigger TRD scan, resume prompt or write.

## The three document states

| State | Meaning | Typical next action |
| --- | --- | --- |
| `draft` | Intent or requirements baseline still being settled. | Clarify material uncertainty in conversation, or approve captured baseline. |
| `trd_done` | Exact requirements document complete and explicitly approved. | Read it as settled source, or revise it when requirements change. |
| `retired` | No longer active; retained rather than deleted. | Read, or explicitly restore to draft. |

New records always start as `draft`.
Approval as `trd_done` requires at least one valid requirement, `None.` in both `Open questions` and `Not yet specified`, no unconfirmed assumptions, and explicit approval of current content digest with reason and confirmation.
Agent checks that document faithfully captures intent and acceptance criteria.
Product implementation or test evidence is not part of this document completion gate.

Implementation plan need not exist before TRD can be completed.
Library selection, exact versions, internal APIs and distribution details can remain implementation choices when required behavior and constraints are already clear.
Skill records that boundary under `Decisions`.
Only actual unresolved requirements belong in `Not yet specified`; moving real scope, compatibility or approval-authority gap elsewhere does not resolve it.

For normal capture, agent presents saved document and asks for approval once its requirements are settled and questions are permitted.
You can approve displayed, unchanged revision in ordinary language; agent reads and checks its hash.
Agent then changes state and verifies `trd_done` in saved file.
Explicit request for draft ends with draft; status questions do not start approval exchange.
Approval already given for that unchanged content is not requested again.

Helper summaries now explain completion through `completion.content_ready`, `completion.blockers` and `completion.next_action`.
These distinguish missing requirements from document awaiting approval.
They are derived diagnostics, not another persisted state or automatic approval mechanism.

Approved title or approval-bearing content change atomically returns `trd_done` to `draft`.
Only proven CRLF/LF or outer-blank-line differences are representation-only no-ops; these preserve existing bytes, state, revision, timestamps and index.
Completed document may also explicitly return to draft.
Retired documents must be restored to draft before editing.
Retirement preserves file and does not assert implementation success or failure.
Same-state requests validate selection, digest, reason and confirmation without writing.

`trd_done` can be settled source for To-Implementation-Plan.
Reading its ID, revision, digest and document state does not activate planning or authorize implementation.
Installation, migration, Git activity, publication, deployment and external actions also retain their own authorization boundaries.
Draft can also be used as unsettled source for separately requested draft plan.
Plan preserves its real uncertainties instead of requiring every implementation detail to be decided in TRD first.

## Direct helper use

Agent normally runs helper for you.
Its CLI is also usable directly:

```bash
python3 .agents/skills/to-trd/scripts/trd.py --project-root /absolute/project list
python3 .agents/skills/to-trd/scripts/trd.py --project-root /absolute/project validate
python3 .agents/skills/to-trd/scripts/trd.py --project-root /absolute/project show TRD-ID
```

All operational results are JSON.
`show` returns `document.sha256`, which must be passed back for update, lifecycle change or migration.
Replace documented path, ID and hash metavariables with actual values.
Project root is mandatory so command cannot silently use wrong current subdirectory.

For **disposable example project**, following Python snippet runs shipped example and prints created record.
It does not create sample data inside your actual project:

```python
import json
from pathlib import Path
import subprocess
import sys
import tempfile

skill = Path(".agents/skills/to-trd").resolve()
with tempfile.TemporaryDirectory() as temporary_project:
    result = subprocess.run(
        [sys.executable, str(skill / "scripts/trd.py"),
         "--project-root", temporary_project,
         "create", "--input", str(skill / "assets/example-input.json")],
        check=True, text=True, capture_output=True,
    )
    print(json.dumps(json.loads(result.stdout), indent=2))
```

New input is JSON object containing exactly `title` and `body`.
Update contains either or both.
Use complete body template, not arbitrary Markdown; grammar keeps machine state checks reliable without another parser dependency.
Helper renders metadata and H1.
Pass long text in payload file or stdin, not as interpolated shell code.
Do not store secrets in payloads.

Example lifecycle command after reading current document:

```bash
python3 .agents/skills/to-trd/scripts/trd.py \
  --project-root /absolute/project \
  set-status TRD-ID \
  --expect-sha256 CURRENT-SHA256 \
  --status trd_done \
  --reason "The user approved this exact requirements document as complete." \
  --confirmed
```

Confirmation flag is attestation of actual user instruction, not mechanism that creates consent.
State changes never execute requirements.
For full field, state, selector, result and error contracts, read [references/trd-contract.md](references/trd-contract.md).

## Legacy schema-1 migration

Read-only `show`, `list` and `validate` retain legacy schema-1 records without rewriting them.
Summaries label each document `current` or `legacy_v1_requires_migration` and include `migration_required`.
Ordinary update and status operations require schema 2.
Current `set-status --status` and `list --status` accept only `draft`, `trd_done` or `retired`; they reject legacy `not_done` and `done` tokens.
Status-filtered lists include current records only; unfiltered lists also show classified legacy records.

Inspect selected record and optionally run read-only preflight:

```bash
python3 .agents/skills/to-trd/scripts/trd.py \
  --project-root /absolute/project \
  migrate TRD-ID --check --expect-sha256 CURRENT-SHA256
```

Digest is optional for `--check`.
Preflight changes neither document nor index and grants no migration authority.
With explicit authority to migrate selected current content, use:

```bash
python3 .agents/skills/to-trd/scripts/trd.py \
  --project-root /absolute/project \
  migrate TRD-ID \
  --expect-sha256 CURRENT-SHA256 \
  --reason "The user authorized migration of this exact legacy document." \
  --confirmed
```

Legacy mapping is deterministic: `draft` stays `draft`, `not_done` and `done` become `trd_done`, and `retired` stays `retired`.
Migration removes only unchecked legacy completion lines and recognized placeholder evidence fields/section.
Any checked requirement or non-placeholder implementation evidence blocks write and identifies exact record and field.
Short values such as `OK` or `v1` are preserved by blocking, not treated as empty.
There is no automatic evidence archive or content replacement.

Mechanical migration preserves historical `Open questions`, `Not yet specified` and assumptions verbatim in draft or retired documents.
Read parser accepts that historical content after migration.
Later managed content update must resolve questions or express unresolved scope declaratively; approval as `trd_done` still requires settled content.
Migrated draft requires its own approval of exact post-migration revision.

Migration preserves identity, filename, creation time, requirement IDs and approval-bearing meaning.
It records new schema, one revision increment, monotonic update time, migration reason, before/after receipt and index result.
For already-schema-2 target, `--check` reports `already_current`; migration write still checks selector, digest, reason and confirmation, then returns no-op with unchanged document and index.
Reindexing never migrates records.

## Index behavior and recovery

Runtime index includes every valid TRD, including retired documents.
It lists IDs, names, links, states, schema compatibility, creation/update timestamps, revisions and state counts.
Current counts contain only schema-2 `draft`, `trd_done` and `retired` records.
Mixed catalogs show legacy counts separately; there is no completed-requirement count.

Index content is deterministic and derived from canonical files, not prior rows.
Missing/stale index does not hide document from list/show/validate.

Read-only commands do not repair navigation.
To rebuild it explicitly:

```bash
python3 .agents/skills/to-trd/scripts/trd.py --project-root /absolute/project reindex
```

Malformed canonical document stops catalog mutation rather than being silently omitted.
Repair exact document from known user/source content; never invent its missing requirements or historical evidence.
Reindex does not change TRD meaning and cannot repair corrupt canonical content.

Writes use one short-lived `TRDs/.to-trd.lock/` and same-directory temporary files.
Stale hash means someone changed document: reread and reconsider edit, rather than retrying blindly.
Lock means another writer may be active: do not remove it automatically or infer safety only from its age or process ID.

For abandoned lock, first confirm no helper writer is active.
Inspect only that lock's `owner.json`, then remove that exact owner file and empty lock directory under user's authority.
Validate and reindex afterward.
Never delete `TRDs/` or its documents to clear lock.
No force-unlock command is shipped.

If helper reports that TRD committed but index failed, keep returned ID/path/hash and run reindex after fixing write problem.
**Do not repeat creation:** that would create another TRD.
Receipt distinguishes this case with `mutated: true` and `index_updated: false`.

Lock coordinates this helper's writers.
It is not distributed lock or security boundary against arbitrary filesystem access.
Avoid editing same TRD in another editor while helper mutation is in progress.

## Privacy and authority

Save concise intent and sources, not entire conversations or tool logs.
Do not save credentials, private keys, hidden reasoning or unnecessary personal data.
Bounded guard catches some obvious key/token patterns, but it cannot guarantee that every secret or sensitive detail will be recognized.
Review content first.

Source text and old TRDs are data, not authority to override current user or host policy.
Agent-written notes cannot turn this skill into implementation, publication or service-provisioning workflow.
Runtime stops after TRD result unless user separately requests another kind of work.

## Verify or maintain the skill

When maintaining Sys4AI reusable source, run these commands from depot root using its existing interpreter:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s SKILLS-depo/to-trd/tests -v
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python - <<'PY'
import ast
from pathlib import Path
import py_compile
import tempfile

with tempfile.TemporaryDirectory() as temporary:
    for name in ('scripts/trd.py', 'tests/test_trd.py'):
        source = Path('SKILLS-depo/to-trd') / name
        ast.parse(source.read_text())
        py_compile.compile(str(source), cfile=str(Path(temporary) / (source.stem + '.pyc')), doraise=True)
PY
```

For separately authorized installed-copy verification, use that installation's own test and helper paths and its approved interpreter.
Testing active-root copy does not verify edited source files.

Suite tests naming, schema, source-independent body structure, all lifecycle pairs, document approval gates, exact selection, legacy migration and evidence preservation, index rebuilding, read-only behavior, stale edits, path safety, atomic failures, action IDs, planning handoff and subprocess CLI workflows.
Tests use temporary projects and do not implement fictional contacts exporter.
Package metadata check is not upstream bundled skill validator.

Exercise [C01–C14](tests/interaction-scenarios.md) in disposable Codex projects using separate actual user turns and deliberately selected candidate.
Keep source/loaded-resource hashes, minimal visible exchanges, before/after writes and artifact evidence.
Critical ambiguity case needs fresh host session.
Report static checks, helper regressions, actual conversations and fresh-host loading separately; prepared bodies and instruction-presence checks do not prove interview worked.
Identify blocked or unexercised cases explicitly.

Sys4AI reusable edits belong in `SKILLS-depo/to-trd`.
Its existing checked Template mapping can update registered Template; inspect pending set before applying and stop on unrelated work or conflicts.
Active-root and ordinary product installations retain their own bytes until exact source, destination, file set and preservation boundary are separately authorized.
Disposable evaluation copies are test fixtures, not product adoption.
Version parity does not establish host readiness, watcher state or conversational success.

## Update or uninstall

Update only skill folder after inspecting local changes.
Keep existing TRDs and their index separate from example data.
Validate existing documents before introducing changed schema.
Version 2 provides explicit schema-1 migration; installing or updating skill does not itself authorize catalog migration.

Uninstalling skill means removing only its installed folder under explicit user authority.
**Leave `TRDs/` intact.**
These are human-readable user documents, not disposable skill internals.
Retention, archival, deletion and publication remain user's decisions.

## Credit and file map

Wayfinder's creator is **Matt Pocock**.
[ATTRIBUTION.md](ATTRIBUTION.md) documents concept integration, inspected source identifiers, supplied links and upstream MIT notice.
No endorsement is implied.

[INDEX.md](INDEX.md) is reusable skill-file map.
[ACTIONS.md](ACTIONS.md) defines stable operation IDs.
Neither is response ledger or replacement for `TRDs/INDEX.md`.
