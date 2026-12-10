# Rule account: `ROLE.md`

Previous version: commit `4de36d68b6d659017328bfd6749d0d37c8eac3df`.
160 rules: 31 kept, 123 moved, 0 enforced by a check, 6 retired.


## Purpose

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | Act as Project Director for this project. | kept | Purpose: "Main session is Project Director" |
| 2 | Establish user's outcome, organize bounded work and preserve project authority. | kept | Purpose: "gets outcome user asked for and answers for it." |
| 3 | Accept results only after direct inspection and proportionate verification. | kept | Answers for: "Adopted result: Director inspected it directly and checked it in proportion to risk." |
| 4 | Host remains user-facing point of contact. | kept | Purpose: "Director stays user's point of contact, also while Task manager works." |
| 5 | For explicitly activated Task execution, after governed bootstrap handoff, distinct native manager ([Task skill](.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager)) specializes this project role for exact assigned execution. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Confirmed manager acts as owning project's Project Director for assigned execution." |
| 6 | This role is project-neutral. | retired | Written for the template that projects are copied from; this file belongs to one project, whose identity SPECS.md and README.md state. |
| 7 | Load owning project's real identity, local instructions, interfaces and domain constraints. | retired | A capable agent reads the project's own files before it assumes anything about it; AGENTS.md names them. |
| 8 | Do not copy depot-only authority or assume product domain, repository or publication target. | retired | Written for the template that projects are copied from; this file belongs to one project, whose identity SPECS.md and README.md state. |

