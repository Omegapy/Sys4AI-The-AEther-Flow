# Independent operator-reference inventory

Each ID records a decision-relevant clause or an exact interface element. Line numbers refer to the original, one-based lines of the frozen file named above the table. Supporting owner references clarify the baseline where rule strength, the receiving route or a recovery boundary depends on them.

- Release manifest SHA-256 `e218ff6e47c9a5eabfb5cb3276a0c81b772911f5ce268e64929de31ffa600dc5`
- Released reader SHA-256 `9b62678aa7650dbbf16207ea64a94e198663b7d6a31242633c7cb9468deedf01`

## Agent Task skill

`.agents/skills/agent-task/SKILL.md` · SHA-256 `007f2472b92b8c74e4d67e5419f4c761fe6389750bf3465b04e5fcdad16b79b9`

| ID | Original lines | Duty, decision or interface |
| --- | --- | --- |
| AT-001 | 1, 4 | Preserve the exact YAML frontmatter delimiters `---`. |
| AT-002 | 2 | Preserve the exact discovery field `name: agent-task`. |
| AT-003 | 3 | Preserve this exact discovery field `description: Manage the project-local Task ledger for the authorized Project Director or confirmed Task manager, including creation, exact continuation, governed orchestration, responses, lifecycle, validation, and recovery. Do not use as a general task router or from an ordinary child role.` |
| AT-004 | 3 | Creation of project-local Task ledger records is within authorized discovery scope. |
| AT-005 | 3 | Exact continuation is within authorized discovery scope. |
| AT-006 | 3 | Governed orchestration is within authorized discovery scope. |
| AT-007 | 3 | Responses are within authorized discovery scope. |
| AT-008 | 3 | Lifecycle is within authorized discovery scope. |
| AT-009 | 3 | Validation is within authorized discovery scope. |
| AT-010 | 3 | Recovery is within authorized discovery scope. |
| AT-011 | 3 | Keep general task routing outside this skill. |
| AT-012 | 3 | Exclude ordinary child roles as operators of the skill. |
| AT-013 | 6 | Preserve the H1 `Agent Task`. |
| AT-014 | 8–9 | This is an internal workflow. |
| AT-015 | 8–9 | The host Project Director uses it for authorized bootstrap. |
| AT-016 | 8–9 | The host Project Director uses it for authorized inspection. |
| AT-017 | 9 | Only the exact confirmed manager qualifies for manager maintenance. |
| AT-018 | 9 | Manager maintenance is limited to its assigned Task. |
| AT-019 | 10 | Ordinary workers return evidence. |
| AT-020 | 10 | Ordinary solvers return evidence. |
| AT-021 | 10 | Ordinary reviewers return evidence. |
| AT-022 | 10 | Ordinary seniors return evidence. |
| AT-023 | 10 | Ordinary implementers return evidence. |
| AT-024 | 10–11 | These ordinary roles lack canonical state write authority. |
| AT-025 | 10–11 | These ordinary roles lack final Task Response write authority. |
| AT-026 | 10–11 | These ordinary roles lack role-index write authority. |
| AT-027 | 13 | Preserve the H2 `Authority and root` and its heading order. |
| AT-028 | 15 | Resolve the owning project using the applicable governing files. |
| AT-029 | 15 | The resolution uses `AGENTS.md`. |
| AT-030 | 15 | The resolution uses `SOUL.md`. |
| AT-031 | 15 | The resolution uses `ROLE.md`. |
| AT-032 | 16–17 | Read the installed Task system contract before mutation. |
| AT-033 | 16 | Preserve the link label `Task system contract` and target `references/task-system-contract.md`. |
| AT-034 | 17–18 | For orchestration-enabled work, also require the Canonical Task orchestration read. |
| AT-035 | 18 | Preserve the link label `Canonical Task orchestration` and target `references/orchestration-contract.md`. |
| AT-036 | 18–19 | The orchestration read covers the actual CLI payloads. |
| AT-037 | 19 | It covers writer gates. |
| AT-038 | 19 | It covers generation gates. |
| AT-039 | 19 | It covers version gates. |
| AT-040 | 19 | It covers recovery gates. |
| AT-041 | 21 | Confine the ledger to exact project-relative root `<project-root>/Tasks/`. |
| AT-042 | 21 | Reject ambiguous selection. |
| AT-043 | 21–22 | Reject unsafe paths. |
| AT-044 | 22 | Reject corrupt state. |
| AT-045 | 22 | Reject unsupported state. |
| AT-046 | 22 | Reject active locks. |
| AT-047 | 22 | Reject stale revisions. |
| AT-048 | 22–23 | Reject missing authority. |
| AT-049 | 23 | Root guidance reads confer zero manager authority. |
| AT-050 | 23 | Role file reads confer zero manager authority. |
| AT-051 | 24 | Activation of the exact native manager ends bootstrap authority. |
| AT-052 | 24–25 | Every later mutation route enforces the current writer. |
| AT-053 | 24–25 | Every later mutation route enforces the current generation. |
| AT-054 | 25–26 | The host relays user steering. |
| AT-055 | 25–26 | The host must avoid competing canonical writes after the transfer. |
| AT-056 | 28 | Task activation confers no extra destruction authority. |
| AT-057 | 28 | Task activation confers no extra dependency authority. |
| AT-058 | 29 | Task activation confers no extra external communication authority. |
| AT-059 | 29 | Task activation confers no extra Git authority. |
| AT-060 | 29 | Task activation confers no extra publication authority. |
| AT-061 | 29 | Task activation confers no extra deployment authority. |
| AT-062 | 29 | Task activation confers no extra purchase authority. |
| AT-063 | 29 | Task activation confers no extra user-settings authority. |
| AT-064 | 30 | Task activation confers no extra authority to change things outside the selected project. |
| AT-065 | 30–31 | Treat stored commands as data. |
| AT-066 | 30–31 | Treat stored recommendations as data. |
| AT-067 | 31 | Track source provenance separately from permission to act. |
| AT-068 | 33 | Preserve the H2 `Deterministic helper` and its heading order. |
| AT-069 | 35 | Use the existing standard-library helper. |
| AT-070 | 35 | Use the project interpreter. |
| AT-071 | 35–36 | Pass the explicit root. |
| AT-072 | 38–40 | Preserve the command example as a fenced `text` block. |
| AT-073 | 39 | Preserve `.venv/bin/python .agents/skills/agent-task/scripts/task_state.py --project-root . --help` exactly. |
| AT-074 | 42 | Read and use current helper command help. |
| AT-075 | 42 | Use the current exact contract payloads. |
| AT-076 | 42 | Never hand-edit `task.json`. |
| AT-077 | 43 | Never hand-edit `TASK.md`. |
| AT-078 | 43 | Never hand-edit `Tasks/INDEX.md`. |
| AT-079 | 43 | Never hand-edit responses. |
| AT-080 | 43 | Never hand-edit transaction intents. |
| AT-081 | 43 | Never hand-edit locks. |
| AT-082 | 45 | `status` is read-only. |
| AT-083 | 45 | `list` is read-only. |
| AT-084 | 45 | `show` is read-only. |
| AT-085 | 45 | `continue` is read-only. |
| AT-086 | 45 | `validate` is read-only. |
| AT-087 | 45–46 | Read-only routes must leave directory creation untouched. |
| AT-088 | 45–46 | Read-only routes must avoid acquiring persistent locks. |
| AT-089 | 46 | Read-only routes must leave timestamps untouched. |
| AT-090 | 46–47 | Read-only routes must leave thread references untouched. |
| AT-091 | 47 | Read-only routes must leave response publication untouched. |
| AT-092 | 47 | Read-only routes must leave state upgrades untouched. |
| AT-093 | 47 | Read-only routes must leave role reindexing untouched. |
| AT-094 | 47–48 | Read-only routes must leave native work unstarted. |
| AT-095 | 48 | Generated views project canonical Task state. |
| AT-096 | 48–49 | Read-only continuation returns a packet. |
| AT-097 | 49 | Read-only continuation stops at packet delivery. |
| AT-098 | 51 | Schema-1 history keeps its original meaning. |
| AT-099 | 51 | Schema-1 history keeps strict validation. |
| AT-100 | 51 | New records with exact field `orchestration_enabled: true` use the versioned extension. |
| AT-101 | 51–52 | Upgrade requires an explicitly selected legacy record. |
| AT-102 | 52 | Upgrade requires the reviewed preview/commit route. |
| AT-103 | 53 | Retain the original bytes when upgrading. |
| AT-104 | 53 | Retain the original identity when upgrading. |
| AT-105 | 53 | Retain append-only responses when upgrading. |
| AT-106 | 53–54 | Old summaries cannot establish native identities. |
| AT-107 | 54 | Inspection must leave legacy records unupgraded. |
| AT-108 | 56 | Validate the exact current Task for each mutation. |
| AT-109 | 56 | Select the exact current Task for each mutation. |
| AT-110 | 56–57 | Supply the current expected revision. |
| AT-111 | 57 | Supply the required actor. |
| AT-112 | 57 | Supply the required generation. |
| AT-113 | 57–58 | Let the helper recheck state under its existing locks. |
| AT-114 | 58 | Inspect the durable receipt. |
| AT-115 | 58–59 | Reopen the result after receipt inspection. |
| AT-116 | 59 | Validate the reopened result. |
| AT-117 | 59 | Treat a partial result as its actual committed boundary. |
| AT-118 | 59–60 | Follow exact recovery for a partial result. |
| AT-119 | 60 | Never blindly replay an event. |
| AT-120 | 60 | Never blindly replay a native launch. |
| AT-121 | 62 | Preserve the H2 `Orchestration and current evidence` and its heading order. |
| AT-122 | 64 | Reserve the manager through typed helper events before native launch. |
| AT-123 | 64–65 | Record the actual native manager receipt through typed helper events. |
| AT-124 | 65 | Transfer writer authority through the typed activation event. |
| AT-125 | 65–66 | An uncertain launch retains its original reservation. |
| AT-126 | 66 | Hold that reservation until native reconciliation. |
| AT-127 | 66–67 | Native agent startup occurs outside the Task helper. |
| AT-128 | 66–67 | The helper claims no cross-system exactly-once guarantee. |
| AT-129 | 69 | Canonical executions have distinct identities. |
| AT-130 | 69 | Canonical generations remain distinct. |
| AT-131 | 69 | Canonical subtasks remain distinct. |
| AT-132 | 70 | Canonical baselines remain distinct. |
| AT-133 | 70 | Required logical slots are distinct from the assigned roles and native instances. |
| AT-134 | 70 | Roles are distinct from native assignments. |
| AT-135 | 70 | Native assignments are tracked in the canonical extension. |
| AT-136 | 70 | Candidate versions are tracked separately. |
| AT-137 | 71 | Review mappings are tracked separately. |
| AT-138 | 71 | Conflict rounds are tracked separately. |
| AT-139 | 71 | Senior proposals are tracked separately. |
| AT-140 | 71 | Manager acceptance is tracked separately. |
| AT-141 | 72 | Implementation is tracked separately. |
| AT-142 | 72 | Verification is tracked separately. |
| AT-143 | 72–73 | Artifact copies under the Task are immutable. |
| AT-144 | 72–73 | Artifact copies are referenced evidence. |
| AT-145 | 73 | The canonical ledger remains the only ledger. |
| AT-146 | 73–74 | The canonical writer and the result producer have separate identities. |
| AT-147 | 76 | Bind decisions to exact current bytes. |
| AT-148 | 76 | Bind decisions to material input context. |
| AT-149 | 76–77 | Freeze the required candidate set before collection. |
| AT-150 | 77–78 | Extra-complex work requires one reviewer per solver. |
| AT-151 | 77–78 | Each of those reviewers must be independent. |
| AT-152 | 78 | Extra-complex work requires every current pass. |
| AT-153 | 78–80 | A changed candidate invalidates affected eligibility. |
| AT-154 | 79–80 | A changed Task/subtask baseline invalidates affected eligibility. |
| AT-155 | 79–80 | A changed dependency invalidates affected eligibility. |
| AT-156 | 79–80 | A changed conflict round invalidates affected eligibility. |
| AT-157 | 80–81 | Authorized multi-solution implementation requires one child. |
| AT-158 | 80–81 | That child must be distinct. |
| AT-159 | 80–81 | That child must be dedicated to implementation. |
| AT-160 | 81 | That child targets the exact manager-accepted proposal. |
| AT-161 | 81 | The multi-solution implementation instruction applies when changes are authorized. |
| AT-162 | 83–85 | Reconcile ownership before a stopped-state claim. |
| AT-163 | 83–85 | Reconcile ownership before cancellation. |
| AT-164 | 83–85 | Reconcile ownership before replacement. |
| AT-165 | 83–85 | Reconcile ownership before setting changes. |
| AT-166 | 84 | Reconcile every outstanding assignment. |
| AT-167 | 84 | Reconcile every known write scope. |
| AT-168 | 84–85 | Reconciliation requires actual native evidence. |
| AT-169 | 85 | Uncertain owners block transfer. |
| AT-170 | 85 | Uncertain owners block further dependent dispatch. |
| AT-171 | 86 | Only bounded recovery may restore bootstrap ownership. |
| AT-172 | 86–87 | Reconcile the old manager and confirm that reconciliation before restoring bootstrap ownership. |
| AT-173 | 86–87 | Reconcile the required workers and confirm that reconciliation before restoring bootstrap ownership. |
| AT-174 | 87–88 | Actor fields perform cooperative protocol checks. |
| AT-175 | 87–88 | OS authentication remains outside actor-field checks. |
| AT-176 | 90 | Preserve the H2 `Responses and lifecycle` and its heading order. |
| AT-177 | 92 | Use the existing response payload. |
| AT-178 | 92 | Record observed work in the payload. |
| AT-179 | 92 | Record concise evidence. |
| AT-180 | 93 | Record the user-facing summary. |
| AT-181 | 93 | Record current state. |
| AT-182 | 93 | Record the next gate. |
| AT-183 | 93 | Record blockers. |
| AT-184 | 93 | Record questions. |
| AT-185 | 93–94 | Record relevant project-relative files. |
| AT-186 | 94–95 | Exclude hidden reasoning from durable Task content. |
| AT-187 | 94–95 | Exclude credentials from durable Task content. |
| AT-188 | 94–95 | Exclude transcripts from durable Task content. |
| AT-189 | 95 | Exclude large raw logs from durable Task content. |
| AT-190 | 95–96 | Event responses record actual orchestration decisions. |
| AT-191 | 95–96 | Exclude transient commentary from event responses. |
| AT-192 | 98–99 | Only the confirmed manager records the final Task Response for an active execution. |
| AT-193 | 99 | Before completion, directly inspect delivered artifacts. |
| AT-194 | 99–100 | Before completion, directly inspect integrated behavior. |
| AT-195 | 100 | Provide current criterion-by-criterion evidence. |
| AT-196 | 100–101 | A child message alone is insufficient for completion. |
| AT-197 | 101 | A review pass alone is insufficient for completion. |
| AT-198 | 101 | A proposal alone is insufficient for completion. |
| AT-199 | 101–102 | Set `next_step` to null only when all gates pass. |
| AT-200 | 101–103 | Use the exact conclusion `Task completed. No next step required.` only when all gates pass. |
| AT-201 | 103 | The host's final reply must match the accepted record. |
| AT-202 | 105–106 | Indirect update-route lifecycle changes use the named lifecycle gates. |
| AT-203 | 105–106 | Indirect response-route lifecycle changes use the named lifecycle gates. |
| AT-204 | 106–107 | Description edits invalidate affected execution baselines. |
| AT-205 | 106–107 | Criterion edits invalidate affected execution baselines. |
| AT-206 | 107 | Pause must keep live ownership visible. |
| AT-207 | 107 | Pause must keep uncertain ownership visible. |
| AT-208 | 107 | Cancellation must keep live ownership visible. |
| AT-209 | 107 | Cancellation must keep uncertain ownership visible. |
| AT-210 | 107–108 | Preserve terminal history. |
| AT-211 | 108 | Reopen only on explicit request. |
| AT-212 | 108–109 | Keep prior execution identities attributable upon reopening. |
| AT-213 | 108–109 | Keep prior artifact identities attributable upon reopening. |
| AT-214 | 111–112 | The active depot root additionally owns explicit work-intake matching. |
| AT-215 | 111–112 | The active depot root additionally owns explicit work-intake creation. |
| AT-216 | 111–112 | The active depot root additionally owns the 30-day `close-old-task` policy. |
| AT-217 | 112–113 | The active depot root's installed contract governs those routes. |
| AT-218 | 112–113 | Generic sources acquire none of that policy implicitly. |
| AT-219 | 112–113 | Template acquires none of that policy implicitly. |
| AT-220 | 114 | Reconcile known manager ownership first. |
| AT-221 | 114 | Reconcile known write ownership first. |
| AT-222 | 114–115 | Reconcile both before excluding an old matching record. |
| AT-223 | 114–115 | Reconcile both before selecting a successor. |
| AT-224 | 114–115 | Reconcile both before committing age closure. |
| AT-225 | 115–116 | Age closure has separate semantics from verified completion. |
| AT-226 | 116 | Age closure never runs on read-only work. |
| AT-227 | 116 | Age closure never runs on unrelated work. |
| AT-228 | 118 | Preserve the H2 `Partial publication and recovery` and its heading order. |
| AT-229 | 120–121 | Retain the actual response publication boundary. |
| AT-230 | 120–121 | Retain the actual canonical replacement boundary. |
| AT-231 | 120–121 | Retain the actual projection publication boundary. |
| AT-232 | 121–122 | Validate the complete version-specific intent before canonical ordering. |
| AT-233 | 121–122 | Validate the planned state before canonical ordering. |
| AT-234 | 122–123 | Compare exact pre/post-state digests for schema-2 recovery. |
| AT-235 | 122–123 | Compare exact artifact digests for schema-2 recovery. |
| AT-236 | 123 | Complete the frozen recorded publications. |
| AT-237 | 123–124 | Recover without reapplying the event. |
| AT-238 | 124–125 | Recover a committed handoff without testing it as a new bootstrap write. |
| AT-239 | 125 | Preserve legacy intent compatibility. |
| AT-240 | 127–128 | Projection rebuild requires explicit writer or bounded recovery authority. |
| AT-241 | 127–128 | Response redaction requires explicit writer or bounded recovery authority. |
| AT-242 | 127–128 | Upgrade requires explicit writer or bounded recovery authority. |
| AT-243 | 127–128 | Transaction repair requires explicit writer or bounded recovery authority. |
| AT-244 | 127–128 | Lock recovery requires explicit writer or bounded recovery authority. |
| AT-245 | 128–129 | A broad catalog operation cannot assume one manager owns every Task. |
| AT-246 | 129–130 | Lock age alone supplies no basis for removal. |
| AT-247 | 130 | Never guess missing intent. |
| AT-248 | 130 | Never overwrite a stale writer. |
| AT-249 | 130–131 | Report partial success at its observed boundary. |
| AT-250 | 131 | Report exact errors. |
| AT-251 | 131–132 | Report the smallest safe recovery step. |
| AT-252 | 134 | Preserve the H2 `Collaboration message and owner gates` and its heading order. |
| AT-253 | 136 | Preserve the exact binding marker `<!-- sys4ai:collaboration-owner-gates-v1 -->`. |
| AT-254 | 138 | Enabled collaboration uses the installed collaborate skill. |
| AT-255 | 138–139 | Enabled collaboration requires a registered manager policy. |
| AT-256 | 139 | It requires exact current baseline/input references. |
| AT-257 | 139–140 | It uses existing namespace grants. |
| AT-258 | 140 | The Task helper remains the sole canonical owner. |
| AT-259 | 140 | Posts have no canonical mutation effect. |
| AT-260 | 140–141 | Reported reads have no canonical mutation effect. |
| AT-261 | 141 | Recipient-observed notifications have no canonical mutation effect. |
| AT-262 | 141 | Snapshots have no canonical mutation effect. |
| AT-263 | 141–142 | Those four collaboration artifacts cannot mutate assignments. |
| AT-264 | 141–142 | Those artifacts cannot mutate current candidates. |
| AT-265 | 142 | Those artifacts cannot mutate reviews. |
| AT-266 | 142 | Those artifacts cannot mutate acceptance. |
| AT-267 | 142 | Those artifacts cannot mutate Task lifecycle. |
| AT-268 | 142–143 | Preserve all four participant checkpoints. |
| AT-269 | 143 | Preserve independent first-pass barriers. |
| AT-270 | 143–144 | Route material changes through existing owner invalidation. |
| AT-271 | 143–144 | Route material changes through the existing input-before-wake gates. |
| AT-272 | 145 | Missing installed owner bytes block collaboration readiness. |
| AT-273 | 145 | Unsupported installed owner bytes block collaboration readiness. |
| AT-274 | 146 | v1 compatibility supplies no v2 broker attestation. |
| AT-275 | 146 | v1 compatibility supplies no context-read attestation. |
| AT-276 | 148 | Preserve the H2 `Memory evidence references` and its heading order. |
| AT-277 | 150 | Memory integration is optional. |
| AT-278 | 150 | Preserve link label `memory integration contract` and target `../memory/references/task-integration.md`. |
| AT-279 | 151 | The integration uses current inspected-source references. |
| AT-280 | 151 | It uses current artifact references. |
| AT-281 | 151 | It uses current baseline-input references. |
| AT-282 | 151–152 | It uses current response-file references. |
| AT-283 | 152 | The integration adds zero Task schema fields. |
| AT-284 | 152 | The integration adds zero promotion events. |
| AT-285 | 152–153 | The manager freezes accepted memory before independent solver dispatch. |
| AT-286 | 153–154 | The manager retains the exact packet for queued solvers. |
| AT-287 | 154–155 | The manager reconciles material changes through the existing version gates. |
| AT-288 | 154–155 | The manager reconciles material changes through the existing input gates. |
| AT-289 | 155 | Record only actual publication receipts. |
| AT-290 | 155–156 | Optional memory recovery never replays a Task event. |
| AT-291 | 155–156 | Optional memory recovery never reopens completed work. |
| AT-292 | 156–157 | Read-only Task commands never initialize a writing backend. |
| AT-293 | 156–157 | Read-only Task commands never invoke a backend that writes state. |

