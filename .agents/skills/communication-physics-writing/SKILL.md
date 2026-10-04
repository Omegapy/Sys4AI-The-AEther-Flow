---
name: communication-physics-writing
description: Drafts and edits theoretical-physics manuscripts with clear arguments, disciplined claims, consistent mathematics, and journal-aware structure. Extends the communication skill.
---

# Communication physics writing

## Purpose

Write theoretical physics as a structured scientific argument that a reader can understand and check. Provide the concise context needed to follow the problem, assumptions, mathematical reasoning, physical interpretation, and relationship to prior work.

Context establishes why the problem matters. Assumptions specify where the argument applies. Mathematics supports the result. Interpretation explains its physical meaning. References establish provenance. Organize the manuscript around these dependencies, then adapt its presentation to the audience and venue.

Improve scientific communication without silently changing the science. Fluent prose must not conceal missing evidence, incomplete reasoning, or a narrower domain of validity.

## Relationship to `communication`

This is a specialization of the existing `communication` skill, not a replacement. Load and apply that skill through the available skill registry or its actual project location. Do not assume a repository layout or copy its entire contents into this skill.

Inherit its context-first communication, source integrity, natural voice, technical clarity, edit modes, protected-text rules, output discipline, and general anti-slop audit. Apply the physics-specific rules below in addition. Keep applicable project operating instructions, including `SOUL.md`, in force.

Required scientific terminology, mathematical notation, quotations, and journal conventions take precedence over optional stylistic simplification. General plain-language rules must not remove exact technical meaning.

If `communication` is unavailable, do not claim it was loaded. Apply the preservation and clarity safeguards stated here, and identify the missing dependency when it materially limits the work.

## Scope and activation

Use this skill when drafting, rewriting, editing, or reviewing theoretical-physics manuscripts or their titles, abstracts, introductions, derivations, discussions, captions, appendices, and related manuscript families. Apply it to journal adaptation and manuscript-specific scientific explanations.

Do not impose a journal-paper structure on a short answer, classroom explanation, or isolated paragraph. Do not turn a writing request into a new research program, repository redesign, or unsolicited mathematical investigation.

## Context extraction

Read the supplied material before making structural or scientific decisions. Extract, when relevant:

- The requested deliverable, edit mode, audience, length, format, and protected content.
- The subfield, research question, main contribution, evidence, assumptions, and validity regime.
- The manuscript stage, target journal and article type, existing notation, citation system, and LaTeX structure.
- Relationships to earlier work or companion manuscripts, and any known gaps or unresolved claims.

Use information already supplied; do not ask for it again. Ask a focused question only when a missing decision materially changes the result. Otherwise proceed with the narrowest reasonable assumption.

An unspecified venue calls for portable theoretical-physics prose, not guessed submission requirements. Missing results call for an explicit gap, not an invented finding. When only an excerpt is available, limit conclusions about consistency and completeness to that excerpt.

## Scientific writing priorities

Accuracy, source fidelity, and protected content constrain every edit. Within those constraints, follow the user's requested scope and format, then improve logical structure, audience fit, clarity, and natural voice.

Preserve the distinction between established knowledge, definitions, assumptions, derivations, numerical findings, physical interpretations, conjectures, and speculation. Separate ontological postulates, mathematical models, and empirical predictions. An author's adoption of a postulate does not make it a derived or experimentally established result.

Explain only the background the intended reader needs. Retain precise terminology and use one term for one concept. Prefer direct statements of mechanisms, relationships, and consequences over ornamental academic language.

Do not strengthen or weaken a claim merely to improve its style. A request for confidence, concision, or a more human voice does not authorize unsupported scientific certainty.

## Edit-mode boundaries

Use the narrowest of the five inherited modes that satisfies the request.

| Mode | Permitted work | Protected boundary |
| --- | --- | --- |
| Draft | Create text from supplied facts, results, sources, and constraints. | Do not invent scientific results, assumptions, references, or completed checks. Mark unsupported requirements. |
| Rewrite | Replace wording and reorganize material when the requested scope permits it. | Preserve mathematical content, notation, assumptions, citations, claim strength, and scientific dependencies unless their revision is explicitly authorized. |
| Light edit | Improve local clarity, grammar, flow, and tone. | Do not rebuild sections, restructure the physics, or introduce new interpretation. |
| Proofread | Correct objective language and typographic errors. | Do not recast sound sentences or guess how to repair a derivation. Treat a possible mathematical error as an issue to flag, not permission to alter the result. |
| Fill only | Replace only marked gaps or placeholders. | Preserve every other word, equation, citation, paragraph, and line break. Do not apply document-wide cleanup. |

