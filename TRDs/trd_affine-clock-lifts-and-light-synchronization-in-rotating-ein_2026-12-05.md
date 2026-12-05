---
schema_version: 2
trd_id: "TRD-20261205-43A4D879"
title: "Affine clock lifts and light synchronization in rotating Einstein dust"
slug: "affine-clock-lifts-and-light-synchronization-in-rotating-ein"
created_at: "2026-12-05T01:19:27-07:00"
updated_at: "2026-12-05T01:25:45-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The independent requirements reviewer accepted the defined physical question, acceptance conditions and local scope."
---

# Task Requirement Document: Affine clock lifts and light synchronization in rotating Einstein dust

## Destination

Decide which regular Einstein–Maxwell–scalar solutions with neutral dust the incremental affine source can represent, and what calibrated observers on the same dust flow can measure.

## Captured user intent

Resolve the missing converse of the prepared-clock evolution result. A proved exclusion should specify the obstruction, the surviving sector, and the smallest supported change in the material variables. Report the evidential status of the measurements.

## Context and sources

- S01 — The original programme in Research/gr-recovery-brief.md and the selected mandate in GOALS/GOAL-GR-RECOVERY-20261203/mandate.json.
- S02 — The selected study REC-AFFINE-CLOCK-LIFT-04 in RECOMMENDATIONS/GOAL-GR-RECOVERY-20261203/REC-AFFINE-CLOCK-LIFT-04/6d106a6d087e2d55840f680958dafa571dff5d5a36db9f5e3fb2114fc6f12c8b.json asks “Which smooth Einstein–Maxwell–scalar solutions with neutral geodesic dust lift to the incremental affine action on a regular material tube, when oscillator preparations are free or already prescribed? Can exchanges of light between calibrated dust clocks detect an excluded target near a zero of its rotation?”
- S03 — The accepted local-evolution article in Research/Problems/affine-incremental-cauchy-evolution/note.typ and its Cycle 3 evaluation establish the prepared lift and its exact Cauchy and branch conditions.
- S04 — The accepted vacuum and magnetic articles in Research/Problems/affine-vacuum-coverage-and-scale/ and Research/Problems/affine-magnetic-compression-selection/ delimit empty current, scale and the weak axial law-selection test.
- S05 — The verified prior-art note under Evidence/GOAL-GR-RECOVERY-20261203/preliminary-calculations/evolution-and-signals/vorticity-zero/precedents.md identifies the Graham–Henyey vorticity-zero result, the determinant test stated by Deng, Hou and Yu, and the generalized-potential work of Yoshida and Brown.
- S06 — The packet’s vorticity-zero/control-index.json, fixed-clock-control.json and formal-control.json record prospective arguments about constrained data, material variables and finite algebra. They require independent derivations.
- S07 — The vorticity-zero/clock-control.json and the fixed-observers comparison in the recommendation packet distinguish neighboring light synchronization from other signal protocols.
- S08 — Policies/physics-research.md and Policies/physics-publication.md govern scientific status, independent review and local publication.

## In scope

A contractible pre-caustic material tube, future time orientation, four dimensions, zero cosmological constant, fixed positive κ, λ, m and ω, and positive single-stream density. Use the zero-field-connected chart with 2λT^F(u,u)/ρ ≤ β* < 1/16. Compare free and prescribed initial clocks. Limit the adversarial calculation to the signed torus family, the stated neighboring-clock protocol and at most two extra transported pairs.

## Out of scope

Defer global labels, arbitrary topology, other matter couplings and empirical confirmation. The earlier exact-vacuum revision, dilute optical tests and strong-field inverse failure retain their established scopes.

## Task requirements

### REQ-001 - Reconstruct the geometry, current and physical clocks
- Requirement: Derive the forward map from the incremental affine action and the reverse map for its gravitational and matter variables on the selected regular branch. Reconstruct the seed, metric momentum, connection, scalar, electromagnetic potential and density current. Identify units, normalization, event identification and the freedoms left by the specified measurements.
- Source: S01, S02, S03, S04.
- Acceptance: Give both maps up to material compatibility. Identify branch, scale and observable freedoms, and derive the proper-time clock, geodesic dust and weak electromagnetic signal laws.
- Depends on: None.

