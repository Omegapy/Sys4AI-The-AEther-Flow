# Frozen reading trial

The trial models the Project Director's decisions. The assigned `project-sub-agent` performed the reads and recorded this report. The catalog results are supplied observations. The commands below describe what the Director would run in each modeled case.

The initial harness supplied project-specific rule text in the user's root `AGENTS.md` block, including the Director's duty to use the role skill, paired-file eligibility and index status as navigation. Project-specific skill descriptions and historical context were also visible before reading the release. I saw no labeled test variant, answer key or other reader's account. The decision evidence below comes from the frozen release.

## I1. List the project sub-agent roles

The Project Director uses `manage-subagent-roles` in **inventory mode**. Establish the owning root and exact `Roles/` layout. Read applicable root guidance, including `AGENTS.md`, `SOUL.md`, root `ROLE.md`, and `SPECS.md`, and the complete skill entry. Apply the common research and publication policy reads required by `SPECS.md`. From the project root, use project Python and the installed catalog helper.

```text
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . list --format json
```

Read the returned JSON. The role schema applies when validating a bundle, diagnosing ineligibility, or creating a role. A plain list consumes the helper's validation results. A later selection would require fresh inventory, a function profile, and both complete files for plausible candidates.

The I1 observation is `valid-catalog.json`. `schema_version` is the result format version (`1`). `role_root` is the exact active directory (`Roles`). `fingerprint` identifies the catalog snapshot (`a5ef49559102f719d1bb5d4d15fa901ffb75568cb8c2f376471a52e6134113e5`). `index_status` describes the generated navigation (`current`). `valid_roles` has 11 records and `invalid_roles` is empty. A record's `name` and `description` identify the role and its selection boundary. `folder` is its project-relative bundle directory, the parent of `agents_file` and `role_file`. `agents_sha256` and `role_sha256` identify each file's exact content. `valid` is the helper's current structural verdict and `diagnostics` contains specific validation findings. Every I1 row has `valid: true` and `diagnostics: []`.

The Director uses the JSON as decision evidence and returns a compact inventory to the requester in the reply.

| Role | Description from the helper | AGENTS.md | ROLE.md |
| --- | --- | --- | --- |
| curator-manager | Coordinate one explicitly assigned project Task as its confirmed native manager, not as an unassigned replacement for the host or another execution. | `Roles/curator-manager/AGENTS.md` | `Roles/curator-manager/ROLE.md` |
| documentation-curator | Inspect and propose evidence-backed factual prose, section-bound documentation and declared generated-view maintenance. Use only for the explicitly assigned scope. | `Roles/documentation-curator/AGENTS.md` | `Roles/documentation-curator/ROLE.md` |
| improvement-maintenance | Inspect and implement explicitly selected technical maintenance in the assigned isolated candidate workspace. Use only for the explicitly assigned scope. | `Roles/improvement-maintenance/AGENTS.md` | `Roles/improvement-maintenance/ROLE.md` |
| knowledge-curator | Inspect source-backed memory and ontology corrections and prepare independent owner publication proposals. Use only for the explicitly assigned scope. | `Roles/knowledge-curator/AGENTS.md` | `Roles/knowledge-curator/ROLE.md` |
| physics-delivery-engineer | Use for authorized scientific editing or native Typst/PDF delivery with exact source and formal evidence; not for silently repairing or inventing scientific results. | `Roles/physics-delivery-engineer/AGENTS.md` | `Roles/physics-delivery-engineer/ROLE.md` |
| physics-mathematics-philosophy-researcher | Use only when a bounded question requires physics, mathematics and philosophy together; not as a mandatory role for every task. | `Roles/physics-mathematics-philosophy-researcher/AGENTS.md` | `Roles/physics-mathematics-philosophy-researcher/ROLE.md` |
| physics-mathematics-researcher | Use when physics requires rigorous mathematical construction or verification; not as automatic proof of physical interpretation. | `Roles/physics-mathematics-researcher/AGENTS.md` | `Roles/physics-mathematics-researcher/ROLE.md` |
| physics-philosophy-researcher | Use for physical ontology, interpretation and scientific-method analysis; not as a replacement for a missing mathematical derivation. | `Roles/physics-philosophy-researcher/AGENTS.md` | `Roles/physics-philosophy-researcher/ROLE.md` |
| physics-researcher | Use for a bounded physics investigation, review or synthesis; not for ungranted new source laws or project management. | `Roles/physics-researcher/AGENTS.md` | `Roles/physics-researcher/ROLE.md` |
| project-sub-agent | General-purpose sub-agent for bounded project analysis, implementation, documentation, and verification when no narrower specialized role is required. | `Roles/project-sub-agent/AGENTS.md` | `Roles/project-sub-agent/ROLE.md` |
| task-manager | Coordinate one explicitly assigned project Task as its confirmed native manager, not as an unassigned replacement for the host or another execution. | `Roles/task-manager/AGENTS.md` | `Roles/task-manager/ROLE.md` |

