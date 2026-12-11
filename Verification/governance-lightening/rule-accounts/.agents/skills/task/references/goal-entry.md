# Rule account: `.agents/skills/task/references/goal-entry.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
22 rules: 19 kept, 3 moved, 0 enforced by a check, 0 retired.


## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | Read the [Compact English policy](../../../../Policies/agent-markdown.md), [goal owner contract](../../pursue-goal/references/owner-integration.md), and [Task orchestration contract](../../agent-task/references/orchestration-contract.md). | kept | Delegated Task entry: "Read the [goal owner contract](../../pursue-goal/references/owner-integration.md) and [Task orchestration contract](../../agent-task/references/orchestration-contract.md)." |
| 2 | Use this route only for an active goal with a current exact mandate. | kept | Delegated Task entry: "Use this route only for an active goal with a current exact mandate." |
| 3 | Reopen the approved TRD and exact executing `Implementation_Plans/<plan>/plan.json`. | kept | Delegated Task entry: "Reopen the approved TRD and exact executing `Implementation_Plans/<plan>/plan.json`." |
| 4 | Record plan baseline approval and execution in separate owner operations. | kept | Delegated Task entry: "Record plan baseline approval and execution in separate owner operations." |
| 5 | Select the current plan steward and retain that assignment in the host's verified evidence. | kept | Delegated Task entry: "Select the current plan steward and retain that assignment in the host's verified evidence." |
| 6 | Reserve `task/new` with the exact new Task object, `orchestration_enabled` set to true and the executing `plan.json` as decision evidence. | kept | Delegated Task entry: "Reserve `task/new` with the exact new Task object, `orchestration_enabled` set to true and the executing `plan.json` as decision evidence." |
| 7 | Dispatch through the Task owner, then reopen the generated schema-2 Task and its original create result. | kept | Delegated Task entry: "Dispatch through the Task owner, then reopen the generated schema-2 Task and its original create result." |
| 8 | Reserve `task/manager-reserve` with the typed `manager.reserve` event and response as the exact argument object. | kept | Delegated Task entry: "Reserve `task/manager-reserve` with the typed `manager.reserve` event and response as the exact argument object." |
| 9 | Bind the same executing plan reference in decision evidence, `source_refs` and `context`. | kept | Delegated Task entry: "Bind the same executing plan reference in decision evidence, `source_refs` and `context`." |
| 10 | Use the existing role, settings, scope, native roster and category gates. | moved | `.agents/skills/task/SKILL.md#manager`: "Check native capability, effective model and effort inheritance, role availability and project authority." |
| 11 | Spawn the one reserved distinct native manager. | kept | Delegated Task entry: "Spawn the one reserved distinct native manager." |
| 12 | Record the actual launch through `task/manager-receipt`. | kept | Delegated Task entry: "Record the actual launch through `task/manager-receipt`." |
| 13 | If launch or receipt is uncertain, reopen the original reservation and actual native roster before selecting an effect. | moved | `.agents/skills/task/SKILL.md#manager`: "Uncertain launch or receipt: reconcile it against its original reservation and actual native roster" |
| 14 | Keep one native owner. | kept | Delegated Task entry: "Spawn the one reserved distinct native manager." |
| 15 | Record the exact role reads and activate through `task/manager-activate`. | kept | Delegated Task entry: "Record the exact role reads and activate through `task/manager-activate`." |
| 16 | Reopen the activated manager's native identity, generation and sole writer. | kept | Delegated Task entry: "Reopen the activated manager's native identity, generation and sole writer." |
| 17 | The goal manager relays steering after this point. | kept | Delegated Task entry: "The goal manager relays steering after this point." |
| 18 | The confirmed Task manager uses the ordinary Task owner calls for category teams and delivery. | moved | `.agents/skills/task/SKILL.md#manager`: "it owns decomposition, assignment, acceptance, completion checks, integration, canonical Task state and final Task Response" |
| 19 | Run each route inside `goal_owner_bridge.delegated` from a protected host. | kept | Delegated Task entry: "Run each route inside `goal_owner_bridge.delegated` from a protected host." |
| 20 | Read the [exact argument and recovery interface](../../pursue-goal/references/recovery.md). | kept | Delegated Task entry: "Read the [exact argument and recovery interface](../../pursue-goal/references/recovery.md)." |
| 21 | Stop if the host cannot verify an actual observation or exact owner state. | kept | Delegated Task entry: "Stop if the host cannot verify an actual observation or exact owner state." |
| 22 | Preserve pending operations, prior receipts and assignment history. | kept | Delegated Task entry: "Preserve pending operations, prior receipts and assignment history." |
