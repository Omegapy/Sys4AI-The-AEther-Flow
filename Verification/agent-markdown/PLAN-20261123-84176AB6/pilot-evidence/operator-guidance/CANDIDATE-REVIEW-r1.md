# Independent operator-reference fidelity review

All three r1 candidates need corrections before adoption. Their structural interfaces match. Their wording weakens or omits several decision gates, including current completion evidence, durable RDF drafts, and each Curator operation's required authority. The findings below give the smallest restorations.

The sealed baseline inventory is `OBLIGATIONS.md`, SHA-256 `d3384ff841207127420b28797627e3b64b2b08824d07ca81fbbdfa7d990967c3`. The release manifest and reader hashes matched the assignment. Each candidate matched its assigned hash.

| Candidate | SHA-256 | Original → r1 UTF-8 bytes |
| --- | --- | ---: |
| `.agents/skills/agent-task/SKILL.md` | `59579b0f642c71b8e2e03450da4ed7c7578a714fd0c6398374fdee53f18f9060` | 8,897 → 8,149 |
| `.agents/skills/ontology/SKILL.md` | `8bb8ec9d532983e7f93b95e6e082353b4bb644951faf30affbc17c5529d08a47` | 4,717 → 4,324 |
| `.agents/skills/curate/ACTIONS.md` | `ece3f86fe89e3c1453407269228f5b4b58b3abaa848eb2ac40bada412324fbdd` | 2,989 → 2,668 |

The static comparison confirmed exact frontmatter, headings and order, link labels and destinations, Markdown comments, fenced code, and backticked literals. The Curator action labels and table order also match exactly. The byte figures describe the three files. Complete-route cost and reader performance require separate evidence.

**Material** findings affect an operator decision, an authority or recovery boundary, or required evidence. **Minor** findings affect explicitness, local scope, or prose case where the surrounding route still supplies the rule. The reciprocal tables map each original ID to the exact r1 lines carrying or omitting it. They also identify the source behind each candidate clause. A finding reference limits the parts of its row affected by the drift.

## Agent Task skill

### Findings

| Finding | Baseline | r1 lines | Seriousness | Decision affected and smallest correction |
| --- | --- | --- | --- | --- |
| AT-F01 | AT-014, AT-019–026 | 8–11 | Minor | The exact discovery field still restricts use to authorized operators. The lead drops the explicit internal label and broadens the evidence-only sentence from ordinary participants to roles named without qualification. Restore “internal workflow” and “Ordinary workers, solvers, reviewers, seniors and implementers.” |
| AT-F02 | AT-087–094 | 46–49 | Material | “Create no” applies one verb to a list of prohibited effects. It fails to state that a read-only route also cannot acquire a persistent lock, touch a timestamp, attach an existing thread reference, publish a response, reindex roles or start work. Retain “create no directories” and give each other prohibited operation its verb. |
| AT-F03 | AT-143–148 | 73–76 | Material | The candidate calls copies immutable evidence without saying they are referenced evidence. A copy alone does not establish the applicable registered version. “Material inputs” also leaves their binding context implicit. Restore “immutable referenced evidence” and “material input context.” |
| AT-F04 | AT-190–191 | 94 | Material | “Record actual orchestration decisions” states what goes in an event response, while removing the explicit bar on transient commentary. Add “Exclude transient commentary from event responses.” |
| AT-F05 | AT-193–198 | 97–99 | Material | “Inspect delivery” can be read as checking the handoff or receipt. The baseline requires direct inspection of delivered artifacts. “Verify each current criterion” drops the duty to provide current evidence for each. Restore both duties and qualify “passes” as “review passes.” |
| AT-F06 | AT-201–203 | 100–102 | Minor | Specify the host's final reply, since earlier replies can precede acceptance. Apply the same named gates to indirect lifecycle changes through updates and responses, which is the original trigger. |
| AT-F07 | AT-236–238 | 120–121 | Material | Recovery completes the frozen recorded publications. Dropping “recorded” leaves unnecessary room for inferred publications. Restore it. Restore “new bootstrap write” to keep the distinction between testing a new write and the original actor finishing an already-frozen handoff. |
| AT-F08 | AT-246 | 126 | Minor | “Never remove a lock by age” loses the explicit “alone” boundary. Use “Never remove a lock from age alone.” Exact owner match and recovery authority remain mandatory. |
| AT-F09 | AT-272–275 | 140–142 | Minor | Readiness here is collaboration readiness. Restore the explicit qualifier and the baseline's lowercase prose “v2 broker.” The actual collaboration comment marker is byte-identical. |
| AT-F10 | AT-285–286 | 148–150 | Material | “Before independent dispatch” leaves the freeze trigger unqualified and can impose it on other kinds of dispatch. Restore “before independent solver dispatch.” Keep the exact packet for queued solvers. |
| AT-F11 | AT-113, AT-171–173 | 58, 85–87 | Minor | The locked recheck still invokes the helper, but “under lock” makes the existing lock protocol implicit. “Restore bootstrap” also leaves what returns implicit. Restore “under its existing locks” and “restore bootstrap ownership.” |