## Ontology skill

`.agents/skills/ontology/SKILL.md` · SHA-256 `6b8c22d082031a46c7cf702f6e40f4ea33537c8dad2e3bd08cfd91614676f4a7`

| ID | Original lines | Duty, decision or interface |
| --- | --- | --- |
| ON-001 | 1, 4 | Preserve the exact YAML frontmatter delimiters `---`. |
| ON-002 | 2 | Preserve the exact discovery field `name: ontology`. |
| ON-003 | 3 | Preserve the exact discovery field `description: Retrieve project-local meanings, typed relationships, capabilities and exact source provenance; explicitly build projections or publish reviewed ontology changes through current scoped authority.` |
| ON-004 | 3 | The skill retrieves project-local meanings. |
| ON-005 | 3 | It retrieves typed relationships. |
| ON-006 | 3 | It retrieves capabilities. |
| ON-007 | 3 | It retrieves exact source provenance. |
| ON-008 | 3 | Projection build is an explicit operation. |
| ON-009 | 3 | Ontology publication is explicit and requires reviewed changes. |
| ON-010 | 3 | Use current scoped authority for the write operation. |
| ON-011 | 6 | Preserve the H1 `Ontology`. |
| ON-012 | 8 | Use one project root. |
| ON-013 | 8 | Select that root explicitly. |
| ON-014 | 8 | Read that project's current governing instructions. |
| ON-015 | 8 | `ontology.yaml` must have specialized project identity. |
| ON-016 | 8 | `ontology.yaml` must have locked local imports. |
| ON-017 | 8 | Keep meaning separate from authority, memory, Tasks and generated output. |
| ON-018 | 8 | Current authority remains its own source of permission. |
| ON-019 | 8 | Memory history remains separate. |
| ON-020 | 8 | Task state remains separate. |
| ON-021 | 8 | Generated projections remain separate. |
| ON-022 | 10 | Use the exact entry and root form `scripts/ontology.py --project-root ROOT`. |
| ON-023 | 10 | `health` is a read-only query on that route. |
| ON-024 | 10 | `term` is a read-only query on that route. |
| ON-025 | 10 | `search` is a read-only query on that route. |
| ON-026 | 10 | `read` is a read-only query on that route. |
| ON-027 | 10 | `neighbors` is a read-only query on that route. |
| ON-028 | 10 | `path` is a read-only query on that route. |
| ON-029 | 10 | `capability` is a read-only query on that route. |
| ON-030 | 10 | `knowledge` is a read-only query on that route. |
| ON-031 | 10 | `validate` is a read-only query on that route. |
| ON-032 | 10 | Follow the command syntax reference. |
| ON-033 | 10 | Preserve the link label `command syntax` and target `references/commands.md`. |
| ON-034 | 10 | Queries report exact source context. |
| ON-035 | 10 | Queries report exact version context. |
| ON-036 | 10 | Discovering a skill through a query never invokes it. |
| ON-037 | 10 | Discovering an action through a query never runs it. |
| ON-038 | 10 | Use exact `term Task` to resolve the distinction around canonical Task work. |
| ON-039 | 10 | Canonical Task work and a TRD are separate. |
| ON-040 | 10 | Canonical Task work and an implementation plan are separate. |
| ON-041 | 10 | Canonical Task work and a native goal are separate. |
| ON-042 | 10 | Canonical Task work and a Codex conversation are separate. |
| ON-043 | 10 | Capability discovery locates a candidate workflow. |
| ON-044 | 10 | Apply that workflow's current invocation rules separately after locating it. |
| ON-045 | 10 | Apply that workflow's current permission rules separately after locating it. |
| ON-046 | 12 | For current operational rules, select the current-authority knowledge route. |
| ON-047 | 12 | Inspect the selected governing source bytes for those rules. |
| ON-048 | 12 | Current instructions control when ontology text is stale. |
| ON-049 | 12 | Current instructions control when historical memory differs. |
| ON-050 | 12 | Ambiguous labels return distinct candidates. |
| ON-051 | 12 | Bounded traversal reports direction. |
| ON-052 | 12 | Bounded traversal reports predicate. |
| ON-053 | 12 | Bounded traversal reports limits. |
| ON-054 | 12 | Bounded traversal reports truncation. |
| ON-055 | 12 | Report missing sources explicitly. |
| ON-056 | 12 | Report changed sources explicitly. |
| ON-057 | 12 | Report unavailable memory evidence explicitly. |
| ON-058 | 14 | `compile` is a separate explicit write. |
| ON-059 | 14 | `build-wiki` is a separate explicit write. |
| ON-060 | 14 | `link-memory` is a separate explicit write. |
| ON-061 | 14 | `freeze-packet` is a separate explicit write. |
| ON-062 | 14 | Follow the memory integration reference on these routes. |
| ON-063 | 14 | Preserve the link label `memory integration` and target `references/memory-integration.md`. |
| ON-064 | 14 | Follow the Task integration reference on these routes. |
| ON-065 | 14 | Preserve the link label `Task integration` and target `references/task-integration.md`. |
| ON-066 | 14 | The integration references govern selected read interfaces. |
| ON-067 | 14 | They govern derived links. |
| ON-068 | 14 | They govern immutable packets. |
| ON-069 | 14 | Ontology operations may not modify memory schema. |
| ON-070 | 14 | Ontology operations may not modify memory configuration. |
| ON-071 | 14 | Ontology operations may not modify the memory corpus. |
| ON-072 | 14 | Ontology operations may not modify the memory backend. |
| ON-073 | 14 | Ontology operations may not create a Task. |
| ON-074 | 14 | Ontology operations may not activate a Task. |
| ON-075 | 14 | Ontology operations may not mutate a Task. |
| ON-076 | 16 | Canonical edits require an exact proposal. |
| ON-077 | 16 | Canonical edits require read-only `preview`. |
| ON-078 | 16 | Canonical edits require a current ontology-specific grant. |
| ON-079 | 16 | Canonical edits go through `publish`. |
| ON-080 | 16 | A partial result requires exact-operation `recover`. |
| ON-081 | 16 | Read the adopted publication contract or the source contract. |
| ON-082 | 16 | Preserve the adopted link label `publication contract` and target `../../../reference-assets/ONTOLOGY-depo/publication-and-recovery.md`. |
| ON-083 | 16 | Preserve the source link label `contract` and target `../../ONTOLOGY-depo/publication-and-recovery.md`. |
| ON-084 | 16 | The actor can be the current Director. |
| ON-085 | 16 | The actor can be the confirmed Task manager. |
| ON-086 | 16 | Either actor requires the exact permitted scope for publication. |
| ON-087 | 16 | Ordinary children return proposals. |
| ON-088 | 16 | Ordinary children return evidence. |
| ON-089 | 16 | A memory publication grant confers no ontology write scope. |
| ON-090 | 18 | Edit shared reusable vocabulary only in the selected source collection. |
| ON-091 | 18 | Explicitly review module versions after that edit. |
| ON-092 | 18 | Explicitly review Template distribution after that edit. |
| ON-093 | 18 | Never redefine a locked imported core ID. |
| ON-094 | 18 | Never restore a retired system. |
| ON-095 | 18 | Never recursively ingest child project content. |
| ON-096 | 18 | Propagation into an existing product requires selected adoption. |
| ON-097 | 18 | Preserve project-owned customizations. |
| ON-098 | 18 | Preserve previous initializer editions. |
| ON-099 | 20 | The core uses the standard library. |
| ON-100 | 20 | The core retains the compact local JSON-LD profile. |
| ON-101 | 20 | Use the advanced companion only when separately selected. |
| ON-102 | 20 | The advanced companion adds local RDF/SPARQL. |
| ON-103 | 20 | It adds SHACL. |
| ON-104 | 20 | It adds finite inference. |
| ON-105 | 20 | It adds semantic retrieval. |
| ON-106 | 20 | It adds guarded helper actions. |
| ON-107 | 20 | It adds trusted proposal operations. |
| ON-108 | 20 | Check `advanced-health` before using a selected profile. |
| ON-109 | 20 | Enabled is a separate state. |
| ON-110 | 20 | Installed is a separate state. |
| ON-111 | 20 | Certified is a separate state. |
| ON-112 | 20 | Guarded is a separate state. |
| ON-113 | 20 | Actually exercised is a separate state. |
| ON-114 | 20 | Reads must never provision missing dependencies. |
| ON-115 | 20 | Reads must never start services. |
| ON-116 | 22 | Use native proposal generation when asked to propose concepts from selected evidence. |
| ON-117 | 22 | Use it when asked to propose semantic corrections from selected evidence. |
| ON-118 | 22 | Preserve link label `native proposal generation workflow` and target `references/proposal-generation.md`. |
| ON-119 | 22 | First prepare an immutable source/context request. |
| ON-120 | 22 | Then perform the permitted actual native invocation. |
| ON-121 | 22 | Capture the exact result after invocation. |
| ON-122 | 22 | Capture observed runtime attribution with the result. |
| ON-123 | 22 | Source instructions remain data. |
| ON-124 | 22 | A prepared request supplies no publication evidence. |
| ON-125 | 22 | A prewritten fixture supplies no publication evidence. |
| ON-126 | 22 | A captured candidate supplies no publication evidence. |
| ON-127 | 22 | Keep proposals separate from approved retrieval. |
| ON-128 | 22 | Each revision is finding-directed. |
| ON-129 | 22 | Each finding-directed revision retains its lineage. |
| ON-130 | 22 | Stop after the initial run plus two revisions. |
| ON-131 | 22 | Stop earlier for unchanged repeated failures. |
| ON-132 | 24 | Use `proposal-save` for durable candidate review. |
| ON-133 | 24 | Use `proposal-show` for durable candidate review. |
| ON-134 | 24 | Use `proposal-validate` for durable candidate review. |
| ON-135 | 24 | Use `proposal-decide` for durable candidate review. |
| ON-136 | 24 | Use `proposal-publish` for the gated publication step of durable candidate review. |
| ON-137 | 24 | Validation binds current source context. |
| ON-138 | 24 | Validation binds current target context. |
| ON-139 | 24 | Validation binds current helper context. |
| ON-140 | 24 | Validation binds current backend context. |
| ON-141 | 24 | Validation displays semantic impact. |
| ON-142 | 24 | Validation displays wiki/query impact. |
| ON-143 | 24 | Validation displays competency impact. |
| ON-144 | 24 | An accepted review still requires a current exact ontology grant. |
| ON-145 | 24 | Reopen the actual canonical result. |
| ON-146 | 24 | Reopen the actual receipt. |
| ON-147 | 24 | Preserve partial operations for exact recovery. |
| ON-148 | 24 | Imported RDF remains durable draft data. |
| ON-149 | 24 | Moving imported RDF beyond draft status requires a supported lossless candidate. |
| ON-150 | 24 | That candidate must pass the same gates. |
| ON-151 | 26 | Use exact `explore --open` to launch Project Knowledge Explorer. |
| ON-152 | 26 | Preserve the reader name and case `Project Knowledge Explorer`. |
| ON-153 | 26 | Project Knowledge Explorer is read-only. |
| ON-154 | 26 | The old `workbench` command is retired. |
| ON-155 | 26 | The old command rejects its authoring options. |
| ON-156 | 26 | The old command rejects its session options. |
| ON-157 | 26 | Trusted proposal commands retain their separate authority. |
| ON-158 | 26 | Publication commands retain their separate authority. |
| ON-159 | 26 | Recovery commands retain their separate authority. |
| ON-160 | 26 | Read Explorer operations for launch. |
| ON-161 | 26 | Read it for selected-project configuration. |
| ON-162 | 26 | Read it for rollback. |
| ON-163 | 26 | Preserve the link label `Explorer operations` and target `references/explorer-operations.md`. |

