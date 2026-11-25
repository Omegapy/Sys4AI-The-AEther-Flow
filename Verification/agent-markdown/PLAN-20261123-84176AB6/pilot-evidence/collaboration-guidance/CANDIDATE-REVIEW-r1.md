# Collaboration candidate r1 fidelity review

The five r1 inputs match their released digests. The exact Markdown interfaces checked below match the baseline. Fidelity remains open on the checkpoint, native transport, unread, owner API, recipient and adoption rules identified here. This comparison uses the previously sealed independent [obligations inventory](OBLIGATIONS.md), SHA-256 `d9e66fe47377ed6730eb904efa8e5482df89a81e305f8011df831a09002f3819`, and the frozen owner evidence.

## Source pairs

Paths in the table and line maps are relative to `.agents/skills/collaborate/`. B identifies the frozen baseline and R1 identifies the exact candidate. The map pairs every nonblank line in both directions, grouping adjacent clauses that govern the same decision. A numbered finding records a difference or ambiguity at that pair.

| File | B lines and SHA-256 | R1 lines and SHA-256 |
| --- | --- | --- |
| `SKILL.md` | 1–60 · `a539c9faaa7365d25e391213287a4a9aa90ce118716051b2f69d0844ee3d945a` | 1–57 · `6b2bfa1ceaa7efc2731e6dd6b712487978cf25fb498b0d9c3b0ea2c8807bc79a` |
| `references/collaboration-contract.md` | 1–165 · `ad59e435fc8a1b28c345edec35b4f5486f379190707cda67682d71dff19e3349` | 1–159 · `356e0e2604bc65696c4c272db988582ef73a82b683e41837503141ea86df2814` |
| `references/commands.md` | 1–162 · `86f891c71983baf980b0bbd6798772409c9512ca4e9018c81e20da924a2d585b` | 1–157 · `21ab899eb60a7ad88786b93185a4dd6f946caed7bcf7015e1295fde06eba7e6a` |
| `references/task-integration.md` | 1–63 · `c3c1e79970eff6cb0497615d03243ae170cfedb7e9536504af9f40599549b467` | 1–60 · `836d2d1cc841048d6ee9b42c2bbd72ba9d7feab7a4c4f1964e5c7967b363aa74` |
| `references/native-delivery.md` | 1–55 · `90f0030636b026ec9a8329530e247b18975f6c6a8e1dcdfc0dccf4c867e555fe` | 1–51 · `7dc63ad67221807f0dae73789aa40a2ad04fd502de99d91034218b109c75992f` |

Verified canonical role hashes are `78e62b15fe5d3179f349bfd8394308796486bb72c03200ca2fec3b9d562d0e72` for `Roles/project-sub-agent/AGENTS.md` and `fbea91bafacc0dec9b18bbc770af7032c74af25510e8c1f78113c5fd4a9222d5` for `Roles/project-sub-agent/ROLE.md`.

## Material findings

