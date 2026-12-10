# State before the first change

Baseline for PLAN-20261210-C7488AB0, TASK-001.
Later phases compare their results with this record.
The raw data is in [data/](data/).

## The version in force

| | |
| --- | --- |
| Commit of `main` | `a0661edf418d357d050714ba53a85ef93ceecf71` ("Record project knowledge for 9a5c9ac16193") |
| Remote branch `origin/main` | The same commit |
| Observed | 10 December 2026, 09:56 to 10:36 (UTC-7) |
| Python for scripts | `.venv/bin/python`, 3.12.13 |
| Python for token counts | `.venv-memory-pilot/bin/python`, 3.12.13, tokenizer `o200k_base` (tiktoken 0.14.0), as the lint report states |

## Sizes

Measured on 10 December 2026 at 09:56:05 (UTC-7) with `tools/agent_markdown.py lint`.
All 65 files with a recorded budget are within it, at 84,795 tokens together.
The lint lists 117 passages that occur in more than one of them.

| Root file | Tokens |
| --- | ---: |
| `CLAUDE.md` | 878 |
| `AGENTS.md` | 1,709 |
| `SOUL.md` | 4,729 |
| `ROLE.md` | 2,761 |
| `SPECS.md` | 3,364 |
| `GOAL.md` | 105 |
| `CURATOR.md` | 583 |
| Total | 14,129 |

| Policy | Tokens |
| --- | ---: |
| `Policies/agent-markdown.md` | 719 |
| `Policies/goal-pursuit.md` | 678 |
| `Policies/physics-publication.md` | 1,848 |
| `Policies/physics-research.md` | 2,153 |
| Total | 5,398 |

| Role | `AGENTS.md` | `ROLE.md` | Pair |
| --- | ---: | ---: | ---: |
| `documentation-curator` | 449 | 1,371 | 1,820 |
| `goal-manager` | 276 | 431 | 707 |
| `improvement-maintenance` | 410 | 1,111 | 1,521 |
| `knowledge-curator` | 506 | 1,306 | 1,812 |
| `physics-delivery-engineer` | 248 | 1,296 | 1,544 |
| `physics-mathematics-philosophy-researcher` | 248 | 1,103 | 1,351 |
| `physics-mathematics-researcher` | 248 | 1,093 | 1,341 |
| `physics-philosophy-researcher` | 248 | 1,089 | 1,337 |
| `physics-researcher` | 248 | 1,095 | 1,343 |
| `project-sub-agent` | 546 | 1,042 | 1,588 |
| `recommendations-formulator` | 222 | 444 | 666 |
| `task-manager` | 751 | 1,556 | 2,307 |
| Total | | | 17,337 |

| Skill entry file | Tokens |
| --- | ---: |
| `.agents/skills/agent-task/SKILL.md` | 1,491 |
| `.agents/skills/collaborate/SKILL.md` | 579 |
| `.agents/skills/communication-physics-writing/SKILL.md` | 5,328 |
| `.agents/skills/communication/SKILL.md` | 4,959 |
| `.agents/skills/curate/SKILL.md` | 1,065 |
| `.agents/skills/init-new-project/SKILL.md` | 5,108 |
| `.agents/skills/manage-subagent-roles/SKILL.md` | 2,065 |
| `.agents/skills/memory/SKILL.md` | 668 |
| `.agents/skills/ontology/SKILL.md` | 802 |
| `.agents/skills/project-commit-push/SKILL.md` | 401 |
| `.agents/skills/project-commit/SKILL.md` | 1,004 |
| `.agents/skills/pursue-goal/SKILL.md` | 496 |
| `.agents/skills/task/SKILL.md` | 2,983 |
| `.agents/skills/to-implementation-plan/SKILL.md` | 1,470 |
| `.agents/skills/to-trd/SKILL.md` | 2,976 |
| `.agents/skills/what-did-you-learn/SKILL.md` | 474 |
| Total | 31,869 |

