# Rule account: `.agents/skills/manage-subagent-roles/SKILL.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
118 rules: 62 kept, 43 moved, 7 enforced by a check, 6 retired.


## (frontmatter)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | name: manage-subagent-roles | kept | (opening): "name: manage-subagent-roles" |
| 2 | description: Discover and return project sub-agent roles with their AGENTS.md and ROLE.md paths; use when the Project Director needs to list, select, create, validate, spawn, supervise, or collect results from role-based Codex sub-agents. Do not use this skill to install missing skills or to create separate user-visible tasks. | kept | (opening): "description: Discover and return project sub-agent roles with their AGENTS.md and ROLE.md paths; use when the Project Director needs to list, select, create, validate, spawn, supervise, or collect results from role-based Codex sub-agents. Do not use this skill to install missing skills or to create separate user-visible tasks." |

## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 3 | Use owning project's live pairs at exact `Roles/`. | kept | Manage Sub-Agent Roles: "Role is valid pair in exact `Roles/`" |
| 4 | Reject case aliases and duplicate trees. | enforced | .agents/skills/manage-subagent-roles/scripts/role_catalog.py, `exact_directory_entry`: "role directory must have exact spelling Roles; found ..." |
| 5 | `Roles/INDEX.md` is navigation, never independent role authority. | kept | Manage Sub-Agent Roles: "`Roles/INDEX.md` is navigation, never independent role authority." |
| 6 | Only Director or exact confirmed Task manager selects and assigns roles. | kept | Manage Sub-Agent Roles: "Director or exact confirmed Task manager selects and assigns roles." |
| 7 | Ordinary children cannot select their own project-level role or write index. | kept | Manage Sub-Agent Roles: "Ordinary children select no project role and write no index." |

## Establish the project root and mode

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 8 | Locate `SOUL.md`, `ROLE.md`, `AGENTS.md` and `Roles/`. | moved | `AGENTS.md#start`: "Before work read `SOUL.md`, `GOAL.md` and own role." |
| 9 | Read applicable guidance. | moved | `AGENTS.md#start`: "Before work read `SOUL.md`, `GOAL.md` and own role." |
| 10 | Use installed helper and project Python. | kept | Command: ".venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . list --format json" |
| 11 | `.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . list --format json` | kept | Command: ".venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . list --format json" |
| 12 | Inventory and validation are read-only. | kept | Command: "`show ROLE_NAME` and `validate` are read-only too." |
| 13 | Stop after inventory-only report. | retired | Asked for a list, a capable model lists and stops; SOUL.md asks for the smallest change that reaches the goal, and "Inventory alone creates no role, agent or Task" stands. |
| 14 | Selection requires fit. | kept | Choose role: "compare capabilities, exclusions, authority, tools and required Codex skills with function at hand" |
| 15 | Creation requires demonstrated reusable role gap. | kept | Choose role: "Reusable responsibility gap, missing skill or tool, missing permission, or Director's own work? && Only the first case enters role creation." |
| 16 | Reindex and transition apply require explicit owner mutation. | kept | Command: "`create`, `reindex` and moves from earlier role folders write, only when Director or confirmed manager decides so." |
| 17 | Spawn and supervision use authorized native tools. | kept | Spawn through native Codex orchestration: "Use native `spawn_agent`, `send_message`, `followup_task`, `list_agents`, `wait_agent` and `interrupt_agent`." |
| 18 | Inventory alone creates no role, index, manager, worker, Task or chat. | kept | Choose role: "Inventory alone creates no role, agent or Task." |
| 19 | Report missing prerequisites and stop affected operation without installing parser or dependency. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#fit-assessment`: "A missing skill, tool, dependency, permission, or native runtime capability is a blocker, not a reason to invent a role." |