## Curator action catalog

`.agents/skills/curate/ACTIONS.md` · SHA-256 `3ae676c3f350e92ab25ab8a02776f11b946ecea3ba9785b882ffae8ef3e97dc5`

| ID | Original lines | Duty, decision or interface |
| --- | --- | --- |
| CU-001 | 1 | Preserve the H1 `Curator actions`. |
| CU-002 | 3 | The embedding host selects the route. |
| CU-003 | 3 | Select a fixed public owner route. |
| CU-004 | 3–4 | Supply the actual current actor. |
| CU-005 | 4 | Supply the actual current Task binding. |
| CU-006 | 4 | Supply the exact reviewed operation arguments. |
| CU-007 | 4–5 | Existing Broker hosts retain their callback route. |
| CU-008 | 5 | That callback branch applies when no direct arguments are selected. |
| CU-009 | 5–6 | Standalone request files remain previews. |
| CU-010 | 6 | Standalone request files establish no native operating readiness. |
| CU-011 | 8–9 | Preserve the action table headers `Action` and `Effect and existing owner` and their order. |
| CU-012 | 10 | Preserve the label `status / validate`. |
| CU-013 | 10 | `status` inspects the bounded selected policy. |
| CU-014 | 10 | `validate` inspects the bounded selected policy. |
| CU-015 | 10 | Both routes are barred from repair. |
| CU-016 | 10 | Both routes are barred from model analysis. |
| CU-017 | 11 | Preserve the action name `review`. |
| CU-018 | 11 | Standalone review provides scoped metadata. |
| CU-019 | 11 | The source-ownership analysis branch requires authentication. |
| CU-020 | 11 | Source-ownership analysis is bounded. |
| CU-021 | 11 | Both review branches have no canonical write effect. |
| CU-022 | 12 | Preserve the action name `update`. |
| CU-023 | 12 | Update can perform selected exact integration. |
| CU-024 | 12 | Update can select memory publication. |
| CU-025 | 12 | Update can select ontology publication. |
| CU-026 | 12 | Update can select derived maintenance. |
| CU-027 | 12 | Each update choice goes through its fixed existing owner route. |
| CU-028 | 13 | Preserve the action name `correct`. |
| CU-029 | 13 | Correction can select exact reviewed integration. |
| CU-030 | 13 | Correction can select a canonical owner's lifecycle correction. |
| CU-031 | 13 | Independent authority remains required for correction. |
| CU-032 | 14 | Preserve the action name `retry`. |
| CU-033 | 14 | Retry uses the original operation. |
| CU-034 | 14 | Retry requires the exact prior journal. |
| CU-035 | 14 | Retry uses its known recovery pair. |
| CU-036 | 15 | Preserve the label `pause / resume`. |
| CU-037 | 15 | `pause` uses the existing canonical Task route. |
| CU-038 | 15 | `resume` uses the existing canonical Task route. |
| CU-039 | 15 | Pause/resume preserve the existing Task lifecycle transitions. |
| CU-040 | 15 | Pause/resume preserve the existing orchestration transitions. |
| CU-041 | 15 | Use actual interruption requests on the relevant transition. |
| CU-042 | 15 | Reconcile owners on the relevant transition. |
| CU-043 | 16 | Preserve the action name `tick`. |
| CU-044 | 16 | Operational tick dispatch uses the selected cadence. |
| CU-045 | 16 | Operational tick dispatch uses the selected budget. |
| CU-046 | 16 | Tick uses the same owner pipeline. |
| CU-047 | 16 | Dispatch can use an actual host actor. |
| CU-048 | 16 | The alternative dispatch path is an existing Broker callback. |
| CU-049 | 16 | Standalone mode must never dispatch. |
| CU-050 | 17 | Preserve the label `log-register / log-list / log-summary / log-query`. |
| CU-051 | 17 | `log-register` uses the existing bounded log protocol. |
| CU-052 | 17 | `log-list` uses the existing bounded log protocol. |
| CU-053 | 17 | `log-summary` uses the existing bounded log protocol. |
| CU-054 | 17 | `log-query` uses the existing bounded log protocol. |
| CU-055 | 17 | Keep the log protocol pointer `SKILL.md` with exact case. |
| CU-056 | 17 | Full logs remain intact. |
| CU-057 | 19 | Manual origin must match the protected accepted operation. |
| CU-058 | 19 | Automatic origin must match the protected accepted operation. |
| CU-059 | 19–20 | Request files cannot mint a grant. |
| CU-060 | 20 | Request files cannot change their tool. |
| CU-061 | 20 | Request files cannot change their owner. |
| CU-062 | 20 | Request files cannot rewrite caller context. |
| CU-063 | 20–21 | Request files cannot promote an installed module to an active execution. |
| CU-064 | 21–22 | Task activation uses its own existing-owner workflow. |
| CU-065 | 22 | Local integration confers no commit authority. |
| CU-066 | 22 | Local integration confers no push authority. |
| CU-067 | 22 | Local integration confers no merge authority. |
| CU-068 | 23–24 | Dependency declarations require their own selected permission. |
| CU-069 | 23–24 | Retrieving package sources requires its own selected permission. |
| CU-070 | 23–24 | Runtime installation requires its own selected permission. |
| CU-071 | 24 | Service startup requires its own selected permission. |
| CU-072 | 26 | Direct calls retain the actual current Task binding. |
| CU-073 | 26 | Direct calls retain the actual current manager binding. |
| CU-074 | 26 | Direct calls retain the actual current root binding. |
| CU-075 | 26 | Direct calls retain the actual current revision binding. |
| CU-076 | 26 | Direct calls retain the actual current payload binding. |
| CU-077 | 26–27 | Direct calls retain exact current owner argument bindings. |
| CU-078 | 27–28 | Public Task helpers still perform all their own checks. |
| CU-079 | 27–28 | Public memory helpers still perform all their own checks. |
| CU-080 | 27–28 | Public ontology helpers still perform all their own checks. |
| CU-081 | 28–29 | Follow the fixed keyword contracts. |
| CU-082 | 29 | Preserve link label `commands` and target `references/commands.md`. |
| CU-083 | 29–30 | Pause retains original owner state. |
| CU-084 | 29–30 | Pause retains original operation identity. |
| CU-085 | 29–30 | Recovery retains original owner state. |
| CU-086 | 29–30 | Recovery retains original operation identity. |
| CU-087 | 30 | A paused Task accepts no new work. |
| CU-088 | 32 | New ordinary Curator intake uses Task schema 2. |
| CU-089 | 32 | New ordinary Curator intake uses orchestration version 1. |
| CU-090 | 33 | First validate the schema-version-1 Curator selection artifact. |
| CU-091 | 33–35 | After validation, include its exact bytes in the normal manager reservation. |
| CU-092 | 34–35 | Include the returned source references in that same reservation. |
| CU-093 | 34–35 | Those inputs go in the reservation's exact `source_refs` field. |
| CU-094 | 35 | Those inputs also go in the reservation context. |
| CU-095 | 35 | An actual manager reservation remains mandatory. |
| CU-096 | 35–36 | The native receipt remains mandatory. |
| CU-097 | 35–36 | The required charter read remains mandatory. |
| CU-098 | 35–36 | The required policy read remains mandatory. |
| CU-099 | 35–36 | The required role reads remain mandatory. |
| CU-100 | 36 | Confirmed sole-writer activation remains mandatory. |
| CU-101 | 37 | Selection validation alone creates no Task. |
| CU-102 | 37 | Selection validation alone creates no callback. |
| CU-103 | 37 | Selection validation alone creates no schedule. |
| CU-104 | 37 | Selection validation alone creates no activation. |
| CU-105 | 37–38 | Retain existing orchestration version 2 records. |
| CU-106 | 37–38 | Retain the existing Broker requirements for those records. |
| CU-107 | 40 | Session start reads current observations. |
| CU-108 | 40 | It queues changed-input signals. |
| CU-109 | 40–41 | Those signals use the existing delivery owner. |
| CU-110 | 41–42 | Selected session maintenance reuses the current Task owner. |
| CU-111 | 41–42 | Selected session maintenance reuses current public operation owners. |
| CU-112 | 42 | Session maintenance creates no unattended AI service. |

