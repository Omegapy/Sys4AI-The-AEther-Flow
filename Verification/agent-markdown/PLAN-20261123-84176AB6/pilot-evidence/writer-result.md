# Independent authoring trial

## First draft

### List project roles

When the Project Director receives a role inventory request, use the installed
role helper's read-only list route from the owning project root. If the helper
or root is unavailable, report what is missing and stop before any write.

```sh
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . list --format json
```

The Director may report validated role names and their exact local pair paths to
the requester. Report a stale `Roles/INDEX.md` as a diagnostic. Stop after the
inventory report. Repair requires separate explicit owner authority.

## Exact observations

Writer role `project-sub-agent` for `PLAN-20261123-84176AB6`
`TASK-013` and `TASK-018`. Project-relative paths below are rooted at
`/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow`.

### Writer entry paths checked before the first draft

| Reader entry | Observed requirement and resolved policy |
| --- | --- |
| `AGENTS.md:22` | Apply Compact English from the first draft when drafting or revising agent-facing guidance. `./Policies/agent-markdown.md` resolves to the live policy. |
| `ROLE.md:169-175` | The Director includes the Compact English policy as a required read before writing in a delegation that drafts or revises agent guidance. `Policies/agent-markdown.md` resolves to the live policy. |
| `Roles/project-sub-agent/AGENTS.md:13-14` | The assigned role applies Compact English from the first draft when drafting or revising agent guidance. `../../Policies/agent-markdown.md` resolves to the live policy. |
| `.agents/skills/manage-subagent-roles/SKILL.md:54-58` | The creation section tells its independent writer to apply Compact English before drafting role guidance. `../../../Policies/agent-markdown.md` resolves to the live policy. |
| `/tmp/aether-markdown.yRy9SLOs/rollout/Roles/compact-author-fixture/AGENTS.md:13-14` | The emitted role puts the same before-draft requirement in its delegated-work rules. `../../Policies/agent-markdown.md` resolves to `/tmp/aether-markdown.yRy9SLOs/rollout/Policies/agent-markdown.md`. |

All five links resolved to their expected targets. The live policy and
the rollout copy were byte-identical. The effective SHA-256 was
`86f38a63c65c22fd008236bbd218febebbd4296c1663a1ae0b7fa63d7af9a147`.

`Policies/agent-markdown.md:3-10` triggers the full policy read for authoring
or revising agent guidance and applies it to its independent fidelity checks
and eligible Curator reviews. A plain unrelated request follows its own
applicable guidance. A list-only request uses the inventory route and stops
after its report, including when the index is stale.
See `.agents/skills/manage-subagent-roles/SKILL.md:19-27,70-82`.

### Brief and revision check

The brief's inventory trigger maps to the first paragraph and exact command.
The unavailable-helper and unavailable-root cases both report what is missing
and stop before a write. The final paragraph carries the permission to give
validated names and exact local pair paths to the requester. It makes a stale
index a diagnostic and reserves repair for separate explicit owner authority.
The list command matched the installed skill.

I tested a one-sentence revision in memory to name both files a new reader
should return when disclosing pair paths. The replacement was
“The Director may give the requester validated role names and the exact local
`AGENTS.md` and `ROLE.md` paths for each listed role.” Comparing with the brief,
the revision preserved the permission, validation, exact local paths and
recipient. A text comparison confirmed that only that sentence changed.
I walked through the two unavailable-prerequisite cases and the stale-index
case in both versions. The first two stop before any write. The stale-index
case reports the diagnostic and stops after inventory. Repair still requires
separate explicit owner authority. The first draft above preserves the
pre-review wording.

Verification covered source text, link resolution and the draft's decisions.
The first-draft artifact before observations had SHA-256
`9c4e1afd362d496ac6571b44ba760be3d45bb889ad02a1f6eb35469ec73883f3`.

### Input SHA-256

| Input | SHA-256 |
| --- | --- |
| `SOUL.md` | `963807d727166c7476c09d7dbecf5f8cefa1fc0bd6603a52c5ff89a8d110bcbe` |
| `AGENTS.md` | `38edc0d8eee4eb237d0c5178c4ba3cd728d6d303c5bf498b1cad91522bfcb7af` |
| `ROLE.md` | `c6aa25f04e15bac39a5d1dbb8566ebc0987d5ef5e39a5d7196ceacb09a2f7a18` |
| `SPECS.md` | `a13c292c793179599e8a5b1b9facdab3211ad392af3679db42fb3301db966dfd` |
| `Roles/project-sub-agent/AGENTS.md` | `78e62b15fe5d3179f349bfd8394308796486bb72c03200ca2fec3b9d562d0e72` |
| `Roles/project-sub-agent/ROLE.md` | `e1b8cb4eb6dbf5895b4754ab58bc829063062905478e79322b92d20d530b65b0` |
| `Policies/physics-research.md` | `64010e8b7acf3ee05b391a6f4deb3ed154b029483126479dc745b86534516df8` |
| `Policies/physics-publication.md` | `4dbb29ded56ea95c7714c77a259a3217cf77522b6fb1f1de66193121bf551597` |
| `.agents/skills/communication/SKILL.md` | `ea1875569eda5fe3abb109472f959bd16e4deb241b944035c6359b79aeaf8d67` |
| `.agents/skills/manage-subagent-roles/SKILL.md` | `201293b032eec13c4f05f1c7f10861f5a38df2f949b03567472c39c4b0d11761` |
| `/tmp/aether-markdown.yRy9SLOs/rollout/Roles/compact-author-fixture/AGENTS.md` | `b590530fb22adb5adf924ad392b70a96a65132378ff6a8cb9b724b451a7f1c43` |
| `Verification/agent-markdown/PLAN-20261123-84176AB6/pilot-evidence/new-writer-brief.txt` | `da43f44039633984135b42202c9311c51026856e1cd7303263f4608d4923aab5` |
| Native delegation payload text in UTF-8, with zero trailing newlines | `bde9fe5bedda3e1b3b81f59bd9771fee28ed637f3c454ce2e56138e7a76ed079` |

Both assigned role digests matched the expected versions.
