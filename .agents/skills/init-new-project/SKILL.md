---
name: init-new-project
description: Create or prepare a selected Sys4AI project using Template governance assets, preserved project content and factual registration.
metadata:
  version: 13.0.0
---

# Initialize a Sys4AI project

Use [helper](scripts/init_new_project.py) for authorized creation or preparation.
Explain or assess read-only.
Setup adopts governance starters, specializes identity, registers project and verifies local files.
Take actual destination, stable project ID, name and purpose from request or existing project identity.
Keep credentials out of those inputs.

## Scope and ownership

Helper derives owning depot from its installed path under `SKILLS-depo/init-new-project/` or registered project's `.agents/skills/init-new-project/`.
Select destination under that depot's `Projects/` other than registered Template.
Reject overlapping registrations, traversal, symlinks, aliased files and identity collisions.
Caller cannot override depot or Template.

Every starter input comes from registered `Sys4AI-Template-Project`: its schema-2 `.template/baseline-assets.json`, README renderer, soul, complete skill and role packages, and selected reference assets.
Eleven required skills: `agent-task`, `communication`, `init-new-project`, `manage-subagent-roles`, `task`, `memory`, `ontology`, `to-implementation-plan`, `to-trd`, `what-did-you-learn` and `curate`.
New projects require `project-sub-agent` and `task-manager` pairs and validated `Roles/INDEX.md`.
Initializer reads Template and does not refresh it.

New Curator installations enable bounded project-session maintenance.
Setup assessment is static and does not prove live session.
Reviewed package inventory binds current supported owner interfaces and retained callers.
Installing or assessing package does not establish native runtime operation; assessment reports runtime as not exercised.

Memory starters: `memory.yaml`, `MEMORY/README.md`, complete memory skill and `reference-assets/MEMORY-depo/` contract assets.
Template config has no project ID or name, publisher authorization, learned records or enabled backend.
New installation enables automatic capture and binds local Director to destination's current SOUL/AGENTS/ROLE hashes and bounded memory paths.
Setup specializes `project.id` and `project.name`, retains project root `.` and uses local `reference-assets/MEMORY-depo` contract path.
Memory helper validates constrained JSON-compatible YAML configuration without contacting or provisioning backend.
Nonempty Template memory and missing required memory starter, skill or contract sources reject setup.

Three required licensing starters: `LICENSE`, `LICENSE-CODE` and `LICENSE-DOCS`.
They retain Template's Apache 2.0 / CC BY 4.0 split and default attribution.
For selected existing project, inspect its licensing before setup.
Helper recognizes root `LICENSE`/`LICENCE` (including `LICENSES/`), `COPYING`, `COPYRIGHT` and `UNLICENSE`, case-insensitively and with dot, underscore or hyphen suffixes.
It preserves that entire system and skips absent companions.
If licensing exists only in other prose or metadata, resolve that project-specific adoption before invoking setup.
Do not infer relicensing authority from registration or presence of template.

Preserve project's existing identity, README, specifications, skills, roles, Tasks, configuration, data and registry metadata.
Add missing starters only where eligible.
Keep existing packages whole, including custom and missing resources, without automatic edition mixing.

- Preserve entire current `Roles/` collection. Generate missing index from actual role pairs with invalid-role diagnostics. Existing index that differs requires explicit reindex before setup.
- Existing lowercase `roles/` requires role helper's explicit case-rename preview/apply and compatible helper adoption before new setup. Directory-entry inspection rejects wrong casing or dual collections even on case-insensitive volumes. Setup never performs that migration or creates second collection.
- Legacy `sub-agent-roles/` or incompatible role helper requires reviewed transition before starter adoption. Accept retained legacy directory after completed copy-first transition only with its strict receipt, original source hashes, current active pairs and index, and compatible helper.

Specialize pristine manual Template README.
Preserve customized README.
Preserve existing `project.json` bytes and extra fields.
Require its project ID and relative destination to agree with request, and use its existing display name and purpose.

