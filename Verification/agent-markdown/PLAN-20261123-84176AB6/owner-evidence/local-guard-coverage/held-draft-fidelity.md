# Independent fidelity review

**Hold revision 4.** The contract-based inventory and the two eligible profile actor types are factually supported. The candidate preserves the document interfaces checked here. Its enablement evidence, exact grant and authority wording still permit readings that the released owners reject.

The baseline contains 80 numbered obligations. Its receipt at 17:30:42.200433 UTC on 2026-11-24 precedes both first reads at 17:30:45 UTC. The baseline SHA-256 is `23f82dad6b557951480db60958defdf3aea1a0465009a7decfe2d029245528bb`. Some original line locators in the sealed baseline were offset. The table below gives the checked line numbers while keeping the original obligation numbers and record.

| Released input | SHA-256 |
| --- | --- |
| `release.json` | `876110f0bc1557b2078c65212bd0ada44c47ca330effbcaca4b94687ecdf92de` |
| Original `reference-assets/ONTOLOGY-depo/actions/coverage.md` | `024b96be14ac791b355e280bf58071b5746438f3731b65a5aca8368f8444edf6` |
| `reviewed-candidate.md` | `b354372cafb95c17ce35b4baecc8235dd38e4bc60d7f1992133cf03d2517b122` |
| `prior-correction.md` | `ad8af60241edffede0b7819374d86a7bb7c4efd3d2558eab6fd78962dcd005fc` |

## Material findings

1. **Enablement evidence, lines 45–48.** “Exact current owner and guard code” requires the presence of code but drops the requirement that dispatch evidence match that code. Evidence from another revision would fail `_verify_evidence`, which compares the adapter digest and the positive receipts' engine and setup helper digests. The applicable evidence covers all eight families and the six cases `positive`, `invalid`, `unauthorized`, `stale`, `ambiguous` and `backend-failure`, with a reopened positive and no intended side effect on failures. Restore the evidence-to-code binding. Original lines 50–53. `ontology_guard_setup.py` lines 20–21 and 57–76.
2. **Enablement preview and apply, lines 61–66.** “Reads” and “Its manifest is read-only” lose the requirement that the operation itself be read-only, fully verify current inventory, bindings and dispatch evidence, and return a reviewed manifest only after those checks. The apply passage also drops its explicit recheck of the exact reviewed manifest. Restore the preview behavior and exact apply check. Name the separate current setup grant so a preview or other operation's receipt supplies no authority. Original lines 69–75. `ontology_guard_setup.py` lines 105–146 and 223–292.
3. **Profile owner authority, lines 78–81.** The Director and confirmed orchestration-v1 manager are the correct actor types. “Current native Director or confirmed ... manager” drops the exact, current native profile authority originally stated for the Director and carried forward for both actors by the prior correction. It also gives only the Director overlap case. The manager needs exact current Task and assignment binding, the companion write scope and absence of a different unreconciled manager with overlapping writes. Both need the exact profile-operation authority for the selected project, profile, Boolean and expected companion hash, with current native proof. The Director must match the destination binding and its governing hashes. Preserve these conditions or give a precise owner-contract pointer. The guard checks before authorization and under the publication lock, and the owner repeats authorization there. Original lines 87–91. Prior correction lines 87–93. `ontology_profiles.py` lines 171–183 and 196–231. `ontology_authority.py` lines 51–70 and 80–142. `commands.md` lines 184–197.
4. **Standards dependency, lines 74–76 and 84.** “While guards need it” leaves the standard for dependency rejection implicit. The installed owner rejects disabling standards whenever the guard profile is enabled. State that trigger. Preserve the separate, explicitly selected provisioning route for a missing standards environment and the prohibition on provisioning through guard repair. Original lines 84–85 and 91–94. `ontology_profiles.py` lines 131–150 and 196–198. `ontology_guard_setup.py` lines 79–96 and 200–220.
5. **Exact grant scope and native evidence, lines 86–93.** The field list is intact. “Scope follows payload order” leaves out every selected path, and “core ontology config” leaves out the current digest requirement. State both as grant checks, alongside the bound path and pre/post digests in `reviewed_records`. “Use an actual observation” and “cooperative local checks” preserve the instruction to obtain native proof, but drop the explicit limit that the validator cannot authenticate a fabricated receipt. An operator needs actual current `collaboration.list_agents` evidence showing the actor running within the five-minute window. Original lines 96–104. `ontology_guard_setup.authorize_setup` lines 223–258. `ontology_authority.validate_native_observation` lines 80–112.

