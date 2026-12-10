# Records tied to the files that will change

Inventory for PLAN-20261210-C7488AB0, TASK-002, made on 10 December 2026 at commit `a0661edf418d357d050714ba53a85ef93ceecf71`.

It lists every record that holds the checksum of a file this work changes, cites that file as a source, or is built from it.
A record is **live** when a program compares it with the file today, and **historical** when it documents a past operation and must stay as it is.

How it was made: every in-scope file's SHA-256, in the working copy and in the commit, was searched for in all 131,858 tracked files. The configuration files, the ontology's records and the twin scope were then read by a script for each file ([data/bindings.json](data/bindings.json)).

## Live records, by kind

| Code | Record | Which check reads it | How it is changed | Codex receipt needed? |
| --- | --- | --- | --- | --- |
| A | SHA-256 of `SOUL.md`, `AGENTS.md` and `ROLE.md` in `memory.yaml` (`publication.director.authority`), `ontology.yaml` (`publication.binding.authority`) and `ontology-advanced.yaml` (`publication.binding.authority`) | Every Director grant of the memory and ontology helpers (`memory_core.py`, `ontology_core.py`, `ontology_guards.py`). With an old checksum no memory note or ontology record can be published. | No helper command exists. The three values are edited in the same commit as the file. After `memory.yaml` changes, the memory index is rebuilt with the memory helper's `reindex`. | No |
| O | Ontology records in `ONTOLOGY/modules/project/` and `ONTOLOGY/bindings/` that cite the file with its SHA-256 and its lines | Ontology `health` and `validate`: each cited source must be current. | Ontology helper: `preview`, then `publish` under a Director grant. The Curator records (`curator.jsonld`) are rebuilt with `integration-preview` and `integration-publish`. The wiki pages and compiled files follow with `build-wiki`, `compile` and `link-memory`. | No. The Director's grant accepts one Claude Code `ListAgents` observation. |
| L | `source_allowlist` in `ontology.yaml` (194 paths) | Ontology loader: only listed paths may be cited. | Edited only when a file is added, renamed or removed. Content changes need nothing here. | No |
| B | `agent-markdown-budgets.json`: the accepted size and checksum of 65 files | `tools/agent_markdown.py lint`, in the documentation stage of each commit. It compares the size only. | `tools/agent_markdown.py budget --basis accepted` | No |
| W | `document-ownership.json`: SHA-256 of seven governance files | `tools/agent_markdown.py review`, which refuses a file whose recorded checksum differs (`source_changed`). | Edited in the same commit as the file. | No |
| P | `project-app.json`: checksums of two policies as sources of the Project app's home page | The Project app (`project_app_core.py`) marks a section as out of date. It blocks nothing. | Reread the section's text against the new policy, then record the new checksum. | No |
| R | `Roles/INDEX.md`: checksums of all 24 role files | `role_catalog.py`, which reports the index as stale. | `role_catalog.py reindex` | No |
| C | `package_inventory` in `control_records/collaboration-installation.json`: checksums of the 21 files of the `collaborate` skill | Collaboration `health` and every Task that uses collaboration. With an old checksum Task collaboration is off. | `collaboration_install.renew_installation` | No |
| T | The HTML twin in `HUMAN/` | `tools/human_html.py status` | The documentation stage of the commit workflow. Never by hand. | No. The stage accepts Claude Code receipts. |
| M | Memory note `MEM-20261209-C3FD4013`, which cites lines 227 to 230 of `docs/sys4ai-runtime.md` | Memory `health`: a cited source must be current. | Memory helper: the note is superseded by one that cites the new version. | No. Same observation as for O. |

## Files and their records

The codes are those of the table above. The number in brackets is the number of records.

