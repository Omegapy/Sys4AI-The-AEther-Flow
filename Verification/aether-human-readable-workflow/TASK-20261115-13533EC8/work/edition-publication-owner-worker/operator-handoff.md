# Operate the local edition publisher

Use the installed TASK-010 companion and the exact current assignment for the
pilot in TASK-016 or the nine manuscripts in TASK-024. The first pilot pointer
is absent at `Research/Problems/observer-rest-projector/migration-v2/research-manifest-v3.json`.
Its fixed alias is the sibling `observer-rest-projector-pilot.pdf`. The family
pointer is `Research/manuscript-family.json`. The family aliases are the exact
ordered entries in `records_v2.FAMILY_OUTPUTS`.

## Admit and prepare the exact request

1. Freeze the actual builder manifests and separately accepted promotion
   records. Select a distinct publisher with current native admission and an
   exact Task baseline carrying the registered `edition_asset_policy` with
   `operation:"publication"`. Grant the fixed target, each fixed alias, each new
   package root and the exact publisher work root. Its reads include its work
   root, the installed paths, all accepted reviews and builder inputs, current
   schemas, previous pointer snapshot, and predecessor evidence. Give each
   original builder the read grants to its published descriptor and logical
   pointer. Keep the registered payloads and Task artifact lineage.
2. At the actual publisher's scope, mint a fresh 32-digit lowercase hexadecimal
   publication ID. Run `edition_publication.capture_admission(publisher_binding,
   publication_id)`. It writes
   `<publisher scope>/publications/<publication_id>/admission.json` before any
   publisher-generated request artifacts. Use its exact returned Ref as
   `owner_admission`. Repeating this call reopens the original capture under the
   same owner and inputs. Each builder, reviewer and promoter brings its own
   applicable earlier admission. The manager's approval registration follows
   the publisher admission.
3. Keep the previous pointer bytes, actual live alias bytes and prior delivery
   owners' selected outputs separately accessible. Save a byte-identical copy
   of the family pointer at a different immutable path before any replacement.
   Use it as `previous_family` and give each legacy family
   `retained_edition.family_snapshot` the same Ref. For the first pilot, keep
   the existing `research-manifest.json` at its original path and use that Ref
   as `family_snapshot`. This record identifies both the previously delivered
   projector and its separate incomplete note. The old pilot register has two
   projector results. Keep the real old incomplete note reachable through the
   v2 history.
4. For each v2 predecessor, reopen its exact selected delivery record and its
   matched PDF at the retained delivery path. Separately measure the live alias
   SHA-256 and POSIX mode. Copy the exact alias bytes under an independent,
   immutable, non-alias path and preserve that mode. Create the existing
   `retained_edition` record with the matching work ID, old pointer snapshot,
   legacy alias path, prior accepted delivery Ref, retained guide Ref and actual
   prior delivery status. Its single `installed_part` table uses the old
   `source_delivery` Ref as subject and records position 1, `part-0001`, the
   retained PDF Ref, byte count and mode. For a previously selected v3 edition,
   use the exact prior published descriptor and independently reopen its
   complete installed parts. For the current v2 pilot, the old observed alias
   and selected retained build have matching SHA-256
   `dbe2cae02b6712a49497aaff7f0048453cc4de4e1ad8518b20b3058ab87c13e4`.
   The old delivery owner's explicit freshness read establishes its separately
   recorded stale status.
5. With the original accepted Ref run
   `edition_publication.prepare_descriptor(publisher_binding, accepted_ref)`
   for each selected work. This uses that work's original builder manifest,
   distinct promoter and checked reviewed PDF parts. It writes only the private
   descriptor and installed-parts table and returns `staged` and `selected` Refs.
   The `selected` Ref names the future `edition.json` at the immutable package
   root and identifies the same precise bytes.
6. Write the complete prospective pointer in the publisher work area. Use each
   returned `selected` Ref. Preserve original family paths and provenance, and
   bind every family predecessor through the previous-family snapshot. For the
   pilot, the admitted research-record writer must have exact file grants for
   both the v3 pointer and the results register named within it. Use a separate
   versioned results path if the v3 register bytes change. Keep the old
   `results.json` readable at its original Ref. When a result uses an unchanged
   Lean target, preserve the target's exact scientific problem version. The
   prospective pilot document has the accepted logical composition and
   explanation and supplies the result and correspondence checks with those
   exact sources.