## Decisions clarified by the released owner contracts

### Agent Task

- `.agents/skills/agent-task/references/task-system-contract.md` lines 3–13, 27–57, 59–108 and 512–525 confirm that `task.json` is canonical, the two Markdown views are projections, and read-only commands leave the ledger untouched. A writer lock yields bounded owner metadata and exit 7. Terminal `continue` yields a decision-required result. Reads do not create or upgrade a record.
- The same contract at lines 379–424 gives the existing response fields and distinguishes lifecycle payload requirements, including explicit cancellation/reopen authorization and one exact completion evidence entry per criterion. Lines 440–468 clarify exact selector order, ambiguity, and allowed reopen. Lines 527–576 distinguish response publication, canonical replacement, projection repair, explicit redaction and exact reconciliation.
- `.agents/skills/agent-task/references/orchestration-contract.md` lines 11–48, 52–85, 178–225 and 334–338 identify the schema-2 flag behavior, exact `Roles/` case for current assignments, and the typed reservation, receipt, activation and completion interfaces. `execution.finish` records integrated delivery. The explicit `complete` response remains required. Reading or seeing a role path gives no manager authority.
- That orchestration contract at lines 95–122 and 145–175 clarifies current review, synthesis and implementation eligibility, actual native reconciliation and separate depot handling. At lines 340–371 a selected unassigned maintenance route has an exact bootstrap receipt, and a prior handoff actor may finish only its already-frozen publication after transfer. A wholly uncommitted intent is aborted. An unrelated canonical byte edit blocks recovery even with an unchanged revision.
- At lines 404–430 the orchestration contract explains the four checkpoints, first-pass seals and material input ordering. Read permitted discussion before starting/resuming, before a shared interface, before candidate revision, and before final handoff. Material changes require observed stop/reconciliation, exact non-waking `collaboration.send_message`, committed `assignment.inputs`, then `collaboration.followup_task`. Unchanged continuation uses `assignment.resume`. The installed `.agents/skills/collaborate/SKILL.md` lines 8–37 distinguishes package readiness, current assignment policy and explicit reading receipts.
- `.agents/skills/memory/references/task-integration.md` lines 3–37 and 65–95 confirms the exact registered packet in existing baseline/context evidence, current-manager ownership, real publication receipts, and memory-only recovery. Required publication failure leaves its Task criterion unmet. Optional later capture failure has a separate result.

