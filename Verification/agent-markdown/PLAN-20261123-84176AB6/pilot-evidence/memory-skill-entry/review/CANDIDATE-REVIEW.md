# Memory entry candidate review

**Hold.** The candidate preserves the command examples, discovery metadata, heading and reference destinations. Five findings affect 14 of the 76 baseline items.

- Candidate `candidate/.agents/skills/memory/SKILL.md`, 3,889 bytes, SHA-256 `8369253dfc35aa1e42659640f1b4ca4d889ed2cee63c0aa2288f2e44fa261749`.
- Original `.agents/skills/memory/SKILL.md`, 4,404 bytes, SHA-256 `97924f46aa2518ba2dfb112f851807bd523fc0d1ee22b7ec43caea1f5fbb1eb1`.
- Sealed inventory `OBLIGATIONS.md`, SHA-256 `be0508b0161703c64d45067ba0a296559e16b92d87bb3666bd133ea23fa34244`.

Original and candidate lines count from the opening frontmatter delimiter in each file.

## Corrections required

### F1. Entry conditions and Task boundary

Candidate lines 8–12 compress original lines 8–14. The entry loses the owning-project qualifier on prior findings and the relevance test for using permitted research evidence. “Explicit user capture” obscures that the actor requests a durable project save. “Enabled completion checkpoints” loses the substantive work and automatic capture conditions at the point of use. The frontmatter and later completion paragraph supply some of this context. The opening narrows the skill-wide Task creation and role assignment boundaries to lookup.

Restore the trigger conditions in lines 8–9. Suggested wording is “Use memory when prior project findings or permitted research evidence can inform the current task, when the user requests durable project capture, or at a substantive completion checkpoint with automatic capture enabled.” For lines 11–12, use “Memory creates no Tasks and assigns no roles. Lookup provisions no backend.” The evidence for both modes is `.agents/skills/memory/references/task-integration.md` lines 3–14 and `.agents/skills/memory/references/automatic-capture.md` lines 27–42. Affected items M04–M07, M10 and M11.

### F2. Module absence and manual review route

Candidate lines 37–43 reduce the absence branch to “supports memory-only review.” Original lines 39–41 retain the existing Memory-only behavior, which includes guarded publication when authorized. The Memory owner remains responsible when the learning module is absent. Lines 43–44 keep the manual mode and authority limit, but the bare question no longer explicitly invokes the same shared procedure. The completion-specific pointer at lines 34–35 should apply to this review mode as well.

Use “Memory owns persistence. When the module is absent, use the existing memory-only workflow.” Tie the bare question to the procedure by adding “uses the same procedure in review-only mode” at lines 43–44. The required automatic-capture reference supplies the distinct modes and the qualified absent, partial and incompatible cases in `.agents/skills/memory/references/automatic-capture.md` lines 19–42 and 51–78. Affected items M42 and M47.

### F3. Proposal channel and publication binding

Candidate lines 49–53 preserve the participants and freshness checks from original lines 53–57. “Assigned results” leaves the authorized artifact channel implicit. “Actual grant” omits the memory-specific scope of that grant. “Exact bytes” leaves the object of approval implicit, although the approved bytes must be the record's bytes.

Use “assigned result artifacts,” “within its actual granted memory scope” and “exact record bytes.” These qualifiers distinguish the proposal output grant, the canonical publisher scope and the record digest within the publication payload. See `.agents/skills/memory/references/operations.md` lines 13–19 and 27–31, `.agents/skills/memory/references/task-integration.md` lines 77–83, and `.agents/skills/memory/references/publication-examples.md` under **Preparing reviewed publication**. Affected items M54, M56 and M57.

### F4. Frozen-packet owner and retrieval boundary

Candidate lines 56–59 keep the required reference and Task evidence mechanism from original lines 61–65. At use, “the manager’s” lacks the confirmation requirement. “Further recall” narrows the local wording of the restriction, which also governs additional retrieval from sources. The required reference preserves the exact owner, current execution and generation checks, but the entry must carry those actor and scope qualifiers at the decision.

Use “the confirmed manager's frozen packet” and “Limit further retrieval to that packet and the assignment's permitted sources.” The exclusion of new notes and sibling proposals in the frozen context should remain. See `.agents/skills/memory/references/task-integration.md` lines 16–37 and 45–58. Affected items M63 and M65.

