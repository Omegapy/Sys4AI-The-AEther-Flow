# Recover a document effect

Use this route when a current document job has an interrupted local effect.
The selected host supplies the existing DocumentJobs, exact current claim fence,
job tip, retry bounds, operation request ID and current UTC seconds. Use the
[owner recovery contract](../../../../reference-assets/CURATION-depo/recovery.md)
for the selected source, target, authority and original operation checks.

1. Reopen the current job and its original effect intent. Hold a missing intent
   for reconciliation. Hold an absent owner journal unless the selected host
   supplies exact affirmative evidence that the owner was never entered.
2. Read the actual IntegrationOwner journal. If it is complete, verify the
   original selection, receipt, applicable source and outputs through
   DocumentJobs. Keep the original actor as the receipt's owner. The current
   Task owner may reopen complete evidence after the worker's release.
3. For a pending journal, verify the current worker, original application HEAD,
   index and owner scope. Record the attempt under the current job fence. Call
   IntegrationOwner with the original candidate and operation IDs. Recheck the
   receipt and authority under the integration lock. With affirmative unstarted
   evidence, enter the same operation through its initial owner route and retain
   the full selected snapshot, index and target checks.
4. Reopen the verified completion. Pass its returned job tip to
   DocumentJobs.acknowledge under the current Task and native claim authority.
   Release or expiry holds any acknowledgement from that worker. After a lost
   response, reopen the same receipt and inspect the same request ID.
5. Read the transport disposition through the delivery queue. Use its owner and
   exact receipt for a separate transport transition.

## Affirmative unstarted evidence

The trusted host can select an exact Curator evidence reference with the
constructor's `unstarted_evidence` input. The evidence is canonical JSON with a
trailing newline. Use schema version 1 and state `owner_not_entered`. Bind the
exact `effect_intent` reference, current `task_binding` and `task_writer`, and
`prior_recovery_sha256`. The last field is null before any retry history and
otherwise binds the preceding recovery row's canonical digest.

Supply this evidence only from an affirmative observation that the original
owner was never entered. Journal absence alone holds. The recovery owner
reopens the evidence and confirms receipt absence under the integration lock.
The selected initial snapshot must exclude the prospective recovery record.
Keep this requirement within the existing approved snapshot scope.

## Retry decisions

The host records a build, review or resource finding with its exact observed
reason and evidence reference. Each record attributes the current Task,
writer, claim and input digest. Recovery history uses the existing queue's
scoped document-recovery namespace. Use `history` to inspect one job fence.
An interrupted attempt publication requires a fresh read before any retry.

| Observation | Decision |
| --- | --- |
| Transient I/O or coordination lock contention | Use the next due time. Delay doubles from the selected initial delay up to its cap. Stop at the selected attempt limit. Repeated matching transient findings follow these bounds. |
| Resource deferral | Wait for fresh resource admission. Keep the transient attempt budget available. |
| Deterministic build failure on the same input | Stop for that input. Keep the last verified output readable. |
| Stale input or failed review | Obtain current inputs or the required new review through its owner. |
| Owner conflict or expired authority | Reconcile the current owner and worker. Recover the original effect only with exact authority. |
| Unsafe target, source or index | Hold the original pending journal and preserve intervening edits. |
| Corrupt or unknown record | Preserve inspectable bytes and hold that job. Keep unrelated eligible jobs available. |
| Missing or unconfirmed receipt | Reconcile the original owner record. Replaying an attempt ID checks the existing result. |

A v1 partial operation holds as `head_changed` if its application HEAD moves.
The job's original content snapshot, current checkout observation and original
application snapshot each keep their recorded identity. The original pending
journal and any partial output remain available for the later owner decision.

## Disposable cache

The selected host may reclaim exact, regenerable files under
`.sys4ai/curator/document-cache/<job-key>/` using the current path and SHA-256
inventory. Keep review inputs, accepted candidates, published outputs and sole
copies of pending work outside this cache. Preserve entries tracked in the
selected commit or index, changed bytes, aliases and files outside the requested
inventory. Cleanup moves each selected file into a private quarantine and
rechecks the moved inode and bytes before removal. A replacement stays at the
reported `quarantine_path`. Preserve any current entry at the original path.
Read back each file disposition and retain the owner journal, retry history,
transport evidence and last verified output.

The verified scope uses local same-root Git and owner fixtures with synthetic
native observations. Registered target worktrees, first effects at descendant
HEADs, canonical Task transfer inside the owner and live native startup
require their separately selected owner qualification.