Keep customized `memory.yaml` bytes untouched, including older formats.
Preserve existing `MEMORY/`, `reference-assets/MEMORY-depo/` and memory skill packages whole, including missing resources.
First preparation specializes pristine manual Template `memory.yaml`, enables capture and binds local authority.
Receipt reports preservation without certifying project-owned config.
Change it through separate scoped work.
Keep original complete memory inventories for recovery.
Completed reruns observe current edits without replacing original hashes.

## Run setup

Use depot's Python interpreter and explicit values:

```text
python scripts/init_new_project.py create|prepare-existing
  --destination ABSOLUTE_PROJECT_PATH
  --project-id STABLE_PROJECT_ID
  --project-name PROJECT_NAME
  --purpose PRODUCT_CONTEXT
```

Use `create` for absent or empty destination, or to resume its recorded setup.
Use `prepare-existing` for selected existing directory or manual Template copy.
Helper requires Python 3.12 and uses its standard library.
Git is used only to observe existing child repository.
Dependency installation, model preparation, service startup, Git creation, publication and deployment are separately scoped work.

Version 3 deliberately removes former `--principal-id`, `--dataset-id` and `--artifact-receipt` arguments and their Python API parameters.
They are rejected, not ignored.
Starter policy has no optional root guide or runtime bundle.

## Learning setup and selected adoption

New setup and first preparation require complete local learning skill and `reference-assets/LEARNING-depo/` contract inventory.
Existing packages are preserved whole and assessed with exact missing/incompatible-resource diagnostics.
For first memory binding only, missing stable completion link may be appended to `AGENTS.md` before its destination-local authority hash is computed.
Preserve already-bound governance and configuration; report unavailable shared capability when its route is incompatible.

Earlier completed setup receives learning only through explicitly selected `prepare-existing --adopt-module what-did-you-learn` request with same exact identity/destination arguments.
Optional `--refresh-dependency memory` selects whole memory skill and contract packages only when their full current inventory matches completed receipt-owned evidence.
Preserve custom/incomplete dependencies, configuration, capture off and memory history.
Missing empty capability may be installed with new local provenance; do not rewrite original setup contract.

Use `assess-learning --destination ABSOLUTE_PROJECT_PATH` for read-only current capability.
It separates manual/shared interfaces, actual capture choice, publication binding/scope and optional backend status.
Publication always needs current exact operation grant and owner checks.
Backend status is never successful runtime check.
Unknown resolver/configuration inspector bytes are preserved without execution instead of being trusted for read-only claim.

Record module operations in existing receipt's `module_adoptions` with frozen source/target hashes and archived earlier receipts.
Finish partial base setup first.
Resume only exact module/dependency selection with frozen inputs and expected target bytes.
Changed inputs or conflicting edits prevent replay.
Ordinary reruns acquire no new edition.
Equivalent completed requests verify current capability and preserve later edits without refreshing packages.

## Ontology setup and selected adoption

Edition v8 adds ontology skill, local contracts, locked core module, neutral `ontology.yaml` and empty `ONTOLOGY/` project and binding graphs.
Create and first preparation specialize saved project ID, name, purpose, unique namespace, import locks and destination-local Director binding.
Binding covers only `ONTOLOGY/modules/project` and `ONTOLOGY/bindings`; exact operation grants remain required for publication.
Setup neither installs nor starts runtime or service.

Use `assess-ontology --destination ABSOLUTE_PROJECT_PATH` for read-only static assessment of configuration, complete import hashes and current local authority.
It executes no copied project Python.
`structural_readiness: available` and `runtime: not-exercised` are separate facts; use installed ontology `health` command for semantic validation and source freshness.
Copied files alone never establish runtime readiness or publication authority.