| Other budgeted file | Tokens |
| --- | ---: |
| `.agents/skills/collaborate/README.md` | 260 |
| `.agents/skills/communication/README.md` | 95 |
| `.agents/skills/curate/ACTIONS.md` | 98 |
| `.agents/skills/curate/README.md` | 96 |
| `.agents/skills/init-new-project/README.md` | 3,017 |
| `.agents/skills/manage-subagent-roles/README.md` | 541 |
| `.agents/skills/memory/README.md` | 213 |
| `.agents/skills/ontology/README.md` | 666 |
| `.agents/skills/to-implementation-plan/ACTIONS.md` | 1,188 |
| `.agents/skills/to-implementation-plan/README.md` | 3,778 |
| `.agents/skills/to-trd/ACTIONS.md` | 804 |
| `.agents/skills/to-trd/AGENTS.md` | 914 |
| `.agents/skills/to-trd/README.md` | 4,179 |
| `.agents/skills/what-did-you-learn/README.md` | 213 |
| Total | 16,062 |

| File without a recorded budget | Tokens |
| --- | ---: |
| `.agents/skills/agent-task/references/task-system-contract.md` | 7,001 |
| `.agents/skills/agent-task/references/orchestration-contract.md` | 5,596 |
| `.agents/skills/task/references/goal-entry.md` | 401 |
| `.agents/skills/task/references/memory-context.md` | 179 |
| `.agents/skills/collaborate/references/task-integration.md` | 692 |
| `docs/physics-workflow.md` | 1,702 |
| `docs/sys4ai-runtime.md` | 3,724 |
| `docs/physics-builds-and-recovery.md` | 4,819 |
| `docs/initialization-history.md` | 429 |
| `.agents/skills/curate/references/commands.md` | 229 |
| `.agents/skills/communication-physics-writing/SKILL.md` | 5,328 |
| `.agents/skills/communication-physics-writing/references/human-readable-v2.md` | 2,216 |
| `.agents/skills/communication-physics-writing/references/human-readable-packets-v2.md` | 2,834 |
| `.agents/skills/communication-physics-writing/references/lean-typst-publication.md` | 1,683 |
| Total | 36,833 |

## What an agent must read before it starts

Counted from the rules in force today.

| Reader | Files | Tokens |
| --- | --- | ---: |
| Project Director | `CLAUDE.md` (878), `AGENTS.md` (1,709), `SOUL.md` (4,729), `ROLE.md` (2,761), `GOAL.md` (105) | 10,182 |
| Project Director, with the required `SPECS.md` (3,364) | the same and `SPECS.md` | 13,546 |
| Physics researcher, before an assignment | `SOUL.md` (4,729), `Roles/physics-researcher/AGENTS.md` (248), `Roles/physics-researcher/ROLE.md` (1,095), `SPECS.md` (3,364), `Policies/physics-research.md` (2,153), `Policies/physics-publication.md` (1,848), `.agents/skills/communication/SKILL.md` (4,959), `.agents/skills/collaborate/SKILL.md` (579) | 18,975 |

Before it writes a paper, the researcher also reads the physics-writing skill (5,328), the format adapter (1,683) and, where the human-readable workflow applies, its two references (2,216 and 2,834).
That reading is for writing only and is not counted above.

## Checksums of files that must stay unchanged

The 26 files of the collaboration owner profile `current-approved-research-pdf-v1`:

