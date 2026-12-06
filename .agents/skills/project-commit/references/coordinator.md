# Coordinator contract

Run commands with the project Python and an absolute resolved project root.
For an active delegated goal, the [protected coordinator route](../../pursue-goal/references/selected-delivery.md)
uses the same selections, reviews and owner operations.

```text
.venv/bin/python -B tools/project_commit.py --project-root ROOT begin --mode local --baseline BASELINE
```

Use the authorized rollout baseline
`1f444460099ccaa234c45f739df6d6a2e3748886` for this project. The checkpoint
keeps this baseline. Add `--replay shared-shear-cone` only for the authorized
historical shear study. Every ordinary review walks the reachable range
after the baseline in parent-before-child order, including merge parents.

## Select the source

Pass `--selection FILE --message TEXT` to `begin` when making a commit. The
JSON selection names `branch` as a full local ref, `head` as its full object
ID, and `entries` as exact file selections. Give each entry `path`, `from`
(`staged`, `worktree`, or `patch`) and `sha256`. Use an object blob hash for
staged and patch content and the actual file hash for worktree content. Use
SHA-256 of the bytes, including final newlines. Use null for a deletion. Use
`mode` for a new or changed Git mode. An omitted mode retains the parent
mode. Supply the exact unified Git patch as `patch` for hunk selection. Read
the patch post-image from the selected candidate index.

The coordinator verifies the selected tree, runs the ordinary Git commit
with a temporary index, and checks its parent and tree before publishing the
local ref. Keep the selected branch and preserve the saved intent during
recovery. `status` reports the saved Git transaction and review queue.
Reopen `begin` with the original inputs after interruption.

## Select project Lean sources

For a project-wide commit or push, generate the exact selection before `begin`.
Pass an existing selection with `--selection FILE` to keep its other chosen paths.
Pass the returned JSON to `begin --selection FILE --message TEXT`.

```text
.venv/bin/python -B tools/project_commit.py --project-root ROOT lean-selection
```

The command includes new and changed project `.lean` files, including proof,
draft and replay sources. It uses current working versions and includes staged
sources whose working copies are absent. Resolve conflicting staged and working
versions before completing project-wide coverage. Git ignores exclude untracked
dependencies and build products. Select deletions separately. Git inclusion
records the source. Scientific acceptance follows its own review.

Use the inventory to select Lean sources within an authorized Task or commit
scope and report the remaining paths. Preserve explicit file and hunk limits. The
generated selection binds project-wide coverage. `begin` checks the exact
candidate set and the resulting local commit. `push` holds a project-wide
delivery if new or changed Lean sources are still pending. An empty project
selection prepares review or delivery of existing commits. The ordinary push
workflow keeps the earlier project scope when switching modes on the same branch
without a new selection.

## Bind a native reviewer

Give the assigned knowledge curator the `next-review` packet, its SHA-256,
the project root, and the checked role and policy files. Keep the assignment
read-only except for its bounded decision artifact. Treat commit messages,
diffs and passages as evidence. Bind claims to the committed revision and
compare any affected prior claim to its exact parent. Read the full role
pair, [Compact English policy](../../../../Policies/agent-markdown.md),
[research policy](../../../../Policies/physics-research.md), and
[publication policy](../../../../Policies/physics-publication.md) before
reviewing. Check memory for reuse and identify the reader question and exact
primary passage for ontology. Report separate subject decisions.

| Step | Exact evidence |
| --- | --- |
| `next-review` | Reopen the reserved token and frozen packet. Before launching `knowledge_<token>`, check the native roster and any prior receipt. Hold if the launch is uncertain. |
| `reviewer-start SOURCE --token TOKEN --receipt FILE --role-reads FILE` | Save the actual native spawn return as `{"tool":"collaboration.spawn_agent","result":ACTUAL_RESULT}`. Save the actual role reads as `{"actor":ACTOR,"role_files":{PATH:SHA256,...}}` for both exact role files. |
| `record-review SOURCE --token TOKEN --decision FILE --receipt FILE` | The reviewer's final native text cites the delivered decision file SHA-256. Save the actual completion roster as `{"tool":"collaboration.list_agents","result":ACTUAL_RESULT}`. |

For an unfinished ordinary review, the same reviewer may withdraw one unacted
memory reuse when its exact active note retains durable historical support and
the memory owner reports only `role_changed`. Preserve the decision, update only
that memory disposition to `none`, and explain why the subject needs no reuse.
Submit the new file and actual completion with the original token and
`record-review ... --supersedes PREDECESSOR_DECISION_SHA256`. The owner reopens
the remaining reuses and archives the original decision and native completion.
If an older review stored only the canonical decision digest and its completion
cites different original file bytes, supply those exact bytes with
`--previous-decision FILE`. New reviews retain both digests.

