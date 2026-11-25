# Foundation interfaces

`load_policy(path)` accepts at most 250,000 input bytes. `validate_policy(document)` checks
strict version 1. `inspect_policy(document)` describes missing selections. These
reads create no runtime state.

`evaluate_operation(policy, accepted_entitlement, operation, observation)` checks
the exact operation against trusted observations. Candidate data cannot prove
the issuer. In the Broker route only the protected Broker supplies the accepted
entitlement. Omitted permission classes deny. Capability descriptions grant no
authority. Null bounds stay unselected and zero permits zero charged use. Automatic memory
capture needs current opt-in. Explicit correction keeps its own authority.

Task, Memory and Ontology helpers own canonical writes. Standalone Curator CLI
performs no canonical publication. `status`, `validate` and metadata `review`
read only. `update`, `correct`, `retry`, `pause` and `resume` return held previews.
`tick` previews scheduling. `session-start` returns bounded catch-up metadata and
can queue a scoped delivery signal. `log-register` writes only local registry
metadata. `log-list`, `log-summary` and `log-query` use the bounded skill routes.

## Implemented owner and broker interfaces

The closed typed Broker union exposes policy inspection, target classification,
assignment-scoped artifact submit/read,
Task create/event/response, independent Memory and Ontology publish/recover,
and fixed controls for already bound actors. Missing operating proof holds
canonical work. Candidate operations cannot proxy arbitrary commands, files,
imports, environment or protocol.

`Broker.dispatch_verified` requires live context installed by the protected
native transport. Trusted bootstrap alone supplies accepted operations, origin,
owner grants, source closure and profiles. Match all actual target classes, owners
and routes to independently accepted permission. Canonical helpers retain their
lock-time checks. The Broker keeps private grants, actual results and delivery
state. Owner journals and transaction boundaries remain separate.

For the ordinary embedding use exact current actor and selected Task/operation
arguments in [Application routes](commands.md#fixed-direct-owner-calls).
Existing Broker hosts keep their actual callback when no direct arguments are
selected for that operation.

`VerificationAdmission` is a trusted-only first-proof route for the retained
Broker. Its exact host-reviewed digest binds a new synthetic root and identity/marker, source manifest, runtime,
profile, tools and expiry. Candidate requests and project config cannot select it.
It establishes no production readiness.

Inspect files with directory descriptors, no-follow/nonblocking opens and regular
file, link and inode checks. Profiles and hashes are input contracts. Require
current native category evidence and observed OS enforcement for all enabled
channels before operating admission.