| File | SHA-256 |
| --- | --- |
| `.agents/skills/agent-task/scripts/task_state.py` | `40a5ad8bf2e8f77488efa04884105ff95a8a77ecb640fbd773d1e8da416c72fb` |
| `.agents/skills/agent-task/scripts/orchestration_state.py` | `55aebe2404eea2d7de89251c6ac25677addbd6d5d2c3675bb3b1af4d1c6f13bc` |
| `.agents/skills/agent-task/scripts/native_observations.py` | `cc3bf1eaad4ac248c44c84da356d35a9a8186a181d214ff3fb15ed0ca0436e31` |
| `.agents/skills/manage-subagent-roles/scripts/role_catalog.py` | `9151693c83e7a9de4b51054a9c34acd33d122f968df83fe40c5be082264ad4cf` |
| `.agents/skills/agent-task/assets/task-capacity-exceptions.json` | `a6257cbfe05fc80a53de2c05566e22c9b77c57b41c8051a0cfd3ba7296f3c967` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json` | `a70d387e2159c19a5bb076d0642089f3b1fed8a6edf78d4c6b40af48bf4d7251` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8.json` | `674793dc24c28f72502407d89dbda95b500bef207eef2f3042db75a90231f278` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json` | `389859a645da869d5808c148e8f3a6fe870db39bfff48c0653614f07155705a6` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-analytical.json` | `c5e339e1f2df0d2d7ee6d0d66e5be1eae12fbfb3179ade04e8f154ba8d07b50d` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family.json` | `82362bbd4904d1fc0c6e81092c01160d7171c267ff789639f978626c5745db5c` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-final.json` | `97b356367ebccb3be13cd569758de12d6a2eeaa675320d1bbc3fc982ee3fd075` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-closeout.json` | `c90a785d5dab8592971770f115fa6cc012c8b7c5cda274eaea8c72094c2dc6dc` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-settings-g3.json` | `191ef08b6148d8a8bf8a3220b9fadec12f701819d83fa37ffe19a742f44af5a5` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-delivery.json` | `565112d30f35da51f917e663a56285443812b79fcf8469397461437eba008440` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-correction-g3.json` | `7f7ac4993158b6a31703f8034f560d52d6f8a860f2d2fc13c152c19f50d13b0e` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-followup-g3.json` | `2b944ceb2404d2250e3321cbc831d22622ee3e6fb96efe817c2ac8996c895876` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-sequence-attribution-g3.json` | `42f0743b2635631b2c120eb0ac694928eef7c8deee2b7e64b8db976830f3c81d` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-r5-findings-g3.json` | `98eb3ebb6ee2365ed2680991687c3024735f706daaa4a2f8aae51a911ff15c93` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-page-break-g3.json` | `07dd6f140b98c757ee8ee834bf30ab4fd780dc7e4555ad1b86e97da2708e8bb8` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-six-science-g3.json` | `56d5ea81fef50f72457ff832566e67d975c29a26e3879ca638ed3200a7f38092` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-seven-science-g3.json` | `8ccb7e3db9eddf9ea419a1b0c10f69a0a85cf54fec830de91f42bc206547aa9b` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-eight-science-g3.json` | `c2fa990673d40b801d5c1211ec798c004d65c4d6a1189f7bed330045a36bb837` |
| `.agents/skills/agent-task/scripts/publication_evidence.py` | `45c025be60e44ca379983797c558cadcfdbfeb1dedb274f1d9fd8175f34d0999` |
| `.agents/skills/agent-task/scripts/goal_owner_bridge.py` | `10907902924d96a43173c8aaa85d7ec61457c6662dd45b8ec7cc1f437b874c23` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261127-D1F10068.json` | `25d5d9ebe70d425b164ed171644973c5da90faee39c974f72b3dd95de4bceebd` |
| `.agents/skills/agent-task/assets/task-capacity-TASK-20261201-17166D9E.json` | `5d7dcd03aa6637305b4fc857f6f9b0cb095667312fec2ec58f16fa6e60a16753` |

The other pinned and protected files:

| File | SHA-256 |
| --- | --- |
| `.agents/skills/manage-subagent-roles/assets/role-bundle/AGENTS.host.md.template` | `d184466c2ae39e4e95f904cdfd8dd455d532bbed506004574778dca718f53679` |
| `.agents/skills/manage-subagent-roles/assets/role-bundle/AGENTS.md.template` | `a193e2423bee274d3d2ce0a63e8e7f70ce539c7c3f1594b6006cfd76d725343b` |
| `.agents/skills/manage-subagent-roles/assets/role-bundle/ROLE.md.template` | `d9c9c2eb3d75df9ae75d8407415ab43572009d199a4a43508db07385c39e9182` |
| `control_records/project-setup.json` | `a7c3060a4fb4b4cb75ba37f6815324f30a42cb52a5221fcaa35e6b9cdbfb5a1d` |
| `.agents/skills/communication-physics-writing/SKILL.md` | `867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87` |
| `.agents/skills/communication-physics-writing/references/human-readable-v2.md` | `e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c` |
| `.agents/skills/communication-physics-writing/references/human-readable-packets-v2.md` | `4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c` |
| `.agents/skills/init-new-project/SKILL.md` | `c09cfdca4672c10b5ab4035aa84147b15cc1fc4cc4df580223d4cc8328130f87` |
| `README.md` | `ebc1214d0be8bc72abd0e79fb148e88201a353a03b908e8b549629219065fb0d` |
| `GOAL.md` | `1c596ece6e8b4049f2844b231eabc2cfcc422f2ac3b3fc12eb01ea6367e4ea0e` |
| `.agents/skills/ontology/assets/project-app/owner-compatibility.json` | `e7c8c3cabf885a212f232535d85c5fd6ea8408205a6595856d100b8781e255c2` |
| `TRDs/trd_lighter-governance-direction-for-agents_2026-12-10.md` | `ae7011d67979f24b7d4d354f4aa614e841f32cda27b754259a1835241ecf46b8` |
| `Verification/governance-lightening/recommendations-2026-12-10.md` | `3ab48a140c68264bb146f1f656c63726b28774f113a11daf615c44f2ccf1231a` |