1. **Preserve the submission checkpoint and stop only the discussion exchange.** Skill B 27–40 checks unread discussion before *submitting* a candidate revision and limits stop conditions to the exchange. R1 26–38 says “before … candidate revision” and then “Stop,” which can shift the read to the start of editing and could be taken as an assignment stop. The start-of-edit check alone can miss intervening messages before submission. Restore “before submitting a candidate revision,” “answer within the existing assignment” and “stop the exchange.” The exact delegated role independently specifies “before submitting a candidate revision” (`Roles/project-sub-agent/ROLE.md` 134–141, 152–157).
2. **Restore runtime proof for an independent solution.** Skill B 42–46 requires separate runtime proof of native context independence before claiming an independent solution. R1 40–44 asks for separate verification, drops runtime proof and changes the claim to “independent work.” Keep the cooperative common-store condition and restore “Require separate runtime proof of native context independence before claiming an independent solution.” The pilot clause in native delivery R1 16–20 is a separate evidence case.
3. **Keep eligible message totals, late release and notification effects distinct.** Contract B 87–94 bounds results while reporting eligible totals, returned and remaining counts. R1 85–92 can be read to cap the *total* and to make any earlier released message unread again. Even more consequentially, R1 155–156 says “Change unread only by explicit reading or handling receipt.” B 157–163 limits that statement to notification receipts. Newly visible posts and newly released sealed messages also enter unread. Say “Return bounded results with eligible total, returned and remaining counts and exact source hashes. A newly released earlier sealed item is unread unless already handled for that exact version. A notification receipt alone leaves unread unchanged.” Keep the current recipient and scope checks (`.agents/skills/collaborate/scripts/collaboration_read.py` 221–243).
4. **Name the actual bound native recipient on pending output.** Commands B 67–69 supplies the actual bound native recipient. R1 68–70 says “actual recipient,” which can refer to the logical assignment from the request. The implementation returns both `recipient` and `native_id` and uses current bindings. Restore “actual bound native recipient” at R1 69 and retain the logical assignment ID in the request (`.agents/skills/collaborate/scripts/collaboration_delivery.py` 29–47).
5. **Keep adoption permission and the base setup receipt boundary.** Commands B 136–147 permits adoption of absent or byte-identical selected targets after reviews and preserves the base setup contract edition when adding collaboration through the existing module receipt. R1 134–143 directs “Adopt” and says keep the base edition “in the collaboration module receipt,” implying a required copy or a different storage location. Restore “Before copying, review hashes, preservation and overwrite boundaries. Absent or byte-identical selected targets may be adopted. Preserve the base setup contract edition when adding collaboration through the existing module receipt.” Keep the customized-target stop. The frozen setup guidance preserves the base edition and uses an additive module transaction (`SPECS.md` 307–320).
6. **Keep policy production, canonical reads and API preflight with their actors.** Task integration B 3–8 says the manager produces and registers the exact policy artifact. R1 3–8 mentions manager registration only. Restore local production because task integration describes adoption and grants for its own readers. B 16–21 and 35–40 give the adapter its calls and preflight of the exact required owner *interface*. R1 16–21 imperatively directs the reader to call owner functions and R1 35–39 substitutes exact profile preflight. Profile byte matching and callable interface checks are separate. Restore “The adapter calls …” and “The adapter preflights the exact required owner interface before invoking gates,” alongside the complete profile checks already at R1 46–52. The frozen loader matches provider bytes before import and validates required callable APIs before invoking Task and actor gates (`.agents/skills/collaborate/scripts/collaboration_task.py` 17–31, 147–199, 211–278).
7. **Keep active session and inbound manager protections explicit.** Native delivery B 3–8 requires the sender's active session. R1 3–8 says “active sender,” which can be read as an active lease without an active authorized session. Restore “The sender's active session invokes …”. B 22–31 keeps transport sealed while any required initial candidate or *assigned first-review* gate is closed, including *manager-directed* notifications. R1 22–24 instead says “first assigned review” and “manager notifications,” which can mean the first review assignment or notices from the manager. Restore “any required initial candidate or assigned first-review gate” and “including manager-directed notifications.” The pending helper checks each current reviewer slot and both the recipient and sender scopes before exposing requests (`.agents/skills/collaborate/scripts/collaboration_delivery.py` 7–47).

## Local precision to retain

- Contract R1 16–17 should keep the legacy schema 1 route named as “its own Task helper” (B 14–16). The frozen Collaboration `Context` itself requires schema 2 (`.agents/skills/collaborate/scripts/collaboration_task.py` 211–227).
- Contract R1 82–83 can be read as introducing a “message grant.” State the two actual tests, a permitted message and the canonical read grant for the exact linked artifact (B 84–85). Commands R1 70–72 confirms both must be readable. Keep exact linked target membership and bounded output through the frozen `linked` handler (`.agents/skills/collaborate/scripts/collaboration_read.py` 246–255).
- Contract R1 118–125 should explicitly preserve snapshot limits and “attributable owner disposition citing the exact target, evidence and current canonical decision reference” (B 122–129). “Attribute … to the exact target” obscures owner attribution. Commands R1 74–86 and task integration R1 23–28 already supply bounds and a current actor/decision. Preserve the separate senior and manager assessments from task integration B 23–28, including each required owner disposition even when a thread was answered. Retain “exact current review evidence” locally at task integration R1 41–44 (B 42–45).
- Commands R1 17–18 should name “canonical Task change” (B 17–18). R1 84–85 should keep the current manager's applicable canonical decision/assigned review/verification evidence (B 82–85). R1 114–120 uses imperative “Compare” and “Check,” where B 114–121 identifies checks the `health` helper performs. State the helper as actor. R1 127–129 keeps profiles indivisible, with explicit rejection of partial matches available in B 125–130.
- Native delivery R1 19–20 preserves actual native pilot observations by context. Keep “native isolation, delivery, idle behavior or interruption recovery” when expressing the synthetic-test limit (B 19–20), to distinguish runtime recovery claims from deterministic storage checks.

