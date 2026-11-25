# Collaboration candidate r2 targeted fidelity review

All seven material findings from the [r1 review](CANDIDATE-REVIEW-r1.md) are resolved on the five exact r2 inputs. The targeted review found no material hold and no newly introduced decision drift. Two prior precision points retain shorter wording. The actor-bound assessments and actual native proof requirements continue to establish the same gates.

## Verified inputs

Paths are relative to `.agents/skills/collaborate/`. B is the frozen baseline. R1 and R2 identify candidate line numbers at their verified digests.

| Path | R1 lines | R2 lines | R2 SHA-256 |
| --- | ---: | ---: | --- |
| `SKILL.md` | 57 | 59 | `3fed8d8e86b52d3796f460ae1b11905b487046061e56e8a9f8a5ffbe70a7fc77` |
| `references/collaboration-contract.md` | 159 | 159 | `041a01456997323ff18e348882485c54e505eecd0a9306d36cbdec086b92bf87` |
| `references/commands.md` | 157 | 157 | `1d146697f925bbdde694bbbba33348555f290be526876198dbc689e23dbd26c7` |
| `references/task-integration.md` | 60 | 61 | `fd135197de81aa4cb81d9840319a6706abeea156d1be9d51ce843bd177923780` |
| `references/native-delivery.md` | 51 | 51 | `608097c6c6f2d464a1af49eb3d3f8b99af33b66743dd0e8dfaa623cb11a32a88` |

The prior independent inventory matches SHA-256 `d9e66fe47377ed6730eb904efa8e5482df89a81e305f8011df831a09002f3819` and the r1 review matches `a61e607ac3d9d7633207c36398739381cec4728e1607cf436d0f31d04c255448`. Canonical role hashes match `78e62b15fe5d3179f349bfd8394308796486bb72c03200ca2fec3b9d562d0e72` for `Roles/project-sub-agent/AGENTS.md` and `fbea91bafacc0dec9b18bbc770af7032c74af25510e8c1f78113c5fd4a9222d5` for `Roles/project-sub-agent/ROLE.md`.

## Material finding readback

| Finding and baseline evidence | R1 → R2 | Disposition on R2 |
| --- | --- | --- |
| 1. Candidate submission checkpoint and exchange stop. Skill B 27–40. | Skill 26–27 → 27–28, 34–37 → 35–39. | Resolved. R2 requires reading before submission and keeps start/resume, reliance on the shared interface, and final handoff. Help stays within the existing assignment and new work goes to the manager. Only the exchange stops at an answered question, phase end or unchanged discussion without new evidence. |
| 2. Runtime proof and scope of an independent solution. Skill B 42–46. | Skill 42–44 → 44–46. | Resolved. R2 explicitly requires separate runtime proof of native context independence for an independent solution. Verified common-store operation and cooperative helper scope remain separate conditions. |
| 3. Count coverage, late release and unread unaffected by notification alone. Contract B 87–94, 157–165. | Contract 86–91 → 86–91, 155–156 → 155–156. | Resolved. Bounded results retain eligible total, returned and remaining counts and exact hashes. The exact-version acknowledgement/handling rule stays in place. An earlier sealed message can enter unread when it becomes visible. Notification alone leaves unread unchanged, and qualifying delivery evidence clears only that recipient's pending notification. |
| 4. Pending output identifies the actual bound native recipient. Commands B 67–71. | Commands 68–72 → 68–72, changed line 69. | Resolved. R2 preserves the logical assignment argument, actual bound native recipient, bounded title, exact source, urgency, transport and non-waking flag. |
| 5. Adoption permission and base setup edition. Commands B 136–147. | Commands 135–136 → 135–136, 141–142 → 141–142. | Resolved. Review precedes copying. Absent or byte-identical targets may be adopted and customization stops adoption. Preserve the base setup edition when adding Collaboration through the existing module receipt. The remaining manifest, role-index, history and runtime boundaries in 134–143 carry through. |
| 6. Policy writer, canonical read actor and exact API preflight. Task integration B 3–8, 16–21, 35–40, 47–55. | Task integration 5 → 5, 16 → 16, 35 → 35–36, 46–52 → 47–53. | Resolved. The manager produces and registers the bound policy version. The adapter calls the installed validator and canonical APIs and checks the exact required interface before invoking gates. Complete installed-profile matching before provider execution, current/depot-v1 distinctions, frozen buffers, target checks and cache freshness remain in place. |
| 7. Actual active sender session and all applicable initial gates for manager-directed delivery. Native delivery B 3–8, 22–31. | Native delivery 4 → 4, 22–24 → 22–24. | Resolved. R2 places the native call in the sender's active session. Any required initial candidate or assigned first-review gate keeps substantive titles, IDs and paths sealed, including in manager-directed notification. Exact canonical release, withheld counts, closed operational notices and ordinary generic/component routes remain intact. |