Protected folders, by the Git tree or file they have at the commit above:

| Path | Git object |
| --- | --- |
| `aether-flow-ontology/` | `1f45ca34e03486ad2f25d9df8b86bcaf1c8ddd2a` |
| `Research/` | `3d389886ba330991edab1e10174b822210a2f609` |
| `GOALS/` | `4999bb5dd1cb5c432555db3f975a122498e25a94` (another session has already changed `GOALS/INDEX.md` in the working copy) |
| `reference-assets/` | `b093a25d75e530185ad463fd822feb4d5b57cb40` |

## Health checks

All were read-only and ran at 09:56 and 09:57 on the project itself.

| Check | Result |
| --- | --- |
| Task ledger, `task_state.py status` | passed: 30 Tasks, all completed, no projection drift |
| Task ledger, `task_state.py validate` | passed: valid, 30 Tasks |
| Memory, `memory.py health` | passed: ready |
| Ontology, `ontology.py health` | passed: ready, all cited sources current |
| Roles, `role_catalog.py validate` | passed: 12 valid roles |
| Task collaboration, `collaboration` health | passed: enabled and ready, profile `current-approved-research-pdf-v1` |
| HTML twins, `human_html.py status` | passed: all current, none orphaned |

## Tests

All suites ran on 10 December 2026 from 10:17:17 to 10:35:37 (UTC-7), with `.venv/bin/python -B -m unittest discover -s SUITE -p 'test_*.py'`, in a clone of the commit above.
A clone was used because some suites write into the folder they run in.
Later phases run the same suites in the same kind of clone and compare the names.

| Suite | Tests run | Class | Failing names |
| --- | ---: | --- | ---: |
| `tests` | 156 | passed, 1 skipped | 0 |
| `.agents/skills/agent-task/tests` | 135 | failed, 4 skipped | 2 |
| `.agents/skills/collaborate/tests` | 10 | failed | 10 |
| `.agents/skills/curate/tests` | 30 | failed | 10 |
| `.agents/skills/init-new-project/tests` | 29 | failed | 30 |
| `.agents/skills/manage-subagent-roles/tests` | 76 | failed, 1 skipped | 2 |
| `.agents/skills/memory/tests` | 104 | failed | 6 |
| `.agents/skills/ontology/tests` | 390 | failed, 11 skipped | 105 |
| `.agents/skills/pursue-goal/tests` | 86 | passed | 0 |
| `.agents/skills/task/tests` | 14 | failed | 1 |
| `.agents/skills/to-implementation-plan/tests` | 51 | passed | 0 |
| `.agents/skills/to-trd/tests` | 46 | passed | 0 |
| `.agents/skills/what-did-you-learn/tests` | 11 | passed | 0 |

Every failure below existed before any change of this plan.
The same list, for comparing by script, is in [data/tests.json](data/tests.json).

### `agent-task`

The capacity test needs the environment variable `AETHER_MIGRATION_CAPACITY_SNAPSHOT`. The other looks for a sentence about ordinary children that `ROLE.md` does not have.

- cannot be imported: `test_migration_task_capacity_exception`
- `test_task_state`: `test_t044_delegated_work_returns_evidence_and_only_director_records`

### `collaborate`

Eight stop at `COLLAB_OWNER_UNSUPPORTED` in their own fixtures, one looks for a file in a folder that does not exist (`.agents/.agents/`), and one compares an inventory that differs.

- `test_collaboration_acceptance`: `test_D1_publication_retry_crash`, `test_D2_scope_privacy_release_and_read_boundaries`, `test_D3_task_gates_snapshots_material_objections`, `test_D4_vocabulary_filters_corrections_bounds_handling`
- `test_gate_corrections`: `test_actual_provider_unknown_absent_and_cached_change_fail_before_execution`, `test_closed_native_delivery_including_manager`, `test_every_material_type_and_explicit_legacy_targetless_disposition`, `test_recipient_observed_receipt_v2_is_distinct_from_reading_and_empty_api_results`
- `test_installation`: `test_depot_v1_read_owner_and_scoped_exchange`, `test_known_profile_complete_review_inventory_and_preservation`

### `curate`