| File | Changes in phase | Bound or derived records |
| --- | --- | --- |
| `SOUL.md` | 2 | A, L, B, T |
| `AGENTS.md` | 2 | A, O (5), L, B, T |
| `ROLE.md` | 3 | A, L, B, T |
| `SPECS.md` | 3 | L, B, T |
| `CLAUDE.md` | only if a link target moves | B, T |
| `CURATOR.md` | only if a link target moves | O (3), L, B, T |
| `Policies/agent-markdown.md` | 2 | B, W, T |
| `Policies/goal-pursuit.md` | 4 | B, W (already stale), T |
| `Policies/physics-publication.md` | 4 | O (7), L, B, P (2), T |
| `Policies/physics-research.md` | 4 | O (53), L, B, P (3), T |
| `Roles/documentation-curator/AGENTS.md` | 5 | B, R, T |
| `Roles/documentation-curator/ROLE.md` | 5 | B, R, T |
| `Roles/goal-manager/AGENTS.md` | 5 | B, W, R, T |
| `Roles/goal-manager/ROLE.md` | 5 | B, W, R, T |
| `Roles/improvement-maintenance/AGENTS.md` | 5 | O (4), L, B, R, T |
| `Roles/improvement-maintenance/ROLE.md` | 5 | O (4), L, B, R, T |
| `Roles/knowledge-curator/AGENTS.md` | 5 | L, B, R, T |
| `Roles/knowledge-curator/ROLE.md` | 5 | L, B, R, T |
| `Roles/physics-delivery-engineer/AGENTS.md` | 5 | B, R, T |
| `Roles/physics-delivery-engineer/ROLE.md` | 5 | B, R, T |
| `Roles/physics-mathematics-philosophy-researcher/AGENTS.md` | 5 | B, R, T |
| `Roles/physics-mathematics-philosophy-researcher/ROLE.md` | 5 | B, R, T |
| `Roles/physics-mathematics-researcher/AGENTS.md` | 5 | B, R, T |
| `Roles/physics-mathematics-researcher/ROLE.md` | 5 | B, R, T |
| `Roles/physics-philosophy-researcher/AGENTS.md` | 5 | B, R, T |
| `Roles/physics-philosophy-researcher/ROLE.md` | 5 | B, R, T |
| `Roles/physics-researcher/AGENTS.md` | 5 | B, R, T |
| `Roles/physics-researcher/ROLE.md` | 5 | B, R, T |
| `Roles/project-sub-agent/AGENTS.md` | 5 | B, R, T |
| `Roles/project-sub-agent/ROLE.md` | 5 | B, R, T |
| `Roles/recommendations-formulator/AGENTS.md` | 5 | B, W, R, T |
| `Roles/recommendations-formulator/ROLE.md` | 5 | B, W, R, T |
| `Roles/task-manager/AGENTS.md` | 6 | L, B, R, T |
| `Roles/task-manager/ROLE.md` | 6 | L, B, R, T |
| `.agents/skills/agent-task/SKILL.md` | 6 | L, B, T |
| `.agents/skills/collaborate/SKILL.md` | 6 | B, C, T |
| `.agents/skills/communication/SKILL.md` | 4 | B, T |
| `.agents/skills/curate/SKILL.md` | 6 | O (6), L, B, T |
| `.agents/skills/manage-subagent-roles/SKILL.md` | 6 | B, T |
| `.agents/skills/memory/SKILL.md` | 6 | O (9), L, B, T |
| `.agents/skills/ontology/SKILL.md` | 6 | O (9), L, B, T |
| `.agents/skills/project-commit/SKILL.md` | 6 | B, T |
| `.agents/skills/project-commit-push/SKILL.md` | 6 | B, T |
| `.agents/skills/pursue-goal/SKILL.md` | 6 | B, W, T |
| `.agents/skills/task/SKILL.md` | 6 | B, T |
| `.agents/skills/to-implementation-plan/SKILL.md` | 6 | B, T |
| `.agents/skills/to-trd/SKILL.md` | 6 | B, T |
| `.agents/skills/what-did-you-learn/SKILL.md` | 6 | L, B, T |
| `.agents/skills/agent-task/references/task-system-contract.md` | 6 | none |
| `.agents/skills/agent-task/references/orchestration-contract.md` | 6 | none |
| `.agents/skills/task/references/goal-entry.md` | 6 | none |
| `.agents/skills/task/references/memory-context.md` | 6 | none |
| `.agents/skills/collaborate/references/task-integration.md` | 6 | C |
| `.agents/skills/curate/references/commands.md` | 6 | L |
| `docs/physics-workflow.md` | 4 | O (13), L |
| `docs/sys4ai-runtime.md` | 3 | O (2), L, M |
| `docs/physics-builds-and-recovery.md` | 3 | O (1), L |