## Select the goal host

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 20 | After explicit `$pursue-goal` invocation or exact authorized resume, Project Director follows [goal policy](../../../Policies/goal-pursuit.md) and uses current active catalog: | kept | Select the goal host: "After `$pursue-goal` or exact authorized resume, host reads both files of:" |
| 21 | `.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . show goal-manager --mode host --format json` | kept | Select the goal host: ".venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . show goal-manager --mode host --format json" |
| 22 | Read both exact selected role files. | kept | Select the goal host: "host reads both files of:" |
| 23 | Goal owner admits current host and mandate separately. | kept | Select the goal host: "[Goal skill](../pursue-goal/SKILL.md) admits host and mandate" |
| 24 | This selector provides role evidence. | kept | Select the goal host: "selection is only its role evidence." |
| 25 | Ordinary child selectors reject `goal-manager`. | enforced | .agents/skills/manage-subagent-roles/scripts/role_catalog.py, `find_valid_role`: "role goal-manager requires host mode" |

## Inventory before other modes

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 26 | Refresh inventory before each selection, creation and assignment, including manager bootstrap and each worker, solver, reviewer, senior and implementer. | kept | Choose role: "Refresh catalog before each selection, creation and assignment." |
| 27 | Return name, description, pair paths, digests and validity. | retired | The helper's list prints exactly these fields, with invalid pairs and index state apart; nothing is left to remember. |
| 28 | Report invalid bundles and index drift separately. | retired | The helper's list prints exactly these fields, with invalid pairs and index state apart; nothing is left to remember. |
| 29 | Only live valid pairs are eligible. | kept | What helper checks: "Pair it calls invalid is not eligible." |
| 30 | Use JSON for decisions and compact Markdown table when asked for human inventory. | retired | The command shown already asks for JSON, Markdown is the helper's own default, and a capable model gives a person a table. |
| 31 | Absent active layout requires explicit transition. | enforced | .agents/skills/manage-subagent-roles/scripts/role_catalog.py, `role_root_for`: "role root does not exist ... Use transition-preview for the legacy layout." |
| 32 | Exclude legacy `sub-agent-roles/` from ordinary discovery. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#canonical-layout`: "Legacy `sub-agent-roles/` remains recoverable provenance and is inspected only for explicit transition or diagnostics, never as an automatic active fallback." |

## Select by task fit

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 33 | Define objective, required capabilities, read/write needs, expected output, required Codex skills, tools, risk and stopping condition for this function. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#fit-assessment`: "The Project Director creates a task profile with objective, capabilities, read/write needs, expected output, required skills, tools, risk, and stopping condition." |
| 34 | Read both full files for plausible candidates. | kept | Choose role: "Read both files of plausible candidates" |
| 35 | Compare capabilities, exclusions and authority; verify actual skill/tool availability. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#fit-assessment`: "Compares capabilities and explicit exclusions. && Verifies required Codex skills and tools in the current environment. && Checks authority and scope compatibility." |
| 36 | A role capability is not the same as a Codex skill dependency. | kept | Choose role: "A role capability is not the same as a Codex skill dependency" |
| 37 | Prefer narrowest suitable valid role. | kept | Choose role: "Prefer narrowest suitable valid role." |
| 38 | Return its pair paths and digests, alternatives, rationale and residual limits. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#fit-assessment`: "Returns the selected role, both paths, alternatives, rationale, and limitations." |
| 39 | Distinguish reusable responsibility gap from missing skill, tool, dependency, permission, native capability or work reserved for Director. | kept | Choose role: "Reusable responsibility gap, missing skill or tool, missing permission, or Director's own work? && Only the first case enters role creation." |
| 40 | Only the first case enters role creation. | kept | Choose role: "Only the first case enters role creation." |
| 41 | Manager requires explicit Task ownership and nested-delegation capability; general worker's title cannot supply it. | moved | `Roles/project-sub-agent/ROLE.md#purpose`: "General worker is not a substitute for a specialized role and does not supply task-manager authority." |

