# Review verification

The inspection covers 12 requirements, their 27 acceptance criteria, all 15 plan activities and the seven delivered review products. Evidence was reopened after scientific production and senior review. The assurance applies to the versions and scopes named in the records. [verification](verification.json) · [preservation](preservation.json)

## Requirement and evidence

| Acceptance | What the review established | Evidence |
| --- | --- | --- |
| REQ-001.1 | The working commit, four scoped Git status rows and the original handoff hash were frozen. The edition inventory resolves the four comprehensive parts, the eight standalone parts and their source, PDF and proof routes. | [baseline](evidence/baseline.json) · [editions](evidence/editions.md) · [works](evidence/works.json) · [rendered text coverage](evidence/rendered-text-coverage.json) |
| REQ-001.2 | No committed difference separated the handoff commit and this HEAD. The baseline preserved the edited README and three pre-existing untracked files in protected scope. The live working README and nested reading route received separate checks. | [readme preexisting](evidence/readme-preexisting.diff) · [findings](findings.md) · [preservation](preservation.json) |
| REQ-002.1 | The source inventory states the type or missing specification for each source concept. The smooth arena has a mathematical witness. The proposed flow, source histories, physical observers and S-time still need definitions. | [claim matrix](claim-matrix.md) · [logical controls](evidence/logical-controls.md) |
| REQ-002.2 | The matrix locates benchmark metric, matter, light and clock rules and follows their use in measurements. The GR controls display the extra input at each calculation. | [claim matrix](claim-matrix.md) · [gr controls](evidence/gr-controls.md) |
| REQ-003.1 | The main matrix provides the attributed premises, domain, quantification, available check, open obligation and consequence. Individual Part 4 notes have source, page and obligation in the index. | [claim matrix](claim-matrix.md) · [part4 claim index](evidence/part4-claim-index.json) |
| REQ-003.2 | The current status of the main claims and repetitions appears in the matrix and migration ledger. The reading route fixes per-work versions and shared dependencies. | [claim matrix](claim-matrix.md) · [migration](migration.md) · [editions](evidence/editions.md) |
| REQ-003.3 | The matrix distinguishes the clock history, rest space and preferred observer questions and specifies the model-comparison parameters and joint probes. Two finite models test the need for common maps. | [claim matrix](claim-matrix.md) · [logical controls](evidence/logical-controls.md) |
| REQ-004.1 | Dilation at a fixed point and transverse scaling plus a stabilizing shear independently diagnose the bare and one-vector, pointwise natural assignments. | [reconstruction tests](evidence/reconstruction-tests.md) · [check_stabilizer](evidence/check_stabilizer.py) |
| REQ-004.2 | A positive conformal bump and two smooth or piecewise timelike histories test clock scale and universal endpoint duration. Each result has an admissible example and a scope boundary. | [reconstruction tests](evidence/reconstruction-tests.md) · [disagreements](disagreements.md) |
| REQ-005.1 | The adopted inverse-metric action, FLRW curvature, static lapse and linear tides have explicit intermediate steps and checks against the fixed papers. | [gr controls](evidence/gr-controls.md) · [check_controls](evidence/check_controls.py) |
| REQ-005.2 | Convention, units, boundary and approximation conditions accompany the derivations. The sample program uses exact fractions, three spatial-curvature signs, two lapse profiles and a vacuum wave. | [gr controls](evidence/gr-controls.md) · [control samples](evidence/control-samples.json) · [rendered spot checks](evidence/rendered-spot-checks.json) |
| REQ-006.1 | The formal record identifies the seven selected modules and 18 declaration targets, and gives the actual individual stages and admitted evidence or exact open obligation. | [formal check](formal-check.md) · [formal selection](evidence/formal-selection.json) · [formal inspection](evidence/formal-inspection.json) |
| REQ-006.2 | The formal and mathematical records distinguish constructors, proposition fields, the full geometry witness, inhabited domains, nonentailment and two-sided maps. | [formal check](formal-check.md) · [logical controls](evidence/logical-controls.md) · [claim matrix](claim-matrix.md) |
| REQ-006.3 | The record distinguishes mathematical validity, statement fidelity, actual replay and structural export, exact axiom closure when available and historical publication. | [formal check](formal-check.md) · [literature](evidence/literature.md) |
| REQ-007.1 | Material migration entries identify the old and new sources, scopes, logical strength, status, classifications and rendered wording. | [migration](migration.md) · [works](evidence/works.json) |
| REQ-007.2 | Separate fidelity and present-validity judgments identify limitations already present in retained TeX and attributed rationale or missing version history. | [migration](migration.md) · [editions](evidence/editions.md) |
| REQ-008.1 | The external comparisons locate the primary EPS, Jacobson–Mattingly, Jacobson and version-matched Lean passages and name missing source premises. | [literature](evidence/literature.md) · [disagreements](disagreements.md) |
| REQ-008.2 | The review makes no new observation or universal novelty claim. Its objections and proposed tests specify which conditions would be required for such a comparison. | [literature](evidence/literature.md) · [proposal](proposal.md) |
| REQ-009.1 | Each major finding has provenance, reasoning, confidence, consequence and a minimal corrective test. The table identifies independent algebra, counterexamples or earlier evidence. | [findings](findings.md) · [gr controls](evidence/gr-controls.md) |
| REQ-009.2 | Source premises, clocks and exact formal meaning are treated before migration, control checks, future work and the reading-route issue. | [findings](findings.md) · [migration](migration.md) |
| REQ-010.1 | Both native readers used the same packet. Each sealed its first assessment before cross-reading, using the stated scope of independence. | [independence](evidence/independence.json) · [disagreements](disagreements.md) |
| REQ-010.2 | The senior and manager give a strongest interpretation, decision, evidence and reversal condition for material objections, including rejected defects. | [disagreements](disagreements.md) · [findings](findings.md) |
| REQ-011.1 | One bounded local-metric question specifies additional material, source states, transformations, construction, domain and nonemptiness or witness work. | [proposal](proposal.md) |
| REQ-011.2 | The candidate sets the signature, conformal and scale conditions, observer meaning and the tests of regularity, covariance, degeneracy and uniqueness. | [proposal](proposal.md) · [reconstruction tests](evidence/reconstruction-tests.md) |
| REQ-011.3 | It states a rejection test and identifies the remaining matter, dynamics, global and measurement obligations. The investigation has not been performed. | [proposal](proposal.md) · [assessment](assessment.md) |
| REQ-012.1 | The assessment connects an arena and source-order claim to a conditional GR result, explains exact closure and scopes the AI evaluation to the actual evidence. | [assessment](assessment.md) · [claim matrix](claim-matrix.md) |
| REQ-012.2 | The assessment links the seven products. This crosswalk, formal record and final preservation check give independent contributions, reproducibility and unresolved obligations. | [assessment](assessment.md) · [formal check](formal-check.md) · [preservation](preservation.json) |

