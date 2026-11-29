# Accepted research publication

Use the project Python and resolved project root. Follow the
[coordinator contract](coordinator.md) for Git selection, native
Knowledge Curator receipts and ordinary review.
For an active goal, retain the current registration and owner evidence through
the [selected delivery contract](../../pursue-goal/references/selected-delivery.md).

## Standing AI workflow

The research team records scientific acceptance after its assigned reviews and
evidence checks. For an article, the delivery owner also verifies the final edition.
The current research owner registers the exact handoff in the active workflow and
assigns the independent Knowledge Curator to review the committed findings. For
an approved finding within the adopted policy, the current local owners admit its
exact sources, publish the graph change, and verify the wiki. The standing policy
authorizes these local steps without a per-item user decision.

Carry an eligible item through this sequence during the active project run.
If approval, current evidence, or an assigned owner is unavailable, retain the
item and its exact pending gate. Reopen it through the current owner on the next
eligible session. Git follow-up and remote delivery use their own authorization.

## Register a finding or article

When recording scientific acceptance, the research owner selects the current
handoff evidence. For an article, register after final delivery acceptance.
Run `register-research --baseline BASELINE --handoff FILE` using the project root
and a project-relative handoff. Registration can precede the selected Git
commit. A held registration reports the current exact evidence it needs.

For an already-delivered study outside the current branch, add `--source-ref REF`
with its full local Git tracking ref. The coordinator verifies the exact committed
source bytes and the publishing checkout's current acceptance evidence. It binds
the local review to that immutable commit. Git follow-up uses the checked-out
branch once it contains the accepted source.

Use schema version 1 and this `project_id`. For an article give `article_id`,
`task`, `delivery` and `primary_sources`. Use exact project-relative `path` and
`sha256` pairs for the current canonical Task, final delivery and approved
primary sources. When the delivery owner differs from the science owner, add
the existing `scientific_task` reference and any required
`editorial_equivalence` reference.

For a standalone finding give `kind` as `scientific-finding`, the study folder
as `article_id`, its stable `finding_id`, and its canonical `task`. Include
the Task's `result_id`, its verified `approval` inspection reference, and the
exact `primary_sources` listed in that verified result.
Keep the approved article result register and its supporting passage
anchors with the accepted delivery.

Both `begin` modes inspect selected research and report each result in
`research_intake`. The coordinator recognizes a qualified delivery or
published-edition manifest with exact owner evidence. Use a committed
`publication-handoff.json` or `publication-handoff-ID.json` under the study
folder for explicit catch-up. Give each distinct finding or article its own
handoff. Related records and approvals remain in their existing workflows.

## Review each finding

The registered item keeps its immutable committed `source` and distinct
`review_id`. Use `next-review --source REVIEW_ID` and give the same selector to
`reviewer-start`, `record-review`, `advance` and any approved
`article-followup`. Use the packet's Git `source` in the review decision and
citations. Each packet selects the exact accepted article or standalone
finding. Keep any completed ordinary review for that source.
A verified current successor can remove a stale earlier version from the
automatic queue. Reopen the historical status for its retained receipts.
Reconcile any in-progress owner mutation through its original operation.

Use `register-research` and either normal Git skill for the shared workflow.
The [explicit article route](coordinator.md#accepted-articles) still supports
`begin-article --baseline BASELINE --handoff FILE` for a scoped article
commit and its existing source-based review. Continue a prior scoped article
from its existing receipt.
An approved committed replacement can supersede a pending earlier version if
that earlier version has no owner operation to reconcile. The coordinator
retains the earlier handoff and review evidence and queues the current version.

For each finding, record `publish`, `none` or `blocked` with a reason.
Use every stable result identifier supplied with the packet. Record the
`question`, `answer`, `assumptions`, `limits`, committed primary `sources`,
`affected_ids` and `prior` references for each reviewed claim. A `publish`
decision adds the reviewed `records`. For a blocked finding include the
question and reason, and give any supporting detail you can verify.
For a correction, include each prior ID and its SHA-256 over the
`project_commit_git.encode(record)` bytes for the exact canonical record. Keep the
current record's location. Use `none` for an unchanged answer after checking its
current entry. Use subject dispositions for optional memory and changed-path
coverage. Article graph and wiki decisions belong to the findings.

## Publish and verify locally

The bound Director uses `article-policy-adopt --policy FILE --approval FILE
--approval-sha256 SHA --authority FILE` only with separate authority for that
exact policy. Use project-relative files. The standing policy and adoption
receipt bind the exact project and checkout, acceptance routes and limited
local operation chain. A successor approval also gives
`previous_policy_sha256` and `previous_adoption_sha256` for the adopted pair.
Resume an interrupted adoption with the same policy, approval and authority.
The `standalone-v1` route requires an adopted policy that covers that route.
The configuration owner may append a reviewed primary
path and an exact empty article graph under `ONTOLOGY/modules/project/articles/`.
The exact owner previews the graph change and publishes or recovers it with
a fresh native grant.

Use `advance REVIEW_ID --article-authority FILE` to continue the eligible local
chain. The authority file names this root, the current Director or confirmed
manager, the actual current native roster and the validity interval. A manager
also supplies the current Task binding. The coordinator checks the selected
source and latest review, reuses owner receipts and verifies the generated
pages. A held result identifies the pending operation or finding. Repeat
the same command after that owner resolves the hold. For bounded session continuation, follow the
[Curator session contract](../../curate/references/session-maintenance.md).

The memory owner can reuse an exact current note or completed Task memory
receipt. A separate reviewed memory capture may use `--action FILE` with an
applicable existing memory grant and the current preference. Optional capture
has its own disposition. The ontology and wiki chain can finish independently.

## Deliver an approved Git follow-up

After verified local publication, use `article-followup REVIEW_ID --approval FILE
--approval-sha256 SHA --authority FILE` for exact separately approved local Git
delivery. The portable receipt selects the reviewed configuration, canonical
ontology and their owner receipts. It excludes memory records, journals and
derived links. Reopen the verified local page even when Git needs reconciliation.

