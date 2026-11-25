# Guarded action coverage

Read `actions` and `optional_actions` in the installed `contracts-v1.json`.
Each entry gives the stable action ID, typed input and target, capability, governing
sources and exact helper and symbol. The optional project-local Task action
supplies no depot intake policy.

| Family | Owning public boundaries |
| --- | --- |
| Ontology | `ontology_publication.preview`, `publish`, `recover`. Accepted commit continuation retains its lock and pre/post checks. |
| Memory | Publication aliases use `memory_recovery.transact` and `recover`. Saved proposals, capture/settings, reindex and reindex recovery have distinct adapters. |
| Task | Create, respond, change lifecycle or orchestration, rebuild projections, reconcile, recover transactions or redactions, and repair exact locks. A present local `command_intake` needs its adapter declaration. |
| TRD | `Store.create`, `update`, `set_status`, `migrate`, `reindex`. |
| Plan | Create, change baseline/phase/task/evidence/lifecycle, continue a shared mutation, rebuild projections or index, and reconcile. |
| Role | Create, transition, rename case, rebuild or publish the index. |
| Template | `template_update.update` apply and `recover`, including recovery before fresh update preflight. Check stays read-only. |
| Setup | `run_initialization`, `run_module_adoption`, `ontology_profiles.configure_profile`. Retain owner locks, exact configuration selection and current authority. |

Wrappers first bind the real signature and project root. Inspect only exact
path fields as files. Inline content, byte/base64 envelopes and filename-keyed
maps remain data. Bound malformed-path diagnostics and omit the input value.
Run available owner structural checks, normalize the exact request and
evaluate its selected contract through the constrained SHACL worker.
Task, TRD and plan lifecycle guards add typed current identity and state
without authorizing transitions. Owners still check sources, evidence, approval, native actor, manager
generation, scope, transaction and post-write state.

An enabled decision binds normalized arguments, target bytes, ontology and
extension inputs, rules, all three root governing files, current Task and
role content, explicit authority/source files and declared adapter digests.
The immutable bootstrap also binds the guard engine and repair helper.
Reject a foreign cached guard or a changed loaded engine. Recheck under the
owner lock. Replacement retains every other input while the owner checks
targets against accepted pre/post hashes. Cooperative checks
guarantee neither cross-helper nor OS atomicity.

Missing companion or explicitly disabled guard uses the standalone path
without importing the ontology runtime. Enabled checks fail closed for
invalid or ambiguous contracts, unsupported actions, stale code or context,
missing backends, worker failures, limits and unknown results. Keep the
profile enabled on failure. Return semantic evidence under `ontology_guard`
alongside the immutable owner receipt. Report semantic pass, authority,
execution result and post-verification separately.

`coverage_manifest` checks installed declarations and hashes. Enablement needs
actual-backend dispatch for every family, reopened positive results and
evidence matching current owner and guard code. Registration alone is
insufficient. Ontology tests use installed fixture helpers and the actual
selected standards environment. They run all six required cases per family,
change governing context at original locks and exercise pending transaction
and projection recovery. Synthetic native receipts and bootstrap establish
neither live actor authority nor adoption.

Direct host, shell and third-party writes fall outside guard dispatch.
Outside owning public transactions, private filesystem calls and private
wrapper implementations also fall outside dispatch. Preserve observable
editor conflicts when races ignore locks. Role
case handling keeps the owner's platform checks. Label unrun platform tests.

## Explicit bootstrap and repair

Read-only `ontology_guard_setup.preview_enablement` verifies the full current
adapter inventory, exact action/repair bindings and actual dispatch evidence
before returning the reviewed manifest. `apply` checks that exact manifest,
the separate current setup grant, native identity/time, Director or Task
authority and overlapping manager scopes under the existing publication
lock. Use the atomic writer. Semantic publication scope stays fixed.

The setup owner changes a selected companion last and keeps immutable intents,
bootstrap and adapter bindings and completion receipts under
`control_records/ontology/guard-bootstrap/`. `preview_repair` binds exact
pre/post content and retained rules. `recover` needs the accepted intent,
current authority and an accepted hash for every selected target. Preserve
unknown bytes and stop when validation is unavailable. Stale bindings in an
interrupted upgrade block normal guarded calls. Repair cannot disable guards,
provision a backend or change backend, publication, imports or limits.
Restore a missing standards environment through separate, explicitly authorized provisioning.

For other profile changes, `ontology_profiles.configure_profile` needs exact
current native authority for the project, profile, Boolean and expected
`ontology-advanced.yaml` hash. Use the bound Director with current governing
hashes, or a confirmed orchestration-v1 manager with exact Task/assignment
binding and companion writes. Another unreconciled manager's overlapping
writes hold either request. The enabled guard checks `configure_profile`
before owner authorization. Recheck guard and authority under the original
publication lock. The owner changes only the selected optional profile's
`enabled` flag and keeps intent and receipt recovery. Enabled guards require
standards. The owner rejects disabling that dependency.

The exact setup grant fields are `schema_version: 1`, `operation`
(`guard-setup` or `guard-repair`), `preview_sha256`, `actor_id`, `actor_kind`,
`observed_at`, `expires_at`, `native_receipt`, `scope`, `reviewed_records`,
`task`, `project_id` and `config_sha256` (current core ontology hash). Scope lists
all selected paths in payload order. Reviewed records repeat each path and
expected/post hashes. Use an actual `collaboration.list_agents` observation
of the running actor, in the existing format and five-minute window. A
manager needs the exact current Task binding and assigned writes. These
cooperative checks cannot authenticate fabricated receipts.