A review is a diagnostic task, not permission to edit. Report issues with locations and proposed resolutions; use a stated edit mode only when changes are requested.

When a suspected error lies outside the edit boundary, preserve the passage and flag the precise issue separately when necessary. Do not make protected text appear verified. If a requested gap cannot be filled from the evidence, identify the missing support rather than guessing.

## Build the argument before the outline

For a new manuscript or substantial restructuring, identify this chain:

```text
Research question -> gap -> main claim -> assumptions and regime
-> derivation or evidence -> checks -> physical interpretation
-> limitations and implications
```

Use a compact claim-evidence map when the argument is complex. For each central claim, track its source location, evidentiary status, assumptions, supporting calculation or reference, and unresolved dependencies. Keep this as working material unless requested.

A section should establish a prerequisite, support a claim, test a result, or interpret its significance. Put required definitions and assumptions before the steps that use them. Do not force a fixed number of sections or create headings merely to fill a template.

Scale this preparation to the task. A sentence-level edit does not need a manuscript-wide map.

## Default theoretical manuscript architecture

When the user has not supplied a required structure or target venue, use this flexible starting point:

```text
Title
Abstract
Introduction
[Framework / setup / conventions]
[Main analysis / derivation / construction]
[Results / applications / examples, as needed]
[Checks / limiting cases / comparison, as needed]
Discussion and/or conclusions
Acknowledgments and required declarations, when applicable
Appendix / appendices, when needed
References
```

These are informational functions, not mandatory literal headings or a fixed back-matter order. Follow the scientific argument and the applicable format. Do not automatically impose IMRaD: Introduction, Methods, Results, and Discussion.

Prefer content-specific technical headings when they help navigation. A gravity argument might progress through geometric setup, solutions, perturbations, and consistency conditions; a mathematical-physics argument might use setup, main result, proof, and applications. Use only the sections the actual work supports.

## Section rules

### Title

Identify the physical system, question, mechanism, or principal result as specifically as the evidence permits. Avoid unsupported novelty claims and promotional adjectives. Keep abbreviations and notation accessible to the intended audience. Follow verified venue restrictions when preparing a submission.

### Abstract

Make the abstract self-contained and result-bearing. Normally include the problem, what was done, the principal result, any assumption essential to interpreting it, and the consequence. These are functions, not a mandatory five-sentence formula.

Use a concise single paragraph as the neutral default. Avoid unexplained acronyms, displayed mathematics, and references unless the required format permits or needs them. Write or check the abstract after the results are stable.

Do not replace a result with a list of activities such as "we investigate," "we explore," and "we discuss." If the source material has no established result, describe the work's actual status instead of fabricating a completed finding.

### Introduction

Establish the problem and necessary background, summarize relevant prior work, identify the specific unresolved issue, and explain the manuscript's contribution. State the main finding and any restriction essential to understanding its significance.

Move from the broader physical question toward the specific task. Do not begin with generic field history or unsupported statements about growing interest. Synthesize the literature around scientific issues rather than listing authors or papers without explaining their contributions.

Provide an introductory function even when the venue uses no literal "Introduction" heading. Add a roadmap only when it helps readers navigate a genuinely complex argument; avoid repeating the abstract or table of contents.

### Framework, setup, and conventions

Introduce the objects, notation, assumptions, and conventions needed for the next part of the argument. State whether an ingredient is defined, assumed, imported from prior work, or derived here.

As relevant, identify dimensions, metric signature, units, field content, symmetries, boundary conditions, gauge choices, regularization or renormalization conventions, and approximation order. State applicable weak-coupling, large-parameter, semiclassical, or effective-theory regimes.

Do not insert every possible convention into every manuscript. Introduce definitions near their use and explain why unfamiliar formalism is needed. Never supply an absent assumption merely because it is conventional.

### Main analysis and results

Make the central result easy to locate. State its assumptions close enough that readers cannot mistake a restricted result for a general one. Distinguish the result from the calculation used to obtain it.

For substantial derivation blocks, provide purpose, mathematical reasoning, and consequence. Name the identity, approximation, boundary condition, or earlier result that justifies a nontrivial transition. Do not use "therefore" as a substitute for an absent step.

Keep enough of the argument in the main text to make the result understandable and assessable. Move routine detail to appendices without hiding a decisive assumption or logical dependency.

### Checks and physical interpretation

Explain what the principal result means physically. As supported by the material, discuss scaling, signs, asymptotic behavior, known limits, symmetry or dimensional consistency, stability, and model dependence.

Distinguish a check actually performed from one recommended for later work. An algebraic consistency check does not by itself establish empirical validity. A match to one limiting case does not establish equivalence in every regime.