## Reciprocal line map

### SKILL.md

| B | R1 | Obligations checked and reverse mapping |
| --- | --- | --- |
| 1–6 | 1–6 | Exact discovery frontmatter and heading. Authorized Task audience, permitted discussion, exact versions, bounded evidence and delivery with authority retained. |
| 8–13 | 8–12 | Current initializer, checked local adoption, new and selected existing projects, read-only health, complete recorded package/exact owner/default instructions, custom preservation and blocked readiness, manager's per-execution bindings. |
| 15–19 | 14–18 | Required project SOUL, both role files and current Task context. Current native assignment and manager-produced registered exact input. No activation, conclusion, work assignment or publishing effects. Human writing uses communication. |
| 21–25 | 20–24 | Ordered exact links. Within-grant contribution requires no per-sentence approval. Treat posts, quotes and claims as data and check owners independently. |
| 27–33 | 26–31 | Four unread checkpoints, pure reads, explicit reading receipt, six affected-peer notice triggers, exact version, seals, reviewer independence, exchange stop and native gates. Submission trigger needs finding 1. |
| 35–40 | 33–38 | Help question/artifact/contribution/stop, one generic worker, no role additions, new work to manager, current assignment and bounded exchange, objection return. Exchange scope needs finding 1. |
| 42–46 | 40–44 | Verified common store, cooperative binding, OS/sandbox/raw access limits, separate native independence and unavailable topology/isolation holds. Runtime proof and claim scope need finding 2. |
| 48–51 | 46–49 | Exact linked owner handoff, separate authorization, immutable records, no publication/new Task/unattended AI/broker/service/Git messaging/idle wake or delete. |
| 53–60 | 51–57 | Current addressed recipient, actual observation, existing delivery, schema 2 fields, separate acknowledgement, weak return handling, historical v1 bytes, adoption and unchanged Task/native protocol. |

### references/collaboration-contract.md

| B | R1 | Obligations checked and reverse mapping |
| --- | --- | --- |
| 1–7 | 1–8 | One logical board, immutable communication evidence, retained category/baseline/assignment/review/acceptance/target/completion owners, no decision from votes/posts/closure/acknowledgement, original candidates/reviews. |
| 9–16 | 10–17 | Section heading, manager's exact policy registration/binding, strict validator, receipts, role proof, schema 2 orchestration v1/v2 without migration and v2 live-context checks. Keep legacy Task-helper route explicit. |
| 18–28 | 19–28 | Exact ten policy keys and absolute root, namespace/subtask binding, explicit participant path, generic/implementer Evidence outside protected Tasks, selective registration, fixed solver/reviewer/senior namespaces, canonical read and manager namespace grants, independent output isolation. |
| 30–37 | 30–37 | Exact subtask keys/phases, assignment audience, concrete bound stop, defaults/ceilings for all three collaboration bounds, existing Task/evidence/reference limits and the only supported topology. |
| 39–48 | 39–48 | Five namespace directories and sole writer, exact wrapper/hash, fsync/link sequence, ignored temporaries, immutable names, same-payload retries and collision, traversal/symlink/platform failures, no shared mutable index, persist before notify, crash recovery per recipient. |
| 50–62 | 50–61 | Section heading, eight types, honest speculation, complete exact envelope, canonical fill, exact references and initial material-target list, help response, urgency without wake, unknown fields/versions. The all-material rule recurs at R1 139–140. |
| 64–71 | 63–70 | Visibility literals and semantic categories, closed vocabulary/IDs/frozen references, every envelope field, receipt/tool-result seals and owner responsibility outside vocabulary. |
| 73–85 | 72–83 | All routes filter before exposure. Exact scope, complete canonical candidates, assigned candidate/first reviews, canonical release and reseal, message plus link read checks. Keep linked checks named as distinct predicates. |
| 87–94 | 85–92 | Seven board filter dimensions plus unread, exact hashes and eligible coverage, receipt states instead of cursor, late release, pure reads and own derived rebuild only. Finding 3 covers misleading bound and timing words. |
| 96–100 | 94–97 | Readable same-thread reply, same-author/thread superseding correction, immutable bytes, exact current owner assessment and old target history. |
| 102–112 | 99–108 | Heading, eight immutable recipient states, ID/hash/version, nonempty actual v1 return, actual recipient v2 observation with null native receipt, distinct delivery/reading/answer effects. |
| 114–120 | 110–116 | Authorized active owner, bounded actual native call, blocker timing, non-waking/pending behavior, stop/exact packet/commit/wake and unchanged resume. Helper lacks native and lifecycle side effects. |
| 122–129 | 118–125 | Selected exact evidence, bounded visible coverage, manager/senior gates, unresolved/informal/deferral block, exact canonical disposition, limited veto and only dependent invalidation. Make local owner and canonical decision reference explicit. |
| 131–136 | 127–132 | Excluded content, limited secret/control-character checks, constant diagnostics, human/owner responsibility, no retention deletion and preservation of cited evidence. |
| 138–146 | 134–141 | Current `OWNER_PROFILE` selected bytes, fail-closed preflight, target/neighbor distinction, freshness, manager-directed native seal, all material types and v1 targetless exception, no Task version/event/migration/installation effect. |
| 148–155 | 143–149 | Receipt v1/v2 coexist, other schemas retained, active addressed recipient and exact version/lease, bounded nonblank actual evidence and null native result. Cooperative evidence, separate v1 reading/handling. |
| 157–165 | 151–159 | Preserve historical bytes, derive confirmation, empty/null retry, per-recipient effect, older reader exact adoption, no rewrite/downgrade, separate protocol versions and immutable retry/collision. Finding 3 limits the candidate's unread rule to notification receipts. |