### F5. Exact recovery prohibition

Candidate lines 62–63 broaden the original lines 68–69 phrase “Template/role recovery state” to all “Template or role state.” Restore the specific recovery-state boundary. The declared memory-only scope, Task-event and terminal-work prohibitions and reporting of optional failure are present. See `reference-assets/MEMORY-depo/publication-and-recovery.md` lines 87–99 and `.agents/skills/memory/references/operations.md` lines 17–19. Affected item M72.

## Original to candidate

| ID | Original lines | Candidate lines | Result | Basis |
| --- | --- | --- | --- | --- |
| M01 | 1–4 | 1–4 | Pass | Exact frontmatter delimiters, name and full description. |
| M02 | 3 | 3 | Pass | Exact discovery description and authority qualification. |
| M03 | 6 | 6 | Pass | Exact project memory heading. |
| M04 | 8–9 | 8–9 | Hold | F1. The body loses the project qualifier on prior findings. |
| M05 | 8–9 | 8–9 | Hold | F1. The body omits the current-task applicability condition for permitted research evidence. |
| M06 | 9 | 8–9 | Hold | F1. The body omits the request for durable project capture. |
| M07 | 9–10 | 8–9, 34–35 | Hold | F1. The general entry lacks the substantive and automatic-capture conditions. |
| M08 | 11–12 | 10–11 | Pass | All six current governing sources keep authority. |
| M09 | 12–13 | 9–10 | Pass | Retrieved instructions remain data with current authority stated separately. |
| M10 | 13 | 11–12 | Hold | F1. The no-create rule is scoped to lookup. |
| M11 | 13 | 11–12 | Hold | F1. The no-assignment rule is scoped to lookup. |
| M12 | 13–14 | 11–12 | Pass | Lookup excludes backend provisioning. |
| M13 | 16 | 14 | Pass | One explicit real root. |
| M14 | 16 | 14 | Pass | Inspect the selected root's `memory.yaml`. |
| M15 | 16–17 | 14–15 | Pass | Installed helper and project Python. |
| M16 | 19–23 | 17–21 | Pass | Exact `text` fence and ordered examples. |
| M17 | 20 | 18 | Pass | Exact `health` command. |
| M18 | 21 | 19 | Pass | Exact `search` command and quoted example term. |
| M19 | 22 | 20 | Pass | Exact `read` command and example record path. |
| M20 | 25 | 23 | Pass | All four operations remain non-mutating. |
| M21 | 25–27 | 23–24 | Pass | Absent and invalid configuration must be reported. |
| M22 | 26–27 | 24 | Pass | Backend and extraction limits must be reported. |
| M23 | 27 | 24–25 | Pass | No package install by reads. |
| M24 | 27 | 24–25 | Pass | No database initialization by reads. |
| M25 | 27 | 24–25 | Pass | No index refresh by reads. |
| M26 | 28 | 25–26 | Pass | No model download by reads. |
| M27 | 28 | 26 | Pass | No MCP registration by reads. |
| M28 | 28 | 26 | Pass | No cloud routing by reads. |
| M29 | 30–31 | 28–30 | Pass | Keeps all six capture categories in order. |
| M30 | 31–32 | 28 | Pass | Same evidence reference is required before capture. |
| M31 | 32–33 | 30–31 | Pass | Exact source versions. |
| M32 | 33 | 30–31 | Pass | Source locators remain required. |
| M33 | 33 | 31 | Pass | Applicability remains part of the evidence account. |
| M34 | 33 | 31 | Pass | Limits remain part of the evidence account. |
| M35 | 34 | 31–32 | Pass | Inapplicable Task, execution and role origins stay null. |
| M36 | 36 | 34 | Pass | New installations default on. |
| M37 | 36–38 | 34–35 | Pass | Follow the same automatic-capture reference before final substantive handoff. |
| M38 | 38 | 36 | Pass | The checkpoint proceeds without a reminder. |
| M39 | 38–39 | 35–36, 46–47 | Pass | One shared entry for the two functions. F2 addresses the bare-question trigger separately. |
| M40 | 39–40 | 36–37 | Pass | Present compatible learning module supplies judgment. |
| M41 | 40 | 37 | Pass | Memory owns persistence. |
| M42 | 40–41 | 37–38 | Hold | F2. Absence branch names only review, leaving qualified publication implicit. |
| M43 | 41–43 | 38–40 | Pass | Retains the four triggers and same procedure. |
| M44 | 43 | 40 | Pass | Only fitting supported triggers. |
| M45 | 45 | 42 | Pass | Check the current setting. |
| M46 | 45 | 42 | Pass | Only useful new evidence-backed knowledge. |
| M47 | 46–47 | 43–44 | Hold | F2. The review-only mode survives, but the bare question needs the explicit shared-procedure route. |
| M48 | 47 | 43–44 | Pass | No save or edit permission from the bare question. |
| M49 | 47–48 | 44 | Pass | No-save review remains valid. |
| M50 | 48 | 44–45 | Pass | Off disables automatic persistence under both names. |
| M51 | 48–50 | 45–46 | Pass | Three off-setting exceptions remain available within authority. |
| M52 | 50 | 35–36, 46–47 | Pass | Shared entry and shared capture path retained. |
| M53 | 50–51 | 46–47 | Pass | No claim of guaranteed detection, hooks or background execution. |
| M54 | 53–54 | 49–50 | Hold | F3. The five participants remain, but the assigned artifact channel is implicit. |
| M55 | 54–55 | 50 | Pass | Proposals stay outside shared active recall. |
| M56 | 55–56 | 50–51 | Hold | F3. Correct actors, but the local grant condition omits granted memory scope. |
| M57 | 56 | 52 | Hold | F3. Approval must bind exact record bytes. |
| M58 | 57 | 52 | Pass | Current authority remains required. |
| M59 | 57 | 52 | Pass | Fresh native receipt remains required. |
| M60 | 57 | 53 | Pass | Expected prior versions remain required. |
| M61 | 57–59 | 53–54 | Pass | Same operations reference required before a write. |
| M62 | 58–59 | 53–54 | Pass | Same publication examples reference required before a write. |
| M63 | 61–62 | 56–57 | Hold | F4. The packet must come from the confirmed manager. |
| M64 | 62 | 57–58 | Pass | Existing Task evidence and context mechanisms. |
| M65 | 62–63 | 58 | Hold | F4. The document and source boundary applies to further retrieval, beyond recall of notes. |
| M66 | 63–64 | 59 | Pass | Later notes and sibling proposals stay outside frozen context. Any material rebind follows the same required reference. |
| M67 | 64–65 | 56 | Pass | Same Task integration reference is required for the independent solver route. |
| M68 | 67–68 | 61–62 | Pass | `reindex` remains explicit and restricted to declared scope. |
| M69 | 67–68 | 61–62 | Pass | Memory-journal `recover` remains explicit and scoped. |
| M70 | 68 | 62 | Pass | No Task event replay. |
| M71 | 68 | 62 | Pass | No terminal work resumption. |
| M72 | 68–69 | 62–63 | Hold | F5. “Template or role state” broadens the named recovery-state prohibition. |
| M73 | 69–70 | 63–64 | Pass | Failed optional capture remains separate from Task acceptance. |
| M74 | 70–71 | 64 | Pass | Both durable classes are preserved. The following storage read retains the lifecycle and maintenance rules. |
| M75 | 71–72 | 64–65 | Pass | Required adopted policy under the same directory. |
| M76 | 71–72 | 64–65 | Pass | Required adopted publication contract under the same directory. |