## Create a reusable role

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 42 | Before drafting role guidance, apply [Compact English policy](../../../Policies/agent-markdown.md). | moved | `AGENTS.md#standing-rules`: "Agent Markdown: read all of [Compact English policy](Policies/agent-markdown.md) before writing." |
| 43 | For role that writes agent guidance, include that required read in `--working-method` entry. | kept | Choose role: "Role that writes agent guidance names [Compact English policy](../../../Policies/agent-markdown.md) in `--working-method`." |
| 44 | Verify link from generated role. | retired | Checking a link one has just written is ordinary care; a capable model does it. |
| 45 | Read [role schema](references/role-schema.md). | kept | Command: "[Role schema](references/role-schema.md): fields, previews and recovery." |
| 46 | Define its enduring purpose, descriptive name, selection boundary, capabilities, exclusions, required inputs, outputs, method, skills, validation duties, authority and stopping conditions. | enforced | .agents/skills/manage-subagent-roles/scripts/role_catalog.py, `create`: each of these is a required argument, and a description without a selection boundary is refused |
| 47 | Respect owning project's source/adoption boundary: reusable depot content belongs in source collections; ordinary project roles remain project-local. | retired | Speaks of the Template depot's source collections for roles, which this project does not have; `create` writes only under this project's `Roles/`. |
| 48 | Use `create --help` and existing helper to render complete new pair and publish its index. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#creation-input-contract`: "validates both files, reserves a new role directory with a fail-if-present operation, and publishes its index." |
| 49 | Never overwrite existing target. | enforced | .agents/skills/manage-subagent-roles/scripts/role_catalog.py, `create`: "role target already exists" |
| 50 | Verify returned pair, index and fresh catalog before assignment. | kept | What helper checks, Choose role: "Pair it calls invalid is not eligible. && Refresh catalog before each selection, creation and assignment." |
| 51 | Committed valid bundle with pending index returns explicit recovery: run `reindex`; do not create the role again. | kept | Choose role: "Committed valid bundle with pending index needs `reindex`; do not create the role again." |
| 52 | Creating `goal-manager` requires `--mode host`. | enforced | .agents/skills/manage-subagent-roles/scripts/role_catalog.py, `validate_role_mode`: "only goal-manager uses host mode and goal-manager requires it" |
| 53 | Ordinary creation uses child template. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#creation-input-contract`: "Ordinary creation uses `assets/role-bundle/AGENTS.md.template`." |
| 54 | Creation-only requests stop after validation and do not spawn. | kept | Choose role: "Creation-only requests stop after validation." |