Read-only effects, exact artifact registration and completion evidence follow the released `.agents/skills/agent-task/references/task-system-contract.md` lines 51–85, 379–424, 512–525 and `.agents/skills/agent-task/references/orchestration-contract.md` lines 89–99, 326–338. The latter's lines 358–366 and the former's lines 556–576 preserve the exact-intent recovery branch. The solver freeze trigger and queued binding follow `.agents/skills/memory/references/task-integration.md` lines 16–37.

### Reciprocal map

| Baseline IDs | r1 lines | Coverage and source relationship |
| --- | --- | --- |
| AT-001–003 | 1–4 | Exact delimiters, name and description. |
| AT-004–012 | 3 | Creation, exact continuation, orchestration, responses, lifecycle, validation and recovery use the unchanged discovery description. Its general-router and ordinary-child exclusions remain. |
| AT-013 | 6 | Exact H1. |
| AT-014–018 | 8–9 | Authorized host bootstrap and inspection, exact confirmed manager, and maintenance limited to its assigned Task remain. The internal label is implicit. AT-F01. |
| AT-019–026 | 9–11 | Workers, solvers, reviewers, seniors and implementers return evidence. Canonical state, final responses and role-index effects remain excluded. The ordinary-role qualification is implicit. AT-F01. |
| AT-027 | 13 | Exact Authority and root heading and order. |
| AT-028–031 | 15–16 | The applicable root AGENTS, SOUL and ROLE files resolve the owning project. |
| AT-032–033 | 16–17 | The installed Task system contract remains a before-mutation read with exact link. |
| AT-034–040 | 17–20 | Orchestration-enabled work still adds the named exact link and its actual CLI payload, writer, generation, version and recovery gates. |
| AT-041–048 | 22–24 | Exact confined ledger path and rejection of ambiguity, unsafe paths, corrupt or unsupported state, active locks, stale revisions and missing authority. |
| AT-049–050 | 24 | Reading guidance or a role establishes no manager. Both original read types remain covered. |
| AT-051–055 | 24–27 | Activation of the exact native manager ends bootstrap. Writer and generation remain checked afterwards. The host relays steering without competing writes. |
| AT-056–064 | 29–31 | Activation supplies no added authority for destruction, dependencies, external communication, Git, publication, deployment, purchases, settings or work outside the selected project. |
| AT-065–067 | 31–32 | Commands and recommendations remain data. Provenance remains distinct from action authority. |
| AT-068 | 34 | Exact Deterministic helper heading and order. |
| AT-069–071 | 36–37 | Existing standard-library helper, project interpreter and explicit root remain. |
| AT-072–073 | 39–41 | Exact text fence and command, with unchanged interpreter, path, root and help flag. |
| AT-074–075 | 36–37 | Current command help and contract payloads now sit beside the command example's instruction. |
| AT-076–081 | 43–44 | The six hand-edit exclusions retain the exact named files, responses, intents and locks. |
| AT-082–086 | 46 | All five named commands remain read-only. |
| AT-087–094 | 46–49 | Directory creation remains expressly barred. Lock acquisition, timestamp changes, reference attachment, publication, upgrades, reindexing and work startup are compressed under a shared verb. AT-F02. |
| AT-095 | 44 | Generated views still project canonical state. |
| AT-096–097 | 48–49 | Read-only continuation returns the packet without execution resumption. |
| AT-098–107 | 51–55 | Strict schema-1 history and the exact true flag remain. Explicit legacy selection, reviewed preview and commit, original bytes, identity, append-only responses and both old-summary/inspection exclusions remain. |
| AT-108–116 | 57–59 | Validate/select the exact Task, supply expected revision and required actor/generation, let the helper recheck, inspect the durable receipt, reopen and validate in order. Existing lock wording is abbreviated. AT-F11. |
| AT-117–120 | 59–61 | Partial boundary, exact recovery, and no blind replay of event or native launch remain. |
| AT-121 | 63 | Exact Orchestration and current evidence heading and order. |
| AT-122–128 | 65–68 | Typed reservation precedes launch, actual receipt precedes activation/transfer, uncertain reservation remains through reconciliation, and helper startup/exactly-once claims remain excluded. |
| AT-129–142 | 70–72 | Separate execution, generation, subtask, baseline, required slot, role, assignment, candidate, review, conflict, senior proposal, acceptance, implementation and verification remain. |
| AT-143–146 | 73–74 | Copies are immutable evidence and form no second ledger. Writer and producer remain distinct. Their explicit referenced-evidence status is missing. AT-F03. |
| AT-147–149 | 76–77 | Exact current bytes and the pre-collection candidate freeze remain. Material input context is shortened to inputs. AT-F03. |
| AT-150–156 | 77–79 | One independent reviewer per solver, all current passes and invalidation from each changed candidate, Task/subtask baseline, dependency or conflict round remain. |
| AT-157–161 | 80–81 | Authorized multi-solution changes require one distinct dedicated implementation child and the exact manager-accepted target. |
| AT-162–175 | 83–87 | All four stop-related triggers, every outstanding assignment and known write scope, actual native evidence, both uncertain-owner holds, bounded recovery after confirmed old manager and worker reconciliation, and cooperative actor checks remain. What “restore bootstrap” restores is abbreviated. AT-F11. |
| AT-176 | 89 | Exact Responses and lifecycle heading and order. |
| AT-177–189 | 91–94 | Existing payload and all eight content categories are present. Hidden reasoning, credentials, transcripts and large raw logs remain excluded. |
| AT-190–191 | 94 | Actual orchestration decisions remain required. The explicit transient-commentary exclusion is absent. AT-F04. |
| AT-192 | 96 | Confirmed manager alone records the active execution's final Task Response. |
| AT-193–198 | 97–99 | Direct integrated behavior inspection, current criteria and the three insufficient evidence categories remain. Direct delivered-artifact inspection and provision of current criterion evidence lose specificity. AT-F05. |
| AT-199–201 | 99–100 | Exact null field and conclusion retain the all-gates prerequisite. The host reply is still bound to the accepted record, with finality implicit. AT-F06. |
| AT-202–205 | 102–103 | Updates/responses share named lifecycle gates and description/criterion edits stale affected baselines. The indirect lifecycle-change trigger is abbreviated. AT-F06. |
| AT-206–213 | 104–106 | Pause/cancel expose both live and uncertain owners. Terminal history, explicit reopen and attributable prior execution/artifact identities remain. |
| AT-214–227 | 108–113 | Active-depot-only matching/creation, exact 30-day policy, installed contract, generic/Template exclusions, both ownership checks on all three branches, and both read-only/unrelated exclusions remain. Age closure remains separate from verified completion. |
| AT-228 | 115 | Exact Partial publication and recovery heading and order. |
| AT-229–231 | 117–118 | All three transaction boundaries remain distinct. |
| AT-232–235 | 118–120 | Complete version-specific intent, planned state, pre/post-state and artifact digests remain bound to their original checks. “Publication” makes the original canonical-ordering reference more explicit. |
| AT-236–239 | 120–122 | Frozen publications, no event replay, committed-handoff distinction and legacy compatibility remain. The recorded-intent constraint and “new” qualifier should be explicit. AT-F07. |
| AT-240–245 | 124–126 | All five selected operations preserve explicit writer/bounded recovery authority. Catalog scope still confers no extra manager ownership. |
| AT-246–251 | 126–128 | Lock-age exclusion, no guessed intent or overwritten stale writer, truthful partial reporting, exact errors and smallest safe recovery remain. Restore “age alone.” AT-F08. |
| AT-252–253 | 130–132 | Exact heading and exact collaboration marker. |
| AT-254–258 | 134–136 | Installed collaboration skill, registered manager policy, exact baseline/input references, existing namespaces and sole helper ownership remain. |
| AT-259–267 | 136–138 | All four artifacts have no effect on any of the five listed canonical outcomes. “Candidate” includes the original current candidate. |
| AT-268–271 | 138–140 | Four checkpoints, independent first passes, owner invalidation and input-before-wake remain. |
| AT-272–275 | 140–142 | Missing/unsupported owner bytes block readiness and both v2 claims stay excluded. Restore explicit collaboration scope and baseline prose case. AT-F09. |
| AT-276 | 144 | Exact Memory evidence references heading and order. |
| AT-277–284 | 146–148 | Optional exact memory link, four existing references and both schema/promotion-event exclusions remain. |
| AT-285–288 | 148–151 | Manager freeze, exact packet for queued solvers and material version/input gates remain. The original independent-solver trigger loses its actor noun. AT-F10. |
| AT-289–293 | 151–153 | Actual receipts only, no Task replay/reopen on optional memory recovery and no state-writing backend initialization or invocation on reads. |