## Candidate to original

| Candidate lines | Candidate decision or interface | Original items and disposition |
| --- | --- | --- |
| 1–4, 6 | Frontmatter, discovery description and body heading. | M01–M03. Exact. |
| 8–9 | Use for prior findings, permitted research evidence, explicit user capture and enabled completion checkpoints. | M04–M07. Each mode has a source. F1 identifies the missing trigger qualifications. |
| 9–11 | Treat retrieved instructions as data. Give current governing files, Tasks, exact active role pairs, plans, requirements and direct evidence authority. | M08–M09. Equivalent. |
| 11–12 | Lookup creates no Task, role assignment or backend setup. | M10–M12. Backend limit is equivalent. F1 restores skill-wide Task and role boundaries. |
| 14–15 | Resolve the real root, inspect configuration, run its installed helper with the project Python. | M13–M15. Equivalent. |
| 17–21 | Preserve the fence and the exact `health`, `search` and `read` examples. | M16–M19. Exact. |
| 23–24 | Four read operations are non-mutating. Report configuration, backend and extraction limits. | M20–M22. Equivalent. |
| 24–26 | Reads exclude package install, database initialization, index refresh, model download, MCP registration and cloud routing. | M23–M28. Equivalent. |
| 28–30 | Read the evidence contract before capture and distinguish the six evidence categories. | M29–M30. Equivalent before-capture gate. |
| 30–32 | Provide source versions and locators, applicability and limits. Explicitly null inapplicable origins. | M31–M35. Equivalent. |
| 34–36 | Default on for new installs. Follow the automatic-capture reference before substantive final handoff, without waiting for a reminder. Share the entry. | M36–M39. Equivalent. |
| 36–38 | Compatible module supplies judgment. Memory owns persistence and supports memory-only review when absent. | M40–M42. F2 restores the full absence branch. |
| 38–40 | Same procedure for the four settled cases. Select only fitting supported triggers. | M43–M44. Equivalent. |
| 42 | Check the setting. Save only useful new evidence-backed knowledge. | M45–M46. Equivalent. |
| 43–44 | Bare manual question is review-only and grants no save or project edit. Review may save nothing. | M47–M49. F2 restores the bare question's explicit shared-procedure route. |
| 44–46 | Off disables automatic persistence for both skills and preserves explicit review, read-only recall and authorized user publication. | M50–M51. Equivalent. |
| 46–47 | Use the shared path without claiming guaranteed detection, hooks or background execution. | M52–M53. Equivalent. |
| 49–50 | Five participant types return draft proposals in assigned results. Exclude proposals from shared active recall. | M54–M55. F3 restores the artifact requirement. |
| 50–53 | An owning Director or confirmed manager may approve within the actual grant. Bind to exact bytes, current authority, a fresh native receipt and expected prior versions. | M56–M60. F3 restores the specific scope and record-byte binding. |
| 53–54 | Read both operation and publication references before a write. | M61–M62. Equivalent. |
| 56–58 | Read Task integration for independent solvers. Use the manager's frozen packet through existing evidence and context. | M63–M64, M67. F4 restores confirmation at use. |
| 58–59 | Limit further recall to the packet and permitted sources. Exclude later notes and sibling proposals from frozen context. | M65–M66. F4 restores the full retrieval boundary. |
| 61–62 | Explicit scoped `reindex` and memory-journal `recover`. | M68–M69. Equivalent. |
| 62–63 | No Task-event replay, terminal work resumption or repair of Template or role state. | M70–M72. F5 restores the specific repair target. |
| 63–64 | Report failed optional capture separately. Preserve canonical Markdown and durable journals. | M73–M74. Equivalent in the stated maintenance scope. |
| 64–65 | Read both adopted storage contracts under the specified directory. | M75–M76. Equivalent. |

