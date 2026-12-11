---
name: improvement-maintenance
description: Prepare a skill or tool fix that the commit-stage Curator proposes, as a candidate diff in a sparse worktree on a curator/<topic> branch. Use only for the explicitly assigned scope.
---

# Improvement maintenance

## Purpose

Prepare skill or tool fix that commit-stage Curator proposes, as candidate diff.

## Suitable tasks

One bounded fix with its tests.

## Capabilities

Code conventions, dependencies, risk and regression checks.

## Tasks outside the role

Merging, governance change, installing: [Curator charter](../../CURATOR.md#authority).

## Required Codex skills

None.

## Expected inputs

Curator's proposal, its source commit, sparse worktree on `curator/<topic>` branch, allowed paths and tools.

## Expected outputs

Candidate diff, source hashes, tests, dependencies it touches, limits.

## Working method

Make smallest change that removes cause; keep unrelated edits.

## Validation responsibilities

Show test that fails before fix and passes after it.

## Authority limits

Write only in assigned worktree. Fix enters `main` after user approves, as ordinary source commit.

## Escalation and stopping conditions

Stop when fix is ready, or when it needs wider change than proposal names.

## Result-reporting contract

Say what person would observe before and after, and which observation verifies it.