## Inventory and exact owner routes

The numeric correction passes. Parsing the released `contracts-v1.json` produces **46 distinct entries in `actions`, plus one entry in `optional_actions`**. The regular counts are Ontology 6, Memory 7, Task 8, TRD 5, Plan 10, Role 5, Template 2 and Setup 3. The three integration entries, `integration_preview`, `integration_publish` and `integration_recover`, belong to `actions` at lines 1084–1157. The optional entry is the local `command_intake` at lines 1164–1192. Candidate lines 3–6 point to the two actual arrays, matching the prior correction at lines 5–7. The original's 43 is stale. `coverage_manifest` checks installed helper source, the present optional symbol and declarations, then records the adapter hashes by family. Neither the JSON count nor a read-only validator probe establishes installed dispatch or readiness to enable. `ontology_guard_setup.py` lines 32–76 and 105–132. `commands.md` lines 18–24.

The profile manager wording is a factual owner correction to original lines 87–88. The schema-1 profile operation admits the current Director or the exact active orchestration-v1 manager, with authority specific to that operation. Its guard preserves the optional-profile-only effect and the separate guard setup and standards provisioning boundaries. The candidate's actor types, timing and output are supported. The conditions in finding 3 are required to route the request correctly. `ontology_profiles.py` lines 154–249.

For guard repair, the released allowlist covers the exact `reference-assets/ONTOLOGY-depo/actions/coverage.md` path. It does not admit the separate `reference-assets/ONTOLOGY-depo/advanced-profile.md` path. The installed Python `preview_repair` binds the requested changes and validated retained shapes. The CLI `guard-preview` dispatches enablement. `guard-apply` selects the exact preview and grant, and `guard-recover` selects the recorded operation ID and a current grant. Recovery resumes the accepted intent. A target already at its accepted post-hash can be reopened without replacing it again. A third digest blocks the operation and preserves the file. Completion requires reopened selected post-hashes, successful enabled dependency context and the immutable `-receipt.json` in the guard-bootstrap control path. The released source establishes these paths and checks. `repair-v1.json` lines 8–26. `ontology_advanced_cli.py` lines 157–165. `ontology_guard_setup.py` lines 186–220 and 260–335.

## Original obligations in the candidate

Every row refers to the obligation numbers recorded in `O.md`. Line numbers refer to the exact released files.