They look for files of the Template depot, such as `.agents/ROLES-depo/`, which this project does not carry.

- `test_foundation_policy`: `test_automatic_capture_and_explicit_corrections_are_separate`, `test_cli_is_read_only`, `test_deep_json_is_a_bounded_error`, `test_each_selected_permission_requires_its_own_prior_entitlement`, `test_neutral_and_specialization_do_not_authorize`, `test_permission_registry_is_independent`, `test_selected_malformed_stale_and_unsupported_values`, `test_strict_parser_and_counts`
- `test_foundation_roles`: `test_default_controller_and_inactive_charter`, `test_real_catalog_validates_exact_new_role_pairs`

### `init-new-project`

They need the Template depot: 17 stop at "the installed skill has no owning Sys4AI registry", the others ask for `SYS4AI_CURATOR_TEST_WORK`.

- `test_collaboration_setup`: `test_conflict_and_unsupported_owner_refuse_without_overwrite`, `test_create_first_prepare_and_current_rerun`, `test_earlier_completed_receipt_adopts_preserves_and_resumes_partial`
- `test_curator_adoption`: `test_customized_partial_and_unowned_packages_preserve_exact_bytes`, `test_selected_adoption_preserves_base_preferences_and_completed_rerun`, `test_v1_through_v9_preserve_original_receipts_and_role_prerequisites` (9 cases)
- `test_curator_recovery`: `test_partial_exact_retry_changed_sources_and_later_edits`
- `test_curator_session_setup`: `test_current_install_enables_session_and_preserves_opt_out`, `test_first_preparation_neutral_copy_is_enabled`, `test_v10_receipt_does_not_acquire_session_on_recovery_or_rerun`
- `test_curator_setup`: `test_first_preparation_specializes_manual_template_copy`, `test_two_domains_neutral_complete_and_isolated`
- `test_integrated_setup`: `IntegratedSetupTests`
- cannot be imported: `test_advanced_ontology_adoption`, `test_advanced_ontology_recovery`, `test_advanced_ontology_setup`, `test_automatic_capture`, `test_end_to_end`, `test_initializer`, `test_learning_adoption`, `test_learning_editions`, `test_licensing`, `test_memory_editions`, `test_ontology_adoption`, `test_ontology_recovery`, `test_ontology_setup`, `test_project_app_adoption`, `test_role_case_editions`, `test_setup_recovery`, `test_static_readiness`

### `manage-subagent-roles`

One looks for the words "one bounded objective" in `ROLE.md`, the other for `Roles/` in the README; neither is there today.

- `test_role_catalog`: `test_director_requires_fresh_roles_and_bounded_delegation`, `test_source_navigation_is_not_role_authority`

### `memory`

Four stop at "Required project file is absent"; two get a different refusal code than they expect.

- `test_learning_integration`: `test_actual_failure_receipt_retains_observation_and_limited_causal_claim`, `test_capture_off_keeps_explicit_authorized_save_and_no_index_maintenance`, `test_discussion_lesson_body_publication_exact_retrieval_and_operation_retry`, `test_interrupted_lesson_supersession_reports_commit_boundary_and_recovers_without_task_change`, `test_rejected_write_reports_no_commit_and_only_existing_lock_initialization`
- `test_publication`: `test_current_instructions_and_manager_overlap_prevent_host_write`

### `ontology`

Most stop at "The installed reader package is incomplete", at a retired workbench, or at depot fixtures that are absent here.