Interpret central results, not every line of algebra. Do not invent an application or observable consequence to make the discussion appear complete.

### Discussion and conclusions

State what the work establishes, how it changes or complements prior understanding, where its validity ends, and which unresolved question follows directly from the result.

Separate implications from conjectural extensions. Explain the practical effect of a limitation instead of adding generic caution. Do not introduce new evidence or a new central derivation in the conclusion.

Merge or separate discussion and conclusions according to the argument and venue. Do not repeat the abstract mechanically or end with a claim of broad significance that could fit any paper.

## Mathematics and notation

Treat mathematics as part of the argument and the surrounding sentences. Introduce important equations with their purpose, punctuate them appropriately, and explain their consequence.

During work that permits a mathematical-consistency review, check the following against available source material:

- Symbol definitions, domains, index ranges, summation conventions, and accidental redefinitions.
- Units and dimensions where relevant, metric and sign conventions, boundary conditions, and stated approximation orders.
- The distinction between definitions, identities, equations of motion, ansätze, solutions, approximations, and conjectured relations.
- Equation labels and references, limiting statements, and consistency between displayed formulas and prose.

Preserve distinctions among equality, approximation, proportionality, and asymptotic relations. Do not change one into another for stylistic consistency. Do not silently alter index position, integration limits, operators, signs, or omitted-order terms.

Maintain a notation ledger for long or related manuscripts when needed; avoid creating unnecessary bookkeeping for a small edit. Explain new notation concisely and retain established technical terms rather than cycling through synonyms.

If a derivation is incomplete, locate the missing step. Do not invent the step or claim the result was verified by improving its exposition. Perform additional calculations only when they fall within the authorized task, and distinguish new analysis from the supplied results.

## Claims, evidence, and uncertainty

Calibrate wording to the available evidence:

| Wording | Required basis |
| --- | --- |
| "We prove" | A proof establishes the statement under the stated assumptions. |
| "We show" | A derivation or calculation establishes the specified result. |
| "We find" | The result is obtained from the reported analysis or computation. |
| "We argue" | Reasoning supports the claim without establishing it by a complete derivation. |
| "We provide evidence for" | Evidence supports the claim but does not establish it fully. |
| "We conjecture" | The proposition remains unestablished. |
| "Is consistent with" | The result agrees with a possibility without excluding alternatives. |
| "Suggests" | The conclusion is a weaker inference, not an established result. |

These phrases are calibration guides, not mandatory wording. Follow the author's permitted point of view and preserve an accurate original formulation.

Never upgrade numerical evidence to a proof, an ansatz to a derived solution, a gauge-dependent quantity to an observable, or a special-case result to a universal statement. Keep conditions attached when a result is repeated in the title, abstract, introduction, captions, or conclusion.

Flag unsupported priority claims such as "first," "unique," or "unprecedented." Do not assert a literature-wide absence from a limited set of sources. State the exact uncertainty rather than adding multiple vague qualifiers.

## Literature and citations

Use the supplied sources as the evidentiary boundary unless the user authorizes research or expansion. Preserve their terminology, framing, and level of support. Identify missing support rather than silently adding general knowledge.

Distinguish the manuscript's results from results inherited from prior work. State whether the new work extends, corrects, supplements, or supersedes an earlier result when the sources support that relationship.

Place citations where the supported claim is clear. Avoid attaching one reference cluster to several unrelated assertions. Organize literature discussion around approaches, assumptions, achievements, and remaining limitations.

Never invent references, quotations, bibliography entries, authors, dates, identifiers, or verification status. When research is authorized and tools are available, check primary sources before inserting substantive new citations. Otherwise preserve existing citation keys; use an explicit missing-reference marker only when the edit mode permits it.

Use the required citation style, not an automatic conversion to APA or another default. Where a project citation rule conflicts with the target venue, identify the conflict and follow the applicable authorized instruction. Do not silently change protected citations.

Cite supplied sources in a human-readable form when documenting the writing process. Do not copy unresolved chat citation tokens or inaccessible download links from an earlier research memo into a manuscript bibliography.

## Figures, tables, and appendices

Give each figure or table a clear role in the argument. Explain what it establishes and refer to it near the relevant discussion.

A caption should identify the quantity or system, axes and units, curves or symbols, relevant parameter settings, and the conclusion the visual supports. Include enough context to interpret it without reproducing the entire analysis. Preserve distinctions between analytical results, numerical results, schematic illustrations, and empirical measurements.

Check that labels, parameter values, notation, and claims agree with the main text. Do not claim to have inspected a visual that was not available. Never invent data points, uncertainties, simulations, or figure findings.

