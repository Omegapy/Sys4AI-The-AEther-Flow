# Current Sequence Overview reading handoff

Use the exact current binding, policy and selection supplied by the manager.
The ordered selection names the complete family. Your package preparation
and scope audit apply to the Sequence Overview at position 6.

Run the bound `operate_g3_followup_family_package.py` using
`.venv/bin/python -B` and `PYTHONPATH=tools/physics`. Pass the exact
binding JSON, selection path, and selected work ID as separate arguments.
Save the actual command, exit, stdout, stderr and parsed result in
`operator-calls/06.json` with the exact binding, position, work ID,
stable Task revision and digest. Reopen the exact returned package.

Run the bound `audit_g3_followup_reading_scope.py` with the exact binding
JSON and position `6`. Preserve its original scoped `scope-audits/06.json`
and the owner's `package-checks/06/owner-observations.json`.

Run the four installed Collaboration digest checkpoints using the exact
current binding and registered policy. Save them in the assigned root as
`board-before-start.json`, `board-before-shared-interface.json`,
`board-before-candidate.json` and `board-before-final-handoff.json`. Record
each phase, binding, revision, Task digest, command, exit, stdout, stderr,
parsed `board`, and unchanged Task readback.

Return the standard `result.json` with the assigned baseline and round.
Include the exact current package Ref in `changes` and the original native
observation, scope audit, operator call and board checks in `checks`.
For a refusal, preserve the actual command and the first unmet scope or
owner condition. The Manager reopens the eight exact carried packages
and integrates the new row into the complete ordered roster.