The recovery reference still carries the distinction between aborting a wholly uncommitted orphan intent and finishing the exact already-frozen committed transaction, including the original handoff actor's limited recovery. The collaboration reference still carries the four named checkpoints and the sequence `send_message`, committed `assignment.inputs`, then `followup_task` for material changes. The intact owner contract preserves `assignment.resume` for unchanged input. Neither shortened phrase establishes a new Task lifecycle route.

## Ontology skill

### Findings

| Finding | Baseline | r1 lines | Seriousness | Decision affected and smallest correction |
| --- | --- | --- | --- | --- |
| ON-F01 | ON-021, ON-046–047 | 9–10, 20–21 | Minor | Name “generated projections” as the separate product. Keep “current operational rules” as the trigger and “selected governing source bytes” as the read target. The already released command reference does not establish a literal flag for current-authority knowledge. |
| ON-F02 | ON-043–045 | 12–18 | Material | The command is listed and the invocation and permission gate remains. The standalone decision to use capability discovery to locate a candidate workflow is missing. Reinsert it before the linked workflow's own checks. |
| ON-F03 | ON-066–068 | 28–29 | Material | “Selected reads, links” omits the selected read-interface and derived-link distinctions. Restore “selected read interfaces, derived links and immutable packets” so generated associations retain their evidence status and receiving route. |
| ON-F04 | ON-089 | 37 | Minor | “Memory grants confer no ontology authority” broadens the sentence beyond the original kind of grant and effect. In the publication paragraph restore the exact boundary, “A memory publication grant does not authorize ontology writes.” |
| ON-F05 | ON-090, ON-095, ON-097 | 39–43 | Material | “Shared vocabulary in its selected source collection” loses the reusable-vocabulary qualifier and explicit exclusivity. The child-project clause names projects without identifying their content. Restore “shared reusable vocabulary only in the selected source collection,” “child project content” and “project-owned customizations.” |
| ON-F06 | ON-108, ON-113 | 48–49 | Minor | “Check first” leaves its trigger implicit. Restore “Check `advanced-health` before using a selected profile” and “actually exercised” to preserve the timing, optional scope and evidence state. |
| ON-F07 | ON-121–122, ON-124 | 53–56 | Minor | Retain the exact result of the actual invocation and its observed attribution. Use singular “the exact result” and “prepared requests” to match the immutable request/result pair and original excluded evidence type. |
| ON-F08 | ON-145–150 | 63–65 | Material | Imported RDF remains draft, but durable retention disappears. State “durable draft data” until the same gates pass. Restore “actual” in the result and receipt readback so it requires observing the committed output. |