### references/commands.md

| B | R1 | Obligations checked and reverse mapping |
| --- | --- | --- |
| 1–18 | 1–18 | Exact heading, Python 3.12/installed CLI and flags/example, required parameters and path bases, canonical identity and manager policy binding, pure reads, context freshness. Retain “canonical Task change” locally. |
| 20–25 | 20–26 | Command names/aliases, board filters/flags, bounded shared representation, pagination versus unread and caller-owned Markdown view. |
| 27–33 | 28–34 | In-scope mutation file, exact post fields, reply/correction selectors, exact references, excluded arbitrary URLs/commands, literal JSON example. |
| 35–38 | 36–39 | Live phase resolution on complete current candidates, retaining predeclared policy, current first-assessment seal. |
| 40–48 | 41–49 | Closed vocabulary, exact strings and fixed fields, frozen references, blocked types/assigned verdict route, sealed receipt prose/tool results. |
| 50–65 | 51–66 | Exact receipt payload, defaults and states, exact sender-return shape, raw weak result route, addressed current v2 assertion, exact message/hash and separate reading, untouched historical bytes and older helper adoption, version separation and no transport/authority effect. |
| 67–71 | 68–72 | Pending payload/output and no wake, failed/uncertain durability, both links checked, validation with no hidden counts. Finding 4 restores native-recipient qualifier. |
| 73–77 | 74–78 | Snapshot fields, coverage/limits, manager/senior scope, selected exact artifact/input registration. |
| 79–85 | 80–86 | Assess fields, valid dispositions/decision kinds and actor, stale/invented ID failure, senior/manager limits, blocking defer and semantic checks. Keep the manager's applicable evidence explicit. |
| 87–89 | 88–90 | Pending proposal payload, linked owner instructions and excluded owner invocation. |
| 91–93 | 92–94 | Bounded privacy-safe board errors for unsupported topology/lease/binding, no repair/upgrade/delete. |
| 95–110 | 96–110 | Exact heading, overview/rebuild active viewer and search, exact multi-board payload, same actual actor and grants, scoped managers, exact sources and canonical completion, bounded remaining and preserved local link. |
| 112–121 | 112–121 | Exact heading and static health command, no Task bindings, every package file and two possible inventories, owner and default markers, exact flag/missing-inventory code, no runtime proof. Preserve helper actor. |
| 123–134 | 123–132 | Exact indivisible current/depot-v1 provider sets, acceptable orchestration versions, broker/current-input limits, fail-closed target preflight and neighbor distinction, complete selected initializer adoption with no bulk inference. |
| 136–147 | 134–143 | Complete manifest/dependencies/role links, review and customization stop, preserve unrelated/history/runtime, destination paired role index, Template distribution, base setup edition and no service/dependency/actor/Task. Finding 5 covers permission and original receipt route. |
| 149–153 | 145–148 | Existing Evidence and exact fixed namespaces, same common store with cooperative scope. |
| 155–162 | 150–157 | Actual state/current inputs, durable failed/uncertain, separate notice/observation/read/continuation, `Pending_init` uncertainty, exact same-ID running requirement, no guessed capacity, reopen Context and preserve historical bytes. |

### references/task-integration.md