The five sub-agent files `Roles/physics-*/AGENTS.md` are byte-identical today, so a search for one checksum finds all five.

## Ontology records that cite a file

| Source file | Ontology file | Cited lines | Records | Record names |
| --- | --- | --- | ---: | --- |
| `AGENTS.md` | `ONTOLOGY/bindings/bindings.jsonld` | `line:92` | 2 | binding-session-maintenance-source, binding-session-maintenance |
| `AGENTS.md` | `ONTOLOGY/modules/project/project.jsonld` | `line:92` | 3 | session-maintenance-source, session-maintenance, session-maintenance-defined-by |
| `CURATOR.md` | `ONTOLOGY/modules/project/curator.jsonld` | `line:1` | 3 | curator-process, curator-edge-process, curator-edge-project-identity |
| `Policies/physics-publication.md` | `ONTOLOGY/bindings/bindings.jsonld` | `lines:1-137` | 2 | binding-physics-publication-policy-source, binding-manuscript-delivery |
| `Policies/physics-publication.md` | `ONTOLOGY/modules/project/project.jsonld` | `lines:1-137` | 5 | scientific-status-separation, physics-publication-policy-source, manuscript-delivery, manuscript-delivery-defined-by, research-review-delivery |
| `Policies/physics-research.md` | `ONTOLOGY/bindings/bindings.jsonld` | `lines:1-163` | 10 | binding-verified-derivation, binding-counterexample-to-entailment, binding-scoped-obstruction, binding-unresolved-search, binding-scientific-status-separation, binding-physics-research-policy-source, binding-research-workflow, binding-research-review, binding-memory-knowledge, binding-ontology-knowledge |
| `Policies/physics-research.md` | `ONTOLOGY/modules/project/project.jsonld` | `lines:1-163` | 43 | causal-reconstruction-target, full-gr-recovery-target, fixed-assumption-audit, open-construction, verified-derivation, counterexample-to-entailment, scoped-obstruction, unresolved-search, source-nonvacuity, scientific-status-separation, research-system-case-study, causal-reconstruction-target-reconstruction, causal-reconstruction-target-benchmark, metric-reconstruction-target-reconstruction, metric-reconstruction-target-benchmark, clock-reconstruction-target-reconstruction, clock-reconstruction-target-benchmark, dynamics-reconstruction-target-reconstruction, dynamics-reconstruction-target-benchmark, matter-coupling-target-reconstruction, matter-coupling-target-benchmark, full-gr-recovery-target-reconstruction, full-gr-recovery-target-benchmark, verified-derivation-category, counterexample-to-entailment-category, scoped-obstruction-category, unresolved-search-category, research-mode-comparison, reconstruction-nonvacuity, physics-research-policy-source, research-workflow, research-workflow-defined-by, research-workflow-governance, research-review, research-review-defined-by, research-review-governance, manuscript-delivery-governance, memory-knowledge, memory-knowledge-defined-by, memory-knowledge-uses-owner, ontology-knowledge, ontology-knowledge-defined-by, ontology-knowledge-uses-owner |
| `Roles/improvement-maintenance/AGENTS.md` | `ONTOLOGY/bindings/curator.jsonld` | `line:1` | 2 | curator-binding-owner-curate, curator-binding-owner-logs |
| `Roles/improvement-maintenance/AGENTS.md` | `ONTOLOGY/modules/project/curator.jsonld` | `line:1` | 2 | curator-owner-curate, curator-owner-logs |
| `Roles/improvement-maintenance/ROLE.md` | `ONTOLOGY/bindings/curator.jsonld` | `line:1` | 2 | curator-binding-owner-curate, curator-binding-owner-logs |
| `Roles/improvement-maintenance/ROLE.md` | `ONTOLOGY/modules/project/curator.jsonld` | `line:1` | 2 | curator-owner-curate, curator-owner-logs |
| `.agents/skills/curate/SKILL.md` | `ONTOLOGY/bindings/curator.jsonld` | `line:1` | 3 | curator-binding-skill, curator-binding-owner-skill-curate, curator-binding-owner-skill-logs |
| `.agents/skills/curate/SKILL.md` | `ONTOLOGY/modules/project/curator.jsonld` | `line:1` | 3 | curator-skill, curator-owner-skill-curate, curator-owner-skill-logs |
| `.agents/skills/memory/SKILL.md` | `ONTOLOGY/bindings/bindings.jsonld` | `lines:1-59` | 3 | binding-memory-owner-source, binding-memory-owner-skill, binding-memory-knowledge |
| `.agents/skills/memory/SKILL.md` | `ONTOLOGY/modules/project/project.jsonld` | `lines:1-59` | 6 | memory-owner-source, memory-owner-skill, memory-knowledge, memory-knowledge-defined-by, memory-knowledge-uses-owner, session-memory-owner |
| `.agents/skills/ontology/SKILL.md` | `ONTOLOGY/bindings/bindings.jsonld` | `lines:1-61` | 3 | binding-ontology-owner-source, binding-ontology-owner-skill, binding-ontology-knowledge |
| `.agents/skills/ontology/SKILL.md` | `ONTOLOGY/modules/project/project.jsonld` | `lines:1-61` | 6 | ontology-owner-source, ontology-owner-skill, ontology-knowledge, ontology-knowledge-defined-by, ontology-knowledge-uses-owner, session-ontology-owner |
| `docs/physics-workflow.md` | `ONTOLOGY/bindings/bindings.jsonld` | `lines:1-86` | 4 | binding-physics-workflow-source, binding-research-workflow, binding-research-review, binding-manuscript-delivery |
| `docs/physics-workflow.md` | `ONTOLOGY/modules/project/project.jsonld` | `lines:1-86` | 9 | scientific-status-separation, physics-workflow-source, research-workflow, research-workflow-defined-by, research-review, research-review-defined-by, manuscript-delivery, manuscript-delivery-defined-by, research-review-delivery |
| `docs/sys4ai-runtime.md` | `ONTOLOGY/bindings/bindings.jsonld` | `lines:1-256` | 2 | binding-memory-knowledge, binding-ontology-knowledge |
| `docs/physics-builds-and-recovery.md` | `ONTOLOGY/bindings/bindings.jsonld` | `lines:1-377` | 1 | binding-manuscript-delivery |