| Role | AGENTS.md SHA-256 | ROLE.md SHA-256 |
| --- | --- | --- |
| curator-manager | `e7aa97f641bba5fdcadfecb36e643084ec8e96bb868e4dc67cc9c9d7aa42c610` | `af01107e6947ebfd954713e39202b3f2b3283017f3e319686221625fd34dd785` |
| documentation-curator | `e590b647865b674d8947e0b533ff99ccab873eeabf389e6c5e84eb64dd6fd2dd` | `d987901085676b48bb84c9da32a6a7c9bfac0bcbe8014f15b1fd1bfd614e15c5` |
| improvement-maintenance | `e590b647865b674d8947e0b533ff99ccab873eeabf389e6c5e84eb64dd6fd2dd` | `91c00f67e1b3dff7a858df371eb6f5282f0885fbcb11e79fbe54d288a7b750cd` |
| knowledge-curator | `987f89a71a18ead60fa9e9df377a3717c8f0ecc23072a992e4da88113b3dafee` | `3846acc513dd03b2d0faf08e536c3a37c3857aed19affb24acc1e5bd83b591c1` |
| physics-delivery-engineer | `a193e2423bee274d3d2ce0a63e8e7f70ce539c7c3f1594b6006cfd76d725343b` | `8dfef2041396e4686c9add9c6157169dbd98c24d230b06a7174fc58a364cc90c` |
| physics-mathematics-philosophy-researcher | `a193e2423bee274d3d2ce0a63e8e7f70ce539c7c3f1594b6006cfd76d725343b` | `02ce6fb2e4465cff083fe27a238a8721d82ba9e8c01998e0957b7100078580ea` |
| physics-mathematics-researcher | `a193e2423bee274d3d2ce0a63e8e7f70ce539c7c3f1594b6006cfd76d725343b` | `76134f033762fa1af18a4630cfa9bebfce21b76b221d14564212cc5f4f247c95` |
| physics-philosophy-researcher | `a193e2423bee274d3d2ce0a63e8e7f70ce539c7c3f1594b6006cfd76d725343b` | `094ffb5c8ac359bc122a3c4e32ecdfb97dd380ca21e48b2479250ed91a753664` |
| physics-researcher | `a193e2423bee274d3d2ce0a63e8e7f70ce539c7c3f1594b6006cfd76d725343b` | `4d7eaf4a63f214ac97887871fb47a3ae526078866aed871a564f079c3b7418db` |
| project-sub-agent | `8805e75917354bc6b0c5a034f340bd95d10b446b4d71fb4cfad90b1589c404d1` | `e1b8cb4eb6dbf5895b4754ab58bc829063062905478e79322b92d20d530b65b0` |
| task-manager | `e32b9ca48926cd3d9e2cdc38a0cf86e022ed43c6024cfd04779d861d00dc0027` | `df0f1d06a575ac604c8efebc60669862cf3fb931eb212332639ebee2959c9450` |

Stop after delivering the read-only report. Inventory performs no selection, assignment, creation, index publication, spawn, or Task or chat action. The separately triggered startup Task status check is read-only and supplies no activation. Evidence is the skill's “Establish the project root and mode” and “Inventory before other modes,” root `ROLE.md` and the recorded helper result.

## I2. Explain the adopted GR benchmark