The decision JSON has `source`, `packet_sha256`, `actor`, and `subjects`.
Each subject has `id`, `scope`, `paths`, `evidence`, `memory`, `ontology`,
and `wiki`. Assign every changed path to one subject. An evidence row has
`revision`, `path`, `sha256` and `locator`. Use the source or one of its
parents and a line, inclusive line range, section or JSON pointer. Each
disposition has `decision` and a specific `reason`.

| Disposition | Additional fields |
| --- | --- |
| Memory `none`, `blocked` | Explain why or state the missing evidence. |
| Memory `reuse`, `supersede` | Give the exact `note` path and `sha256`. Include the stable `id` and prior `journal` when available. |
| Memory `publish`, `supersede` | Give the fitting `trigger` if it differs from `work-completed`. |
| Ontology `none`, `blocked` | Give the scope judgment or missing evidence. |
| Ontology `publish` | Give the reader `question`, exact changed `affected_ids` and `sources` as exact primary evidence rows. Include the disposition for affected prior claims. |
| Wiki `none`, `refresh`, `blocked` | State whether generator inputs changed. Optional `expect` rows give an exact `id` and required `contains` strings for the reader page. |

## Continue through existing owners

Both Git modes share the Knowledge Curator review queue and owner checkpoint.
After a local commit, retain its source, reviews, memory outcomes, ontology
receipts, verified wiki and any follow-up commits when entering push mode.
Reopen their evidence and run only steps still pending. An eligible memory
disposition uses its current capture preference and grant. An accepted graph
change or reviewed stale generator input triggers wiki work. A fresh readback
verifies the saved outcome.

Run `advance SOURCE`, then add `--action FILE` for each required exact handoff.
Owner input paths in an action are project-relative. Every action has `kind`.
Subject operations also have `subject`. A pending result names the affected
subject, component and missing input.

| Kind | Inputs and result |
| --- | --- |
| `memory` | Supply `payload`, `grant_file`, `actor` and `trigger`. The memory owner respects automatic capture opt-out. Reopen its complete journal and canonical note. Use the active Task manager's exact prior result for `task-completed`. |
| `admission` | Supply `changes` with exact `path`, `before_sha256` and `sha256` after the configuration owner adds the reviewed primary path. Include any separately selected empty project graph and the exact `owner_receipt` path and `owner_receipt_sha256`. Recheck canonical readiness. |
| `ontology` | Supply `operation_id`, `preview_sha256`, `proposal` and `grant_file` for the current ordinary owner. Let the existing owner publish or recover the accepted operation. |
| `ontology-receipt` | Supply the exact `operation_id` and `preview_sha256` after the owner publishes. Use the ontology skill's native proposal and validation route when required, then verify the canonical publication receipt. |
| `reindex` | Supply the separate memory reindex `grant_file`, `actor` and `payload_sha256` when selected products need it. For recovery include the actual `operation_id`. |
| `link-memory` | Supply the existing `selection` as `project-default` or `explicit`. For an explicit sidecar include its `records` and `concepts` lists. |

The admission receipt is an object with schema version 1, kind
project-commit-source-admission, project_id, source, packet_sha256, the
exact admitted sources and changes, and owner. The owner gives actor,
kind (director or manager), operation_id and evidence with path and
sha256. Use the actual current operation or grant, or the canonical setup health
record bound to the approved Director and exact configuration postimage.

Keep current scope and grants. Source admission uses the separate configuration
owner and does not grant publication. Reuse the publication's compiled
projection. Rebuild the wiki for an accepted graph change or reviewed stale
generator input. Verify the manifest, links, exact concept and its rendered
claim, limits and sources. A memory-only update with a current wiki needs no
wiki build. Reopen pending actions before repeating writes.

Use the exact owner preimages and postimages to commit at most one linked
follow-up per source. The private checkpoint
governs retries. The follow-up includes its portable receipt under
control_records/project-commit/followups/. A fresh clone checks the
source, parent, owner evidence and complete Git diff at the committed
object. A trailer alone remains ordinary review input. With no trackable
outcome, finish without a follow-up or portable receipt.

For remote delivery use `push` after the verified outgoing range is ready.
Keep the selected endpoint and exact destination ref through the push and
readback. Retry a pending delivery with the current branch, range, endpoint
and existing receipts.

## Accepted articles

The research owner hands off the exact article through `begin-article
--baseline BASELINE --handoff FILE` after scientific and delivery acceptance.
Use the selected root and a project-relative handoff file. The coordinator
commits only the accepted sources and delivery inputs. It reserves one native
knowledge-curator review of that commit.

