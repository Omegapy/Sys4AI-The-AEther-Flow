# Task collaboration contract version 1

The board joins immutable participant files as communication evidence.
It creates no second ledger.
Existing owners retain canonical Task categories, baselines, assignments,
reviews, acceptance, implementation targets and completion. A done-post, vote,
claimed approval, answered thread or acknowledgement decides none of them.
Preserve original candidates and reviews.

## Publication reader version 2

The authenticated `current-publication-read-v2` provider declares a shared
publication input maximum of 2,000,000 UTF-8 bytes. Its read-only interface
exposes the owner's `PUBLICATION_READ_VERSION` and its published byte maximum
as `MAX_JSON_BYTES`. The underlying Task writer retains its own storage and
transaction limits. Use `task_read_limit(owner, folder)` for the applicable
canonical capture, including previously approved larger editions.

Pass decoded captured text through `validate_state_shape`. The storage owner
reopens the canonical Task with its own per-Task bound and checks the signed
ancestry. Enlarged retained inputs also require their own selected capacity.
The original shape and canonical encoding checks still apply. Scientific
consumers authenticate each retained admission's exact path, digest,
historical assignment and scope before using its observations.

## Binding and storage

The `current-approved-research-pdf-v1` provider retains the version 2 Task
publication reader. The Task owner also admits independently approved research
PDFs up to 2,000,000 bytes under its
[orchestration contract](../../agent-task/references/orchestration-contract.md).

The manager registers the policy with artifact.register and binds its path/hash
in applicable baseline.inputs and assignment.context. The helper uses the
actual strict Task validator, current native receipts, role-read evidence and
exact policy bytes. It accepts schema 2 orchestration versions 1 and 2 without
migration. Version 2 retains protected live native-context checks. Legacy
schema 1 stays readable by its own Task helper and needs explicit upgrade before posting.

Policy keys are exactly version, project, task, execution, generation, manager,
participants, subtasks, bounds and topology. Project is the selected absolute
root. Each participant maps to namespace and subtask_id. Namespace ends in
collaboration under its expressly granted assignment path. Generic workers and
implementers use Task-specific Evidence/TASK_ID/work/ASSIGNMENT outside protected
Tasks/, expressly named in baseline and fit grants. Register only selected owner
snapshots as Task evidence. Solver/reviewer/senior keep existing work/ASSIGNMENT_ID
namespaces. Readers need a canonical read grant for each author namespace.
Policy grants no extra access. Manager policy and snapshot namespaces require
express grants. Independent outputs share no mutable file.

Subtask entries require phase, audience, independent_first_pass,
reviewer_first_pass and exchange_stop. Phase is independent, peer-exchange,
review, component or integration. Audience contains current assignment IDs.
Exchange_stop names a bounded question, phase or evidence condition. Bounds
record_bytes, output_bytes and page_items default to 65536, 32768 and 20,
with respective ceilings of 250000, 32768 and 200. Existing limits are 2000000
Task JSON bytes, 250000 evidence bytes and 200 references. Topology is
common-store-cooperative. Other stores or transports are unsupported.

Each namespace has messages/, receipts/, snapshots/, proposals/ and views/.
Only its assigned owner writes. Each regular JSON file contains payload and
sha256 of canonical UTF-8 JSON payload. Complete and fsync the temporary file,
publish by atomic exclusive hard link, then fsync the directory. Ignore temporary
files. Never overwrite on collision. Identical operation/payload retries return
the original. Directory-relative O_NOFOLLOW reads and writes reject traversal
and symlinks. Unsupported platforms fail closed. Stable operation IDs name
complete immutable files. Write no shared array, journal or index. Durability
precedes notification. After a crash subtract successful per-recipient receipts
from durable messages to reconstruct pending delivery.

## Contributions and visibility

Types are note, question, finding, challenge, blocker, help-request, change-notice
and proposal. Honest questions and speculative notes need no proof. Envelope keys
are version, project, task, execution, generation, assignment, native_id,
policy_sha256, operation_id, message_id, thread_id, reply_to, supersedes, subtask,
type, title, body, phase, visibility, recipients, requested_response, urgency,
targets, evidence, limitations and material. Fill identity from the current
assignment. Use exact path/hash references. Material findings, challenges,
blockers and change notices need an exact target. Requested_response states
the help question, contribution and stopping condition. Urgency is routine or
blocker and authorizes no wakeup. Unknown fields or versions fail closed.

Visibility is operational, findings or verdict. Substantive reasoning,
interpretations, assumptions and candidate conclusions belong to findings even
in notes. Reviewer conclusions are verdicts. Independent/reviewer-first
operational notices use the closed fixed vocabulary, numeric IDs and exact
frozen baseline references in commands.md. Arbitrary authored prose is findings.
Validate every envelope field to prevent a mechanical seal bypass. Receipt
prose and tool results stay sealed from other independent recipients. Owners
remain responsible for semantic truth and runtime context outside the fixed vocabulary.