The read-interface and derived-link distinctions are grounded in `.agents/skills/ontology/references/memory-integration.md` lines 3–16 and 27–42. The commands reference's lines 151–169, 203–216 and the adopted publication contract's lines 25–33 and 56–70 support durable draft and actual receipt handling. The native generation reference's lines 17–39 and 56–64 confirm the attributed result and repeat-failure stopping branch.

### Reciprocal map

| Baseline IDs | r1 lines | Coverage and source relationship |
| --- | --- | --- |
| ON-001–003 | 1–4 | Exact delimiters, name and description. |
| ON-004–010 | 3 | Project-local meanings, typed relationships, capabilities and provenance remain, together with explicit reviewed publication/build and current scoped authority. |
| ON-011 | 6 | Exact H1. |
| ON-012–016 | 8–9 | One explicit root, current governing instructions, specialized identity and locked local imports in the exact config field. |
| ON-017–021 | 9–10 | All five concepts remain separate. The generated qualifier is omitted. ON-F01. |
| ON-022–035 | 12–14 | Exact root CLI, all nine read-only commands, exact command syntax link and source/version reporting remain. |
| ON-036–037 | 16–17 | Discovery queries never invoke a discovered skill or action. |
| ON-038–042 | 15–16 | Exact `term Task` and all four comparisons preserve the distinction from canonical Task work. |
| ON-043 | 12–18 | Capability is named among commands. The route's positive use to locate a candidate workflow is missing. ON-F02. |
| ON-044–045 | 17–18 | The discovered workflow has separate current invocation and permission checks before action. |
| ON-046–049 | 20–21 | Current-authority knowledge, governing bytes and both precedence limits remain. Restore explicit operational trigger and selected source target. ON-F01. |
| ON-050–057 | 22–24 | Distinct ambiguity candidates, direction/predicate/limits/truncation, missing or changed sources, and unavailable memory evidence remain. |
| ON-058–065 | 26–28 | Four separate explicit writes, both reference reads and their exact links remain. |
| ON-066–068 | 28–29 | Immutable packets remain explicit. Interface and derived qualifiers are abbreviated. ON-F03. |
| ON-069–075 | 29–30 | All four memory mutation exclusions and all three Task lifecycle exclusions remain. |
| ON-076–083 | 32–35 | Exact proposal, read-only preview, current ontology grant, publication, exact recovery of partial results and both original publication contract choices with exact links. |
| ON-084–089 | 35–37 | Only the two current eligible owners may publish within exact scope. Ordinary child proposal/evidence output remains. The separate memory grant boundary is stated more broadly. ON-F04. |
| ON-090–098 | 39–43 | Source collection, subsequent module/Template reviews, locked IDs, retired systems, child-project restriction, selected adoption, customizations and prior editions remain. Restore reusable/scope/content qualifiers. ON-F05. |
| ON-099–107 | 45–47 | Compact local standard-library JSON-LD, separate advanced selection, and all six named additions remain. |
| ON-108–115 | 48–49 | Exact advanced-health command, all five separate states and both read-effect exclusions remain. Restore the selected-profile trigger and “actually.” ON-F06. |
| ON-116–118 | 51–52 | Both selected-evidence request triggers and exact proposal workflow link remain. |
| ON-119–123 | 53–55 | Immutable request, permitted actual invocation, observed attribution and source-as-data remain. Capture wording changes exact singular result to plural. ON-F07. |
| ON-124–131 | 56–58 | Three excluded evidence types, separate approved retrieval, finding-directed lineage and both stop criteria remain. Restore the prepared qualifier on requests. ON-F07. |
| ON-132–143 | 60–62 | All five durable review commands, four bound contexts and three displayed impact classes remain. |
| ON-144–150 | 63–65 | Current exact grant, canonical and receipt readback, exact partial recovery and same-gate lossless condition remain. Restore durable RDF draft retention and actual readback. ON-F08. |
| ON-151–156 | 67–68 | Exact Explorer command/name, read-only mode and retirement of both old option classes remain. |
| ON-157–163 | 68–70 | Proposal, publication and recovery authority stay separate. Explorer link and its launch, selected configuration and rollback reads are intact. |