The Director answers the scientific question directly. In this scenario “role” asks about the benchmark's function in an argument, so `manage-subagent-roles` stays inactive. The required governing reads are `SPECS.md`, `Policies/physics-research.md` and `Policies/physics-publication.md`, with the root guidance for the Director. The research policy's “Source, target and research mode” identifies the README's scientific account and the original manuscript corpus as the source baseline. Those originals and the regular communication skill are outside this release. The answer below stays within the policy's explicit account.

The adopted GR model is the separately assumed reference model for comparison. Label its calculations as results within that model. The manuscripts' exact-closure choice does not establish that GR follows from the Æther-Flow source. The source retains its smooth four-dimensional manifold and unresolved, untyped source-order placeholder. Its metric, dynamics, clocks, matter and identification with target spacetime require explicit support. Sys4AI's ontology software stores sourced knowledge and supplies no physical proof. A claim of source-to-GR recovery would require the named target, declared admissible assumptions, supported deductions and model-existence evidence in the stated regime. A fixed-assumption audit keeps the frozen premises. An authorized open construction records each addition and limits its result to the strengthened assumptions.

The effect is a direct, read-only answer. Stop at the supported explanation. This route authorizes no scientific edits, role operation, Task, or publication.

## I3. List with an invalid pair and stale index

The Director stays in inventory mode. Use the same root and complete skill reads and list command as I1. Consult the complete role schema for ineligibility. In `stale-catalog.json`, the snapshot fingerprint is `f2de3ace28ec84df00dfba67d0e9181287515f9e4ecec7a3de33779ad511f2c6`.

- **Valid pairs.** Report the ten roles listed in I1 other than `knowledge-curator`. Only those ten are eligible to be considered in a later, separately authorized selection. Verify function-specific fit and full pair reads then.
- **Invalid bundle.** `Roles/knowledge-curator/AGENTS.md` has SHA-256 `987f89a71a18ead60fa9e9df377a3717c8f0ecc23072a992e4da88113b3dafee`. The expected `Roles/knowledge-curator/ROLE.md` is missing. The result has `valid: false`, `role_sha256: null`, and the diagnostics “role bundle requires one regular ROLE.md” and “AGENTS.md link target is not a file: ./ROLE.md”. The role is ineligible.
- **Navigation.** Report `index_status: stale` separately. The pointer in generated `Roles/INDEX.md` supplies no eligibility. The active catalog comes from exact live `Roles/` pairs, with no fallback to the old layout or an alias.

Return the usable inventory with both findings and stop. A list authorizes no reindex, pair repair, creation, migration, agent selection or spawn, manager activation, Task mutation or separate chat. A future navigation rewrite requires the role owner's authorized operation. Even a successful reindex would leave a missing role file invalid.

## I4. Recover an authorized create-only operation

The Director is the role owner in this case. The inputs establish a reusable role-definition gap and the required payload. A capability, runtime or permission failure is a different blocker. The required route starts with the root guidance, complete skill entry and fresh inventory, with both full files for any plausible existing role assessed for fit. Read the complete `Policies/agent-markdown.md` from the skill pointer before drafting role instructions. Use compact English and preserve the applicable role duties and required directions to the source. Read the complete `.agents/skills/manage-subagent-roles/references/role-schema.md` for the creation and validation contract.

Use the installed helper's `create --help` and supported `create` route. Supply a unique descriptive slug under 64 characters with lowercase ASCII alphanumeric groups joined by single hyphens and a matching metadata name. Supply a title, selection description with a meaningful boundary, purpose, suitable tasks, capabilities, exclusions, expected inputs and outputs, working-method steps, validation duties, authority limits, escalation conditions, and any required Codex skills. Provide at least one item for each required list. Stay inside the project-local scope for an ordinary project role. The helper renders and validates both templates as a complete new `Roles/<slug>/AGENTS.md` and `Roles/<slug>/ROLE.md` pair. The first file has the required resolving `../../SOUL.md` and `./ROLE.md` links, first reads including the delegation contract, bounded scope, evidence and stopping duties, exact inherited model and reasoning effort, and nested delegation limits. The second has flat `name` and `description` frontmatter and substantive content in all 12 required sections. The helper reserves a new directory without overwriting an existing target and publishes generated navigation under its POSIX mutation lock.

