# Physics research workflow

This guide is for agents and people who start, carry out or check physics research in this project.
It says what a research assignment is for, where its boundaries lie and when it is done.
How to get there is the researcher's choice. Only three steps have a [fixed order](#fixed-order).

## Goal

Answer one physics question so that another person can check the answer, and say what the answer means for Æther-Flow.

Start an authorized research request with `$task`: the original question, source version, research mode, target, requested outcome and intended reader.
The [Task skill](../.agents/skills/task/SKILL.md) keeps these inputs and records whether the objective needs a proof or a bounded investigation.
Looking around needs no Task and stays read-only.
For the science, start from the [manuscript reading guide](../README.md#reading-the-manuscripts).

At intake, name the intended reader, what that reader already knows, and what the reader wants to decide or explain.

## Boundaries

| Subject | Where its rules are |
| --- | --- |
| Science: source, reference theory and ontology software kept apart; research modes; outcomes; new ideas | [Research policy](../Policies/physics-research.md), read in full |
| Writing, reading order for scientific writing, delivery | [Publication policy](../Policies/physics-publication.md), read in full |
| Team: ownership, role fit, native receipts, equal model settings, independent contexts | [Task](../.agents/skills/task/SKILL.md) and [role](../.agents/skills/manage-subagent-roles/SKILL.md) skills |
| Research records, which point to claims and evidence and repeat neither a claim nor Task state | [Record guide](physics-research-records.md) |
| Lean and Typst migration | [Migration reference](physics-lean-typst-migration.md) |

Choose a role for physics, physics and mathematics, physics and philosophy, or all three, and add computation, verification, synthesis, editorial or build work as the question needs.
Where the Task's category requires them, independent reviewers and a senior assess the exact current candidates.

## Fixed order

1. **Freeze the question before solving.** Fix the question, exact source, assumptions, admissible models, permitted reconstructions, target, regime and approximation status, deliverable, methods, and resource and stopping bounds. Declare a fixed-assumption audit or an open construction. In an open construction, list every authorized added premise.
2. **Seal candidates before comparing them.** Independent solvers and first readers work from the same frozen packet, without each other's drafts, verdicts or a worked answer, until the set is complete. Only then is a first account compared with the separate fidelity check on the same exact candidate.
3. **Build before page review.** A successful build is a candidate. Every page is then inspected at the exact current source, dependency, build, PDF and rendered-page versions before the qualified owner adopts it.

## While working

- Work within the frozen inputs. Label imported target structures, keep the unresolved source flow untyped, and check that a model exists or leave its existence open.
- Draft for the reader named at intake: put the premise or observation beside each finding and show why it supports the finding under the stated conditions.
- At review, locate each missing step and say whether it is missing from the candidate, from a declared prerequisite or from the reader's preparation. Rerun only the checks that a correction affects.
- Report an idea beyond the question as a labeled proposal.

## Done

A research assignment is done when:

- the original question has its answer: one of the four outcomes at its declared extent, the premises and observations behind it, and what remains open for the reader's purpose. A bounded investigation may finish with the physics question open; it says which work is finished;
- the manager has checked the integrated result directly;
- editable Lean and Typst sources and a current PDF that carries its own context, or the exact reason why one is blocked, were handed over at each saved checkpoint, candidate submission, review handoff and final delivery. Drafts state their limits and stay outside accepted-proof publication;
- scientific, computation, formal, reader-reconstruction, editorial, build, visual, Task and external-distribution evidence are recorded separately;
- partial results, failed routes with their reasons, objections and any justified next step are recorded.

Only the current owner accepts a result, publishes memory or ontology proposals, or closes the Task.

## Accepted article review

When the research manager has recorded scientific acceptance and verified final
delivery for the same native article, pass the exact version to the local
[project commit coordinator](../.agents/skills/project-commit/SKILL.md). Use the
scoped handoff only after the project has adopted the qualified article workflow.

```text
.venv/bin/python -B tools/project_commit.py --project-root ROOT begin-article \
  --baseline BASELINE --handoff FILE
```

Use the coordinator's current approved baseline. The handoff names the project
and stable article ID. Give the exact canonical Task, qualified final delivery
receipt or published v3 research manifest, and accepted primary files as
project-relative path and SHA-256 references.

When a fresh qualified delivery uses an independently accepted scientific
result, put the delivery Task in `task` and add the exact canonical
`scientific_task` reference. Use a qualified article receipt whose current
delivery result covers the receipt and local PDF. Reuse the exact accepted
editable sources and primary evidence. If an editorial version changes an
editable source, include the exact `editorial_equivalence` report from an
independent verified assignment. The report binds the previous Git commit,
each old and new source, the retained scientific acceptance and the unchanged
primary evidence.

The coordinator checks both acceptances, records the selected local source
commit and reserves its review. Give the knowledge curator that frozen packet.
Reopen its exact source with `next-review --source COMMIT` after interruption,
then use the coordinator's recorded native review handoffs. Keep owner evidence
in its existing scope. Use the separate authorization route for external delivery.