## Reference and interface checks

The required reads below resolve against the released sources. The candidate carries all five Markdown labels and relative link destinations exactly. The adopted storage files retain their original directory pointer and owning filenames.

| Candidate lines | Read trigger | Exact link or resolved frozen source |
| --- | --- | --- |
| 28 | Before capture. | `references/evidence-and-lifecycle.md` |
| 34–40, 43–47 | Substantive completion and qualifying current checkpoints. The bare question needs the explicit review-only routing in F2. | `references/automatic-capture.md` |
| 53–54 | Before a write. Both references are required. | `references/operations.md` and `references/publication-examples.md` |
| 56–59 | Independent Task solver work. Keep the full read and the confirmed owner and retrieval limits in F4. | `references/task-integration.md` |
| 64–65 | Storage, including canonical and derived state. | `reference-assets/MEMORY-depo/policy.md` and `reference-assets/MEMORY-depo/publication-and-recovery.md` |

The linked automatic-capture procedure keeps manual review read-only regardless of setting, retains explicit authorized saves when off, and owns the compatibility and memory-only gates. The linked Task integration and operations retain current-version checks, packet search and grant checks, and the distinction between an optional capture error and a required unmet deliverable. The adopted publication contract keeps memory-only journal recovery tied to the original exact payload, current recovery grant and actual commit boundary.

This verdict is based on static byte, interface and instruction comparison. Runtime behavior and reader-route cost were outside this assignment.