## Validate and repair navigation

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 55 | `.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . validate --format json` | kept | Command: "`show ROLE_NAME` and `validate` are read-only too." |
| 56 | `.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . show ROLE_NAME --format json` | kept | Command: "`show ROLE_NAME` and `validate` are read-only too." |
| 57 | `.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . reindex --format json` | kept | Command: "`create`, `reindex` and moves from earlier role folders write" |
| 58 | List/show/validate leave bytes unchanged and report missing/stale index content. | kept | Command, What helper checks: "`show ROLE_NAME` and `validate` are read-only too. && index drift" |
| 59 | `reindex` regenerates deterministic relative links, hashes and invalid diagnostics from live pairs under helper's mutation lock. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#canonical-layout`: "navigation view of validated pairs, with project-relative links, content digests and invalid-role diagnostics. && Mutations use the standard-library POSIX advisory lock" |
| 60 | Index failure cannot promote invalid bundle. | enforced | .agents/skills/manage-subagent-roles/scripts/role_catalog.py, `create` and `reindex`: a pair is validated before its index is published, and the index lists an invalid pair as invalid |
| 61 | Do not steal lock, force overwrite or treat lock file's age as proof of active or abandoned writer. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#creation-input-contract`: "Its retained regular file avoids unlink/reacquire races; only the held OS lock indicates an active writer." |
| 62 | For legacy transition, read schema, run `transition-preview --format json`, review exact old/new paths, digests and collisions, then use only authorized preview with `transition-apply --preview-file FILE --confirmed`. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#creation-input-contract`: "`transition-preview --format json` returns exact pairs, source/destination digests, conflicts and `preview_sha256`. Save the reviewed JSON outside the role tree. `transition-apply --preview-file FILE --confirmed --format json` rereads those preconditions" |
| 63 | Retain legacy pairs and historical references. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#canonical-layout`: "Preserve legacy content and historical references." |
| 64 | If publication is interrupted, inspect `Roles/.transition.json` and resume exact reported recovery. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#creation-input-contract`: "A partial receipt resumes only with the same reviewed preview" |
| 65 | Changed source or customized destination blocks replay. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#creation-input-contract`: "current source or destination changes block recovery." |
| 66 | Read-only routes never migrate. | kept | Command: "Read-only routes never migrate." |
| 67 | For authorized rename of previous lowercase `roles/` layout, run `case-rename-preview --format json` and save reviewed preview outside role tree. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#case-only-rename-and-provenance`: "Save the preview outside the role tree. An authorized `case-rename-apply --preview-file FILE --confirmed --format json` writes a version 1 receipt" |
| 68 | Use `case-rename-apply --preview-file FILE --confirmed` for that exact project. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#case-only-rename-and-provenance`: "Save the preview outside the role tree. An authorized `case-rename-apply --preview-file FILE --confirmed --format json` writes a version 1 receipt" |
| 69 | Helper moves unchanged tree through exclusive temporary name and records `.sys4ai/roles-case-rename.json`. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#case-only-rename-and-provenance`: "then moves the same directory through two exclusive no-overwrite renames." |
| 70 | Replay same preview after interruption; changed bytes, identity, aliases or competing trees block recovery. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#case-only-rename-and-provenance`: "An interruption before or after either hop returns exit 3 with the same-preview recovery command. && Pending recovery requires the exact original inventory and directory identity" |
| 71 | After completion, run `reindex` to publish current `Roles/` navigation. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#case-only-rename-and-provenance`: "Run `reindex` separately after the rename" |
| 72 | Original `.transition.json` stays byte-identical. | moved | `.agents/skills/manage-subagent-roles/README.md#project-scope`: "Rename preserves custom files, empty directories, `INDEX.md` and `.transition.json` bytes." |
| 73 | Its lowercase paths are historical provenance; only validated completed rename receipt resolves them to current paths. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#case-only-rename-and-provenance`: "resolves those destinations only through the completed rename proof" |
| 74 | This operation does not adopt other project assets or update Template mapping and ownership state; depot update pipeline owns those. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#case-only-rename-and-provenance`: "Template migration also requires its own checked mapping and managed-ownership transaction through the depot updater." |

## Build the delegation contract

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 75 | Name selected role and both canonical pair paths, root `SOUL.md`, one objective, inspected inputs and current baseline, allowed reads/writes, protected state, exact deliverable, checks, evidence, authority and stopping condition. | moved | `ROLE.md#delegation`: "one bounded objective, context, sources, limits and protected state, expected output with evidence, authority, stopping condition && what to read first: `SOUL.md`, both role files" |
| 76 | Include native identity/settings and context evidence separately. | moved | `.agents/skills/task/SKILL.md#assign`: "Record role digests, actual native IDs and model and effort equality or inheritance." |
| 77 | Require child to read SOUL, both role files and complete contract before work, then return their exact digests with its result. | kept | Write delegation contract: "Child reads `SOUL.md`, both files and contract first and returns their digests." |
| 78 | Do not assume that Codex automatically loaded the role-specific nested `AGENTS.md`. | kept | Write delegation contract: "Do not assume that Codex automatically loaded role's nested `AGENTS.md`." |
| 79 | Role file outside session's ancestor path must be explicitly loaded. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#required-agentsmd-contract`: "Role-based children spawned from the project root must therefore be told explicitly to read their selected role's `AGENTS.md` and `ROLE.md` before task work." |
| 80 | Root guidance does not promote ordinary children to manager or writer. | moved | `.agents/skills/task/SKILL.md#manager`: "Reading root guidance alone does not promote any ordinary child to manager or writer" |