Filter before any titles, bodies, previews, counts, search/digest, notifications,
views, memory-selection snapshots or linked artifacts reach a reader. Author
and addressed recipients read only in current scope. Managers require explicit
current read scope. With independent_first_pass, withhold sibling findings until
candidate_set resolves all current frozen solver slots against exact preserved
bytes. Reviewers receive only their assigned candidate. Withhold other findings
and verdicts until their own exact first review, and withhold each verdict from
other reviewers until their respective first assessments. A phase or claimed
gate supplies no proof. Peer exchange opens after preserved candidates. Material
changes recheck inputs and gates and reseal affected conclusions as needed.
Direct linked content requires a permitted message and the canonical read grant
for the exact linked artifact. Paths and previews cannot bypass either check.

Filter by subtask, thread, participant, type, affected artifact, phase, literal
search and unread. Return bounded results with eligible total, returned and
remaining counts and exact source hashes. Unread equals current
eligible exact versions minus recipient acknowledgement or handled/answered/deferred
receipts. There is no global cursor. Releasing an earlier sealed message makes it
unread even after later messages were handled. Read/list/search/digest/validate
never acknowledge or mutate files. Rebuild writes only caller-authorized derived Markdown and never
writes Task projections.

Reply within the same thread to a readable original. Correct with a new
supersedes message from the same author and thread. Preserve original bytes.
An original material objection remains relevant until assessed with exact
current owner evidence. Old-version challenges prove nothing about later targets.

## Receipts, decisions and privacy

Immutable per-recipient receipts distinguish delivery-attempt, notified, failed,
uncertain, acknowledged, handled, answered and deferred. Bind the exact message
ID/hash and current recipient. Sender schema 1 notified requires the nonempty
actual native send_message result. Empty/null returns establish no notification.
Recipient schema 2 notified records actual observation of the exact immutable
notice with native_receipt:null. Persisted state alone establishes no delivery.
Acknowledged reports reading. It proves neither comprehension nor use.
Answered/deferred are attributed communication evidence without formal resolution.

The active authorized owner prepares permitted pending requests, calls native
send_message and records actual results. Routine delivery wakes no idle agent.
Attempt manager blocker notice at the next available active-session control
opportunity. Preserve pending outside authorized sessions. Material rebind needs
observed stop/completion, exact send_message, committed assignment.inputs and then
followup_task. Unchanged resume retains assignment.resume. The helper does no
native launch, invocation, polling or lifecycle write.

Within existing limits, selected snapshots retain exact messages, targets,
hashes, included and omitted visible coverage. Manager/senior assess material objections at review,
synthesis, acceptance and completion. Current unresolved or informally closed
objections hold unsupported gates. Attributable owner dispositions cite the exact
target, evidence and current canonical decision reference. Defer remains unresolved.
Speculative or obsolete posts carry no universal veto. Changed bytes or versions
invalidate only dependent candidate, review, synthesis or acceptance evidence.
Retain history.

Exclude credentials, unnecessary personal data, hidden reasoning and full
transcripts. A small known-secret/control-character validator rejects obvious
credential forms with constant diagnostics and never returns rejected payloads.
Authors and owners inspect content. This validator does not detect all secrets
or judge all personal data. No retention deletion is supplied. Preserve unresolved
threads, referenced decision evidence and candidate history.

The version 1 adapter's current profile is the exact reviewed installed
Task/orchestration/native-observation/role-helper bytes in OWNER_PROFILE.
Unknown, older or customized providers fail constant preflight before execution.
A compatible neighbor is insufficient. Cache and current Context reread
installed bytes. Pending native outputs honor independent seals even for managers.
Assess every material type. New material posts need exact targets. Valid prior
targetless posts retain an explicit target:null owner-disposition route.
These corrections add no Task schema/event, migration or installation.

Receipt schemas 1 and 2 coexist. Message and policy schemas stay 1.
Schema 2 uses the same bounded fields for the current addressed recipient's own
notified assertion with concise nonblank actual mailbox evidence and
native_receipt:null. Check current recipient/write lease and exact message
ID/hash. The assertion is cooperative evidence without OS authentication.
Notification proves no reading, comprehension or use. Separate schema 1
acknowledged receipts report reading. Other handling states stay schema 1.

Preserve historical schema 1 raw state/results, including empty notified returns.
Expose derived notification_confirmation separately. Empty {} and null are
equally unconfirmed. Historical state alone cannot suppress retry. Qualifying
nonempty sender evidence or recipient-observed schema 2 clears only that
recipient's pending notification. A notification receipt alone leaves unread
unchanged. Schema 1-only readers need exact helper adoption for schema 2.
There is no downgrade or old-record rewrite. Receipt version 2 is separate from
Task and native protocol version 2. Keep immutable payload-bound retry and
collision protections.
