# Maintain the To-TRD examples

Before drafting or revising agent-facing examples, read the complete
`Policies/agent-markdown.md` from the project root at the version supplied for
the assignment. Keep example dialogue illustrative. Ground execution evidence
in observed runs and consent in the current user's actual instructions.

1. Start only when the user explicitly invokes `$to-trd` or asks to use the
   named skill. Limit its effect to the requested local document work. Planning,
   Task creation or execution, implementation and external action require
   separate authority.
2. If an unresolved decision affects the requirements or authority, ask one
   focused question in the live conversation and end the turn without writing
   or updating a TRD. Wait for the actual answer or an explicit change of mode.
   If the user explicitly requests an incomplete draft, save supported intent
   and requirements in `draft` with declarative gaps under `Not yet specified`.
   If follow-ups are prohibited, state the unresolved limits and save an
   incomplete draft only with explicit write authority. Resume stays read-only
   until the user explicitly requests a save.
3. Set `trd_done` only after explicit user approval of the exact current
   revision. Check that the current hash identifies the approved content.
   Require at least one valid requirement, `None.` in `Open questions` and
   `Not yet specified`, and no unconfirmed assumptions. A title or
   approval-bearing content update returns a completed TRD to `draft`.