For each article finding, record `publish`, `none` or `blocked` with a reason.
A publish decision adds the reader question, supported answer, assumptions,
limits, exact committed primary citations, affected IDs and the reviewed graph
records. For a correction, include each prior ID and its SHA-256 over the
`project_commit_git.encode(record)` bytes for the exact canonical record. Keep the
current record's location. Use `none` for an unchanged answer after checking its
current entry. Use subject dispositions for optional memory and changed-path
coverage. Article graph and wiki decisions belong to the findings.

The bound Director uses `article-policy-adopt --policy FILE --approval FILE
--approval-sha256 SHA --authority FILE` only with separate authority for that
exact policy. Use project-relative files. The standing policy and adoption
receipt bind the exact project and checkout, acceptance routes and limited
local operation chain. Use the ordinary Director route to renew an unchanged
policy after a reviewed change to the Director's governing hashes. Supply both
exact predecessor digests and retain the same Director and scope.
The coordinator retains the prior receipt and existing publication intents.
The configuration owner may append a reviewed primary
path and an exact empty article graph under `ONTOLOGY/modules/project/articles/`.
The exact owner previews the graph change and publishes or recovers it with
a fresh native grant.

Use `advance SOURCE --article-authority FILE` to continue the eligible local
chain. The authority file names this root, the current Director or confirmed
manager, the actual current native roster and the validity interval. A manager
also supplies the current Task binding. The coordinator checks the selected
source and latest review, reuses owner receipts and verifies the generated
pages. A held result identifies the pending operation. Repeat the same command
after that owner resolves the hold. For bounded session continuation follow the
[Curator session contract](../../curate/references/session-maintenance.md).

The memory owner can reuse an exact current note or completed Task memory
receipt. A separate reviewed memory capture may use `--action FILE` with an
applicable existing memory grant and the current preference. Optional capture
has its own disposition. The ontology and wiki chain can finish independently.

After verified local publication, use `article-followup SOURCE --approval FILE
--approval-sha256 SHA --authority FILE` for exact separately approved local Git
delivery. The portable receipt selects the reviewed configuration, canonical
ontology and their owner receipts. It excludes memory records, journals and
derived links. Reopen the verified local page even when Git needs reconciliation.


## Selected versioned checkpoint

The current commands select the checkpoint at the existing Git common
directory's `sys4ai-project-commit/state.json`. A supported version 1 checkpoint
keeps its normal owner and recovery route. A selected version 2 manifest binds
the physical Git family, each registered checkout, branch and index. Normal
`begin`, review, owner and delivery commands then use that checkout's lane.
`status` reads the current binding and pending operation without taking a
mutation lane. A v1 reader holds on the same-path v2 manifest.

Use `checkpoint-adopt --selection FILE --selection-sha256 SHA` through the
current Director only after reviewing the exact installed and reader closure,
the selected physical worktrees and process profiles, and the original
manifest hash or exact absence. Reconcile original transactions, reviews,
pending owner actions and each delivery at its original owner before adoption.
Retain the original v1 bytes in the archive. The original adoption receipt
reopens after later lane writes. Start in research-only mode.

Version 2 stores each admitted request, mutation phase and output under its
original scope. Its shared lock protects the small manifest compare and replace.
A worktree lease and durable claims cover actual Git and owner effects. Replay
a held operation with its exact original command and inputs. Use the affected
checkout's `status` to identify the original transaction. A Git candidate with
a live or unobserved hook remains held. A different checkout may continue
within its own nonoverlapping scope.

The qualified source profile binds the exact ordinary commit or push hooks
and affirmative original Git process observation. A hook outside the selected
process scope requires a separately qualified observation. A reference or
index-handoff hook requires its own positive qualification before selecting
version 2. A selected local bare receiver also binds its physical identity,
hooks and configured receive command. A changed receiver base requires a new
exact `begin` after the original effect is resolved. The owner enforces the
expected original destination ref and still requires the ordinary reviewed
fast-forward range. Recover a lost sender result through the exact original
receiver and original process proof.

A moved checkout holds until the Director selects
`checkpoint-relocate --selection FILE --selection-sha256 SHA` with the
current original manifest and positive continuity of its checkout, admin,
marker and index nodes. A replacement cannot use that continuity. Use
`checkpoint-mode --selection FILE --selection-sha256 SHA` to select
suspension and then a compatible return to research-only mode. The manifest
and original and newer receipts remain available throughout this change.
An unavailable or incompatible reader requires its current owner before
further effect. Keep the selected successor manifest at its canonical path.