Two limits to remember:

- The five records that cite `AGENTS.md` point at line 92, "Commit workflow is Curator's only entry; nothing else starts Curator work." The new file needs a line that says this, and the records must point at it. They describe the retired session-start review and are marked deprecated.
- `project.jsonld` holds 249,801 of the 250,000 bytes a module may have, so refreshed records must not grow.

## Text that a tool reads

A rewrite must keep these, whatever else it removes.

| File | Text | Read by |
| --- | --- | --- |
| `SOUL.md`, `AGENTS.md` or `ROLE.md` | The path `.agents/skills/memory/references/automatic-capture.md`, in at least one of them | Learning contract check of `what-did-you-learn` |
| `SOUL.md`, `AGENTS.md`, `ROLE.md` | The files exist at the project root | `task_state.py`, `role_catalog.py` |
| `.agents/skills/task/SKILL.md` | Heading "Task collaboration ownership" and marker `<!-- sys4ai:collaboration-default-v1 -->` | `collaboration_install.py` |
| `.agents/skills/agent-task/SKILL.md` | Heading "Collaboration message and owner gates" and marker `<!-- sys4ai:collaboration-owner-gates-v1 -->` | `collaboration_install.py` |
| Every `Roles/*/ROLE.md` | Frontmatter with `name`, one title, and twelve non-empty sections: Purpose; Suitable tasks; Capabilities; Tasks outside the role; Required Codex skills; Expected inputs; Expected outputs; Working method; Validation responsibilities; Authority limits; Escalation and stopping conditions; Result-reporting contract | `role_catalog.py` |
| Every ordinary `Roles/*/AGENTS.md` | Headings `# Sub-Agent Instructions`, `## Required first reads`, `## Delegated-work rules`; the phrases "delegation contract", "stopping condition", "evidence", "authority", "exact model and reasoning effort inherited", "do not create nested sub-agents", "project director"; links to `../../SOUL.md` and `./ROLE.md` | `role_catalog.py` |
| `Roles/goal-manager/AGENTS.md` | Headings `# Project Director Host Instructions`, `## Required first reads`, `## Host-mode rules`; the phrases "project director", "explicit", "$pursue-goal", "current mandate", "native task manager", "model and reasoning effort", "evidence", "stopping condition"; the same two links and `../../Policies/goal-pursuit.md` | `role_catalog.py` |
| `Roles/improvement-maintenance/ROLE.md` | Text "## Purpose", "## Authority", "## Expected" | `ontology_integration.py` |
| Every skill entry file | Frontmatter `name` and `description` | Claude Code, Codex, tests |

