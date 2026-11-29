# Delegated Task entry

Read the [Compact English policy](../../../../Policies/agent-markdown.md), [goal owner contract](../../pursue-goal/references/owner-integration.md), and [Task orchestration contract](../../agent-task/references/orchestration-contract.md). Use this route only for an active goal with a current exact mandate.

1. Reopen the approved TRD and exact executing `Implementation_Plans/<plan>/plan.json`. Record plan baseline approval and execution in separate owner operations. Select the current plan steward and retain that assignment in the host's verified evidence.
2. Reserve `task/new` with the exact new Task object, `orchestration_enabled` set to true and the executing `plan.json` as decision evidence. Dispatch through the Task owner, then reopen the generated schema-2 Task and its original create result.
3. Reserve `task/manager-reserve` with the typed `manager.reserve` event and response as the exact argument object. Bind the same executing plan reference in decision evidence, `source_refs` and `context`. Use the existing role, settings, scope, native roster and category gates.
4. Spawn the one reserved distinct native manager. Record the actual launch through `task/manager-receipt`. If launch or receipt is uncertain, reopen the original reservation and actual native roster before selecting an effect. Keep one native owner.
5. Record the exact role reads and activate through `task/manager-activate`. Reopen the activated manager's native identity, generation and sole writer. The goal manager relays steering after this point. The confirmed Task manager uses the ordinary Task owner calls for category teams and delivery.

Run each route inside `goal_owner_bridge.delegated` from a protected host. Read the [exact argument and recovery interface](../../pursue-goal/references/recovery.md). Stop if the host cannot verify an actual observation or exact owner state. Preserve pending operations, prior receipts and assignment history.