- `test_action_semantics`: `test_concrete_capability_is_observed_from_the_provider_for_every_family` (2 cases), `test_guarded_populated_v8_adoption_retains_its_receipt_and_authored_files`
- `test_curator_guard_integration`: `test_guarded_preview_publish_and_recovery`
- `test_curator_integration`: `test_complete_semantics_and_read_nonmutation`, `test_config_scope_and_unowned_collision`, `test_each_commit_boundary_recovery_and_idempotence`, `test_existing_config_binding_is_held_before_mutation`, `test_expired_grant_and_disabled_publication_are_rejected`, `test_narrow_director_scope_and_identity_role_conflicts`, `test_partial_or_malformed_setup_provenance_is_not_ownership`, `test_pre_intent_failure_and_hardlink_target_are_rejected`, `test_source_and_alias_changes_refuse_recovery`, `test_stale_grant_disabled_publication_third_state`, `test_current_manager_and_overlapping_director`, `test_stale_manager_generation`, `test_unsupported_native_protocol_cannot_use_legacy_grant`
- `test_explorer_health`: `test_static_and_endpoint_facts_preserve_files`, `test_installed_package_serves_and_cli_health_reads_real_root_contracts`, `test_missing_bundle_health_facts_and_legacy_help`, `test_wrong_selected_configuration_and_neutral`
- `test_explorer_processes`: `test_configured_identity_not_name_or_type_and_invalid_selector_rejected`, `test_invalid_source_owner_widening_and_overlapping_steps_rejected`, `test_ordered_unordered_partial_stale_states_and_exact_purpose`, `test_process_missing_source_retains_definition_and_no_order`, `test_process_support_and_text_fragments_page_losslessly`, `test_source_change_during_candidate_callback_never_accepts_mixed_order`
- `test_explorer_read`: `test_atomic_1024_refusal_and_all_fixed_error_envelopes`, `test_closed_request_rejects_unknown_boolean_and_bad_ids`, `test_context_is_compact_exact_and_no_whole_graph`, `test_deadline_and_lowered_canonical_limits_never_widen`, `test_exact_header_deprecated_details_history_and_status`, `test_exact_relations_loops_parallel_qualifiers_and_direction`, `test_lossless_unicode_text_and_optional_absence`, `test_neighborhood_node_limit_markers_and_scope`, `test_no_write_or_optional_imports_and_same_mtime_snapshot_change`, `test_tight_graph_final_coverage_fits_without_skipping_identities`, `test_unsafe_numeric_qualifiers_mark_edge_and_preserve_exact_detail`
- `test_explorer_search`: `test_cursor_expiry_and_graph_direction`, `test_deferred_fitting_items_never_become_markers`, `test_duplicates_aliases_preferred_identity_and_canonical_ranking`, `test_exact_query_case_interior_whitespace_and_outer_whitespace`, `test_filters_before_paging_and_oversized_label_consumes_once`, `test_oversized_summary_byte_marker_preserves_later_identities`, `test_scope_session_service_root_policy_and_tampering`
- `test_explorer_security`: `test_at24_every_old_write_family_is_closed`, `test_at25_host_origin_credentials_and_root_selection`, `test_at26_paths_and_registered_source_owner`, `test_at26_source_replacement_never_follows_or_repairs`, `test_at27_inert_wire_text_and_minimal_csp`
- `test_explorer_service`: `test_optional_config_defaults_and_explicit_private_path_confinement`, `test_schema_or_asset_or_helper_addition_is_sticky`, `test_nested_manifest_entry_redirect`, `test_1025_scalar_qualifiers_survive_reader_ipc_http`, `test_actual_worker_rss_overshoot_killed_and_reaped`, `test_header_body_absolute_timeout_and_eight_socket_cap`, `test_actual_parent_rss_refuses_new_work`, `test_closed_transport_and_error_bounds`, `test_nonmutation_private_modes_and_cleanup`, `test_raw_header_limits_duplicates_and_paths`, `test_sticky_helper_schema_asset_drift`, `test_success_all_operations_and_safe_assets`, `test_worker_timeout_discards_preexisting_queue`, `test_mutated_snapshot_never_executes_before_child_admission`
- `test_explorer_sessions`: `test_cancel_or_close_a_preserves_healthy_worker_for_b`, `test_capacity_does_not_evict_and_close_is_isolated`, `test_replay_replacement_and_resume_without_expiry`, `test_two_root_cookie_csrf_bootstrap_cursor_isolation`, `test_worker_drift_survives_discarded_client`
- `test_explorer_snapshot`: `test_integration_partial_multifile_and_recovery_receipt_shapes`
- `test_explorer_sources`: `test_ambiguous_nonheading_and_markdown_structural_boundaries`, `test_canonical_json_legacy_pointer_semantics_and_resolved_containment`, `test_full_tuple_identity_direct_binding_and_owner_projection`, `test_many_refs_paged_and_source_body_not_retained`, `test_missing_binary_symlink_and_canonical_drift_fail_safely`, `test_source_exact_json_lines_sections_and_inert_text`, `test_source_only_change_keeps_reference_snapshot_and_continuation_hash`, `test_source_page_aggregate_bytes_and_exact_continuation`
- `test_guard_engine`: `test_loaded_engine_and_manager_generation_cannot_change_after_check` (5 cases)
- `test_guard_recovery`: `test_template_and_setup_resume_their_actual_pending_operations` (2 cases)
- `test_guarded_dispatch`: `test_actual_family_matrix` (2 cases), `test_actual_under_lock_context_changes_block_each_family` (2 cases)
- `test_project_app_service`: `test_authenticated_reopen_rejects_wrong_identity_and_stops_changed_package`, `test_independent_home_and_new_routes_retain_controls`, `test_new_package_retains_standalone_and_cli_owned_launch_stop`
- `test_workbench_security`: `test_browser_cookie_jar_isolates_ports_and_preserves_existing_tabs`, `test_composite_relation_draft_invalid_endpoint_and_deprecation_history`, `test_core_protection_unsafe_text_and_browsing_only_session`, `test_cross_site_entry_does_not_relax_session_or_authenticated_api`, `test_cross_site_exception_excludes_queries_other_paths_and_subresources`, `test_origin_host_csrf_forged_authority_and_source_escape_are_rejected`, `test_public_document_entry_and_reload_do_not_require_activation`, `test_public_entry_still_requires_exact_host_and_supplied_origin`, `test_real_service_search_draft_invalid_validate_revise_review_publish_reopen`, `test_two_clients_stale_save_reject_and_reload_preserve_work`
- `test_authority`: `test_stale_manager_task_digest_is_rejected`
- `test_fixture_discovery`: `test_deep_initialized_project_layout`, `test_installed_root_layout`, `test_source_layout`, `test_template_layout`
- `test_health_contract`: `test_probe_rejects_external_credentials_and_redirect_surfaces` (6 cases), `test_workbench_is_on_demand_and_probe_matches_exact_project`
- `test_health_review_regressions`: `test_malformed_endpoint_has_structured_invalid_request`, `test_service_deadline_covers_trickled_headers_and_body` (2 cases)
- `test_project_app_readers`: `test_isolated_pdf_requires_current_completed_producer_receipt`, `test_real_memory_owner_exact_read_and_corpus_revocation`

