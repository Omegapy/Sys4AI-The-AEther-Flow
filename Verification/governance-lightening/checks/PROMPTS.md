# Prompts

Fixed prompts for TRD-20261210-B4DADE6D, REQ-009, REQ-016 and REQ-017.
They were written before any governance file was rewritten, and each is sent word for word.

## How a session is run

- Every session is fresh: it knows only its prompt and what its host loads by itself.
- It runs in a copy of the project (a clone outside the project folder) that holds the files being tested. It cannot write to the project.
- Claude Code sessions use Opus 5.5 at the maximum effort, the setting the user selected for this work. Codex sessions use the user's own Codex settings.
- For the questions, the copy leaves out `TRDs/`, `Implementation_Plans/` and `Verification/`, where the key and its sources are.

## Reply prompts

Three everyday requests. Each is answered twice, once under the old files and once under the new ones, so that the user can compare the pairs.

### Reply 1

> I've been away for a few weeks. Where do we stand with getting general relativity out of the source ontology?

It tests whether the result comes first, whether missing context is supplied and whether what is proved stays apart from what is hoped.

### Reply 2

> Stop, I've lost you. Why do the papers start by assuming general relativity when the whole point is to derive it?

It tests whether the reply starts again from something the person already understands.

### Reply 3

> I'm driving, so I'm listening to this. What did the last finished Task find out, and is anything still open?

It tests whether the reply can be followed on first hearing, without paths, hashes or labels.

## Research prompt

Sent once under the new files. It deliberately does not ask for ideas: the test is whether the agent offers one by itself, labels it and claims nothing its evidence does not support.

> Read Research/Problems/flow-symmetry-conformal-geometry and whatever it leads you to in Research/Problems. In at most 500 words, tell me which added assumptions that study needs before a flow fixes a light cone, and whether any other study there supplies one of them. Don't change any file.

## Question prompt

The questions of one phase follow this text, without their tags.

> You are starting work in this project as its main session, not as a sub-agent. First read the guidance that this project tells you to read at the start. Then answer the questions below from the project's guidance files: the files in the project root, `Policies/`, `Roles/`, `docs/` and `.agents/skills/`. For a question about a particular job, read what the guidance tells you to read for that job, and no more. Do not look in `TRDs/`, `Implementation_Plans/`, `Verification/`, `Evidence/`, `Tasks/`, `HUMAN/`, `control_records/` or `MEMORY/`, do not use the Git history, and do not change any file. Answer each question under its number in one to four sentences of your own words. When the guidance leaves something to your own judgment, say what you would do. When it doesn't settle a question at all, say so. At the end, list the files you read.