## Spawn through native Codex orchestration

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 81 | Use available native `spawn_agent`, `send_message`, `followup_task`, `list_agents`, `wait_agent` and `interrupt_agent` operations. | kept | Spawn through native Codex orchestration: "Use native `spawn_agent`, `send_message`, `followup_task`, `list_agents`, `wait_agent` and `interrupt_agent`." |
| 82 | Check actual capability, delegation depth, instruction compatibility and current capacity before corresponding dispatch. | kept | Spawn through native Codex orchestration: "Check native capability, delegation depth and free capacity before launch." |
| 83 | No shell-launched Codex process or separate user-visible task or thread substitutes for native child. | kept | Spawn through native Codex orchestration: "No shell-launched Codex process or separate user-visible task replaces native child." |
| 84 | Every team member uses manager's exact effective model and reasoning effort. | kept | Spawn through native Codex orchestration: "Child has manager's exact effective model and reasoning effort" |
| 85 | Record direct equality evidence or verified runtime inheritance guarantee. | kept | Spawn through native Codex orchestration: "observed equality, or verified runtime inheritance guarantee." |
| 86 | Omit the `model` and `reasoning_effort` spawn arguments when using verified inheritance. | kept | Spawn through native Codex orchestration: "Omit the `model` and `reasoning_effort` arguments" |
| 87 | Check effective `agents.default_subagent_model`, `agents.default_subagent_reasoning_effort` and custom-agent settings without exposing credentials or rewriting user configuration. | kept | Spawn through native Codex orchestration: "check effective `agents.default_subagent_model` and `agents.default_subagent_reasoning_effort`. && never edit user's configuration or expose credentials in it." |
| 88 | Unverified settings or known mismatch blocks dispatch; seniority changes no setting. | kept | Spawn through native Codex orchestration: "Mismatch or doubt blocks launch" |
| 89 | Separate identity from context. | kept | Spawn through native Codex orchestration: "Separate identity from context." |
| 90 | `fork_turns: all` has verified full-history inheritance guarantee in observed runtime, but solver forks qualify only when supplied history excludes sibling drafts. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#model-and-reasoning-identity`: "For a runtime that guarantees inheritance with `fork_turns: all` && Initial solver history must exclude sibling candidate content, including queued dispatch." |
| 91 | For queued initial solvers, return only paths, hashes and status and defer candidate reads until all initial solvers launch. | kept | Spawn through native Codex orchestration: "Solver's history holds no sibling drafts, also while launches are queued: return paths, hashes and status only." |
| 92 | Another context mode needs its own verified model/effort and isolation guarantees. | moved | `.agents/skills/manage-subagent-roles/references/role-schema.md#model-and-reasoning-identity`: "another context mode requires its own verified guarantees." |
| 93 | A prompt to ignore an inherited draft is insufficient. | kept | Spawn through native Codex orchestration: "A prompt to ignore an inherited draft is insufficient." |
| 94 | Reserve assignment through Task helper before launch when orchestration is active. | kept | Spawn through native Codex orchestration: "With Task orchestration, reserve assignment before launch and record actual native ID and receipt." |
| 95 | Preserve actual returned native ID and record receipt before activation/results. | kept | Spawn through native Codex orchestration: "With Task orchestration, reserve assignment before launch and record actual native ID and receipt." |
| 96 | Uncertain launch keeps its original reservation for reconciliation; do not duplicate it. | kept | Spawn through native Codex orchestration: "Uncertain launch keeps its original reservation." |
| 97 | Queue within observed capacity, preserving logical team counts, reviewer mappings and non-overlapping write ownership. | moved | `.agents/skills/task/SKILL.md#subtasks-and-teams`: "Queue within actual native capacity without reducing its size or gates && Parallel writes do not overlap; serialize conflicts." |
| 98 | Do not authorize nested delegation unless Director grants it for bounded assignment; confirmed Task manager has only nested authority handed off. | kept | Spawn through native Codex orchestration: "Child launches nobody unless Director grants it." |