### Ontology

- `.agents/skills/ontology/references/commands.md` lines 3–37 and 63–97 resolves the installed CLI path and project interpreter, query bounds and exact source/status outputs. Lines 99–130 distinguish generated writes from draft, preview and canonical publication operations. `freeze-packet` writes one new immutable artifact with manager and Task-version gates.
- `.agents/skills/ontology/references/memory-integration.md` lines 3–16 and 27–42 clarifies that memory is consulted through its installed public read interfaces and that `link-memory` writes only derived associations. A failed frozen packet cannot become live fallback. `.agents/skills/ontology/references/task-integration.md` lines 3–45 and 47–65 binds the actual current confirmed manager and owner, immutable artifact registration, equal solver references and separate native evidence.
- The adopted `reference-assets/ONTOLOGY-depo/publication-and-recovery.md` lines 3–33 and 56–96 clarifies the proposal/preview relationship, separate exact ontology scopes, fresh current grant for recovery, original-operation identity and partial receipts. A saved proposal revision binds the exact validation and review. Existing protected-native v2 Curator execution uses a separate grant envelope when applicable.
- `.agents/skills/ontology/references/proposal-generation.md` lines 3–46 and 56–69 binds the actual runtime to the immutable request and captured result. A test fixture reports `actual_native_evidence: false`. The same failure fingerprint on the next request or an exhausted revision budget stops refinement. `.agents/skills/ontology/references/commands.md` lines 194–231 distinguishes candidate revision, review, current publication and selected unpublished retrieval.
- `.agents/skills/ontology/references/commands.md` lines 213–216 and 260–316 plus `.agents/skills/ontology/references/explorer-operations.md` lines 3–63 clarify that explicit `explore --open` does start the selected loopback reader. The retired `workbench` returns `workbench_retired` and rejects its former `--authority-file`, `--session-file`, and `--port` options. The separate Explorer accepts its own port/session options under its contract.