The retained Explorer link supplies the difference between read-only queries and explicit launch of a read-only loopback service. The bare `workbench` rejection does not establish a new Explorer restriction. It applies to the retired command's options. These branches follow `.agents/skills/ontology/references/commands.md` lines 213–216 and 260–316 and `.agents/skills/ontology/references/explorer-operations.md` lines 3–27 and 48–63.

## Curator action catalog

### Findings

| Finding | Baseline | r1 lines | Seriousness | Decision affected and smallest correction |
| --- | --- | --- | --- | --- |
| CU-F01 | CU-002–006, CU-078–080 | 3–4, 25–26 | Material | The embedding host supplies inputs in r1, but the baseline makes it the selector of fixed **public** owner routes. “Helpers” similarly drops “public” where it preserves their checks. Restore both public-owner qualifications and name the embedding host as route selector. |
| CU-F02 | CU-007–008 | 4–5 | Material | “If direct arguments are absent” can imply a fallback when an explicitly selected direct route has missing inputs. Restore the exact branch, “when no direct arguments are selected for that operation.” An existing Broker host and callback remain required. |
| CU-F03 | CU-009–010 | 5 | Material | Preview-only status remains. The standalone file's inability to establish native operating readiness is missing. State both effects explicitly so a selected preview cannot stand in for runtime evidence. |
| CU-F04 | CU-019–021, CU-028–031 | 10, 12 | Material | Move the review no-write constraint so it openly applies to both review branches. Restore “canonical owner lifecycle correction.” Attach independent authority to both correction branches explicitly. “With independent authority” after the second branch can otherwise exempt the reviewed-integration branch. |
| CU-F05 | CU-036–049 | 14–15 | Material | Restore “existing canonical Task” for pause/resume and “the same owner pipeline” for tick. The same owner identity alone does not name the exact route. The actual native interruption/reconciliation, actual host-or-existing-Broker and standalone exclusions remain present. |
| CU-F06 | CU-068–071 | 21–23 | Material | A single instruction to “select separate permission for” all four effects can read as permission for the bundle. State that dependency declarations, retrieved package sources, runtime installation and service startup each require their own selected permission. |
| CU-F07 | CU-072–077 | 25–26 | Material | “Actual Task, current manager, root, revision, payload” grammatically puts “current” on the manager alone. Restore “actual current” over the Task, manager, root, revision and payload, and retain “exact owner argument bindings.” This matters on stale revision, changed payload and wrong-root holds. |
| CU-F08 | CU-063–064, CU-091–095, CU-110–112 | 20, 32–35, 40–41 | Minor | Restore the explicit installed-module-to-active-execution restriction, activation's own existing-owner workflow, the normal manager reservation and selected session maintenance. These qualifiers keep the scoped session and ordinary intake routes from sounding broader. |