Earlier completed receipt acquires ontology only through exact selected `prepare-existing --adopt-module ontology` request.
Ordinary reruns retain their base edition and locked versions.
`prepare-existing --refresh-module ontology` selects new reviewed Template inventory for previously receipt-owned ontology installation; it may be combined with `--adopt-module ontology`.
It does not select memory dependency refresh.
Repeating same source request verifies current capability, while changed Template source inventory creates separate hash-bound operation in `module_adoptions` and archives prior receipt bytes.

Treat `ontology.yaml`, `ONTOLOGY/`, ontology skill and contracts as unit.
Keep it whole; if customized, incomplete or incompatible, report exact diagnostics.
Complete pristine manual Template copy may specialize its neutral config.
Refresh requires whole file and directory inventory to equal prior receipt-owned evidence.
Missing, extra or customized files block replacement.
Keep current ontology authority, memory choices, learning, governance, Tasks, roles, licensing and records.
Resume partial operation only with same module/refresh selection, frozen Template hashes and expected target bytes.

## Advanced ontology v9 and selected capability upgrades

New and first-prepared projects receive `ontology-advanced.yaml`, complete advanced ontology contracts and interfaces, browser assets, pinned dependency manifests, eight guarded action families and reusable Template updater.
All five advanced profiles start disabled.
Companion gets its destination project ID and separately scoped destination-local publication binding.
No environment, dependency, model, backend process, service or guard bootstrap is provisioned or enabled.
Static capability installation, profile enablement, current operation authorization, backend certification and observed runtime behavior are reported separately in `ontology_advanced`.

Initializer's trusted static inventory requires complete current ontology, memory and initializer packages, including shipped tests, acceptance runner, local contracts and pinned dependency/model specifications.
Inventory is bound to executing initializer's reviewed digest.
Unknown target Python is parsed for syntax without executing it.
Only known pure memory configuration validators, learning resolver and role-index inspector may execute during assessment; unknown customized inspectors are preserved and reported as unavailable.
Role inspection accepts only reviewed current helper or its exact known v1/v2 root-name variants; ordinary rerun never grants custom helper execution.

Use `assess-ontology-advanced --destination ABSOLUTE_PROJECT_PATH` to inspect capability and exact existing extension locks without executing project Python.
Installed capability with `runtime: not-exercised` is not ready backend.
Existing configured profiles and certification may need separately selected setup or recertification after code changes.

For completed earlier setup, select `prepare-existing --adopt-module ontology-advanced` with exact existing identity arguments.
V1-v8 base editions and their original source/adoption records remain unchanged.
This route updates only complete verified receipt-owned capability packages: ontology, memory, Task, TRD, plan, role and initializer skill code, ontology reference contracts, and selected updater helper.
It preserves `ontology.yaml`, existing `ontology-advanced.yaml`, authored project/binding/extension graphs, locked core imports, proposals, publication history, memory records/preferences, licensing and governance.
It never uses whole `ONTOLOGY/` equality as reason to replace authored data.

Missing baseline ontology can be installed as explicitly recorded neutral prerequisite inside same `module_adoptions` operation.
Partial, customized, missing receipt-owned or unowned incompatible packages are preserved and refused before writing.
Exact known source-equal packages may be retained without overwriting them.
Already enabled destination guard configuration requires its exact selected adapter repair before capability upgrade; setup does not silently change guard bindings or disable enforcement.

Repeated selected adoption verifies current result when Template inventory is unchanged.
Newly selected Template capability inventory creates new exact operation while preserving original base receipt history.
Partial operations resume only their original source inventory and recognized pre/post bytes.
Changed authored data, configuration, source packages or unknown target edits stop replay and retain both pending receipt and project work.
Existing setup receipt and guarded transaction entry points own this flow; there is no second setup ledger.

## Default collaboration activation

Create and first preparation install and enable complete collaboration capability automatically.
Ordinary selected `prepare-existing` also adopts missing capability for previously completed setup.
No adoption flag is required.
This additive `collaborate` operation uses existing receipt's `module_adoptions`; it preserves original base edition, source hashes, archived receipts and project identity.
Enabled readiness requires supported current Task owner and marked Task/Agent Task collaboration instructions.