7. Hash the prospective pointer bytes. Use that Ref as the subject of both
   publisher-owned ordered tables. Each release row names the work, its exact
   `accepted_edition` Ref, the returned `staged` descriptor Ref as
   `expected_installed_descriptor`, and the predecessor edition Ref. Each
   alias row names the work, fixed alias path, measured old hash and mode,
   the accepted staged or installed first-part PDF Ref, and the independent
   retained `predecessor_pdf` Ref. Use exactly the one pilot or all nine
   family IDs in fixed order. Each table and row uses the installed native
   v2 schemas.
8. Give the current manager the nine fields below. The manager inspects them
   and registers its original closed `edition_publication_approval` record as
   a Task artifact. Its fields are `schema_version:1`,
   `kind:"edition_publication_approval"`, and the exact same nine values.

   ```text
   publication_id owner baseline round target expected_pointer
   family_candidate release_set aliases
   ```

   `owner` is the exact publisher binding. `expected_pointer` is the live
   path, hash and mode measurement or `{"path":PILOT,"expected":"absent"}` for
   the first pilot. `family_candidate` is the prospective pointer Ref for
   either target. After registration, save the closed v2
   `publication_request` with these same values, the publisher's earlier
   `owner_admission` Ref and the original exact manager approval Ref as
   `internal_acceptance`. This sequence keeps descriptor, pointer, approval
   and request identities independent of future bytes.

## Exercise the actual bounded pilot interruption

Prepare `manifest` as the original builder manifest path, `publisher_binding`
and `builder_binding` as their exact JSON strings, and `request` as the
immutable publisher-owned publication request path. Run from the project root
with its prepared Python. The optional fourth argument selects an explicit
stop inside the same owner with all ordinary gates intact.

```sh
PYTHONPATH=tools/physics .venv/bin/python -B -c '
import json, sys
from native_delivery import ROOT, _edition_delegate
m, b, r, boundary = sys.argv[1:]
publish = _edition_delegate("edition_publication", "publish")
print(json.dumps(publish(ROOT / m, json.loads(b), ROOT / r, stop_after=boundary)))
' "$manifest" "$publisher_binding" "$request" part_installed
```

The first operation returns `publication_pending` after one durable new part
and its journal observation, with a partial Task asset marker. Inspect the
actual part and the still-selected previous pointer and alias. Reopen the
retained predecessor PDF independently and record the checked bytes and mode.
For the first pilot the v3 pointer still has its expected absent state and the
v2 pointer remains readable.

Run the same command with `pointer_replaced` in the last position to resume
the exact request. It installs and checks the complete edition, durably commits
the exact fixed pointer and reads it back, then returns with the immutable
`pointer_prepared` leaf still selected. Alias synchronization is pending. This
gap has no Task-credited pointer observation yet. Read the actual pointer, the
unchanged alias, the preceding record and both immutable part paths. Read the
selected edition through a separate pure process using the original builder
binding.

```sh
.venv/bin/python -B tools/physics/validate_delivery.py "$manifest" \
  --binding-json "$builder_binding" --checkpoint final_delivery
```

The supported read identifies the complete selected edition, guide, exact
parts table, the alias's actual edition and position, and the pending
`commit_pointer` journal edge. Reading does not advance the head. Keep these
observations as actual TASK-016 evidence after the real approved pilot run.

Resume with the normal facade, using the very same request and publisher
binding.

```sh
.venv/bin/python -B tools/physics/build.py publish "$manifest" \
  --binding-json "$publisher_binding" --publication-request "$request"
```

The owner accepts only the exact prepared pointer postimage, independently
reads the complete set, records the commit, and synchronizes each alias.
Check `status:"published"`, the exact journal named by `head.json`, all final
alias states and the returned `asset_set` marker. For the family use its first
work's original builder manifest as the publication anchor, then run the
existing `validate_research.py --family Research/manuscript-family.json`.
Use the live Task owner's exact marker for `result.changes` and the current
checks for inspection. Read the pure delivery outcome again with the original
builder binding. A blocked operation preserves its exact pending destination,
and the same request can resume once that actual precondition is resolved.

The TASK-010 controls use isolated typed records and staged module bytes.
The later actual publisher must use the current admitted assignments,
separately accepted pilot and family artifacts, captured native receipts and
exact current owner inputs.
