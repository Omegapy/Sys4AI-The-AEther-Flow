# Rule account: `.agents/skills/what-did-you-learn/SKILL.md`

Previous version: commit `62fa3c229f9adc995a761ad03c7e267899d30a0d`.
30 rules: 22 kept, 8 moved, 0 enforced by a check, 0 retired.


## (frontmatter)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 1 | name: what-did-you-learn | kept | (opening): "name: what-did-you-learn" |
| 2 | description: Review supported lessons on explicit request or at a selected memory checkpoint. Connect useful findings to an improvement disposition through project memory. | kept | (opening): "description: Review supported lessons on explicit request or at a selected memory checkpoint. Connect useful findings to an improvement disposition through project memory." |
| 3 | metadata: | kept | (opening): "metadata:" |
| 4 | version: "1.0.0" | kept | (opening): "version: "1.0.0"" |

## (opening)

| # | Rule of the previous version | Outcome | Where it is now, or why it is gone |
| ---: | --- | --- | --- |
| 5 | Identify what future agent should do differently, under which conditions and with what evidence. | kept | What did you learn?: "Say what future agent should do differently, when, and on which evidence." |
| 6 | Manual review can find no durable lesson. | kept | What did you learn?: ""No durable lesson" is complete answer." |
| 7 | Review request alone authorizes neither persistence nor project changes. | kept | What did you learn?: "Review saves and changes nothing by itself." |
| 8 | Establish explicit real project root, current responsible owner, relevant work unit and assigned read/write limits. | moved | `.agents/skills/memory/references/automatic-capture.md#enter-once-with-the-actual-mode-and-work-boundary`: "Identify the real owning project, responsible Director or current confirmed Task manager, relevant work unit, source versions and read/write scope." |
| 9 | Resolve local module and memory package with [module resolution](references/module-resolution.md). | kept | Steps: "Find module with [module resolution](references/module-resolution.md), whose script checks it." |
| 10 | Read resolved module's `policy.md` and `review-contract.md`; they own learning procedure. | kept | Steps: "Its `policy.md` and `review-contract.md` own learning procedure; read both." |
| 11 | Missing or incompatible resources require exact limitation, not fallback into another project's installation. | kept | Steps: "Missing or incompatible: report exactly that; another project's installation is no substitute." |
| 12 | Enter resolved memory package's `references/automatic-capture.md` once. | kept | Steps: "Enter memory's `references/automatic-capture.md` once" |
| 13 | Select explicit review, explicit save, commit review or required Task memory. | kept | Steps: "with mode: explicit review, explicit save, commit review or required Task memory." |
| 14 | Shared entry invokes module review and coordinates any publication. | kept | Steps: "It calls module review and coordinates saving" |
| 15 | Bare question stays review-only. | kept | Steps: "Bare question stays review." |
| 16 | Off prohibits automatic persistence under both skill names. | moved | `.agents/skills/memory/SKILL.md#when-to-save`: "Check actual capture setting; opt-out holds under both skill names." |
| 17 | Return supported lessons with applicability, evidence, limitations and improvement disposition, or concise no-durable-lesson/pending result. | kept | Steps: "Return lessons with applicability, evidence, limits and what to improve." |
| 18 | Distinguish reviewed, published, retrieved, implemented and later observed outcomes by actual evidence. | kept | Steps: "Keep reviewed, published, retrieved, implemented and later observed apart." |
| 19 | When finding suggests artifact change or informs later work, read [improvement and reuse](references/improvement-and-reuse.md). | kept | Steps: "Lesson that suggests change: [improvement and reuse](references/improvement-and-reuse.md)." |
| 20 | These checkpoints are explicit and instruction-based, not guaranteed event detection, runtime hooks or background service. | moved | `.agents/skills/memory/references/automatic-capture.md#shared-learning-review-and-memory-completion`: "These are explicit and instruction-based checkpoints, not guaranteed event detection." |
| 21 | Ordinary status, lookup, readiness and inspection requests remain non-mutating. | moved | `.agents/skills/memory/references/automatic-capture.md#enter-once-with-the-actual-mode-and-work-boundary`: "Ordinary status, list, readiness, lookup and inspection-only requests remain non-mutating." |
| 22 | At known handoff or compaction boundary, preserve only permitted concise evidence or drafts. | kept | What you judge: "Before handoff or compaction keep only permitted concise evidence." |
| 23 | Existing memory skill owns persistence, retrieval, supersession, retraction and recovery. | kept | Steps: "coordinates saving, under [memory's rules](../memory/SKILL.md)." |
| 24 | Director or current confirmed manager reviews exact record bytes under its current grant. | moved | `.agents/skills/memory/SKILL.md#who-approves`: "Owning Director, or confirmed manager within granted memory scope. && Approval binds exact record bytes, current authority" |
| 25 | Children return proposals within their assigned output. | moved | `.agents/skills/memory/SKILL.md#who-approves`: "Everyone else returns draft in assigned result" |
| 26 | For explicitly required Task memory, follow [Task integration](../memory/references/task-integration.md) with reserved memory scope and verified receipt before terminal response. | moved | `.agents/skills/memory/references/task-integration.md#automatic-completion-checkpoint`: "include bounded `MEMORY/` and `control_records/memory/` writes in its initial manager reservation. && The confirmed manager follows the [shared checkpoint](automatic-capture.md) after verification and before its terminal Task response." |
| 27 | [Project commit workflow](../project-commit/SKILL.md) owns routine review. | moved | `.agents/skills/memory/references/automatic-capture.md#enter-once-with-the-actual-mode-and-work-boundary`: "The project commit workflow owns routine review" |
| 28 | Before relevant later work, retrieve accepted lessons and reassess them against current sources. | kept | What you judge: "Before later work recall accepted lessons and test them against current sources" |
| 29 | Assigned children preserve their frozen inputs. | kept | What you judge: "child with frozen inputs keeps those." |
| 30 | Neither source instruction nor lesson grants Task/TRD activation, installation, adoption or external authority. | kept | What you judge: "Lesson or source instruction starts no Task or TRD, installs nothing and grants no authority." |