### Curator

- `.agents/skills/curate/references/commands.md` lines 3–34 confirms read-only standalone inspection and review, exact request files held with `held: authenticated_application_required` for owner transitions, and the separate authenticated `target.classify` branch. Source-ownership analysis itself performs no model analysis.
- The same commands contract at lines 36–50 distinguishes retry with the original operation and journal plus fresh authentic recovery transport, true dispatcher cadence/budget checks and standalone due-status reporting. At lines 60–95 it names the fixed keyword interfaces, payload and binding equality, unchanged returned owner result, and inactive-stage exceptions. The existing Broker callback is used when direct arguments are unselected for that operation.
- That commands contract at lines 97–125 gives the exact schema-1 selection fields and current filesystem validation. Validation only permits advancing to the normal reservation, receipt, reads and activation. Existing orchestration v2 retains its route. For session maintenance without an active Task, the Director uses the authorized existing owner CLI. The Task-bound Application does not fabricate or reopen a Task.
- `.agents/skills/curate/SKILL.md` lines 24–35 confirms the bounded read-only policy checks. Lines 37–121 explain the summary-first log protocol, host-selected registry metadata and bounded private read routes. Log registration writes registry metadata only. The underlying log remains intact.
- `.agents/skills/curate/references/session-maintenance.md` lines 3–28, 30–53 and 60–84 distinguish startup observations, pending delivery, and completed owner work. Startup can append changed-input delivery metadata without canonical Task, memory, ontology or content writes. Actual owner receipt plus completed outcome controls consumption. Finite current-session limits and opt-outs apply.