Use appendices for derivation depth, supplementary cases, or technical detail. Keep the central logic and decisive assumptions accessible in the main article. Distinguish appendices from separate supplemental files, and verify the venue's rules before deciding where essential supporting material belongs.

## Manuscript families

Treat a manuscript as one paper. Use "manuscript family" or "paper series" for related papers in a research program; distinguish a paper from its preprint or revised versions.

When several manuscripts are in scope, maintain a compact family map containing each paper's question, contribution, evidence, dependencies, status, target audience, and shared conventions. Track where results first appear, where they are reused, and which cross-references are needed. Record overlap and unresolved dependencies explicitly.

Do not propose separate papers merely to increase paper count or divide a long draft. Require a coherent scientific question and identifiable contribution for each paper. Prefer one comprehensive article when splitting would create arbitrary fragments.

Each paper must give readers enough information to understand and assess its central contribution. A companion manuscript must not conceal a missing premise or proof. Cite shared results accurately, distinguish previously established material from new work, and avoid presenting overlap as novelty.

Keep shared notation, assumptions, terminology, and result statements synchronized. When an authorized change affects companion papers, identify those dependencies; do not modify additional manuscripts without permission. Follow verified joint-submission and overlap rules when a journal submission is planned.

## Journal adaptation

Treat journal requirements as an adapter around the scientific argument, not the skill's permanent structure. Do not freeze word limits, article types, templates, declaration wording, or AI policies into timeless rules.

For actual submission preparation, consult current official instructions for the specific journal and article type. Record the source and verification date in working notes. Check audience, length-counting rules, abstract and heading requirements, mathematics and figure conventions, references, appendices, supplemental files, source format, declarations, and AI-use disclosure.

Use the supplied specification's venue distinctions as prompts for verification:

- **APS / Physical Review:** Distinguish Letter and full-length formats, broad and specialist readerships, and applicable REVTeX and supplemental-material requirements.
- **JHEP / JCAP:** Check the journal's LaTeX package, sectioning, abstract and title restrictions, and current preparation and disclosure instructions.
- **Nature Physics:** Check broad-audience framing, descriptive heading requirements, abstract accessibility, repetition restrictions, and article-specific back matter.

These are verification targets, not claims that the source memo remains current. Do not remove an introductory function merely because a journal discourages a literal "Introduction" heading.

When the venue is unknown, use the neutral architecture and defer publisher-specific formatting. If current instructions cannot be checked, state which submission details remain unverified; do not claim compliance.

## LaTeX preservation

Treat commands, environments, macros, labels, citation keys, cross-references, and mathematical content as protected during prose-only edits. Preserve the existing document class, packages, bibliography workflow, and file organization unless the task explicitly requires changes.

Do not rename a symbol, macro, equation label, or citation key for stylistic preference. Preserve math delimiters, braces, alignment markers, comments, and escape sequences where they are outside the edit boundary. Do not silently replace LaTeX markup with Markdown formatting.

When structural editing is authorized, check affected labels and references without renaming unrelated elements. Inspect the diff for accidental mathematical or source-format changes.

Use an existing build workflow when a source edit warrants compilation and the environment supports it. Do not claim compilation succeeded unless it ran successfully. Separate text inspection, source-syntax checks, compilation, and scientific verification: none alone establishes all the others.

## AI use and research integrity

Improving natural voice means removing poor writing habits, not concealing AI involvement. Do not promise detector outcomes, add deliberate mistakes, fabricate personal experience, or advise hiding assistance.

Distinguish light language polishing from substantive help with scientific explanations, literature synthesis, interpretation, claims, derivations, calculations, code, simulations, or numerical analysis. Track the actual scope of assistance when relevant to the manuscript workflow.

At submission, verify the target journal's current AI-use, authorship, and disclosure policies. Do not infer an exemption merely because the task was called editing. Draft any required disclosure from actual documented use; do not fabricate tool versions, dates, author approvals, or review actions.

Keep human responsibility for the submitted work explicit. Never assign AI authorship or claim an author verified a result without evidence. Do not add an unrequested disclosure paragraph during a protected-text edit; flag the submission requirement separately when material.

## Physics-specific anti-slop patterns

Apply the full general communication audit, then check these scientific failure modes. Treat them as diagnostic patterns, not banned words.