## Local precision and remaining changed clauses

| Baseline obligation | R1 → R2 | Readback |
| --- | --- | --- |
| Legacy schema 1 stays readable through its own Task helper. Contract B 14–16. | Contract 17 → 17. | Exact route restored. Explicit upgrade is still needed before posting. |
| A permitted message and an exact linked artifact's canonical read grant are both required. Contract B 84–85. | Contract 82–83 → 82–83. | Both predicates are explicit again. Paths and previews cannot bypass either. |
| Snapshots stay within limits, and attributable owner dispositions cite exact target, evidence and current canonical decision. Contract B 122–129. | Contract 118–119 → 118–119, 121–122 → 121–122. | Limits, included and omitted visible coverage, and owner and decision reference are explicit. Deferred or informally closed material objections still hold unsupported gates. |
| Reopen Context after a canonical Task change. Commands B 17–18. | Commands 18 → 18. | Task scope and stale read/write failure restored. |
| Manager uses its applicable current canonical decision, assigned review or verification evidence. Commands B 79–85. | Commands 84–85 → 84–85. | Manager and senior decision references remain current and actor-bound. Exact evidence, stale/invented ID failure, formal owner criteria and deferred blocking carry through. |
| Health performs inventory, owner and marker checks. Reject partial owner matches. Commands B 114–130. | Commands 116 → 116, 118 → 118, 127 → 127. | The helper is the check actor. The prose explicitly rejects partial profile matches. The reviewed inventory option, unsupported-target failure and static/runtime distinction are preserved. |
| Senior and manager each supply a separate attributed assessment. Task integration B 23–28. | Task integration 23–28 → 23–28, identical. | The word “separate” remains implicit. “Each provide an attributed assessment” still requires both actors. The exact `assess` payload binds `owner` to the current actor's assignment. The frozen helper checks that equality, so joint or proxy attribution cannot replace either actor's assessment (`.agents/skills/collaborate/scripts/collaboration_decisions.py` 34–50 and commands R2 80–85). No gate changed. |
| Assigned current reviewer needs exact current candidate and exact current review evidence. Task integration B 42–45. | Task integration 41–44 → 42–45. | Both exact current references are explicit. A current re-review can release the recipient. Earlier superseded, missing and corrupt evidence retain their existing effects. |
| Actual native observations establish pilot proof; synthetic deterministic tests cannot establish native isolation, delivery, idle behavior or interruption recovery. Native delivery B 19–20. | Native delivery 19–20 → 19–20. | Native scope and all four limits are explicit again. “Deterministic” remains implicit in the contrast with the immediately preceding actual-observation requirement. The decision still turns on actual native observations, including when a native pilot uses fixture inputs. |
| Health checks installed capability before manager-bound execution. Skill B 8–13. | Skill 9–10 → 9–11. | Whitespace-only reflow. Complete package, exact owner, default instructions, preservation and readiness remain in the same scope. |

The changed-span check covered every r1-to-r2 hunk, including reflow and clauses adjacent to each fix. The surviving precision items introduce no new write actor, release predicate, read scope, receipt or source-version requirement. The native pilot still requires actual observed behavior and `assess` retains attributable current canonical evidence.

## Protected interfaces and boundary

The static comparison verified all five actual r2 digests, exact r1 and frozen baseline inputs, and the prior reports. The original frontmatter, all ordered headings and Markdown links, fenced examples including whitespace, CLI flag sequence, fixed operational title/body/requested-response strings, native receipt and pending templates, health invocation and error literals match. The external exact Task and Agent Task markers remain at their frozen owner paths, `<!-- sys4ai:collaboration-default-v1 -->` and `<!-- sys4ai:collaboration-owner-gates-v1 -->`.

The changed bytes still differ from the installed package inventory in the frozen receipt. Any later adoption depends on the actual installation owner, reviewed compatibility and the appropriate inventory/receipt route. This review establishes documentary fidelity and static literal checks within the frozen release. The comparison stopped at this report.