Existing source-equal complete package is retained.
Customized, incomplete or unsupported packages and owner interfaces remain untouched and block readiness.
Missing instruction sections may be appended only to unchanged receipt-owned Task guidance.
Unknown project Python never executes during this assessment.
`assess-collaboration --destination ABSOLUTE_PROJECT_PATH` reports current static installation, enabled readiness and exact diagnostics.
Runtime is not exercised.

Manager still registers each Task policy and exact assignment grants.
Setup creates no board, Task, native binding, background service or idle-agent wakeup.
After interruption, automatic operation resumes through same setup request; its frozen source/target hashes reject changed sources or conflicting edits.
Reruns preserve base provenance and complete module identity, without refreshing installed packages or replacing later project edits.

## Completion and receipts

Durable receipt is `control_records/project-setup.json`, schema version 1, with setup contract `governance-starter-v11`.
Edition v11 enables session maintenance on installation; v10 preserves its inactive Curator defaults.
Edition v9 adds neutral advanced capability; edition v8 adds ontology; edition v7 adds learning.
Memory remains supported for v5-v11 and capture for v6-v11.
Edition v6 defaults automatic capture on and binds destination's own Director for reviewed memory writes.
`memory_capture` result reports actual current setting and readiness.
Edition v5 added memory starters and records `specialized` identity/configuration assets separately from `adopted` copies and `preserved-project-owned` files.
`preserved_memory` records original complete config and collections; `current_memory` records latest observation.
Missing resources inside existing memory collection use `skipped-existing-package`, retaining every Template source entry.

Editions v4, v5, v6, v7, v8 and v9 require license trio and record original `preserved_licenses` inventory (empty when adopting trio) separately from `current_licenses` observed during verification.
Entries for absent companions use `skipped-existing-license`; every Template license source remains in receipt.
Original markers must remain present; ordinary content edits are observed without rewriting original hashes.
During interrupted asset adoption, licensing must still match reviewed inventory.

Earlier `governance-starter-v5` receipts retain their original capture setting and publisher binding; reruns do not silently upgrade them.
Earlier `governance-starter-v4` receipts retain seven-skill licensing edition without acquiring memory.
Earlier `governance-starter-v3` receipts retain their original license-free starter requirement and `Roles/` layout.
Earlier `governance-starter-v1` and `governance-starter-v2` contracts retain their original `sub-agent-roles/` and lowercase `roles/` source and adoption evidence.
Reruns never convert their contract.
Version-2 rerun after authorized rename requires completed `.sys4ai/roles-case-rename.json` proof and compatible current helper.
It records that proof separately and observes hashes under actual `Roles/` paths in `current_files`; original source, destination and adoption hashes remain intact.
Its stages are `assets`, `registration` and `verification`.
Completed result contains all three stages and passed checks for project identity, project files and factual registration.
`static_health` records selected setup edition or module, observation time, input inventory versions, each required/preserved capability outcome, and `runtime: not-exercised`.
`static_ready` and `aggregate` describe this current assessment.
They never establish backend, model, guard or service operation.
Adopted or explicitly selected capability that fails required static check stops at `verification`, retains partial receipt and returns nonzero.
Resolve its recorded cause and repeat exact request; copying success is insufficient.

