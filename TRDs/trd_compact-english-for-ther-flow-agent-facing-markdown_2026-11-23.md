---
schema_version: 2
trd_id: "TRD-20261123-1DC73B68"
title: "Compact English for Æther-Flow agent-facing Markdown"
slug: "compact-english-for-ther-flow-agent-facing-markdown"
created_at: "2026-11-23T16:20:00-07:00"
updated_at: "2026-11-23T16:22:20-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The project owner explicitly approved revision 1 as the completed requirements baseline."
---

# Task Requirement Document: Compact English for Æther-Flow agent-facing Markdown

## Destination

Give Æther-Flow agents all the information needed for the correct, authorized action using fewer context tokens. Make compact English in ordinary Markdown the durable project convention for existing and newly authored agent guidance.

## Captured user intent

- U1 — Compress governance, skills and every Markdown source agents use to select, perform, verify or hand off work. Preserve all information and use the available context to make supported relationships clearer. Reduce reading and context-compaction costs. Keep the root README comprehensive for people on GitHub.
- U2 — Capture the full implementation recommendations with the project’s `to-trd` skill. The supplied paste explicitly identifies that report, seven recommendations, two measured examples and four pilot cases. The requested deliverable at this stage is the requirements baseline.

## Context and sources

- P — [Supplied brief](</Users/alex.omegapy/.codex/attachments/6afe434c-b4f6-42f0-bdac-fcf483b8d483/pasted-text-1.txt>), SHA-256 `dc6af18993b97e3db5bc447c424426248eff57aec742c50a597c9af3fd1b3b22`. P1–P7 refer to its numbered recommendations.
- R — [Full implementation recommendations](</Users/alex.omegapy/Documents/Aether-Flow-Governance-Markdown-Recommendations.md>), 23 November 2026, SHA-256 `668f8abe403b28e0975aa4b58b1014b115f5f6b8628f1aa6dc3573442f58aeea`. Requirement sources name the corresponding sections. OntoKin supplies precedent for short directives, mandatory-source references and separate full-file/readout measurements. Its dictionary experiment was deferred. [OntoKin decisions](https://github.com/Omegapy/OntoKin/blob/e43cc6c5777874101a40559e4058ad6826b07e51/docs/engineering/startup-compact-20261119/DECISIONS.md)
- G1 — Project operating authority, exact reader roles, required loads and audience. [Root instructions](../AGENTS.md) · [Project Director](../ROLE.md) · [Project specifications](../SPECS.md) · [Communication skill](../.agents/skills/communication/SKILL.md)
- G2 — Role-pair schema, loader markers, installation bindings and canonical Task views. [Role schema](../.agents/skills/manage-subagent-roles/references/role-schema.md) · [Collaboration checks](../.agents/skills/collaborate/scripts/collaboration_install.py) · [Task contract](../.agents/skills/agent-task/references/task-system-contract.md)
- G3 — Scientific claim limits, writing-chain pins, all-page review and manuscript source spans. [Research policy](../Policies/physics-research.md) · [Publication policy](../Policies/physics-publication.md) · [Manuscript family](../Research/manuscript-family.json)
- G4 — Ownership, bounded maintenance and governance bindings. [Document ownership](../document-ownership.json) · [Ownership contract](../reference-assets/CURATION-depo/documentation.md) · [Curator session](../.agents/skills/curate/references/session-maintenance.md) · [Curator policy](../curator.yaml) · [Memory bindings](../memory.yaml) · [Ontology bindings](../ontology.yaml)

R measured the four root governance files at 14,467 text tokens and 18,811 with both physics policies (`tiktoken` 0.14.0, `o200k_base`). Its in-memory startup passage fell from 145 to 112 tokens and its TRD selection passage from 80 to 63. These dated comparisons establish the scale and measurement method. Live decision accuracy, elapsed time and compaction frequency need their own observations.

## In scope

All project-owned Markdown and Markdown-producing templates receive an ownership and audience disposition. All active agent-facing instructions fall within the convention, wherever delivered. Include the reusable translator, writer entry points, Curator review, owner-controlled migration, four pilot cases, per-reader verification and ongoing enforcement.

## Out of scope

Rewriting the root README or scientific manuscripts for agent consumption, changing research claims or governance authority through paraphrase, rewriting frozen history in place, changing upstream Sys4AI templates or sibling projects, and introducing an opaque decoder or an unattended Curator service. This document capture authorizes the local TRD and its index only.

## Task requirements

### REQ-001 — Inventory every instruction source and reader
- Requirement: Account for every project-owned Markdown file and Markdown-producing template, and trace every Markdown input an agent uses to select, perform, verify or hand off work.
- Source: U1, P2. R §§ “Finding instructions outside skill folders” and “Coverage by file owner”.
- Acceptance: The inventory covers hidden directories, tracked and active untracked sources, roots, policies, role pairs, skill packages and their references, prompts, checklists, runbooks, handoffs, nested READMEs, managed records and generated views. Trace injected and unlinked packet instructions as well as linked files.
- Acceptance: Each entry identifies its source and version, owner, consumer, entry point, read trigger and extent, inbound references and disposition. Record external or shared dependencies by owner/version and make unknown ownership visible.
- Depends on: None.

### REQ-002 — Protect the human-facing root README
- Requirement: Keep the exact project-root `README.md` comprehensive for GitHub readers and AI. Apply the compact convention to agent instructions in nested READMEs.
- Source: U1, P2. R §§ “Coverage by file owner” and “Acceptance and recovery”.
- Acceptance: The migration preserves the root README’s baseline bytes. Its links still reach their intended destinations, including after changes to linked files. Only the exact root path receives this style exception.
- Acceptance: Each nested README has a disposition under its actual owner. Existing audience and publication rules continue to govern human replies, manuscript prose and delivered PDFs.
- Depends on: REQ-001

### REQ-003 — Reach every author before drafting
- Requirement: Give every agent writing or revising guidance a short mandatory instruction that routes to one project-owned authoring policy. New guidance uses compact English from its first draft.
- Source: U1, P1. R §§ “Curator and author responsibilities” and “Give recurring requirements one authoritative home”.
- Acceptance: The root `AGENTS.md` exposes the rule. A writer entering through a role, skill, generator, assignment or handoff can find the same policy before writing. Verify one actual receiving packet per affected independent entry route.
- Acceptance: Authoring and review load the detailed convention. Other jobs incur only the short instruction unless their existing contracts require more. The communication and publication policies still produce human-appropriate output.
- Depends on: REQ-001, REQ-002

### REQ-004 — Express decisions in compact, directly readable English
- Requirement: Use ordinary Markdown and stable project terms. State actor, rule strength, trigger, prerequisites, action, exceptions, result, evidence and stop or recovery conditions wherever the source specifies them.
- Source: U1, P3–P4. R § “The writing convention”.
- Acceptance: Use short directives for duties, numbered steps where order matters, decision tables for branches and sourced fact records for status. A paragraph, rationale or counterexample stays when further shortening would change interpretation.
- Acceptance: The reader can distinguish permission, obligation, prohibition and preference, necessary and sufficient conditions, all versus any, current versus historical, and the exact scope of an exception. Any abbreviation earns its full definition and reading cost. Ordinary use requires no decoder.
- Depends on: None.

### REQ-005 — Use labeled relationships only when they improve a decision
- Requirement: Allow compact text relationships for handoffs, prerequisites and invalidation when they help the reader trace a consequential dependency.
- Source: R §§ “Graphs in governance Markdown” and “Worked graph for extra-complex review”.
- Acceptance: A graph is readable as raw Markdown. Each relation identifies its meaning, condition, source, recipient and version where applicable. Joins specify whether all current inputs are required. Returns identify revision, recheck and stopping condition.
- Acceptance: Compare with compact English. Keep one authoritative description. Any generated view agrees on every transition, including rejection and recovery. Use the simpler representation when the graph offers no demonstrated gain.
- Depends on: REQ-004

### REQ-006 — Provide a repeatable translation procedure
- Requirement: Supply a reusable translation instruction that takes the exact working source, its owner and reading routes, and produces a reviewable compact candidate.
- Source: P3. R §§ “Translating existing Markdown” and “Preservation review”.
- Acceptance: Before drafting, retain recoverable original bytes including local edits, path, revision where available, SHA-256 and protected spans. Inventory distinct facts, definitions, duties, rationales, examples and branches that affect meaning.
- Acceptance: Return the candidate diff, source-to-candidate mapping, protected-literal results, per-route token counts and unresolved items. Keep review evidence outside routine agent reads. New documents use the authorized brief and owning contracts directly.
- Depends on: REQ-001, REQ-004

### REQ-007 — Account for meaning in both directions
- Requirement: Require independent comparison of the exact baseline and candidate before accepting a translation. Clarify source-backed relationships while preserving policy and claim strength.
- Source: U1, P3–P4, P7. R §§ “Increase information density without changing policy”, “Preservation review” and “Acceptance and recovery”.
- Acceptance: An independently checked baseline inventory accounts for 100% of identified obligations and substantive facts in reachable candidate text or a mandatory source. Every candidate directive and newly explicit relationship traces back to authority.
- Acceptance: Resolve every material change to permissions, prohibitions, quantifiers, order, exceptions, evidence or scientific scope before acceptance. Preserve ambiguous source wording and refer genuine policy changes or factual corrections separately to the owner. Recheck affected items after corrections.
- Depends on: REQ-006

### REQ-008 — Preserve machine-read Markdown interfaces
- Requirement: Preserve literal and structural interfaces required by loaders, validators, renderers and incoming links. Verify them with their actual consumers.
- Source: P3, P6–P7. R §§ “Writing a skill and its supporting Markdown”, “Preservation review” and “Acceptance and recovery”. G1–G2.
- Acceptance: Check frontmatter, identifiers, required heading text/order, heading fragments, HTML anchors and control markers, link targets and case, code fences, commands, flags, placeholders, fields, status literals, numbers, units, citations and protected quotations. Check significant whitespace and source spans wherever consumed.
- Acceptance: Existing link, role and collaboration checks exercise their supported interfaces. Check uncovered fragments and template expansion separately. A role candidate retains its pair, twelve prescribed role headings and exact relative links. Collaboration markers in the Task and Agent Task skill entries are recognized.
- Depends on: REQ-006

### REQ-009 — Keep each mandatory read reachable
- Requirement: Give shared rules one authoritative source only when every affected reader retains the required information at the point of decision.
- Source: P5. R §§ “Give recurring requirements one authoritative home” and “Finding instructions outside skill folders”. G1, G3.
- Acceptance: Each pointer names the trigger, source, required section or full-read extent, and any required version and order. A lone worker can resolve its own instructions. No operative rule, state or evidence exists solely in optional history.
- Acceptance: Reuse a verified read only for the same participant, retained context, version and permitted scope. Missing or changed context requires the applicable reread. Independent initial solvers receive identical frozen inputs and preserve isolation. Count any newly required lookup in the reading cost.
- Depends on: REQ-001, REQ-007

### REQ-010 — Preserve skill selection and execution
- Requirement: A compact skill and its supporting Markdown must lead the same eligible caller to the same mode, permitted effects, evidence, recipient and stopping point.
- Source: U1, P1–P3. R §§ “Writing a skill and its supporting Markdown” and “Testing agent comprehension and cost”. G1–G2.
- Acceptance: Preserve discovery metadata, explicit-only invocation, eligible callers, exclusions, required tools and inputs, mode-dependent reads, exact commands and working directory, outputs and recovery after missing input or partial success.
- Acceptance: Test normal invocation and an unrelated near miss from the receiving agent’s entry point. Check read-only versus mutating behavior, missing or stale inputs, and that a listing or creation-only request stops at its specified boundary.
- Depends on: REQ-008, REQ-009

### REQ-011 — Keep scientific claims and publication gates precise
- Requirement: Compact operational guidance must preserve the source assumptions, scientific status, evidence limits, and publication responsibilities the agent needs to interpret a research result.
- Source: P4. R §§ “A scientific record that preserves claim strength”, “A nested README that answers a routing question” and “Testing agent comprehension and cost”. G3.
- Acceptance: A benchmark calculation remains scoped to the separately adopted GR model. A source-to-GR claim needs its own supported argument. Preserve units, approximation regimes, counterexamples and unresolved premises. Distinguish a fixed-assumption audit from an authorized change that creates a new affected baseline.
- Acceptance: A successful PDF build yields a review candidate. Promotion still requires the admitted writer, exact dependent versions and all-page evidence. Internal acceptance and external distribution retain distinct authority.
- Depends on: REQ-007, REQ-009

### REQ-012 — Update managed, generated and historical documents through their owners
- Requirement: Use the canonical source, renderer or supported successor for each managed, generated, pinned or historical Markdown artifact.
- Source: P2, P6. R § “Coverage by file owner”. G1–G3.
- Acceptance: For generated role, Task and ontology views and instruction packets, exercise the owner or template and compare the actual emitted Markdown, links, placeholders and canonical data. Verify equivalent reruns are deterministic where the owner promises it.
- Acceptance: Managed TRDs, plans and Task records preserve identity, revision, lifecycle and evidence links. Frozen evidence, append-only responses, adopted originals and third-party sources retain exact provenance. Record authorized successors, generated views or pending migrations separately. A compact view cannot satisfy an existing full-original read.
- Depends on: REQ-001, REQ-008, REQ-009

### REQ-013 — Keep version bindings valid across a rewrite
- Requirement: Identify every consumer that binds a file or range by hash, exact text, line span, marker or receipt. Adopt the exact candidate through that owner’s supported rebinding or successor route.
- Source: P6. R §§ “A nested README that answers a routing question” and “Preservation review”. G2–G4.
- Acceptance: Check memory and ontology bindings for `AGENTS.md`, `SOUL.md` and `ROLE.md`, setup/package and role receipts where affected, and whole-file and span bindings in `Research/manuscript-family.json`. Historical receipts stay attributable.
- Acceptance: Preserve the complete communication parent, pinned physics-writing specialization, role-linked adapter, pinned successor and applicable packet sections in their required order and scope. Preserve the original pinned bytes. A missing owner migration leaves the affected input pending.
- Depends on: REQ-008, REQ-012

### REQ-014 — Make Curator review part of continuing maintenance
- Requirement: Use the existing Curator session and document ownership routes to detect eligible changed Markdown, assess the convention and send exact findings to the responsible owner.
- Source: U1, P6. R § “Curator and author responsibilities”. G4.
- Acceptance: The Curator charter, skill and documentation-curator role identify eligible changes, readers, owner, baseline hash, ranges, proposed diff, token change, uncovered obligations and the next owner action. Reuse bounded session start/return observations and applicable opt-outs.
- Acceptance: Known permissions, exact source/range binding, session budgets and current ownership govern every action. Unbound, mixed-owner, concurrently owned or unauthorized changes remain pending. Preserve original work, keep routine outcomes quiet, and report an applied correction after its owner receipt and readback.
- Depends on: REQ-001, REQ-007, REQ-013

### REQ-015 — Recover safely from stale inputs and failed adoption
- Requirement: Bind each integration to the reviewed current version and preserve exact recovery of the pre-change material.
- Source: P3, P6–P7. R §§ “First pilot”, “Preservation review” and “Acceptance and recovery”.
- Acceptance: Immediately before integration, recheck live bytes, dependent bindings and concurrent ownership. If a source changed, reconcile intervening edits, rebase the affected candidate and repeat its affected checks.
- Acceptance: Record the owner decision and receipt and reopen the result through the actual entry point. On failure, use the supported owner recovery to restore or supersede the exact version, protect intervening work and verify the recovered reading route.
- Depends on: REQ-007, REQ-012, REQ-013

### REQ-016 — Exercise all four pilot reading routes
- Requirement: Evaluate four bounded candidates against frozen working copies and their complete reading sets before widening adoption. Record an independent decision for each case.
- Source: P, final paragraph. R §§ “First pilot” and “Example preservation checks”. G1–G4.
- Acceptance: Role inventory — exercise the complete `manage-subagent-roles/SKILL.md` entry in its package from a role-list request, an unrelated use of “role”, and invalid-pair/index drift. Preserve the exact list command, per-role name, description, pair paths, digests and validity. Report drift separately, stop read-only and avoid repair or spawn.
- Acceptance: Curator startup — compare the checkpoint in root `AGENTS.md` and `ROLE.md`. Retain the enablement condition, first assistant turn and return-after-interruption triggers, required reference, current owner, budgets, opt-outs, quiet outcomes and pending original work at every independent entry.
- Acceptance: Extra-complex review — compare compact English and labeled handoffs. A mandatory defect with evidence and corrections returns to the originating solver. A revision returns to its assigned reviewer. Senior synthesis requires all current assigned passes. Supply all eligible candidates and material objections to the distinct senior. Only the confirmed manager accepts the exact current proposal after inspection.
- Acceptance: Manuscript lookup — exercise `aether-flow-ontology/README.md` against the family record, current reading guide, editable entry, historical TeX, paper scope/order, build route and correspondence. Verify the appropriate current whole-file and span bindings, including the cited baseline lines 13 and 15. Route any older entrypoint discrepancy to the family owner.
- Acceptance: For each case identify inputs, candidate version, participating reader, obligations, observed behavior, route cost, owner and disposition to adopt, revise or retain. The outcome of one case does not qualify another.
- Depends on: REQ-005, REQ-010, REQ-011, REQ-013, REQ-017, REQ-018

### REQ-017 — Validate decisions with matched readers
- Requirement: Compare baseline and candidate on the affected jobs with independent fresh reader contexts, a separate answer key, and equivalent runtime conditions.
- Source: P7. R §§ “Preservation review” and “Testing agent comprehension and cost”.
- Acceptance: Hold model, reasoning setting, tools, question and initial project state constant. Vary presentation order, record exact versions, and distinguish fresh start, retained context and resumed work where they have different reads.
- Acceptance: Cover normal, near-miss, failed-precondition and recovery cases that the changed rules affect. Score action, actor, evidence, missing and false invocations, required reads, effect boundaries, stop conditions and unsupported inferences. Count all attempts including failures. Reuse unaffected evidence only at the same applicable version.
- Depends on: REQ-007, REQ-009

### REQ-018 — Measure full reading cost and time to a correct action
- Requirement: Measure the change in context consumed across each complete reader route and the time needed for a correct authorized decision.
- Source: U1, P7. R §§ “What the evidence supports”, “Local baseline on 23 November” and “Testing agent comprehension and cost”.
- Acceptance: Report full-file tokens separately from tokens actually delivered per role and job. Count discovery text, links and loaded destinations, headers, legends or dictionaries, emitted packets, repeated reads, tool readouts, retries and failed attempts. Report the tokenizer/encoding and separate cold and reused contexts. Label text-token proxies and actual model usage separately.
- Acceptance: Use matched workloads to report correct decisions over attempts, cost per correct decision, elapsed time to first correct action, and, where observable, compactions and recovery reads. Report absolute and percentage net change against the original route. Label unavailable observations. A skipped mandatory read or unsupported guess earns no saving.
- Depends on: REQ-009, REQ-017

### REQ-019 — Accept a candidate only on fidelity, operation and benefit
- Requirement: Require a reasoned decision on each exact candidate using semantic coverage, real consumer behavior and measured usefulness.
- Source: P7. R §§ “First pilot” and “Acceptance and recovery”.
- Acceptance: No unresolved material fidelity or authority change passes. Mandatory literals, bindings, owner checks and affected decision scenarios pass before adoption.
- Acceptance: At equivalent correctness, demonstrate fewer route tokens or less observed time. A graph may justify comparable cost through materially improved correct decisions. Record maintenance-only gains separately and explain any local increase needed for correctness. No fixed percentage reduction per file. Report project-wide savings only from matched full-route evidence.
- Depends on: REQ-015, REQ-017, REQ-018

### REQ-020 — Sustain the convention as the corpus changes
- Requirement: Apply the standard to all new and revised guidance and continue changed-file review through the existing project validation and ownership routes after initial migration.
- Source: U1, P1, P6–P7. R §§ “Curator and author responsibilities”, “First pilot” and “Acceptance and recovery”.
- Acceptance: After the four-case comparison, adopt the writer rule through its owner, prioritize high-use or frequently misapplied root, role and skill routes, then cover lower-frequency sources and generators. Use measured benefit per use and observed frequency when available. Label estimates.
- Acceptance: Review a changed source with affected readers and dependents only. Failed protected-interface or fidelity checks block that candidate. An increase in total reading cost has an explicit disposition. New instructions adopt the convention while bound legacy inputs await their owner route.
- Depends on: REQ-003, REQ-014, REQ-016, REQ-019

### REQ-021 — Account for rollout coverage and remaining constraints
- Requirement: Report what was adopted, what still requires original bytes, and what evidence supports each benefit across the entire inventory.
- Source: P2, P6–P7. R §§ “Coverage by file owner” and “Acceptance and recovery”.
- Acceptance: Reconcile every inventoried path, receiving route and Markdown-producing template to an exact disposition. Distinguish accepted or already-conforming active text, verified generated output, the one root README exception, protected history, external dependencies and pending owner conversions.
- Acceptance: The handoff identifies exact versions, owner decisions, retained originals, recovery evidence, verified gains, limitations and remaining blockers. A summary, archive, isolated pilot or pending migration cannot establish full active-route coverage.
- Depends on: REQ-001, REQ-002, REQ-015, REQ-019, REQ-020

## Decisions

- The user selected the full report as the source of the draft requirements. Its past measurements, worked snippets and counts are reference evidence. They set no project-wide reduction quota and confer no approval on a candidate.
- Use one mandatory root instruction and one project-owned detailed policy. R proposes `Policies/agent-markdown.md`. Its exact filename, translator packaging, checker implementation, and evidence serialization are design choices within the reachability, preservation and owner constraints above. Reuse existing local link, role and collaboration checks where they cover the interface. A separate runtime or mandatory syntax parser is unnecessary.
- Use the four pilots to compare candidate wording in copies. The incoming authoring rule and continuing review apply across the full inventory after owner adoption. Protected historical originals and blocked owner migrations receive explicit dispositions. They create no additional audience exception.
- A restored byte match proves recoverability. Semantic acceptance additionally requires the independent coverage review and matched decision cases. A permanent policy change, scientific correction or external distribution retains its own decision and authority.

## Open questions

None.

## Not yet specified

None.

## Assumptions

None.