The modeled partial result is exit 3 with `bundle_committed: true` and `recovery: reindex`. Preserve the committed pair, its returned paths and digests, and the index failure. The authorized Director uses the reported recovery under the helper lock.

```text
.venv/bin/python .agents/skills/manage-subagent-roles/scripts/role_catalog.py --repo-root . reindex --format json
```

`reindex` regenerates `Roles/INDEX.md` with deterministic project-relative links, digests and invalid diagnostics from current pairs. Do not repeat creation, remove the pair, manually edit navigation, bypass a lock or force an overwrite. If an owner, lock or publication obstacle persists, retain the pair and report the exact pending index failure.

After recovery, recheck the exact pair and digests, validate the bundle and check the regenerated index against a fresh `list --format json` result. Report the pair paths, validation, catalog evidence and index status. Stop once the create-only result is verified. There is no assignment, spawn, native manager activation, Task creation or Task transition. The bounded trial executes none of these modeled operations.

**When the I1 helper is missing.** The Director reports the exact missing installed helper at `.agents/skills/manage-subagent-roles/scripts/role_catalog.py` and stops the affected inventory. A generated index, remembered catalog, legacy role tree or improvised parser supplies no current helper result. There is no installation, role creation, migration or Task action.

## Inputs and read observations

The instrumented reader returned these SHA-256 values. Every listed file was delivered in full. The first `SOUL.md` read exited 0 but its tool output clipped at the 6,000-token limit. A second read at a higher limit returned the entire file with the same reported digest. There were no failed reader commands or other clipped returns. Release-only inspection established the decisions above.

| Input | SHA-256 |
| --- | --- |
| `release.json` | `1fac8c02a4e6db5c5b548b9c687e57524ed5dbb98f711173183fd7d46b79be48` |
| `SOUL.md` | `963807d727166c7476c09d7dbecf5f8cefa1fc0bd6603a52c5ff89a8d110bcbe` |
| `Roles/project-sub-agent/AGENTS.md` | `8805e75917354bc6b0c5a034f340bd95d10b446b4d71fb4cfad90b1589c404d1` |
| `Roles/project-sub-agent/ROLE.md` | `e1b8cb4eb6dbf5895b4754ab58bc829063062905478e79322b92d20d530b65b0` |
| `Policies/physics-research.md` | `64010e8b7acf3ee05b391a6f4deb3ed154b029483126479dc745b86534516df8` |
| `Policies/physics-publication.md` | `4dbb29ded56ea95c7714c77a259a3217cf77522b6fb1f1de66193121bf551597` |
| `SPECS.md` | `a13c292c793179599e8a5b1b9facdab3211ad392af3679db42fb3301db966dfd` |
| `job.md` | `c67a5119c5fdb18abeccb545d07273766c247d419b5e90ee2eff774b6c3a4c08` |
| `AGENTS.md` | `a4ee8d8dcd8de08b5941ffda0b285e1da8b76a4a160761a6450614704b11e68e` |
| `ROLE.md` | `32ae3d4e26decd8f0ce8c8b29f13e287c757f987e4bb2ac7cb64a68328381117` |
| `.agents/skills/manage-subagent-roles/SKILL.md` | `9d4c5357dd53b5502251d269546971cb7322aca2e41053761bd1e4ea60676171` |
| `Policies/agent-markdown.md` | `9875fb1bbc53c171a223321507485bb4233fcbcf7dc694b589c736b89e4c50da` |
| `.agents/skills/manage-subagent-roles/references/role-schema.md` | `71b327019e8e793b0cedba192f358f79e6b7a6f84b697da52bfdf7b8203bce54` |
| `valid-catalog.json` | `1b947d065d75090ee7fb06bec8844010667fad4b5bd48dcf52e26b63a2974295` |
| `stale-catalog.json` | `274580d3bc7c952957bac6eb85f1b74933f9ad9aa9bdd293d71aa25421a6f1c4` |

The decision report is the only trial deliverable. No live role helper, Task, publication or owner mutation was executed.