Preserved customized capability may remain unavailable.
In that case base asset/registration receipt can complete, with `preserved-unverified` diagnostics, `static_ready: false`, `aggregate: degraded`, and CLI exit 1.
Its completed base receipt keeps later governed module adoption possible.
Do not describe that result as complete healthy capability installation.
Valid disabled publication and capture-off choices remain disabled.
CLI exit 0 requires passing selected static assessment; exit 2 retains existing invalid/incomplete setup error contract.
Reruns use receipt's recorded edition and original source inventory, then assess current bytes; earlier completion evidence does not certify new edits.
Receipt retains source hashes and original adoption hashes separately from hashes observed during latest verification.
Preserved or skipped resource is identified explicitly; copied Template bytes are not claimed for it.
Receipt must account for every source destination in both directions: adopted files match `owned_files`, preserved files match `preserved_files`, and both maps match source adoption hashes.
Only explicitly skipped resources inside existing package, nonempty Task tree, or v4/v5/v6/v7/v8/v9 preserved licensing system may be absent from both maps.
Standalone starters and required source inventory cannot be omitted.

After helper returns `status: completed`, read `memory_capture` and tell user its actual setting.
When `status: on`, say: "Memory automatic capture is on. Would you like to turn it off?"
Setup is already complete; do not wait for answer to enable it.
Keep it on unless user opts out.
If they ask for off, use installed memory `set-capture off` command with current config hash.
Preserved off preference remains off on reruns.
If status is unavailable, explain preserved configuration/package limitation and complete any separately authorized upgrade; never report capture ready just because flag is true.
For completion trigger, follow memory skill's automatic-capture reference.

Reinspect result and affected files before reporting completion.
State actual checks performed and any unresolved conflict.
Receipt establishes local starter setup, not readiness of future project software.
Existing setup records at other paths and project-specific configuration or data are preserved.
Prior receipts from this helper are retained under `control_records/project-setup-history/` by content hash.

## Reruns and recovery

Equivalent rerun verifies current files and registration and preserves normal project edits and registry metadata.
It adds no duplicate registration and does not adopt later Template edition.
For partial asset stage, keep exact sources and before/after hashes.
Retry accepts already-published bytes and writes remaining unchanged targets.
Changed Template inputs or conflicting edits stop recovery.
Once asset adoption has completed, remaining stages can resume without original Template edition.

Finish any interrupted lowercase asset stage against its recorded Template edition before case rename.
Partial operation whose asset stage already completed can resume registration and verification after proven rename.
Missing, pending, wrong-root or changed proof refuses rerun before mutation; receipt is never relabeled to bypass recovery.

Partial result identifies failed stage and saved receipt.
Resolve reported cause and repeat same request.
Preserve working project files; never delete receipt to evade identity or ownership conflict.
Per-project and registry advisory locks reject live competing writers and release after process exit.
Shared Template lock prevents adoption during updater transaction and is released after asset adoption.

Verification commands and boundaries: [README.md](README.md).

## Curator session installation and explicit existing-project adoption

New and first-prepared projects use `governance-starter-v11`.
They receive `CURATOR.md`, destination-specialized `curator.yaml`, enabled `curator-session.yaml`, protected `document-ownership.json`, complete Curator/owner packages, current reference contracts and four paired Curator roles.
Existing role owner generates `Roles/INDEX.md`.
Repository/branch selection, runtime, standing entitlements, autonomous writes, unattended schedules, external notifications, service and hook activation remain disabled.
Automatic memory capture retains existing new-project on/default notice and existing explicit opt-outs.

Earlier v1-v10 receipts retain their base edition and exact inventories.
Ordinary reruns do not acquire session maintenance or Curator or refresh adopted Curator edition.
For selected completed project, use `prepare-existing --adopt-module curator` with its exact existing identity and destination.
Existing receipt records original receipt hash/history, source manifest, complete package before/after inventories, charter/configuration preservation, role index and current checks.
No second adoption store or canonical Task writer is created.

Adoption may add missing Curator files or refresh complete unchanged receipt-owned owner packages.
Customized, unknown or incomplete packages require selected repair; existing charters/configuration/maps are preserved.
Legacy role layouts require existing explicit role transition before adopting active `Roles/` pairs.
Authored knowledge, Tasks, project identity, licensing, capture choice, unrelated roles and runtime state remain protected.
Interrupted operation resumes only with its original source bytes and exact recognized target pre/post bytes.
Later edits and changed sources hold recovery.
Completed reruns verify current installed state without refreshing new source editions implicitly.