| Obligations | Original lines | Candidate lines and clause finding |
| --- | --- | --- |
| 1 | 3 | 3 names the installed `contracts-v1.json`. |
| 2 | 3–4 | 4 says “action ID.” Restore the stable identity guarantee explicitly. |
| 3–5 | 4–5 | 4–5 retain typed input and target, capability, governing sources and exact helper/symbol. |
| 6–7 | 5–7 | 3–6 use both arrays and retain the singular project-local optional action and depot policy boundary. The verified correction is 46 regular plus one optional. |
| 8–9 | 11 | 10 retains the ontology symbols and the accepted continuation's lock and pre/post checks. |
| 10–11 | 12 | 11 retains both memory symbols, alias delegation and the four separate adapter groups. |
| 12–13 | 13 | 12 retains the Task list, exact lock repair and the declaration trigger for `command_intake`. |
| 14 | 14 | 13 retains all five TRD symbol literals. |
| 15 | 15 | 14 retains all plan operation groups, including the shared continuation and both rebuilds. |
| 16 | 16 | 15 retains role creation, transition, case rename, index rebuild and index publication. |
| 17 | 17 | 16 retains both template routes, recovery before fresh preflight and the read-only check. |
| 18–19 | 18 | 17 retains the three setup symbols, existing locks, exact configuration selection and current authority. |
| 20–21 | 20–21 | 19–20 introduce the binding ahead of file inspection. “Explicit path fields” should identify the exact designated fields. Keep the initial binding order explicit. |
| 22–23 | 21–23 | 20–21 keep inline text, byte/base64 envelopes and filename-keyed maps as data, and preserve bounded diagnostics with the input value omitted. “Inline content” more precisely covers nontext content too. |
| 24 | 24–26 | 22–23 retain available owner structural checks, exact normalization and the selected contract through the constrained SHACL worker. |
| 25–26 | 26–29 | 24–26 retain typed current facts and original owner checks. 42–43 preserve semantic result and actual authority as separate claims. State the lack of transition authority next to the lifecycle fact check. |
| 27–30 | 31–34 | 28–30 retain arguments/target bytes, ontology/extension inputs and rules, three root files, current Task/role content, authority/source files and adapter digests. |
| 31–32 | 34–35 | 31–32 retain immutable engine/setup bindings and the two stale-cache/code stops. |
| 33–35 | 35–38 | 32–35 retain the lock recheck, retained replacement inputs, accepted target pre/post hashes and cooperative atomicity limits. Keep target hash verification expressly on the owner. |
| 36–39 | 40–44 | 37–41 retain the standalone triggers and no ontology import, all enabled rejection cases and enabled failure behavior. |
| 40–42 | 44–48 | 41–43 retain the `ontology_guard` key, the separate immutable owner receipt and the four evidence claims. “Alongside the immutable owner receipt” preserves receipt immutability. |
| 43–45 | 50–52 | 45–46 retain installed declaration/hash inspection, an actual-backend matrix for all families and reopened positives. |
| 46–47 | 52–53 | 47–48 retain the insufficiency of registration. Evidence matching current owning/guard code is missing. See finding 1. |
| 48–51 | 53–58 | 48–52 retain installed fixture dispatch, actual selected standards, six family cases, governing context changed at original locks, both recoveries, and synthetic evidence limits. |
| 52–53 | 60–62 | 54–56 retain the excluded public and private paths. Keep the outside-public-transaction qualifier clear for both private routes. |
| 54–55 | 63–65 | 56–57 retain race conflict reporting, the owner platform checks and labels for unrun tests. 34–35 retain the OS limit. “Observable” keeps conflict reporting tied to evidence. |
| 56–57 | 69–71 | 61–63 downgrade verification to reading and describe the manifest as read-only. The operation's purity, full verified inventory and reviewed return are missing. See finding 2. |
| 58–59 | 71–75 | 63–66 retain actor/time checks, overlap hold, the lock and atomic writer and semantic scope. Preserve the separate current grant and apply's exact manifest check. See finding 2. |
| 60–61 | 77–79 | 68–70 retain companion-last ordering, immutable intent, both bindings, completion receipts and the exact control path. Name the owner as the actor responsible for those effects. |
| 62–65 | 79–84 | 70–74 retain exact pre/post contents and semantic rules, accepted intent and current authority, accepted hashes, validation/unknown-state hold and stale-upgrade hold. |
| 66 | 84–85 | 74–76 retain guard enablement and separate authorized backend restoration. State the ban on provisioning through repair explicitly. See finding 4. |
| 67 | 87–88 | 78–81 add the supported orchestration-v1 manager and Director overlap hold. Exact current grant conditions for both actors need repair. See finding 3. |
| 68–69 | 88–91 | 81–84 retain pre-authorization checking, the lock check, the single selected flag and original intent/receipt recovery. |
| 70–72 | 91–94 | 74–76 and 84 retain configuration preservation and backend restoration scope. The enabled-guard standards trigger is too vague. See finding 4. |
| 73–76 | 96–101 | 86–90 preserve the exact fields, operation names, path/hash review rows and payload order. Current core digest and exhaustive selected scope are missing. See finding 5. |
| 77–79 | 101–104 | 91–93 preserve the native format, time maximum, exact current Task scope and genuine observation instruction. The limitation of cooperative receipt checking is incomplete. See finding 5. |
| 80 | 1, 9–18, 67 | 1, 8–17 and 59 preserve the heading and table interfaces below. |

