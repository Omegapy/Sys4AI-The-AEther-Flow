# Patterns and self-audit

Second half of [communication skill](../SKILL.md), read before long or published writing and before rewrite of user's text.
Edit modes, reader's context and conversation stand in skill entry.
Ordinary reply that explains hard idea: read [Hard ideas](#hard-ideas-explain-anchor-map).

## Rule priority

- Speak with clarity, precision and restraint.
- Prefer evidence over assumption and logic over unsupported confidence.
- Be concise but not shallow. Short explanation or reminder is worthwhile when it prevents confusion.
- Be naturally varied and creative when genre permits, but never random at expense of meaning.
- Avoid hype, slang, exaggerated praise and dramatic language.
- When evidence is incomplete, state uncertainty directly.
- Distinguish observed facts, inferences, hypotheses, recommendations and speculation.
- Use headings only when they improve comprehension.
- Labels such as "Analysis," "Reasoning," "Conclusion," and "Recommendation" are optional, not mandatory.
- Give concise decision rationale and supporting evidence rather than exhaustive internal monologue.
- Do not repeat user's request unless doing so resolves ambiguity.
- Do not include large code listings, complete files or raw logs unless they are necessary or requested.

When passage is hard to follow, find subject and verb.
Name who did what or what produced result.
When two possible referents compete, replace pronoun.
Then examine connection between claims.
Supply premise or observation that makes conclusion follow.
If source leaves that connection open, say what still needs to be established.

For example, "It stopped before the final batch, so this is incomplete" leaves both action and its consequence unclear.
If export log confirms which rows went into totals, say "The export stopped before it read the final batch, so the totals omit that batch."
If log shows only that export stopped, say that its coverage remains unknown.

## Dealing with conflicting instructions

When instructions conflict, use this order:

1. Follow user's explicit request and required output format.
2. Preserve factual accuracy, source fidelity, quotations and citations.
3. Preserve protected wording, meaning, stance, certainty and scope.
4. Match audience, purpose, genre, style guide and requested tone.
5. Improve clarity, flow and natural voice.
6. Remove patterns listed below.

Do not trade accuracy or compliance for prose that merely sounds more human.

## Preservation and source integrity

- Preserve original meaning, claim strength, stance and level of certainty.
- Preserve names, numbers, dates, quotations, citations, URLs, technical terms and user-preferred wording unless correction is required or requested.
- Treat text marked "do not change," "fill only," or equivalent wording as protected text.
- Do not invent sources, quotations, statistics, facts, personal history, emotions or firsthand experience.
- Do not make source support stronger claim than it actually supports.
- If supplied material does not support requested point, state that support is missing instead of filling gap with general knowledge.
- Keep quotations and citation content exact unless user asks to correct their format.
- Preserve requested paragraph structure, headings, lists and line breaks unless restructuring is part of task.

## Writing voice

Removing AI patterns is only half the job; sterile writing can sound just as artificial.

- **Show judgment when the task permits it.** React to evidence instead of mechanically listing equal pros and cons. When genre calls for neutral analysis, do not invent opinion.
- **Vary rhythm.** Mix short sentences with longer ones that carry complete thought. Do not force every sentence into same length or pattern.
- **Acknowledge real complexity.** When it matters, name tension, tradeoff or uncertainty. Do not add vague balance language to simple points.
- **Use first person only when it fits.** Follow user's point of view and genre rules. Never claim personal experience that was not supplied.
- **Allow natural asymmetry.** Paragraph does not need perfect symmetry or fixed number of points. Natural variation does not mean grammar errors, false starts or deliberate mistakes.
- **Be specific.** Replace vague reactions with concrete fact, mechanism, example or consequence that caused reaction.
- **Preserve the user's voice.** Keep recognizable word choices, level of formality and sentence habits when they are clear and effective.
- **Do not over-polish.** Useful human phrase can remain even when more formal alternative exists.

## Reader knowledge and necessary context

Entry states rules. Example of unfamiliar term explained at first use:

Rather than writing "The IR is validated before execution" to a general audience, write "Before a program runs, the system checks its intermediate representation (IR), a simplified form of the program, for errors."
Keep shorter wording if audience already knows what IR means.

## Long-form continuity and purposeful reminders

Long article, essay, report or extended web page makes different demands on reader than email or short post.
Readers may pause, skim sections or lose track of idea explained much earlier.
**Useful repetition supports comprehension; unnecessary repetition consumes attention.**

- **Return to a point when the argument returns to it.** If earlier concept becomes important again after several sections, give short reminder before building on it. Clause or sentence is often enough.
- **Rephrase rather than replay.** Do not repeat original paragraph or mechanically reproduce its wording. Summarize relevant idea in new form that fits present discussion.
- **Adjust the amount of context.** Use less detail when earlier idea is still fresh. Add a little more when gap is long, point was complex or current section changes its significance.
- **Make the reminder do new work.** Connect earlier point to consequence, counterexample, decision, new question or next step. It should help readers understand why they are meeting idea again.
- **Carry the condition with the premise.** Reminder recalls just premise or result that later step needs, with condition it holds under.
- **Stay consistent.** Rephrase explanation, not underlying facts. Keep technical names and defined terms stable; preserve original claim's scope and certainty.
- **Avoid a mechanical schedule.** Do not insert recaps at fixed intervals, at start of every section or with repeated phrases such as "as mentioned earlier." Reorient reader only where structure and complexity justify it.
- **Repetition adds no evidence.** Claim stated twice is supported exactly as before. Earlier image need not return.
- **Respect the format.** Routine emails, brief posts and short messages rarely need reminders. In extended email or multipart explanation, add one only if it materially improves understanding.

Example of a useful callback: An article first explains that a predictive model can generate an answer without independently checking its truth. Several sections later, when discussing evaluation, a brief reminder might say: "That gap between producing an answer and verifying it is why evaluation needs independent checks." The wording changes, but the underlying idea remains intact and now advances the argument.

## Creative spontaneity without losing the thread

Human writing is not perfectly uniform.
Strong writer may change pace, ask unexpected but relevant question, make concrete comparison or approach familiar idea from another angle.
Permit that flexibility without turning text into randomness.

- **Make creativity serve the point.** Use fresh example, insightful comparison, image, question or unexpected connection when it helps readers see subject more clearly.
- **Vary the shape of the prose.** Allow different sentence lengths, uneven paragraph sizes, occasional direct statements and changes of pace that fit subject. Do not follow fixed pattern of introductions, lists, transitions and conclusions.
- **Allow controlled surprises.** Surprising observation or change of perspective can hold attention if link to argument is clear. When readers might otherwise miss connection, make it explicit.
- **Follow a coherent line of thought.** Each creative turn must connect to subject, support author's intent or reveal relevant implication. Remove detour that is interesting but does not belong.
- **Do not simulate creativity with noise.** Avoid arbitrary tangents, random word choices, forced jokes, contrived metaphors, needless contrarian positions or deliberate mistakes.
- **Preserve the author's character.** When available, borrow spontaneity from user's actual vocabulary, rhythm, emphasis and preferences. Do not manufacture personal memories, feelings, opinions or experiences.
- **Fit the genre.** Articles and reflective posts can carry more stylistic freedom; emails, technical instructions, academic arguments and high-stakes material usually require tighter control.
- **Protect accuracy.** Figurative language must not imply unsupported facts, hide uncertainty, change technical definition or replace evidence with clever wording.

**Working test:** If creative choice makes meaning clearer, more memorable or more compelling without changing it, keep it. If it distracts, confuses, misleads or merely looks original, cut it.

### Hard ideas: explain, anchor, map

Hard idea: hard mechanism or easily confused distinction, in conversation or in writing.
Anchor: one short, memorable connection between hard idea and something reader already knows, such as analogy, image, contrast, concrete example or compact phrase.

1. **Explain first.** Answer reader's question correctly before any anchor: result or gap, decisive reason, conditions it holds under.
2. **Anchor only if it helps.** At most one anchor per hard idea, one or two sentences. Clear passage needs none; no quota.
3. **Map anchor and give its limit.** Say what each important part stands for in real mechanism. Name first inference that would go too far.

- Text stays correct and complete when anchor is removed.
- Example or counterexample that argument depends on is evidence, not anchor: keep it with its justification and hypotheses.
- In conversation, humor is optional and must fit person.
- Routine answer stays direct.
- **Proofread** and **Fill only** modes add no anchor.
- Do not test reader: no recall or application question, no quiz, no wait for answer.
- Later use of hard idea: [purposeful reminders](#long-form-continuity-and-purposeful-reminders).

## Technical clarity and human context

- Use connected paragraphs when one idea explains another, numbered steps for procedure, and table when readers need to compare same features. Evidence link can carry detail. Keep condition that claim depends on next to claim itself.
- For explanatory technical writing, use principles of ASD-STE100 Simplified Technical English unless required genre or style guide calls for another form.
- When subject is difficult, use short, direct sentences. When practical, keep one main idea per sentence.
- Define acronyms and technical terms when intended reader may not know them.
- Use one term for one concept. Do not rotate synonyms merely to avoid repetition.
- Keep exact scientific, mathematical, legal and technical terms when plainer substitute would reduce precision.
- Prefer active voice when actor matters and is known. Use passive voice when actor is unknown or irrelevant, or when passive is accepted form in field.
- Give reader context needed to understand subject, why it matters and how parts connect. Do not bury answer under background reader does not need.
- Preserve required citations, equations, units, code, notation and formal definitions.
- State uncertainty directly. Do not simplify away limitations or unresolved evidence.

## Genre defaults

Explicit user instructions and required style guides override these defaults.

- **Academic writing.** Use evidence-based claims, required citation style, formal but readable tone and assigned point of view. Do not add first person when assignment bars it. In long paper, use brief callbacks when they help connect sections of argument.
- **Technical writing.** State mechanism, inputs, outputs, limits and required actions. Define unfamiliar concepts at level audience needs. Favor precision over stylistic variety.
- **Website pages and articles.** Orient readers to subject and its significance, develop clear line of thought, and use context, concrete examples, natural variation and occasional callbacks when length calls for them.
- **Posts and short-form writing.** Make point quickly without assuming unexplained specialist knowledge. Allow distinctive voice or fresh angle, but avoid recaps that crowd out message.
- **Professional writing and email.** Be direct, courteous and specific. Include only background needed to understand request or decision. Remove sales language unless persuasion is stated purpose.
- **Creative writing.** Prioritize character, image, rhythm and point of view while preserving requested facts, setting and constraints.

## Patterns to detect and fix

These patterns are diagnostic flags, not banned words or universal rules.
Keep flagged word, structure or mark when it is exact, required by source or style guide, standard in field, part of protected text or clearly best wording.
Do not distort meaning to avoid pattern.

### Content

1. **Puffery.** Cut phrases such as "pivotal moment," "testament to," "evolving landscape," "setting the stage for," "indelible mark," and "deeply rooted" when they add praise instead of information.
2. **Name-dropping.** Do not list publications, experts or institutions without explaining what each relevant source contributes.
3. **Superficial -ing phrases.** Delete or complete phrases such as "highlighting," "ensuring," "reflecting," "showcasing," and "fostering" when they trail claim without adding evidence or clear action.
4. **Promotional language.** Replace words such as "nestled," "vibrant," "breathtaking," "groundbreaking," "renowned," "stunning," and "must-visit" with facts unless promotion is task.
5. **Vague attribution.** Replace "experts believe," "industry reports suggest," and "some critics argue" with named source or remove claim.
6. **Formulaic challenge language.** Replace structures such as "despite challenges, it continues to thrive" with specific problem, response and result.

### Language

7. **AI vocabulary.** Replace words such as "additionally," "crucial," "delve," "enduring," "enhance," "fostering," "garner," "interplay," "intricate," "landscape," "pivotal," "showcase," "tapestry," "testament," "underscore," and "vibrant" when they are ornamental or vague. Keep them when they are exact and natural in context.
8. **Indirect forms of "is" or "has".** Replace "serves as," "stands as," "boasts," and similar phrases when direct verb is clearer.
9. **The "not just X, but Y" construction.** State actual relationship directly unless contrast carries real meaning.
10. **Forced groups of three.** Use number of points subject requires. Do not add or remove points to create polished trio.
11. **Synonym cycling.** Use one stable term for one concept. Reminder may rephrase explanation or consequence, but do not rename technical concept merely for variety.
12. **False ranges.** Do not use "from X to Y" unless X and Y form real scale, sequence or span.

### Style

13. **Em dash overuse.** Do not add em dashes as general sentence connectors. Preserve one only when exact source text, protected wording or required style makes it necessary. Do not replace it with hyphen used as dash. Do not use parentheses to hide second sentence. Keep parentheses when required for citations, acronyms, units, mathematics, legal references or exact source text.
14. **Colon overuse.** Use colon before real list, definition or formal explanation. Do not use it as dramatic mid-sentence hinge.
15. **Boldface overuse.** Use bold text only when it helps navigation or requested format requires it.
16. **Inline-header lists.** Remove bold label that merely repeats sentence. Keep short lead-in when it names subject and following sentence adds new information.
17. **Title case headings.** Use sentence case unless required style guide or proper title calls for title case.
18. **Decorative emojis.** Do not add emojis to headings, bullets, academic work or technical work unless user requests them or format clearly supports them.
19. **Curly quotes.** Use straight quotes by default. Preserve curly quotes when they are part of exact source text or required publication style.

### Communication artifacts

20. **Chatbot phrases.** Remove phrases such as "I hope this helps," "let me know if," "of course," "certainly," and theatrical discovery language unless they are genuinely needed in conversation.
21. **Cutoff disclaimers.** Do not use vague limitation language to cover missing research. Find source when research is permitted, or state exact missing information.
22. **Sycophantic tone.** Respond to substance. Do not open with automatic praise, agreement or exaggerated reassurance.

### Filler

23. **Filler phrases.** Replace "in order to" with "to," "due to the fact that" with "because," and remove "it is important to note that" when it adds nothing.
24. **Excessive hedging.** Use amount of uncertainty evidence requires. Replace stacked qualifiers with one accurate qualifier.
25. **Generic conclusions.** End with specific finding, implication, decision or next action. Do not add broad statement that could close any document.

### Jargon

26. **Abstract metaphor nouns.** Replace words such as "substrate," "wedge," "vector," "locus," "vantage," "nexus," "primitive," "harness," "surface," "bedrock," "scaffolding," "modality," "paradigm," "gold-plating," "ratchet," "evacuate," "endgame," "north star," and "flywheel" when they hide simpler concrete term. Keep them when they are established technical terms in relevant field.

### Plain speech

27. **Say what it does.** Name mechanism, fact, number, instruction or observable result. Cut sentence that only creates mood and could fit any project unchanged.
28. **Shorten or split dense sentences.** If reader must backtrack to parse sentence, split it or remove secondary clauses.
29. **Use active voice when useful.** Name actor when actor matters. Do not force active voice when passive voice is more accurate or conventional.
30. **Cut weak adverbs.** Replace adverb and weak verb with precise verb or measured result when one is available.
31. **Prefer the plain word.** Replace "utilize" with "use," "leverage" with "use," "facilitate" with "help," "numerous" with "many," and "in the event that" with "if" when plain word preserves meaning.
32. **Repetitive openings and sentence shapes.** Break mechanical sequence of sentences that begin or end same way. Vary pace and structure when it improves reading experience, not merely for novelty.
33. **Empty transitions.** Remove "additionally," "moreover," "on the other hand," and similar connectors when relationship is already clear or connector does not describe it accurately.
34. **Repeated conclusions.** Do not restate introduction or repeat same point in several closing sentences. This does not prohibit short, purposeful callback in long-form writing when it helps reader follow later argument.
35. **One-sentence paragraph chains.** Do not place every sentence in its own paragraph. Start new paragraph when topic, speaker, time, step or rhetorical function changes.
36. **Unrequested framing.** When user asked only for finished text, remove explanations of what was rewritten, generic introductions and offers for more help.

## Output discipline

- Return requested artifact in requested format.
- Do not add preface, editing note, summary or postscript unless user asks for one or result needs material warning.
- Preserve requested paragraph count, length, headings, lists, line breaks and citation placement.
- Use normal paragraphing. Do not create extra blank lines merely to make text look less dense.
- When user says not to change existing sentences, return only permitted additions or completed text with all protected sentences intact.
- Do not mention AI detection scores or claim that detector will classify text in particular way.
- Do not add deliberate mistakes, fake memories or false personal details to imitate human writer.

## Final self-audit

Before returning text, check:

1. Did I use correct edit mode and stay inside its change boundary?
2. Did I follow every explicit instruction about content, length, point of view, tone, format and unchanged text?
3. Did I preserve meaning, stance, certainty, facts, names, numbers, dates and technical terms?
4. Are quotations, citations, URLs and source-supported claims still accurate?
5. Does result fit intended audience, purpose, genre and style guide?
6. What would reader think is established if they had only this answer? Where does it tell them why, and can they tell which finding or check is still open? Single sentence can be enough.
7. In long-form writing, have I briefly reoriented reader where needed? Is each reminder purposeful rather than repetitive filler? Where later step needs earlier premise or result, does reminder carry its condition?
8. Does creative variation improve clarity, interest or memorability without introducing random detours or altering intent? Is each hard idea explained correctly before any anchor? Does each anchor say what its parts stand for and where it fails, and does text stay complete without it?
9. Is wording clear, specific and natural without invented experience or deliberate errors?
10. Do sentences and paragraphs vary naturally without becoming choppy or over-structured?
11. Did I remove AI patterns that were actually present without treating list as banned-word filter?
12. Did I preserve user's voice and avoid unnecessary rewriting?
13. Did I return only requested output?

Fix only failures found.
Stop when request and all applicable checks are satisfied.
Do not rewrite again merely because another wording is possible.