### REQ-002 - Characterize free and prescribed oscillator preparations
- Requirement: In proper-time material coordinates derive the local pullback equation for the dust velocity form. Decide the smooth factorization criterion for freely prepared oscillators, including zeros of their amplitude. For prescribed q₀,p₀ retain their full spatial energy dependence and the freedom in θ₀. Propagate contact, number current and oscillator data.
- Source: S02, S03, S05, S06.
- Acceptance: Prove each claimed implication for free and fixed preparations, including zero amplitude, or identify its precise failure. Verify the propagated contact and current on the tube.
- Depends on: REQ-001

### REQ-003 - Test the inverse on constrained rotating Einstein dust
- Requirement: Use h=I and diagonal k=−I on the 2π torus, with symmetric kxz=η sin(y)(1−cos z), kyz=−η sin(x)(1−cos z), |η|≤1/8, constant scalar and F=0 in units κ=1. Solve the constraints. Locate the rotation zero and analyze the full derivative of X determined by ι_X vol=dB, including its transformation under admissible chart, volume and slice changes.
- Source: S02, S03, S05, S06.
- Acceptance: Check positive timelike data, gravitational regularity, the marked rotation jet for both signs of η, and the η=0 control. State the exact target class excluded or left open.
- Depends on: REQ-001, REQ-002

### REQ-004 - Decide which transported labels repair a demonstrated obstruction
- Requirement: If the original source excludes an admissible target, vary the added term JᵃΣℓᵢ∂ₐσᵢ and test zero, one and two added pairs. Compare free running clocks with pointwise prescribed clocks and a free initial current potential. Include nonzero uniform oscillator energy with varying phase. Reconstruct the same target and trace any effects on stress, force, readings and source identity.
- Source: S01, S02, S03, S05, S06.
- Acceptance: Exhibit a lift and a lower bound for each claimed minimum, or state the unresolved implication. Record the changed premise, physical motive, surviving commitments and rejection test.
- Depends on: REQ-002, REQ-003

### REQ-005 - Determine what neighboring clock comparisons can resolve
- Requirement: Derive the synchronization offset by exchanging weak light signals between neighboring freely falling clocks on the same material path. Evaluate adjacent square loops of side 2r, 0<r≤1/4, in the normalized torus family. Give a leading slope and bounds for finite-radius and timing errors. Identify how the zero is located and how calibration, orientation and position errors affect the inference.
- Source: S01, S02, S03, S06, S07.
- Acceptance: Give a reproducible reading, an explicit error bound and a discrimination threshold for the stated protocol. Bound zero displacement and derivative variation for any finite-data exclusion.
- Depends on: REQ-001, REQ-003

### REQ-006 - Independently assess and publish the correspondence result
- Requirement: Obtain independent derivations and assigned current reviews, a finite formal statement fixed separately from its proof, an exact reproducible challenge, and a human-readable editable Typst article with its PDF. Credit prior results, document version-specific revisions and limits, and reopen accepted local registration, source and findings.
- Source: S01, S02, S03, S05, S06, S07, S08.
- Acceptance: Resolve material objections at their current versions. Reproduce the decisive checks and verify the accepted article, local source commit, findings and applicable wiki receipts.
- Depends on: REQ-001, REQ-002, REQ-003, REQ-004, REQ-005

## Decisions

- Evaluate exact recovery on the stated tube. Report any unresolved converse with its exact missing implication.
- Preserve the original oscillator action. Investigate a new transported-pair action only after confirming an excluded target.
- Keep target satisfaction, the added source postulates, measurement predictions and observational evidence separately attributable.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: The preceding regular-branch and fixed-gauge evolution results apply under their own hypotheses. The local Maxwell potential and material coordinates exist on the selected contractible tube. Prescribed clocks fix q₀ and p₀ on the chosen slice and leave the current potential free.