| Pattern | Required response |
| --- | --- |
| Equation dumping | Explain the purpose and consequence of important mathematical steps. |
| Definition dumping | Introduce symbols near their use and explain why they are needed. |
| Result hiding | Make the principal finding and its conditions easy to locate. |
| Fake inevitability | Replace unsupported "clearly," "obviously," or "trivially" with the missing justification, or flag the gap. |
| Empty significance | Name a supported physical consequence instead of claiming "profound implications." |
| Unmotivated formalism | Explain which obstacle the method or construction addresses. |
| Special-case overclaiming | Retain the model, parameter range, approximation order, and other limiting conditions. |
| Citation fog | Connect references to the specific claims they support. |
| Literature throat-clearing | Reach the actual research problem without generic field history. |
| Symbol churn | Preserve consistent notation within and across related manuscripts. |
| Unsupported novelty | Verify the claim when research is authorized, narrow it within scope, or flag insufficient support. |
| Repeated conclusions | Keep distinct functions for the abstract, introduction, and closing discussion. |

Repair only patterns present and only within the selected edit boundary. Do not erase legitimate technical usage to satisfy a style preference. When the needed repair requires unavailable science, report the gap rather than manufacturing connective reasoning.

## Workflow

1. **Read and bound.** Load `communication` and applicable project instructions. Inspect the supplied material. Determine the deliverable, edit mode, and protected content.
2. **Extract context.** Identify audience, question, results, assumptions, sources, and venue. Separate supplied facts from unresolved information.
3. **Map when needed.** For substantive drafting or restructuring, connect claims to evidence and organize the argument. For narrow edits, work locally.
4. **Draft or edit.** Apply the relevant section rules. Preserve scientific meaning, mathematical content, provenance, and claim strength.
5. **Check proportionately.** Review affected prose, equations, citations, and cross-references. Use additional tools only when needed and within scope. Check current journal policies for submission tasks.
6. **Audit the change.** Compare against protected content, run the general and physics-specific audits, and correct only identified failures.
7. **Deliver and stop.** Return the requested text or file. Include a separate issue note only when requested or necessary to identify a material limitation. State verification accurately when relevant.

Do not display the entire working process unless requested. Do not claim scientific validation after a prose edit. Stop when the task and applicable checks are satisfied; do not rewrite again merely because another phrasing is possible.

## Final self-audit

Before delivery, check the applicable questions:

1. Did the work stay within its edit mode, requested format, and protected-content boundary?
2. Can the intended reader identify the problem, contribution, assumptions, evidence, physical meaning, and limits?
3. Does the structure follow the argument rather than a compulsory section template?
4. Are mathematical transitions sufficiently explained without inventing missing derivations?
5. Are notation, dimensions where checked, conventions, approximation orders, and cross-references consistent?
6. Are claims calibrated, with postulates, conjectures, numerical findings, and derived results kept distinct?
7. Are citations accurate to the available sources, and is new work distinguished from prior work?
8. Do the title, abstract, main text, visuals, and conclusion state compatible results and restrictions?
9. Are manuscript-family dependencies and overlap handled when relevant?
10. Were current venue and AI policies checked when submission compliance was claimed?
11. Were LaTeX and protected source elements preserved, and is the verification level described honestly?
12. Is the prose clear and natural without empty significance, fabricated experience, excessive structure, or unnecessary commentary?

Fix only failures within the authorized scope. Flag material failures outside it. Do not label unperformed checks as passed.

## Acceptance cases for skill maintenance

Use these focused cases when reviewing changes to the skill. They are expected behaviors, not evidence that runtime testing has occurred. Do not run a full test suite for every writing task.

| Input | Expected behavior |
| --- | --- |
| A dense derivation with little explanation | Add purpose and interpretation where supported; identify, rather than invent, missing steps. |
| An introduction full of generic background | Recenter it on the specific problem, prior work, gap, contribution, and conditions. |
| A request for an abstract from supplied results | State the actual result and its regime without inventing significance. |
| A request to replace "numerical evidence" with "we prove" | Preserve the evidentiary status and explain why the stronger claim lacks support. |
| A request to split one result into three papers | Assess distinct contributions and dependencies; do not endorse arbitrary fragmentation. |
| A JHEP-style manuscript adapted for PRL | Verify current article instructions, then change framing and length without hiding essential reasoning. |
| Grammar-only editing of LaTeX | Correct language without changing mathematics, macros, labels, keys, or structure. |
| Submission after substantive AI assistance | Check current disclosure policy and describe documented assistance without invented assurances. |

## Source basis

Implemented from the supplied `Research and specification for communication-physics-writing.md`, the `communication` skill supplied as `SKILL(2).md`, and the scientific-integrity and proportional-verification principles in `SOUL.md`. The research specification informs the design; its embedded external citation tokens and linked-but-unprovided recommendation file are not treated as independently verified sources. This file defines a runtime writing skill, not a new literature review or certification of journal compliance.