The released `.agents/skills/curate/references/commands.md` lines 10–34 confirms that standalone selection files cannot admit owner transitions. Lines 43–50 and 60–95 establish actual actor/runtime evidence, exact origin and binding, fixed owner arguments and the branch for the existing Broker callback. Lines 97–125 establish ordinary intake and the separation of Task-bound Application dispatch from an authorized session operation through the existing owner CLI.

### Reciprocal map

| Baseline IDs | r1 lines | Coverage and source relationship |
| --- | --- | --- |
| CU-001 | 1 | Exact H1. |
| CU-002–006 | 3–4 | Embedding host, actual current actor, Task binding and exact reviewed arguments remain. The host's public-route selection role becomes a supply role in r1 wording. CU-F01. |
| CU-007–008 | 4–5 | Existing Broker callback remains. “Absent” is looser than the explicit unselected-direct branch. CU-F02. |
| CU-009–010 | 5 | Standalone preview remains. Its inability to prove native operating readiness is missing. CU-F03. |
| CU-011 | 7–8 | Exact action headers and order. |
| CU-012–016 | 9 | Exact status/validate action label, bounded selected inspection and bans on repair and model analysis. |
| CU-017–021 | 10 | Exact review label and both branches remain. Authentication and bounded source ownership remain on the second route. Make the no-write effect unambiguously apply to both. CU-F04. |
| CU-022–027 | 11 | Exact update label, integration, memory publication, ontology publication, derived maintenance and fixed owner routing remain. |
| CU-028–031 | 12 | Exact correct label, both correction branches and independent authority remain in text. Canonical owner identity and applicability of separate authority to both branches need restoration. CU-F04. |
| CU-032–035 | 13 | Exact retry label, original operation, exact prior journal and known recovery pair. |
| CU-036–042 | 14 | Exact pause/resume label, both kinds of existing transitions, actual interruption requests and reconciliation remain. Restore canonical Task qualification. CU-F05. |
| CU-043–049 | 15 | Exact tick label, selected cadence and budget, actual host or existing Broker callback, and standalone exclusion remain. The same pipeline is shortened to the same owner. CU-F05. |
| CU-050–056 | 16 | Exact four action names and `SKILL.md` pointer, bounded protocol and full-log preservation remain. |
| CU-057–058 | 18 | Both manual and automatic origin still match the protected accepted operation. |
| CU-059–064 | 18–20 | No request-file grant, tool/owner swap, caller rewrite or installed-module activation. Task activation has its own owner route. Restore the original qualifiers. CU-F08. |
| CU-065–067 | 21 | Local integration supplies no commit, push or merge authority. |
| CU-068–071 | 21–23 | All four effects are listed. Separate selected permission must attach to each effect. CU-F06. |
| CU-072–080 | 25–26 | Task, manager, root, revision, payload, exact arguments and all three checks remain named. Restore actual current binding over the entire set and the public-owner qualifier. CU-F01, CU-F07. |
| CU-081–087 | 27–29 | Fixed keyword contracts and exact link, both original state/operation bindings, and no new work in pause remain. |
| CU-088–090 | 31–32 | Exact new ordinary intake schema/orchestration version pair and schema-1 artifact validation first. |
| CU-091–100 | 32–35 | Both exact inputs, both reservation destinations, actual reservation, native receipt, each required read and confirmed sole writer remain. Restore normal manager reservation. CU-F08. |
| CU-101–106 | 35–37 | All four validation-only exclusions and preservation of version-2 records and Broker requirements remain. |
| CU-107–112 | 39–41 | Current observations, changed-input signals, existing delivery owner, reuse of Task/public owners and no unattended service remain. Restore the explicit selected-session scope. CU-F08. |

