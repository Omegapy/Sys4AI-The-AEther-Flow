# Task capacity exceptions

Read before handling records of `TASK-20261002-B64A749D`, `TASK-20261010-66C3AADA`,
`TASK-20261115-13533EC8`, `TASK-20261127-D1F10068` or `TASK-20261201-17166D9E`, and before
changing Task helper or its capacity policies. Each section gives one named Task larger size
limits. [Task system contract](task-system-contract.md#canonical-state) sets limits of every
other Task.

### Selected Æther-Flow capacity maintenance exception

The separately approved local policy `assets/task-capacity-exceptions.json`
permits only `TASK-20261002-B64A749D` to use up to 2,000,000 canonical-state
bytes and 2,000,000 transaction-intent bytes. The helper pins the exact policy
SHA256. The project identity, canonical path, original writer, execution,
generation, manager and revision-244 SHA256 are bound in that policy. Installation
is the reviewed maintenance operation and does not rewrite the admitted Task.

The 1,000,000-byte pretty/compact selection boundary remains fixed. The admitted
994,930-byte compact revision stays byte-identical. Later states must retain the
admitted Task identity and complete existing event prefix under the same writer,
execution and generation; normal shape, append, artifact, actor and recovery
checks still apply. The exception creates no schema field or CLI size override.
Missing policy keeps default caps; a changed policy or selected identity fails
closed. Other Tasks and generic JSON, request, lock, response, artifact and
bootstrap limits remain unchanged. Intent recovery uses the same bound policy
and selected encoding. A 2,000,000-byte overflow remains a resource blocker.

`validate_state_shape(state, folder, raw_text)` remains a pure shape/encoding
interface for retained historical snapshots within the original 1,000,000-byte
bound. This grants no live lease or larger historical capacity. Validation above
that bound requires the selected policy and its admitted ancestry. Explicit live
`read_task_json`, state writers and intent paths always retain their strict policy
checks, even for smaller selected states. Historical provenance readers must still
perform their own exact source/admission and scope checks.

The app's reviewed Task-owner inputs include the exact policy asset and helper.
Its existing isolated mirror receives those bytes through the compatibility
manifest. No filesystem search or app time/output-limit change is required.
Preserve the original helper and admitted state as rollback evidence. Before a
larger append, the old helper may be restored only with its corresponding app
package; after a larger append, retain readable capacity support and never
restore an older Task over newer history.

### Selected Lean and Typst migration capacity maintenance

The separately reviewed exact asset
`assets/task-capacity-TASK-20261010-66C3AADA.json` permits only
`TASK-20261010-66C3AADA` to use 2,000,000 state bytes and 2,000,000 intent
bytes. It binds the actual admitted canonical bytes, original Task identity,
complete event prefix, history, native writer, execution, generation and manager.
The original qualification exception and asset remain unchanged. No wildcard,
caller-selected policy, generic size option or inferred successor is supported.
Missing selected assets retain the default; changed bytes or bindings fail closed.

Admission and post-state digests use the fixed canonical formatting selector:
complete two-space-indented JSON when it fits 1,000,000 bytes, otherwise compact
JSON, with UTF-8, `ensure_ascii=False` and one terminating newline. Formatting
does not depend on the selected cap. Admission never rewrites existing Task bytes.
Historical shape checks retain the original bounded semantics described above;
larger states require the exact selected policy and admitted ancestry.

Intent reads first enforce their existing namespace and regular-file gates, then
bound decoding by the maximum of the installed exact selected intent policies.
The decoded Task selects its own exact policy and owner/prestate/poststate checks.
Unmatched Tasks still have the 1,000,000-byte intent limit. Every normal Task,
request, response, artifact, actor, review, history and recovery gate is preserved.
The app retains its independent resource budgets and requires the exact complete
owner edition, including both policy assets. The collaboration profile and its
installer's independent profile digest require reviewed companion adoption.
A later manager or generation needs separately reviewed capacity maintenance;
this exception supplies no transition authority.

### Selected migration capacity successor and bounded reading

The reviewed successor for `TASK-20261010-66C3AADA` permits 6,000,000 canonical
state bytes and 7,000,000 intent bytes. It retains the original revision-268
admitted SHA, identity, event prefix, history and exact manager/execution bindings.
The installation revision is separate evidence; it does not replace that ancestry.
The old 2,000,000-byte migration policy is retained as a predecessor. The other
selected Task exception, ordinary 1,000,000-byte defaults, fixed formatting cutoff
and all record/response/artifact/actor/recovery controls remain unchanged.

[Task system contract](task-system-contract.md#canonical-state) describes the `continue`
projection that this edition added.

### Selected migration capacity extension after revision 1484

The exact reviewed successor for this same Task permits 8,000,000 canonical
state bytes and 9,000,000 intent bytes. The 6,000,000/7,000,000 edition above is
retained predecessor evidence. Original revision-268 identity, event-prefix,
history, writer, execution and manager bindings remain unchanged, as do the
1,000,000-byte formatting cutoff, other Task/default limits and all guard budgets.
This numeric bound is not a guarantee that future full-guard timing or all
remaining work will fit; actual finite owner/compatibility evidence governs.
No automatic later increase or history deletion is permitted.

### Selected migration settings handoff at revision 1603

The reviewed successor policy retains the original selected Task, exact
ancestry, and 8,000,000-byte state and 9,000,000-byte intent ceilings. It
admits the exact reviewed replacement event and the generation 6 manager
handoff through the existing Task transitions. The original guard,
bootstrap, role, native receipt and lifecycle checks still apply.

The existing verification gate may recheck selected completed subtasks
against the exact frozen predecessor and the live evidence. The recorded
verification remains attributable to the original producer. Changed
baselines, superseding current work and stale evidence require their usual
checks. Current candidate, review and implementation producer gates remain
bound to the current generation.

### Selected migration capacity extension for the measured intermediate workload

The exact reviewed successor for `TASK-20261010-66C3AADA` permits
14,000,000 canonical state bytes and 15,000,000 intent bytes. The original
admitted revision and exact generation 6 replacement event, predecessor,
complete event prefix, history, project, execution, writer and manager remain
bound. The canonical encoding threshold and ordinary Task, response, request
and guard limits retain their existing values. This selection preserves all
recorded events and admissions.

### Selected migration capacity for the remaining plan workload

The next exact reviewed successor for `TASK-20261010-66C3AADA` permits
24,000,000 canonical state bytes and 25,000,000 transaction intent bytes.
It retains the complete event prefix, recorded evidence and admissions, and
the original admitted ancestry, project, execution, writer and manager.
The enabled ontology guard retains its five-second decision limit,
10,000-file inventory and 128 MiB byte limit. All general Task and response
limits, proof and delivery bounds, and other selected Task policies continue
to apply.

### Selected human-readable research workflow capacity

The exact local successor policy `assets/task-capacity-TASK-20261115-13533EC8-successor.json`
permits 2,600,000 canonical state bytes and 2,750,000 transaction-intent bytes
for `TASK-20261115-13533EC8`. It retains the original admission of the
prior 1,600,000-byte state and 1,800,000-byte intent policy, preserved at
`assets/task-capacity-TASK-20261115-13533EC8.json`. It binds the Æther-Flow project identity,
canonical Task path, exact revision-128 SHA-256, stable Task identity,
complete event prefix and history, execution `EXEC-20261115-1065D00E-R2`,
generation 2, writer `/root/human_readable_manager_g2` and manager assignment
`HUMAN-READABLE-MANAGER-G2`. Revision 128 occupied 772,432 canonical bytes,
or 582,528 bytes in the compact representation. The selected state ceiling
covers the forecast for the remaining ordinary and independent review gates,
the affected adoption checks and one complete observed recovery. The intent
ceiling includes the separate budget for encoded operation operands.

The fixed 1,000,000-byte encoding cutoff and both other selected policies retain
their existing values. The existing generation and recorded writer remain bound.
The existing edition asset gate uses the same state ceiling for its current and
retained Task snapshots under its exact Task and assignment checks. Its other
evidence, job, table and guard limits keep their existing values.

The selected intent joins the existing bounded discovery and exact owner
checks. A missing policy leaves the ordinary Task limit in force and changed
policy bytes fail validation. Collaboration and Project App reads require the
exact complete provider edition. The app retains its independent child budgets
and uses the bounded `continue` projection. Its raw `show` still returns
canonical state subject to the existing output limit. Preserve the original
provider as rollback evidence. Once selected-only bytes are durable, retain
capacity support for current Task state and pending intents through any repair.

### Selected autonomous goal pursuit Task capacity

The reviewed policy `assets/task-capacity-TASK-20261127-D1F10068.json` permits
`TASK-20261127-D1F10068` to use up to 4,000,000 canonical state bytes and
4,000,000 transaction intent bytes. It binds the project and canonical Task
path, exact revision-149 bytes, Task identity, complete admitted event prefix
and history, execution, writer, manager and generation 1. Installation
preserves the admitted Task bytes. Later writes must pass the existing owner,
ancestry, intent and recovery checks.

The 1,000,000-byte canonical encoding cutover, ordinary limits and other
selected policies retain their current values. Collaboration and Project App
readers select the reviewed provider edition with the exact policy asset.
After any larger append, preserve support for the current state and pending
intents through recovery.

### Selected vacuum chronology Task capacity

The reviewed policy `assets/task-capacity-TASK-20261201-17166D9E.json` grants
1,250,000 canonical state bytes and 1,250,000 transaction intent bytes to
the vacuum chronology Task. It binds the project, canonical Task path,
revision 128, identity fields, full admitted event prefix and history, and
the generation-1 manager and execution. The ordinary state and intent caps
and the fixed formatting cutover remain 1,000,000 bytes.

The Task owner checks ancestry and exact intent ownership during append and
recovery. Collaboration and the Project App pin the selected provider and
policy. After a larger append, retain this provider or a reviewed successor
that can read the current state and pending intents.