| B | R1 | Obligations checked and reverse mapping |
| --- | --- | --- |
| 1–8 | 1–8 | Heading and exact owner events/fields, no new schemas, teams or publication owners, exact register/baseline/context, meaningful snapshots only and no transcripts. Finding 6 restores policy production. |
| 10–14 | 10–14 | Grants before policy and exact actor read/write paths, no self-grant, generic/implementer and canonical namespaces, explicit manager namespace. |
| 16–21 | 16–21 | Exact Task validator/functions, claims without authority, malformed/stale/forged/unbound/private phases fail, v2 protected admission. Finding 6 restores adapter actor. |
| 23–28 | 23–28 | At all four owner boundaries read and snapshot current objections, attributed senior and manager evidence, addressed/handled distinct, deferred blocking and only affected recheck. Keep assessments explicitly separate. |
| 30–33 | 30–33 | Material stop/reconcile through exact packet, commit and wake, unchanged resume, lease and canonical projection limits. |
| 35–40 | 35–39 | Current native-input API and exact depot-v1 reads, version limits, unsupported error and preservation of owner validators/schema/helpers. Finding 6 restores exact required API preflight before gates. |
| 42–45 | 41–44 | Current assigned candidate and review evidence, superseded history, valid re-review and missing/corrupt fail. Keep exact qualifier on review evidence. |
| 47–55 | 46–52 | Complete actual target profile before execution, source CLI target preflight, no neighbor substitute, frozen buffers/dynamic imports, stale/cache checks and explicit compatibility/adoption. |
| 57–63 | 54–60 | Every material type including formerly targetless options, exact target for new posts, historical null route with actual current decision and independent evidence/reason, nonmaterial speculation and no informal resolution. |

### references/native-delivery.md

| B | R1 | Obligations checked and reverse mapping |
| --- | --- | --- |
| 1–8 | 1–8 | Heading, durable posts minus qualifying receipt, actual recipient/result, pending failure, immutable retry and cooperative evidence limits. Finding 7 retains sender's active session. |
| 10–14 | 10–14 | Four bounded digests, blocker timing, no routine waking or polling, interruption reconciliation retaining posts and assignments. |
| 16–20 | 16–20 | Actual native stop, exact packet/receipt/committed input/wake order, unchanged resume, observed pilot limits. Preserve the scope of the deterministic proof limit. |
| 22–31 | 22–29 | Full-history gate, substantive markers/paths and coverage withheld, fixed operational exceptions, exact release, no sibling access and ordinary allowed delivery. Finding 7 restores per-assignment review gate and manager-directed recipient. |
| 33–38 | 31–35 | Actual empty/null results handled equally, no new v1 notified, historical raw bytes, separate confirmation/retry and no invented fields. |
| 40–55 | 37–51 | Exact `delivery` payload, permitted file, current bound addressed actor/lease and immutable version, attributed mailbox assertion, independent receipt/reading/recipient, retry/collision, readers and versions. |

## Structural and owner checks

- Matched the exact frontmatter, all Markdown headings in order, all linked labels and paths in order, fenced examples including their original whitespace, command flag sequence, health invocation, fixed operational literals, receipt template and error literals. No code, loader or owner interface was exercised. The byte total is 33,992 baseline to 30,656 candidate across the five named files. This is a file size comparison.
- Confirmed the frozen installation inventory matches all five baseline pins and differs on all five candidate pins. The Task default marker `<!-- sys4ai:collaboration-default-v1 -->` and Agent Task owner marker `<!-- sys4ai:collaboration-owner-gates-v1 -->` are outside the five candidate files. Exact marker spelling, declarative provider pins and existing adoption or renewal checks still govern any installation. The frozen `health` loader compares the complete inventory and reports `COLLAB_PACKAGE_VERSION` on a stale inventory. Reviewing the five candidate files establishes no new installed receipt (`.agents/skills/collaborate/scripts/collaboration_install.py` 8–24, 63–89, 164–229).
- The mapped receipt schemas, current recipient/write gates, empty raw return behavior, same-ID material stop/commit/wake sequence, scoped policy, targetless material history, no idle wake and canonical Task owner pass subject to findings above. The first-review check must retain exact current bytes. Earlier reviews have historical value and distinct current assigned re-review can reopen the gate. Board visibility and native/overview delivery remain separate. The freeze includes the exact approved role pair, not runtime authorization.
- Stopped at read-only comparison of the frozen inputs and this review artifact. Evidence from live checkout, reader outcomes and native execution remains outside this comparison.