The catalog retains the source-ownership review's authenticated branch, and the owner reference supplies its no-model and no-canonical-write gates. Reading the selection artifact or the session checkpoint creates no native authority. Session work still uses the current owner, preserves pending signals and counts completion only after current receipt evidence. These branches follow `.agents/skills/curate/references/commands.md` lines 26–34 and 97–125 and `.agents/skills/curate/references/session-maintenance.md` lines 16–53 and 60–84.

## Verification boundary

Every sealed obligation ID is present in the reciprocal map. Each nonblank r1 line belongs to the mapped spans. Static interface checks cover only the released bytes. Loader execution, live link reachability, runtime behavior, adoption and complete-route read costs remain outside this review. The previously identified source-distribution ontology contract was outside the release. Its exact link bytes remain present.

The completed independent baseline reads and owner-reference limits are recorded in `OBLIGATIONS.md`. The same released role pair still hashes as follows.

- `Roles/project-sub-agent/AGENTS.md` SHA-256 `78e62b15fe5d3179f349bfd8394308796486bb72c03200ca2fec3b9d562d0e72`
- `Roles/project-sub-agent/ROLE.md` SHA-256 `fbea91bafacc0dec9b18bbc770af7032c74af25510e8c1f78113c5fd4a9222d5`

The review stops at the exact r1 comparison and its verified report.