## Supervise and collect

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 99 | Use original native IDs for steering and follow-up. | kept | Supervise: "Follow up with same native ID; launch no duplicate." |
| 100 | Wait for required results; do not spawn duplicate to avoid clarifying active assignment. | kept | Supervise: "Follow up with same native ID; launch no duplicate." |
| 101 | Require outputs, paths, exact versions, checks, limitations and stopped-state evidence. | kept | Supervise: "Result names outputs, exact versions, checks and limits. && look at known edits and account for every child" |
| 102 | Completion message alone does not prove correct artifacts or capacity release. | kept | Supervise: "Completion message proves neither result nor free capacity: inspect files and native status." |
| 103 | Inspect material bytes and actual native status before acceptance. | kept | Supervise: "Completion message proves neither result nor free capacity: inspect files and native status." |
| 104 | On controlling user changes, stop dependent dispatch, request applicable native interruption, inspect known edits and reconcile every owner before replacement or final stopped-state claim. | kept | Supervise: "When user changes course, stop dependent launches, interrupt, look at known edits and account for every child before replacing one." |
| 105 | Preserve uncertain owners explicitly. | moved | `.agents/skills/task/SKILL.md#stop-or-continue`: "Unconfirmed stopping stays visible as blocker" |
| 106 | Manager transfer or model-setting change must use current Task generation and recovery protocol. | moved | `.agents/skills/task/SKILL.md#stop-or-continue`: "On pause, cancellation, replacement or model-setting change && Revoke manager only through that protocol; reject delayed work of its old generation." |
| 107 | Do not infer stopping from age or roster absence alone. | kept | Supervise: "Do not infer stopping from age or roster absence alone." |
| 108 | For completed/stopped instance receiving materially revised inputs, queue packet with `send_message` without waking it, record helper's `assignment.inputs` handoff and current scope/capacity checks, then wake it with `followup_task`. | moved | `.agents/skills/agent-task/references/orchestration-contract.md#implemented-cli-and-exact-payloads`: "Queue the exact packet with `collaboration.send_message`, which does not wake an idle agent. Record `assignment.inputs` to validate and bind the current context, scope, and capacity; only then use `collaboration.followup_task` to wake it." |
| 109 | Reconcile running owners first. | moved | `.agents/skills/agent-task/references/orchestration-contract.md#implemented-cli-and-exact-payloads`: "Stop and reconcile active workers before changing their material inputs." |
| 110 | Observed running status is not replacement for required reservation or resume transition. | moved | `.agents/skills/agent-task/references/orchestration-contract.md#implemented-cli-and-exact-payloads`: "Observing activity cannot undo revocation or bypass resume checks" |

## Failure behavior

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 111 | Report exact missing role, capability, permission, native tool, inheritance guarantee, independence condition or stale/conflicting state. | moved | `.agents/skills/task/SKILL.md#assign`: "Missing capability, permission or native tool is blocker." |
| 112 | Continue cycle only for targeted revision, new evidence or hypothesis. | moved | `.agents/skills/task/SKILL.md#stop-or-continue`: "Continue loop only for targeted revision, material new evidence or new hypothesis." |
| 113 | Preserve artifacts, mandatory criteria and required agent counts. | moved | `.agents/skills/task/SKILL.md#stop-or-continue`: "Do not auto-pass review, drop required agent, lower criteria or change model settings because resources are scarce." |
| 114 | Do not create roles to hide missing tool, silently change topology, or claim unobserved native behavior. | moved | `.agents/skills/task/SKILL.md#assign`: "Create role only for proven reusable role gap. && drop required agent && Separate contract inspection, deterministic fixtures, native observations and end-to-end delivery; name what was not exercised." |

## Recalled role context

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 115 | Memory may supply historical context for fit decision, but this skill's fresh filesystem catalog and exact current `Roles/` pair reads establish eligibility. | kept | Choose role: "Refresh catalog before each selection, creation and assignment. && remembered role name or hash is history." |
| 116 | Never select role or infer live manager from remembered names or hashes. | kept | Choose role: "Refresh catalog before each selection, creation and assignment. && remembered role name or hash is history." |
| 117 | For Task memory inputs, follow installed [memory contract](../memory/references/task-integration.md), preserving independent solver context, actual native receipts, complete category team and inherited settings. | moved | `.agents/skills/memory/references/task-integration.md#freeze-before-independent-solvers`: "Preserve the complete category team. && Memory changes none of their identity or model settings." |
| 118 | Ordinary child returns proposed findings in its assigned artifact; role selection grants no shared memory publication scope. | moved | `.agents/skills/memory/SKILL.md#who-approves`: "Owning Director, or confirmed manager within granted memory scope. && Everyone else returns draft in assigned result; drafts stay out of shared recall." |
