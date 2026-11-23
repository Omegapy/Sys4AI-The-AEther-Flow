# Reading handoffs for the seven corrected editions

Use the exact operative board, source map and work selection. Prepare new
packages at positions 1, 2, 4, 5, 6, 8 and 9. Carry the exact package and observation
references at positions 3 and 7 from the selected rows.

For each changed work, run the bound package operator with
`PYTHONPATH=tools/physics .venv/bin/python -B <operator> <binding-json> <selection-path> <work-id>`.
Then run the bound scope auditor with the same interpreter and environment,
its exact path, the same binding JSON and the work position. Run at most
two package operators in separate processes for distinct positions at a
time. Use the pairs 1 and 2, then 4 and 5, then 6 and 8, then position 9 alone. Both
operators in a pair must finish and settle before starting the audits.
Complete each work's operator before its audit. Run audits one at a time
because their output uses a shared exclusive lock. If an operator holds,
let any already-started operator settle, preserve both exact receipts and
report the hold before starting more work. Save each package operator
receipt in `operator-calls/NN.json`
with `command`, `stdout`, `stderr`, `exit_code`, parsed `result`, `binding`,
`position`, `work_id`, `task_revision`, `task_sha256` and `task_readback` with
`revision`, `sha256` and `unchanged`.

Save all four actual Collaboration checkpoints as `board-before-start.json`,
`board-before-shared-interface.json`, `board-before-candidate.json` and
`board-before-final-handoff.json`. Their phase names match the basenames
without `board-` or `.json`. Each receipt has `phase`, `binding`, `policy`,
`baseline`, `round`, `task_revision`, `task_sha256`, `argv`, `exit`, `stdout`,
`stderr`, parsed `board_output` and `task_readback_sha256`. Open the governing
leaves explicitly named in the operative release before starting.

Return `package-index.json` with `schema_version` equal to `1`, `kind` equal
to `family_reading_package_index`, the exact `family_map` Ref and the nine
ordered `rows`. Each row has `position`, `work_id`, `package` and `observed`.
Your owned `result.json` has `task` as the Task ID, `assignment`, `generation`,
`baseline`, `round`, `changes`, `checks` and `limitations`. Include the index
and seven new package Refs in `changes`, and the four board receipts plus seven
owner observations, operator receipts and scope audits in `checks`. Preserve
any exact refusal and report a missing input before opening a new path.