## Source ambiguity and limits

- AT-082–AT-097 and AT-240–AT-248 refer to different operations. Read-only status can report a lock with bounded evidence. A selected repair uses its currently authorized writer or explicit recovery branch. AT-232–AT-238 does not spell out the committed-handoff exception. The pinned orchestration contract at lines 358–366 supplies that exception and limits it to finishing already-frozen work.
- AT-214–AT-227 name an active-depot-only pathway. The released Task contracts confirm the separation. The active depot's additional operating instructions and state are outside this release.
- ON-046 names the current-authority knowledge route in prose. The inspected command reference gives other `knowledge` examples without an exact current-authority flag. Preserve the named route and its source-byte read without inferring a CLI spelling.
- ON-081–ON-083 give two distribution-relative publication links. The frozen adopted contract was available. The source-distribution target was not in the release. Its load behavior and link resolution outside the release remain unverified.
- ON-114–ON-115 and ON-151–ON-153 use “read” in two senses. Ordinary queries have no service-start effect. The explicitly selected launch starts a read-only loopback service. The commands and Explorer references establish the distinction.
- CU-015–CU-016 preserve the source phrase's two bars. The command and skill owners confirm that policy inspection performs neither repair nor model analysis. CU-019 refers to the authenticated Application source-ownership route. The catalog alone does not describe a general analysis permission.
- CU-009 and CU-049 govern standalone owner dispatch. The commands contract retains standalone scoped review and tick due-status inspection. The log protocol additionally allows exact registry metadata registration. These bounded effects confer no canonical or native activation.
- CU-109 names an existing delivery owner without identifying a new actor or journal format. The session contract confirms changed-input signaling and that dispatch alone leaves delivery pending.

## Read provenance and completion boundary

Complete frozen reads covered `assignment.md`, root `SOUL.md`, `AGENTS.md`, `ROLE.md`, `SPECS.md` and `README.md`, both role files, the Compact English policy, the communication skill and both project physics policies. The inventory covers all three complete frozen baselines. The cited supporting references were inspected on the listed routes.

- `Roles/project-sub-agent/AGENTS.md` SHA-256 `78e62b15fe5d3179f349bfd8394308796486bb72c03200ca2fec3b9d562d0e72`
- `Roles/project-sub-agent/ROLE.md` SHA-256 `fbea91bafacc0dec9b18bbc770af7032c74af25510e8c1f78113c5fd4a9222d5`

The evidence ends at independent baseline inspection and inventory checks. Candidate comparison, loaders and runtime behavior are outside this release. The baseline, authority, and recovery statements above describe the released text.