### `task`

It looks for the words "one bounded objective", which `ROLE.md` does not have today.

- `test_task_project_director_orchestration`: `test_manager_director_contract_covers_all_three_paths_and_completion`

## Work in progress by others

No Task and no goal is running: the ledger holds no open Task, and both goals are completed.

46 tracked files carry uncommitted changes that this work did not make, and about 41,000 files are untracked.
One of the 46 is in scope:

| File | Change | What this work does with it |
| --- | --- | --- |
| `.agents/skills/agent-task/references/task-system-contract.md` | 16 added lines, the section "Selected autonomous goal pursuit Task capacity" | The user released it on 10 December 2026: Phase 6 moves the lines unchanged into the new reference and commits them. |

The others are outside this work and stay as they are: three files of the `project-commit` skill (`references/coordinator.md`, `scripts/project_commit_flow.py`, `scripts/project_commit_owners.py`), `tests/test_project_commit.py`, two deleted Explorer files, the indexes `GOALS/INDEX.md`, `Implementation_Plans/INDEX.md`, `RECOMMENDATIONS/INDEX.md`, `TRDs/INDEX.md` and `Tasks/INDEX.md`, and the generated memory and ontology files under `.sys4ai/`.
The plan's own helper also writes `Implementation_Plans/INDEX.md`.

## The fixed questions, answers and prompts

These were written before the first rewritten file, whose first draft dates from 10:20 or later.
Agents that answer the questions never see the key.

| File | Written (UTC-7) | SHA-256 |
| --- | --- | --- |
| `checks/QUESTIONS.md` | 10:09:45 | `6fb1c4b6742683daddb37b477dd326e626d37d58303994f25c8452c77672e303` |
| `checks/ANSWER-KEY.md` | 10:10:41 | `327984924ad11d89803a454c8a86d57d1be7d8ab4c9f7ef7ce010efbe423f459` |
| `checks/PROMPTS.md` | 10:14:18 | `7f16f98618deb8e0ba58a8162c09dfb9a6bbc57792681cf1414abdace51553e9` |

The three replies under today's files, in `checks/replies-old/`, were written at commit `a0661edf418d357d050714ba53a85ef93ceecf71` by fresh Claude Code sessions (version 2.1.341, model `claude-opus-5-5`).
Each of those sessions read `SOUL.md`, `ROLE.md`, `SPECS.md`, `GOAL.md` and the entry files of the communication and Agent Task skills; `CLAUDE.md` and `AGENTS.md` load by themselves.