## Candidate directives and their authority

| Candidate lines | Released authority and disposition |
| --- | --- |
| 3–6 | Reading the exact `actions` and `optional_actions` members is supported by their JSON definitions and the declaration audit in `coverage_manifest`. Prior correction lines 5–7 use the same reader route. The literal “action ID” loses the stability qualifier from the original. |
| 10–17 | Each family row is bounded by the corresponding original row at lines 11–18. The “Retain” instruction at 17 describes original owner locks, exact configuration and current authority. |
| 19–26 | Signature/root binding, exact file-field limits, diagnostic bounds, structural checks, normalization, SHACL and current owner checks come from original lines 20–29. Keep the order, exact path-field qualification and lifecycle authority limit clear. |
| 28–35 | The protected bindings, stale guards, lock and replacement checks and atomicity limits come from original lines 31–38. The owner performs the target pre/post checks. |
| 37–43 | Original lines 40–48 supply the disabled and enabled branches, enabled-on-failure behavior, receipt placement and evidence distinctions. |
| 45–52 | Original lines 50–58 and `coverage_manifest` / `_verify_evidence` supply the audit, matrix, backend and fixture limits. Each accepted dispatch matrix must be bound to current code. |
| 54–57 | Original lines 60–65 supply exclusions, cooperative race handling and unrun filesystem-specific test labels. Restrict reporting to observed conflicts. |
| 61–66 | Original lines 69–75 and `preview_enablement` / `apply` supply these owner operations. The candidate phrase “Its manifest is read-only” lacks the covered operation-level read-only guarantee. `apply` validates exact review, target bytes and grant. |
| 68–76 | Original lines 77–85, 91–94, the repair contract and `preview_repair` / `apply` / `recover` supply the owner ordering, durable files, fail-closed recovery and separate provisioning. The imperatives describe owner behavior within the accepted transaction. |
| 78–84 | Original lines 87–94, prior correction lines 87–96, `configure_profile` and `validate_manager_binding` support the two actors and selected effect under current exact authority. Overlap and the standards dependency follow the actual checks described in findings 3 and 4. |
| 86–93 | Original lines 96–104 and `authorize_setup` / `validate_native_observation` supply the exact grant keys and conditional checks. Restore complete target scope, current configuration digest and the native-proof limit. |

## Document interfaces and evidence limits

A Python text check found the same H1 `Guarded action coverage` and H2 `Explicit bootstrap and repair` in order in all three versions. Their derived anchors are `#guarded-action-coverage` and `#explicit-bootstrap-and-repair`. The table has the exact headers `Family` and `Owning public boundaries`, with Ontology, Memory, Task, TRD, Plan, Role, Template and Setup in order. All 36 distinct original inline-code literals are present. The five added literals are `actions`, `optional_actions`, `configure_profile`, `enabled` and `ontology-advanced.yaml`. All three files have no frontmatter, explicit anchors, Markdown link targets or code fences. The concerns are with the surrounding operational language.

This is a detached source and structural review. The release reader verified input digests and recorded its reads. The initial `--help` probe was rejected as an undeclared source name. The required released inputs opened successfully. Live adapters, native actor evidence, actual backend dispatch, acceptance, recovery and consumer adoption require evidence from their respective owners. Hold this revision for correction and review of the affected clauses.