## Plan activities

| Activity | Work | Evidence |
| --- | --- | --- |
| TASK-001 | Record the checkout and protected inputs | [baseline](evidence/baseline.json) · [readme preexisting](evidence/readme-preexisting.diff) |
| TASK-002 | Assemble the common review packet | [review packet](evidence/review-packet.md) · [works](evidence/works.json) · [editions](evidence/editions.md) |
| TASK-003 | Preserve the first scientific and formal readings | [independence](evidence/independence.json) · [disagreements](disagreements.md) |
| TASK-004 | Trace source premises to measurements | [claim matrix](claim-matrix.md) · [logical controls](evidence/logical-controls.md) |
| TASK-005 | Index and reconcile the family’s claims | [claim matrix](claim-matrix.md) · [part4 claim index](evidence/part4-claim-index.json) |
| TASK-006 | Challenge the four proposed diagnostics | [reconstruction tests](evidence/reconstruction-tests.md) · [disagreements](disagreements.md) |
| TASK-007 | Recompute the four GR controls | [gr controls](evidence/gr-controls.md) · [check_controls](evidence/check_controls.py) · [control samples](evidence/control-samples.json) |
| TASK-008 | Replay the selected Lean statements | [formal check](formal-check.md) · [formal selection](evidence/formal-selection.json) |
| TASK-009 | Compare historical and current scientific meaning | [migration](migration.md) · [editions](evidence/editions.md) |
| TASK-010 | Compare external results with the exact claims | [literature](evidence/literature.md) |
| TASK-011 | Rank the evidence-backed findings | [findings](findings.md) |
| TASK-012 | Adjudicate objections and finalize the claims | [disagreements](disagreements.md) · [claim matrix](claim-matrix.md) |
| TASK-013 | Specify one next investigation | [proposal](proposal.md) |
| TASK-014 | Write the owner’s scientific assessment | [assessment](assessment.md) |
| TASK-015 | Verify coverage and preservation for handoff | [preservation](preservation.json) · [verify_preservation](evidence/verify_preservation.py) · [verification](verification.json) |

## Reverse mapping

| Delivered output | Requirements |
| --- | --- |
| [assessment](assessment.md) | REQ-012 |
| [claim matrix](claim-matrix.md) | REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-008, REQ-010 |
| [migration](migration.md) | REQ-007 |
| [formal check](formal-check.md) | REQ-006 |
| [findings](findings.md) | REQ-009 |
| [disagreements](disagreements.md) | REQ-010 |
| [proposal](proposal.md) | REQ-011 |

The computational and source-index companions link to their main claims through the matrix, controls and the Part 4 concordance. The historical plan copy preserves the exact revision used by both initial readers. [part4 claim index](evidence/part4-claim-index.json) · [PLAN](../bootstrap/approved-plan-r3/PLAN.md)