Existing tests also look for exact phrases in `ROLE.md`, the task-manager and project-sub-agent roles and several skill entry files. They are found by running the tests before and after each phase.

## Links into sections that will change

| Target | Section | Linked from |
| --- | --- | --- |
| `AGENTS.md` | `#project-director-workflow` (4), `#project-memory` (3), `#task-system-workflow` (6), `#task-collaboration-ownership` (3), `#writing-and-review` (2) | `ROLE.md` (11 of the 18), `CURATOR.md`, `SPECS.md`, `Policies/physics-research.md`, `Policies/agent-markdown.md`, `Policies/goal-pursuit.md` |
| `ROLE.md` | `#delegation-contract-and-settings`, `#mandatory-role-management-skill-workflow`, `#supervision-stopping-and-recovery` | itself |
| `ROLE.md` | `#goal-manager-host-mode`, `#task-activation-and-ownership`, `#task-decomposition-and-categories` | `AGENTS.md` |
| `SOUL.md` | `#delegation-and-sub-agent-discipline` | `ROLE.md` |
| `SPECS.md` | `#default-task-collaboration`, `#required-project-duties` (3) | `AGENTS.md`, `Policies/goal-pursuit.md`, `Policies/physics-research.md` |
| `.agents/skills/manage-subagent-roles/SKILL.md` | `#select-the-goal-host`, `#spawn-through-native-codex-orchestration` | `.agents/skills/pursue-goal/references/cycle-contract.md` |

## Already out of date before this work

None of these comes from this work, so a later check that finds them has not found a regression.

| Record | What is out of date | Effect today |
| --- | --- | --- |
| `document-ownership.json` | The checksum of `Policies/goal-pursuit.md` (`a8cd2b405c5e…` recorded, `c3e5ceb0a2ec…` actual) | `tools/agent_markdown.py review` refuses that file. Phase 4 records the new checksum. |
| `agent-markdown-budgets.json` | The checksums of `SPECS.md` and `.agents/skills/ontology/SKILL.md` | None: the lint compares sizes. |
| `control_records/project-commit/article-publication-adoption.json` | It repeats the Director binding of `ontology.yaml` as it was on 5 December, with the checksums of `SOUL.md`, `AGENTS.md` and `ROLE.md` from before the rewrites of 8 and 9 December | The commit workflow refuses to publish an accepted research article (`article_policy_unadopted`). Its own route renews it, with an approval record by the Director; it was last used on 5 December. Until then no paper can be published through the commit workflow. This work changes the three files again, so the renewal belongs after Phase 3. |
| `owner-compatibility.json` (Project app) | It names `curate` scripts that no longer exist | None found. The file is pinned and out of scope. |

## Historical records that stay unchanged

| Record | Why it is historical |
| --- | --- |
| `preserved_inventory` in `control_records/collaboration-installation.json` (it also holds the checksums of `SOUL.md`, `AGENTS.md` and `ROLE.md`) | Written at each renewal and compared only during the next one, with values taken then. |
| `control_records/collaboration-installation-history/` | Earlier installation records. |
| `control_records/ontology/` intents and receipts | Receipts of past publications. |
| `control_records/project-commit/followups/` | Receipts of past documentation stages. The newest holds the checksum of every twin source. |
| `control_records/project-setup.json` and its history | The record of the first installation (T7 D10: it stays unchanged). |
| `.agents/skills/agent-task/scripts/publication_evidence.py`, lines 24 to 47 | Pinned script. It names the archived versions that one completed Task read. |
| `.sys4ai/` memory and ontology files | Built by the helpers from the live records. |
| `Tasks/`, `Evidence/`, `Research/`, `TRDs/`, `Implementation_Plans/`, `Verification/` | Evidence of finished work. |