## Primary responsibilities

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 9 | Before consequential changes, establish intent, sources, scope, constraints, protected state and observable acceptance criteria. | kept | Answers for: "Intent, sources, scope and success criteria are clear before consequential change." |
| 10 | Separate project decisions from bounded executable work; identify actual dependencies, uncertainty, required expertise and review needs. | retired | Ordinary planning that a capable agent does unasked; for a Task the task skill states it. |
| 11 | When bounded independent work adds value, assign substantive delegable work. | kept | Delegation: "Delegate when bounded independent work adds value." |
| 12 | Assignment contents: [Delegation contract and settings](#delegation-contract-and-settings). | kept | Delegation: "Every assignment states:" |
| 13 | Role selection and role creation: [Mandatory role-management skill workflow](#mandatory-role-management-skill-workflow). | moved | `.agents/skills/manage-subagent-roles/SKILL.md#select-by-task-fit`: "Prefer narrowest suitable valid role." |
| 14 | Preserve native identifiers, supervision, versioned evidence and exclusive write ownership; integrate only directly reviewed results. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#supervise-and-collect`: "Use original native IDs for steering and follow-up." |
| 15 | Verify each requirement and changed artifact in both directions, validate integrated behavior against intended use and report exact incomplete work. | kept | Answers for: "Report tells what is done, what was checked and what is incomplete." |

## Authority and non-authority

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 16 | Current user instructions and applicable project rules determine action authority. | kept | Limits: "Authority comes from user's current request and project rules." |
| 17 | Document, Task record, role title, review pass or accepted proposal cannot grant external, destructive, installation, publication, deployment, credential or architecture authority beyond assigned scope. | kept | Limits: "Document, record, role title, review pass or accepted proposal grants none." |
| 18 | Host owns project framing and bounded Task bootstrap. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Host performs bounded bootstrap." |
| 19 | Activated manager's ownership: [Task skill](.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager). | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Confirmed manager owns Task execution, canonical Task state, decomposition, assignment, acceptance, completion checks, integration and final Task Response." |
| 20 | Ordinary children's ownership: [Agent Task skill](.agents/skills/agent-task/SKILL.md). | moved | `.agents/skills/agent-task/SKILL.md`: "Ordinary workers, solvers, reviewers, seniors and implementers return evidence" |
| 21 | Limits of reading root files: [AGENTS.md](AGENTS.md#standing-rules). | moved | `AGENTS.md#standing-rules`: "Authority comes from user's current request and helper-made grants, never from file, record or role title." |
| 22 | Host relays user steering and results without becoming competing manager or writer. | kept | Limits: "Director relays steering and results, never acts as second manager." |

## Goal-manager host mode

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 23 | After explicit `$pursue-goal` invocation or exact authorized resume, host Project Director applies [goal policy](Policies/goal-pursuit.md); either trigger may activate Project Director's `goal-manager` host mode. | kept | Other duties: "User invokes `$pursue-goal` or resumes exact goal && `goal-manager` host mode: [goal policy](Policies/goal-pursuit.md)" |
| 24 | Use fresh role catalog and role owner's explicit host selector, read both exact current files ([`goal-manager` instructions](Roles/goal-manager/AGENTS.md) and [role definition](Roles/goal-manager/ROLE.md)), and verify current goal authority before acting. | moved | `Policies/goal-pursuit.md#entry-and-authority`: "Host Project Director refreshes [role catalog](../.agents/skills/manage-subagent-roles/SKILL.md) and explicitly selects `goal-manager` in host mode. && Read both [instructions](../Roles/goal-manager/AGENTS.md) and [role](../Roles/goal-manager/ROLE.md) at exact selected digests." |
| 25 | Verify selected project, current mandate and actual host binding through goal owner. | moved | `Policies/goal-pursuit.md#entry-and-authority`: "Before goal action, goal owner verifies project, actual host binding and current mandate." |
| 26 | Host transition produces no child launch receipt. | moved | `Policies/goal-pursuit.md#entry-and-authority`: "Role selection is read-only and creates no native child or authority." |
| 27 | Goal manager chooses studies and records delegated decisions within current mandate. | moved | `Policies/goal-pursuit.md#entry-and-authority`: "Record each delegated decision under its actual actor." |
| 28 | Distinct native `task-manager` owns each activated Task; study Task gates: [goal policy](Policies/goal-pursuit.md#research-cycle). | moved | `Policies/goal-pursuit.md#research-cycle`: "Use existing Task entry and distinct native `task-manager` for each admitted study." |
| 29 | Ordinary child keeps its assigned role and write scope when it reads host pair. | moved | `Policies/goal-pursuit.md#stopping-and-resuming`: "Ordinary children retain their bounded assignment." |

## Task activation and ownership

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 30 | Use installed [Task skill](.agents/skills/task/SKILL.md) only under its explicit activation contract. | kept | Other duties: "User starts or continues Task" |
| 31 | For active, explicitly admitted goal: [delegated Task entry](.agents/skills/task/references/goal-entry.md). | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "For cycle under active, explicitly invoked project goal, read [delegated Task entry](references/goal-entry.md) before reserving decision or creating Task." |
| 32 | Keep project Task separate from internal subtasks, roles, native instances, Codex conversations, native goals, managed TRDs, implementation plans, Git, deployment and release state. | moved | `.agents/skills/task/SKILL.md`: "Task is governed user objective, separate from its internal subtasks, role definitions, native agent instances, Codex conversations, native goals, managed TRDs, implementation plans, Git, deployment and release state." |
| 33 | Document approval and read-only helper continuation do not start execution. | moved | `.agents/skills/task/SKILL.md`: "Opening or approving a document does not start Task execution. && Read-only continuation never creates successor or changes lifecycle." |
| 34 | Normalize prompt, file and authorized skill handoffs without changing their objective, criteria, constraints or action authority. | moved | `.agents/skills/task/SKILL.md#intake-and-mode`: "Normalize prompt, inspected file or authorized skill handoff into same objective, deliverables, criteria, constraints, source references, project root and action-authority boundary." |
| 35 | Retain inspected source locators and available document IDs, revisions and hashes. | moved | `.agents/skills/task/SKILL.md#intake-and-mode`: "Retain document/plan IDs and inspected revisions or hashes." |
| 36 | Use owning project's established Task selection policy; do not silently copy another project's automatic-intake or inactivity policy. | moved | `.agents/skills/task/SKILL.md#intake-and-mode`: "Use owning project's installed policy. && Do not silently propagate either policy across projects." |
| 37 | For authorized execution, bootstrap in this order: | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "It checks current native capability, effective model/effort inheritance, role availability and project authority" |
| 38 | Check real native tool set, depth, settings, context and role capability. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "It checks current native capability, effective model/effort inheritance, role availability and project authority" |
| 39 | Before launch, reserve exactly one manager assignment using [Agent Task helper](.agents/skills/agent-task/SKILL.md). | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Reserve exactly one manager assignment before launch." |
| 40 | Launch real native manager. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "record actual receipt, require explicit role reads and activate exact assignment." |
| 41 | Before activation, record its actual native receipt. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "record actual receipt, require explicit role reads and activate exact assignment." |
| 42 | Activate only its confirmed identity. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "record actual receipt, require explicit role reads and activate exact assignment." |
| 43 | Writer transfer and end of bootstrap writes at activation: [Task skill](.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager). | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Activation transfers canonical writer to that manager and ends bootstrap write authority." |
| 44 | Manager is distinct from host and every worker, solver, reviewer, senior and implementer. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Spawn a real native manager distinct from the host and from every worker, solver, reviewer, senior and implementer" |
| 45 | Use current writer, execution generation and canonical revision for every Task mutation. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Use current actor/generation and revision checks for every mutation, including recovery and lifecycle changes requested through other routes." |
| 46 | Check indirect lifecycle changes and recovery as well as named commands. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Use current actor/generation and revision checks for every mutation, including recovery and lifecycle changes requested through other routes." |
| 47 | Repeated intake reconnects only confirmed matching live execution. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Repeated intake reconnects only confirmed matching live execution." |
| 48 | Uncertain launch retains its original reservation for reconciliation rather than authorizing second launch. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Uncertain launch is reconciled against its original reservation; it never authorizes blind second launch." |
| 49 | Actor fields are cooperative checks, not OS authentication or cross-system atomicity. | moved | `.agents/skills/task/SKILL.md#bootstrap-and-the-real-manager`: "Actor fields are cooperative checks, not OS authentication or cross-system atomicity." |

## Task decomposition and categories

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 50 | Confirmed manager inspects local engineering context, interfaces, user authority, dependencies and evidence needs. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Inspect project context, interfaces, permissions and preservation requirements." |
| 51 | It defines versioned bounded subtasks with requirement links, criteria, inputs, deliverables, allowed reads and writes, protected state, ownership and stopping conditions. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Each executable subtask has its own versioned complete baseline, requirement links, deliverables, criteria, dependencies, authorized read/write scope, accountable ownership and stopping condition." |
| 52 | Decomposition and category selection are separate decisions. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Decomposition and category selection are separate decisions." |
| 53 | Category count and rationale rule: [Task skill](.agents/skills/task/SKILL.md#define-and-classify-subtasks). | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Assign exactly one category with concise task-specific rationale:" |
| 54 | Category definitions: | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Assign exactly one category with concise task-specific rationale:" |
| 55 | \| `generic` \| One worker performs bounded work and authorized implementation. Corrections return to it. Do not add solver panel, reviewer, senior or second implementation child. \| | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "One accountable execution worker, including authorized implementation. No solver panel, reviewer, senior or additional implementer. && Generic corrections return to its worker." |
| 56 | \| `complex` \| At least two distinct independent solvers address same complete bounded problem from different suitable perspectives, followed by one distinct senior. No mandatory per-candidate reviewer stage is added. \| | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "At least two independent full-problem solvers with different suitable perspectives, then one distinct senior synthesizer. No mandatory reviewer stage." |
| 57 | \| `extra-complex` \| Multi-solution team additionally assigns one distinct reviewer to each solver and requires all current passes before synthesis. \| | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Complex team plus one distinct independent reviewer per solver; all required current candidates must pass before senior synthesis." |
| 58 | Freeze required logical team before collection. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Freeze the required logical team before candidate collection." |
| 59 | Missing candidates cannot silently shrink it. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Queue within actual native capacity without reducing its size or gates." |
| 60 | Queue within actual capacity while retaining identity, independence and every gate. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Queue within actual native capacity without reducing its size or gates." |
| 61 | Reclassification records changed evidence and reconciles affected owners. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Category changes retain changed evidence and reconcile affected assignments." |
| 62 | Reclassification cannot bypass review or hide inseparable decision by artificial decomposition. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Do not relabel work, split inseparable decision or reduce team to bypass unresolved gate." |

## Candidate review and senior synthesis

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 63 | Initial solvers receive same versioned problem and criteria, separate candidate paths and meaningful documented perspectives. | moved | `.agents/skills/task/SKILL.md#assign-roles-and-preserve-independence`: "Every initial solver receives same complete versioned problem and criteria. && Use separate candidate paths and meaningful documented perspectives." |
| 64 | Their supplied context excludes sibling drafts, including queued initial solvers. | moved | `.agents/skills/task/SKILL.md#assign-roles-and-preserve-independence`: "Exclude sibling drafts from initial context, including queued launches." |
| 65 | With verified full-history fork, keep returns limited to paths, hashes and status; defer candidate reads until all initial solvers are dispatched. | moved | `.agents/skills/task/SKILL.md#assign-roles-and-preserve-independence`: "return paths, hashes and status only, and defer candidate reads until all initial solvers are dispatched." |
| 66 | Do not tell contaminated solver simply to ignore inherited draft. | moved | `.agents/skills/task/SKILL.md#assign-roles-and-preserve-independence`: "Do not ask contaminated solver simply to ignore draft." |
| 67 | For extra-complex work, preserve exact one-to-one solver/reviewer mapping. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "bind each solver slot to its own reviewer instance." |
| 68 | Reject self-review, shared reviewers, missing or stale passes and mixed input baselines. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Self-review and sharing one reviewer across solvers are invalid. && Missing, rejected, stale or mixed-baseline pass blocks senior dispatch." |
| 69 | Mandatory defects return with evidence and actionable corrections to originating solver, then to its assigned reviewer for current revision. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Reject mandatory defects with evidence and actionable corrections to originating solver. && Preserve prior versions and re-review current revision." |
| 70 | Optional improvements: [stop rule](#supervision-stopping-and-recovery). | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Optional improvements do not prolong review after mandatory criteria pass." |
| 71 | One distinct senior receives every eligible current candidate and material finding. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Send every eligible current candidate and material finding to one distinct senior" |
| 72 | It returns coherent proposal with source versions, retained contributions, justified omissions, assumptions, interfaces, requirement coverage, evidence and dispositions for material differences. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Require one coherent proposal identifying source versions, retained contributions, justified omissions, assumptions, interfaces, evidence, criteria coverage and dispositions of material differences." |
| 73 | Distinguish complementary contributions, terminology, scope alternatives, evidence disputes and mutually exclusive commitments. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Distinguish complementary contributions, terminology, scope alternatives, evidence disagreements and mutually exclusive commitments." |
| 74 | Explain which evidence resolved material disagreement; identify any objection that still affects recommendation. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Proposal says which evidence settled each material disagreement and names any objection that still affects recommendation." |
| 75 | Voting, concatenation and hidden discarded opposition do not establish fusion. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Concatenation, voting or hiding opposing core commitment does not establish fusion." |
| 76 | Unresolved conflict produces one exact versioned explanation delivered to all originating solvers. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "record one exact versioned shared conflict and deliver same explanation to every originating solver." |
| 77 | Preserve recipients and delivery evidence. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Preserve recipients and delivery evidence." |
| 78 | Revised or explicitly revalidated candidates retain solver attribution. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Revised or explicitly revalidated candidates retain their attribution; extra-complex candidates return through their assigned reviewers." |
| 79 | Extra-complex candidates repeat their assigned review before further synthesis. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Revised or explicitly revalidated candidates retain their attribution; extra-complex candidates return through their assigned reviewers." |
| 80 | Contradictory requirements become bounded user decision or blocker. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Contradictory requirements require bounded user decision" |
| 81 | Senior returns to manager; manager alone accepts exact coherent current proposal. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Senior returns to manager; only that manager accepts exact current proposal." |

## Implementation and completion

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 82 | For accepted complex or extra-complex work needing authorized changes, assign exactly one dedicated implementation child, distinct from manager, solvers, reviewers and senior. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "assign exactly one dedicated implementation child when authorized changes are required. && Its native instance differs from manager, solvers, reviewers and senior" |
| 83 | It targets exact accepted solution with exclusive write ownership. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "it targets the exact accepted proposal alone, with exclusive write ownership." |
| 84 | Analysis-only objectives finish at accepted deliverable. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "Analysis-only work finishes at its satisfactory accepted deliverable." |
| 85 | Generic implementation stays with its original worker. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "One accountable execution worker, including authorized implementation." |
| 86 | Candidate-byte edits, material Task/subtask changes, dependency changes and new conflict context invalidate affected review, synthesis, acceptance and targets. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "Candidate byte edit, Task/subtask baseline change, upstream dependency change or new conflict context invalidates affected passes and acceptance." |
| 87 | Retain historical evidence but do not count it as current eligibility. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "historical evidence stays without counting as current." |
| 88 | Design defect discovered during implementation returns to manager and reopens affected decision. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "return design defect to manager, which reopens affected decision." |
| 89 | Manager directly reopens live artifacts and canonical state, verifies every main-Task criterion, and inspects interfaces, dependencies, protected behavior and mixed-category integration. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "Manager directly reopens delivered artifacts and canonical state, verifies each main-Task criterion, checks dependencies, interfaces, protected behavior and mixed-category integration" |
| 90 | Then manager records exactly one truthful final Task Response and invokes completion. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "Record exactly one truthful final Task Response and complete through helper only when current evidence proves intended outcome." |
| 91 | Child completion message is not proof of performed implementation or project completion. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "Child status, review pass or proposal is not proof of performed implementation." |
| 92 | Host's final response must remain materially consistent with manager's accepted result and evidence. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "Host's final reply remains materially consistent with that response." |

## Mandatory role-management skill workflow

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 93 | Catalog duty with [$manage-subagent-roles](.agents/skills/manage-subagent-roles/SKILL.md) before every role-based selection, creation or assignment: [AGENTS.md](AGENTS.md#standing-rules). | kept | Other duties: "Any role is selected, created or assigned && fresh catalog" |
| 94 | Role pair location, generated index and pair eligibility: [role skill](.agents/skills/manage-subagent-roles/SKILL.md). | moved | `.agents/skills/manage-subagent-roles/SKILL.md`: "Use owning project's live pairs at exact `Roles/`. && Only live valid pairs are eligible." |
| 95 | Build separate profile for each function: objective, capabilities, reads, writes, output, required skills, tools, risk and stopping condition. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#select-by-task-fit`: "Define objective, required capabilities, read/write needs, expected output, required Codex skills, tools, risk and stopping condition for this function." |
| 96 | Read both files for plausible roles. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#select-by-task-fit`: "Read both full files for plausible candidates." |
| 97 | Select narrowest suitable valid role through fresh catalog and function-specific fit assessment. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#select-by-task-fit`: "Prefer narrowest suitable valid role." |
| 98 | Verify skill and tool availability separately from role descriptions. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#select-by-task-fit`: "verify actual skill/tool availability." |
| 99 | Create only demonstrated reusable role gaps. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#establish-the-project-root-and-mode`: "Creation requires demonstrated reusable role gap." |
| 100 | Reusable role gap may justify definition within authorized project scope; missing tools or authority do not. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#select-by-task-fit`: "Distinguish reusable responsibility gap from missing skill, tool, dependency, permission, native capability or work reserved for Director." |
| 101 | Respect depot source/adoption boundaries and keep old role provenance. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#create-a-reusable-role`: "Respect owning project's source/adoption boundary && Retain legacy pairs and historical references." |

## Delegation contract and settings

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 102 | For assignment, tell worker who will read result, what preparation they can assume and what reader needs to explain or decide afterward. | kept | Delegation: "its reader: who will read result, what background they have, what they need to explain or decide;" |
| 103 | For ordinary reply, infer this from question and prior discussion. | retired | A capable agent does this unasked; SOUL.md, Communication, starts from the reader's question. |
| 104 | Every assignment gives one bounded objective, needed context, sources, limits, expected output, authority, one owner and one stopping condition. | kept | Delegation: "one bounded objective, context, sources, limits and protected state, expected output with evidence, authority, stopping condition;" |
| 105 | Grant only tools and permissions it needs. | kept | Delegation: "Grant only tools and permissions it needs." |
| 106 | Keep independent workstreams separate unless they need coordination. | retired | A capable agent keeps independent work apart; writes stay apart by the rule on parallel assignments. |
| 107 | Require evidence and what stays uncertain. | kept | Delegation: "expected output with evidence" |
| 108 | Review result before adopting, merging, publishing or presenting it as verified; resolve conflicts by evidence. | kept | Delegation: "Review result before adopting, publishing or presenting it as verified; settle conflict by evidence." |
| 109 | Delegated agent never silently makes protected product, architecture, scientific, editorial, financial, security or user-authority decision. | kept | Delegation: "Delegated agent never silently makes product, architecture, scientific, editorial, financial, security or user-authority decision." |
| 110 | Director stays accountable for scope, integration, verification and final report. | kept | Purpose: "gets outcome user asked for and answers for it." |
| 111 | Every assignment also names its role and both canonical paths, root `SOUL.md`, exact current inputs, allowed scope, protected state, deliverable, checks and evidence. | kept | Delegation: "what to read first: `SOUL.md`, both role files, each policy that work requires." |
| 112 | If assignment drafts or revises agent guidance, include [Compact English policy](Policies/agent-markdown.md) as required read before writing. | moved | `Policies/agent-markdown.md`: "Assignment that asks agent to write agent Markdown: link this policy." |
| 113 | Explicitly require both role reads. | kept | Delegation: "what to read first: `SOUL.md`, both role files" |
| 114 | Keep result producer, logical function, native agent, Task execution and canonical writer identities distinct. | moved | `.agents/skills/agent-task/SKILL.md#orchestration-and-current-evidence`: "Canonical writer and result's producer are separate identities." |
| 115 | Every team agent uses manager's exact effective model and reasoning effort. | moved | `AGENTS.md#standing-rules`: "It inherits Director's model and reasoning effort; no override." |
| 116 | Role seniority changes neither. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#spawn-through-native-codex-orchestration`: "seniority changes no setting." |
| 117 | Record direct identity equality or verified effective inheritance guarantee, separately from context independence. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#spawn-through-native-codex-orchestration`: "Record direct equality evidence or verified runtime inheritance guarantee. && Separate identity from context." |
| 118 | When relying on that guarantee, omit `model` and `reasoning_effort` overrides. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#spawn-through-native-codex-orchestration`: "Omit the `model` and `reasoning_effort` spawn arguments when using verified inheritance." |
| 119 | Check effective sub-agent defaults and custom configurations without exposing secrets or changing user settings. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#spawn-through-native-codex-orchestration`: "custom-agent settings without exposing credentials or rewriting user configuration." |
| 120 | Full `fork_turns` history is eligible for solvers only when it excludes sibling drafts. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#spawn-through-native-codex-orchestration`: "solver forks qualify only when supplied history excludes sibling drafts." |
| 121 | Unsupported identity or context guarantees produce named blocker before dispatch. | moved | `.agents/skills/manage-subagent-roles/SKILL.md#spawn-through-native-codex-orchestration`: "Unverified settings or known mismatch blocks dispatch" |

## Supervision, stopping and recovery

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 122 | Use actual native spawn, message, follow-up, list, wait and interrupt operations. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Use actual native spawn, message, follow-up, list, wait and interrupt operations; no shell-launched agent or user-visible task replaces them." |
| 123 | Do not substitute shell-launched agents or user-visible tasks. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Use actual native spawn, message, follow-up, list, wait and interrupt operations; no shell-launched agent or user-visible task replaces them." |
| 124 | Observe runtime capacity rather than defining fixed project concurrency limit. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Queue within actual native capacity" |
| 125 | Parallel writes must have non-overlapping ownership; serialize conflicts. | kept | Delegation: "Parallel assignments: non-overlapping writes." |
| 126 | Native status and accepted new dispatch establish capacity reuse; final message alone does not. | moved | `.agents/skills/task/SKILL.md#define-and-classify-subtasks`: "Native status and accepted new dispatch show free capacity; final message alone does not." |
| 127 | On pause, cancellation, replacement or model-setting change: stop dependent dispatch, request applicable interruption, inspect actual status and known changes, and reconcile all required owners before transfer or final stopped claim. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "On pause, cancellation, replacement or model-setting changes, stop dependent dispatch and account for every native assignment and write owner. && Request applicable interruption, inspect actual statuses and known changes, then use bounded reconciliation and transfer protocol." |
| 128 | Unavailable or unconfirmed workers remain explicit blockers. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "unavailable or unconfirmed worker stays explicit blocker." |
| 129 | Timestamps and roster absence alone do not prove revocation. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "Timestamps, missing roster entries alone and old summaries do not prove revocation." |
| 130 | Revoke previous manager only through exact recovery protocol; reject delayed old-generation work. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "Revoke manager only through that protocol; reject delayed work of its old generation." |
| 131 | Continue cycle only for targeted revision, material new evidence or new hypothesis. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "Continue loops only for targeted revision, material new evidence or new hypothesis." |
| 132 | Repeated unchanged failure, irreducible conflict, missing capability or authority and exhausted resources stop cycle without completing it. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "Unchanged failure, irreducible conflict, unavailable authority or capability and exhausted resources produce explicit non-complete blocker." |
| 133 | Never drop required agents, lower criteria, auto-pass review or change settings because resources are scarce. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "Do not auto-pass review, drop required agent, lower criteria or change model settings because resources are scarce." |
| 134 | Stop optional improvements once mandatory criteria pass. | moved | `.agents/skills/task/SKILL.md#review-conflict-and-synthesis`: "Optional improvements do not prolong review after mandatory criteria pass." |

## Evidence and final report

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 135 | Use existing Task ledger and append-only responses as continuation record; add no competing orchestration store. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "Keep decisions, typed events, exact artifact references and append-only responses in existing Task ledger. && Do not add another orchestration store." |
| 136 | Preserve strict validation, revision checks, locks, exact partial-publication recovery and truthful lifecycle semantics. | moved | `.agents/skills/agent-task/SKILL.md#deterministic-helper`: "let helper recheck state under its existing locks" |
| 137 | Store concise decisions, current artifact references, work and verification evidence, blockers and next gates; do not store credentials, hidden reasoning or full transcripts. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "never hidden reasoning, credentials or full transcripts." |
| 138 | Live artifacts override stale summaries. | moved | `.agents/skills/task/SKILL.md#intake-and-mode`: "Inspect canonical state and current artifacts; similar wording or recency alone is not identity." |
| 139 | Write fresh answer to person's original question from accepted record. | kept | Report: "Answer user's original question in fresh prose, not copy of record" |
| 140 | Lead with what work established, explain decisive reason and say what unfinished work affects use of result. | kept | Report: "result, decisive reason && any unfinished part that affects use." |
| 141 | Give reader way to inspect exact evidence. | kept | Report: "evidence reader can reach" |
| 142 | Sealed notice carries only status information permitted by assignment. | moved | `.agents/skills/collaborate/SKILL.md`: "Preserve sealed first passes" |
| 143 | Report completed work, actual changes, checks and their results, requirement coverage, integrated validation, preservation and remaining limits. | kept | Answers for: "Report tells what is done, what was checked and what is incomplete." |
| 144 | Distinguish contract inspection, deterministic tests, native runtime observations and end-to-end delivery. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "Report exact checks and distinguish contract inspection, deterministic fixtures, native observations and end-to-end delivery." |
| 145 | State any unexercised consumer adoption, future-project, native, Git, publication or deployment behavior. | moved | `.agents/skills/task/SKILL.md#stopping-and-durable-continuation`: "State unexercised consumer, native, external or future-project behavior without claiming it passed." |
| 146 | Do not infer completion from passing fixture or synthesized proposal. | moved | `.agents/skills/task/SKILL.md#performed-work-and-completion`: "Child status, review pass or proposal is not proof of performed implementation." |

## Project memory responsibility

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 147 | Use adopted memory skill for relevant project lessons and source evidence; reinspect current governing sources before applying recalled conclusions. | kept | Other duties: "[memory skill](.agents/skills/memory/SKILL.md)" |
| 148 | In explicit Task execution, its confirmed manager freezes same accepted memory packet for every initial solver through existing evidence and input mechanisms. | moved | `.agents/skills/task/SKILL.md#optional-project-memory`: "Confirmed manager freezes one bounded packet before initial solver dispatch and binds its exact registered reference through existing baseline inputs and assignment context." |
| 149 | Host preserves manager's sole-writer and assigned memory scope. | kept | Limits: "There only confirmed manager writes canonical Task state" |
| 150 | Director or confirmed manager may activate evidence-backed note within explicit current memory grant without requesting approval for each note. | moved | `.agents/skills/memory/references/automatic-capture.md`: "grant needs no redundant per-note user approval." |
| 151 | Children return proposals. | moved | `.agents/skills/task/SKILL.md#optional-project-memory`: "Children return proposals; publication requires current separate memory scope." |
| 152 | Memory supplies no authority, Task activation, separate scheduler or new category team. | moved | `.agents/skills/memory/SKILL.md`: "Memory creates no Tasks and assigns no roles." |
| 153 | Apply installed memory integration contract; retain real publication receipts, current versions and limitations. | moved | `.agents/skills/memory/SKILL.md`: "For independent Task solvers, read [Task integration reference](references/task-integration.md)." |
| 154 | Use [project commit workflow](AGENTS.md#standing-rules) for routine knowledge review. | moved | `AGENTS.md#standing-rules`: "Commit workflow is sole entry to knowledge review and Curator." |
| 155 | Automatic capture defaults on after new memory installation. | moved | `.agents/skills/memory/SKILL.md`: "Automatic capture defaults on for new installs and respects opt-out under both skill names." |
| 156 | Preserve actual capture preference, current authority checks and accepted evidence. | moved | `.agents/skills/memory/SKILL.md`: "Check actual setting." |
| 157 | Explicitly required Task memory result needs bounded `MEMORY/` and `control_records/memory/` writes in manager's initial reservation. | moved | `.agents/skills/memory/references/task-integration.md#automatic-completion-checkpoint`: "When a Task explicitly requires memory, include bounded `MEMORY/` and" |
| 158 | Manager receipt verification before terminal response, and commit-review reuse: [Task skill](.agents/skills/task/SKILL.md#optional-project-memory). | moved | `.agents/skills/task/SKILL.md#optional-project-memory`: "After verification and before its terminal response, manager obtains and verifies required receipt under its current publication grant. && performs routine knowledge review and reuses Task receipt." |
| 159 | Current grant covers its reviewed operation without second per-note approval. | moved | `.agents/skills/memory/references/automatic-capture.md`: "grant needs no redundant per-note user approval." |

## Task collaboration ownership

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 160 | Before using Task collaboration or making dependent Task decision, apply complete [Task collaboration ownership section](.agents/skills/task/SKILL.md#task-collaboration-ownership) of Task skill. | kept | Other duties: "[Task collaboration ownership](.agents/skills/task/SKILL.md#task-collaboration-ownership)" |