Use `assess-curator --destination ABSOLUTE_PROJECT_PATH` for read-only Curator assessment.
Parse selected sources and configuration without executing unknown customized project Python.
Report installed, configured, authorized, compatible and runtime-observed separately.
Neutral capability may be statically available with authorization and runtime observation false.
Native, service and optional backend/model checks have separate selected gates.
Prefer `prepare-existing --adopt-module curator`; `project-curator` remains compatible alias for canonical module ID.

Affected-owner fixture tests use explicitly selected read-only depot sources and isolated, existing work directory.
They do not require private release snapshots or special source-directory name and never choose live source root implicitly.
Set `SYS4AI_CURATOR_TEST_SOURCE` to real absolute selected depot source root containing its packaged starter assets and registered Template.
Set `SYS4AI_CURATOR_TEST_WORK` to separate fixture directory (never that source root or its ancestor).
Only new temporary children of work directory are written.
Run selected interpreter with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH` pointing to this package's `tests` directory:

```sh
python -m unittest test_curator_setup test_curator_adoption test_curator_recovery -v
```

Source root is copied for testing; its registry, Template and reusable collections are read-only inputs.
Earlier editions are explicitly reconstructed from packaged baseline assets.
Historical role helpers execute only after their reconstructed bytes match existing approved pin.
These fixtures are not original historical binaries.
v1/v2 retain incompatible role layouts and require existing separately selected transition; tests never force migration or relabel completed receipts to make Curator adoption succeed.

Selected v11 installations enable bounded session maintenance (depot `SKILLS-depo/curate/references/session-maintenance.md`) immediately.
Template remains neutral; explicit opt-outs and earlier setup receipts retain their choices.
Unattended scheduler, services and runtime installation remain separate.

## Integrated Curator edition

New and first preparation select governance-starter-v12.
This edition specializes Curator process and all function semantics after identity, session choice, owner packages and Roles/INDEX.md settle.
Template retains empty active graphs, null project identity, unbound authority and disabled session policy.

For previously initialized project, select `prepare-existing --adopt-module curator`.
To refresh earlier Curator installation, explicitly add `--refresh-module curator`; `project-curator` is retained alias.
Ordinary rerun verifies its recorded edition.
Original setup receipts and v1-v11 meanings remain unchanged.
Unchanged completed selections verify without new operations.

Compatible authored ontology uses exact ontology-owner publication.
Missing grant leaves resumable `curator_integration.preview` in setup receipt.
Supply `--integration-grant-file` and optionally `--integration-proposal-file` on same request after exact review.
API callers may supply trusted current grant callback.
This route adds no installation, background AI, Git or unselected-project authority.
Static semantic success is separate from current runtime execution.

## Shared Project app edition

New and first-prepared projects use `governance-starter-v14`, carrying shared reader package plus `project-app.json`, `Launch Project.command` and `Project App Setup.html`.
Identity is specialized; explanatory starter sections remain labeled gaps until project owner supplies reviewed source-linked text.
New launcher is published with recorded mode 0755.
Existing launcher modes and user-authored content are preserved.

Use `prepare-existing --adopt-module project-app` with normal destination and identity arguments for one selected earlier completed setup.
Its base receipt edition is preserved.
Module reuses existing locks, immutable base receipt, frozen source/target manifests, idempotence and interrupted-operation recovery.
Complete unchanged receipt-owned ontology/Explorer package may be refreshed as one unit.
Unknown, incomplete or customized packages are held for separate reviewed adoption.
Completed rerun preserves later Home edits.

`assess-project-app --destination ABSOLUTE_PROJECT_PATH` reads static files and launcher mode; it starts no runtime.
App module does not widen existing child-project destination boundary or create knowledge, Tasks or services.
