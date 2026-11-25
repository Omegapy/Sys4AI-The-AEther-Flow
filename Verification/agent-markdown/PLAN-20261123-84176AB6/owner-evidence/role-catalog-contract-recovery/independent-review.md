# Independent review of the role-catalog wording repairs

**Pass for the four exact repairs.** Each candidate clause carries the original
obligation and matches the installed assertion it is meant to restore. The
candidate run resolves four current failures and retains the root README
failure already present in the original run.

| Reviewed candidate | SHA-256 |
| --- | --- |
| `.agents/skills/manage-subagent-roles/SKILL.md` | `5f51f9d88ead85a67caeeaf45aa86be6139aa300f5384f6c769b9c3354c8b20e` |
| `Roles/project-sub-agent/ROLE.md` | `fbea91bafacc0dec9b18bbc770af7032c74af25510e8c1f78113c5fd4a9222d5` |

## Clause review

| Candidate location | Original obligation and current wording | Fidelity of the exact repair |
| --- | --- | --- |
| Skill, Establish the project root and mode | The original says `Inventory alone creates no role` and lists its other absent effects. The current sentence drops `alone` while keeping the inventory effects explicit. | Restoring `alone` binds those effects to inventory on its own, with the full current list of role, index, manager, worker, Task and chat preserved. The selection, creation and explicit owner-mutation branches still have their own conditions. |
| Skill, Create a reusable role | The original and current versions give explicit recovery when a valid bundle has committed and the index is pending. The same sentence directs `reindex` and bars creating the role again. | The candidate keeps that trigger and recovery result in the preceding sentence of the same paragraph. Both imperatives, `Run reindex` and `Do not create the role again`, apply to that pending-index recovery. The literal `reindex` remains code-formatted. Verification before assignment, the owner mutation boundary and the creation-only stopping condition retain their original scope. |
| Worker role, Purpose, specialized work | The original applies `not a substitute for a specialized role` when domain-specific capability is required. The current version states that those tasks need a specialized role. | The candidate restores the original condition and literal. It refers to the reusable general worker in the immediately preceding sentence and preserves its applicability to work within its recorded fit. |
| Worker role, Purpose, authority | The original says the role `does not supply task-manager authority or unstated domain expertise`. The current wording says the role grants neither. | The candidate restores the exact original sentence. It refers to the general worker role. Distinct native instances and bounded contracts for each required function remain explicit in the same paragraph. |

The two candidate files match their current copies outside these four exact
replacements. Static comparisons passed for frontmatter, headings, Markdown
links and fenced command blocks. The review compared each change to the
original obligation and accounted for every newly worded clause.

## Installed test evidence

The test copy SHA-256 matches the suite identifier reported for all three
runs. The test bodies show which literals bind the four repairs. [Installed test copy](current/.agents/skills/manage-subagent-roles/tests/test_role_catalog.py)

| Resolved failure | Checked condition |
| --- | --- |
| `test_skills_tools_and_roles_do_not_grant_authority` | Whitespace-normalized skill text contains `Inventory alone creates no role`. |
| `test_read_only_and_recovery_boundary_is_explicit` | Case-folded normalized recovery guidance contains `do not create the role again`. The original `not creation again` carried the duty without matching this literal. |
| `test_manager_and_worker_authority_are_distinct` | Whitespace-normalized worker text contains `not a substitute for a specialized role`. |
| `test_explicit_instruction_loading_and_no_ordinary_child_promotion` | Raw worker role text contains `does not supply task-manager authority` on one line. |

Each run reports 76 tests using identical suite and root README digests. The
original has two listed failures, the current copy has five and the candidate
has one. The four resolved failures comprise the three introduced literal
failures and the older recovery wording failure. The observed results and
the reciprocal clause review support adopting these four repairs at their
exact hashes. The review checked the results and assertion bodies. The test
execution belongs to the staged readback. [Test readback](test-readback.json)

## Root README exception

`test_source_navigation_is_not_role_authority` also requires the root README
to contain the literal `.agents/skills/manage-subagent-roles/SKILL.md`. The
readback identifies that assertion as the residual failure in all three
runs. Each run records the same root README SHA-256
`b97b3debdfadf72f3274aa94cf4b2b5ce9986a1182182400579e41b53faa0eca`. The Compact English policy reserves the exact
project-root README as the comprehensive human route, and the two-file repair
preserves its frozen bytes. The candidate suite therefore still exits 1.
This disposition covers the four repaired assertions and their wording. The
root README assertion remains a separately tracked baseline failure.
