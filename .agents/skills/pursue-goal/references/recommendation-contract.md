# Recommendations

Read the [goal contract](goal-contract.md) before using this owner. Apply the [Compact English policy](../../../../Policies/agent-markdown.md) before editing this guidance.

The goal manager assigns a distinct native `recommendations-formulator` to one exact goal revision and cycle.

## Draft and return a submission

The child reads this exact contract and the assigned mandate before choosing
a study. Use the assigned goal revision, cycle and criterion. Write one
JSON object at the granted submission path with exactly `goal_id`,
`goal_revision`, `goal_sha256`, `cycle`, `assignment_id`, `recommendation_id`,
`proposal` and `supersedes`. Return the path and SHA-256 with the native
completion, assignment identity, contract digest and both exact role
digests. Canonical publication is the goal host's duty.

Use one bounded study. Give the proposal's unmet `criterion_id`, stable `route_id`, bounded `question`, proposed `study`, `contribution`, exact `sources`, `assumptions`, `conditions`, `dependencies`, `alternatives`, `cost`, observable `acceptance`, `stop_rule` and `hypothesis`. Respect the mandate's research mode and frozen premises. A proposal does not grant work or qualify a scientific result.

Use `supersedes` with the exact latest immutable version when revising.
Use null for the first version. Revisiting a failed route needs a
`repeat_basis` with `kind` and `reason`. Supply actual new evidence,
changed conditions or a distinct hypothesis for `new-evidence`,
`changed-conditions` or `distinct-hypothesis`. Use null for
`repeat_basis` when no revisit is needed. The owner compares stable
study identity and normalized questions. The manager checks whether the
difference matters scientifically.

## Authenticate and publish

The goal manager uses the current native child result to bind the exact
role pair, assignment, author, session and generation. Reopen the submission
against the current goal before selecting a disposition. The host uses
`cycle.recommendation` to construct `RecommendationAssignment` with
the assignment identity, observed child role and author, current goal
ID, revision, digest and cycle, native evidence and observation time.
It binds the child's `ActorObservation` to that author, generation and
session. The owner saves the immutable submission
with `submit_recommendation` and records the current host's disposition
with `record_disposition`. Record an attributable acceptance, rejection or revision request against the exact submission. An accepted recommendation can later record failure or supersession. The canonical goal links the disposition and its predecessor. Submitted versions in `RECOMMENDATIONS/<goal-id>/<recommendation-id>/` stay immutable.

`RECOMMENDATIONS/INDEX.md` and the per-goal indexes are generated. If a projection fails, reopen the exact submission and use `rebuild_recommendation_indexes` against the current exact goal. Retain earlier versions and their dispositions.
