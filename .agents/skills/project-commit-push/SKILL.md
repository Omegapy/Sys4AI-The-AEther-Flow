---
name: project-commit-push
description: Run the project commit workflow and push its verified Git range to one user-authorized destination ref.
---

# Project commit and push

Use it when user authorizes remote delivery of selected project.
It is [project commit](../project-commit/SKILL.md) with delivery at end.

## Command

`begin --mode push --remote NAME --ref refs/heads/BRANCH`, same project and baseline, then `push`.
Exact commands and recovery: [coordinator contract](../project-commit/references/coordinator.md); research handoffs: [accepted research contract](../project-commit/references/research-intake.md).

## What script checks

Branch and destination are those selected; each outgoing source after baseline is reviewed, its knowledge steps and research gates done; selected Lean sources are in; Git LFS push is not switched off; destination really holds commit afterwards.

## What you judge

- Authority: user named remote and branch for this range, and approved any publication follow-up in it.
- Range: `push` sends everything from remote tip to current commit and does not ask; look at those commits first.
- Coverage of project-wide delivery: [Lean source selection](../project-commit/references/coordinator.md#select-project-lean-sources).
  Empty selection confirms that all Lean sources are committed.
- Open work: finish pending reviews and owner steps; reuse completed ones.
  Running documentation job holds nothing.
- Update is fast-forward, with normal Git hooks.
- Result: report ref and commit ID seen at destination.
  Rejected or unseen: keep local commits and reopen same range.
