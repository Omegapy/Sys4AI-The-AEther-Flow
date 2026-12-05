---
schema_version: 2
trd_id: "TRD-20261204-7F8B7533"
title: "Local Cauchy evolution of the incremental affine law"
slug: "local-cauchy-evolution-of-the-incremental-affine-law"
created_at: "2026-12-04T16:31:18-07:00"
updated_at: "2026-12-04T16:35:11-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "The independent requirements reviewer accepted the defined physical question, acceptance conditions and local scope."
---

# Task Requirement Document: Local Cauchy evolution of the incremental affine law

## Destination

Determine exactly which smooth data can evolve locally under the surviving affine law, and whether a regular Einstein spacetime can pass beyond the law’s curvature description.

## Captured user intent

Test whether the previously selected affine model yields a controlled nonlinear Einstein–matter development, completing the action calculation with constrained initial conditions, genuinely varying matter, a source lift and an independently challenged boundary.

## Context and sources

- S01 — The original programme in Research/gr-recovery-brief.md and its selected mandate in GOALS/GOAL-GR-RECOVERY-20261203/mandate.json.
- S02 — The independently recommended and selected study REC-AFFINE-CAUCHY-EVOLUTION-03 at RECOMMENDATIONS/GOAL-GR-RECOVERY-20261203/REC-AFFINE-CAUCHY-EVOLUTION-03/faef96aa0b757eb07b689275d6c8c31fc827ca42b93fa867bb0132ce7dd5b3a0.json. Its scientific question is “Does the incremental affine law have an exact, locally unique smooth development for an open class of constrained, positive-density initial data with a dynamical scalar, electromagnetic flux and rotating neutral dust, and which loss of regularity can end its affine description while the Einstein–matter solution stays smooth?”
- S03 — Research/Problems/affine-magnetic-compression-selection/note.typ and Research/Problems/affine-vacuum-coverage-and-scale/note.typ establish the accepted action, magnetic survivor, material symbol and vacuum boundary. Neither paper proves this inhomogeneous nonlinear Cauchy problem.
- S04 — The mixed-cauchy-data and prepared-data-lift evidence in the frozen recommendation supplies proposed nonempty constrained data and clock compatibility. Independent calculations must test their assumptions, including what is actually open and what is prescribed.
- S05 — The preliminary smooth-scalar-evolution argument and graded-energy evidence cite Choquet-Bruhat and Friedrich, Theorem 3.1 and Corollary 3.2 (https://arxiv.org/pdf/gr-qc/0605096) and the general hyperbolic Cauchy theorem. The scalar evolution and its coupling require a separate justification here.
- S06 — The crossed-field-chart controls and direct spacetime substitution in the exact recommendation describe one prospective general-field sufficient inverse bound and one finite null-field fold. Both remain open to rejection.
- S07 — Policies/physics-research.md and Policies/physics-publication.md define scientific status, independent assessment and local publication.

## In scope

One local four-dimensional zero-cosmological-constant Cauchy problem with future timelike neutral dust, an electromagnetic field and a massless scalar. Use one open mixed-data family and one independent null-field challenge to the full curvature inverse.

## Out of scope

Global evolution, multi-stream dust, complete classification of electromagnetic states, a changed action using an independent metric momentum, and additional signal or clock-loop predictions belong to other questions. Scientific conclusions and publication remain local to the declared model and project.

## Task requirements

### REQ-001 - Derive the nonlinear equations on the surviving affine branch
- Requirement: State the independent affine fields, the incremental action and its implicit constitutive law. Vary the connection, current, oscillator, current potential, electromagnetic potential and scalar before imposing a metric or a gauge. Establish the correspondence from the regular curvature momentum to the projected Einstein, Maxwell, scalar and material equations in the declared zero-cosmological-constant regime.
- Source: S01, S02, S03.
- Acceptance: Give the affine action, independent fields, provenance, signs and normalization. At fixed source current, oscillator mass and covariant electromagnetic field, specify both regular algebraic changes of variables. Show when torsion-free compatibility fixes the connection, and derive the stress, nonlinear Einstein and matter equations, number conservation, proper-time clock and geodesic law.
- Depends on: None.

### REQ-002 - Construct admissible constrained data and source clock preparations
- Requirement: Write the four Einstein and two Maxwell initial constraints in a fixed convention. Construct a nonempty, relatively open class of smooth target data in the stated physical regime and specify which of those data lift to the original current and oscillator fields. Distinguish freely chosen material labels from prescribed clock data.
- Source: S01, S02, S03, S04.
- Acceptance: Give the Cauchy variables, their topology, the relevant affine connection or curvature jets and the map to compatible metric initial data, with the scope of any uniqueness claim. Exhibit a nonempty smooth constrained neighborhood containing an event with electromagnetic energy flux, scalar momentum, and dust vorticity. Check positivity, timelikeness and a sufficient affine regularity condition. Build a free local clock preparation and derive the initial spatial contact condition and its propagation for prescribed labels.
- Depends on: REQ-001

### REQ-003 - Establish a controlled local evolution and propagation of constraints
- Requirement: Obtain a local nonlinear Cauchy result for the precise matter content claimed. Give coordinate and electromagnetic gauges, regularity, evolution equations, initial gauge conditions, constraints and their propagation. Identify the derivative requirements for pressureless dust and the domain before trajectory crossing.
- Source: S01, S02, S03, S04, S05.
- Acceptance: Establish existence, the claimed uniqueness and the controlled dependence and lifetime in an appropriate topology, or identify a concrete obstruction to that statement. Check every imported theorem's matter content, regularity, gauge and hypotheses. Derive any extension to a moving scalar and demonstrate that the reduced solution satisfies the unreduced equations and the material conditions.
- Depends on: REQ-001, REQ-002

### REQ-004 - Challenge affine invertibility on a smooth null-field spacetime
- Requirement: Independently test the full source curvature inverse on one smooth, constrained Einstein–matter solution with a nonzero null electromagnetic field at positive density. Compare failure of the curvature representation with breakdown of the target geometry, the dust flow or the material clock.
- Source: S01, S02, S03, S04, S06.
- Acceptance: At fixed current, effective mass and covariant two-form, compute the ten-component Jacobian and its rank. A claimed fold needs an independent second-order test in its kernel direction and a constrained solution reaching it in finite time with smooth metric, matter and clock. Keep the sufficient weak-field bound distinct from a singularity, and identify the exact unproved step if the proposed boundary fails.
- Depends on: REQ-001, REQ-002, REQ-003

### REQ-005 - Independently assess and publish the scoped evolution result
- Requirement: Submit the central claims to independent scientific and editorial review, retain decisive calculations and formal statements at their actual scope, and deliver the current readable article through the existing local research owners.
- Source: S01, S02, S07.
- Acceptance: Account for each live scientific objection and the distinction between the additional affine postulates, an imported existence theorem and new deductions. Reproduce the central exact or bounded checks, obtain a qualified reading and technical assessment of the final editable paper and PDF, and reopen the accepted local research and knowledge-publication receipts.
- Depends on: REQ-001, REQ-002, REQ-003, REQ-004

## Decisions

The recommendation selects the incremental action. Record its origin as an additional law. The moving-scalar theorem, freely chosen versus prescribed clock data, and finite null-field fold require independent analysis. The published constant-scalar result is an admissible restricted outcome when its hypotheses hold. A definite obstruction or an identified unresolved step is an admissible result of the study.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: Use signature (−+++), fixed positive gravitational and electromagnetic coefficients, clock mass and frequency, a torsion-free connection, a spacelike local patch, positive dust density, and the inverse branch connected to zero field. Require positive margins for timelikeness, the material flow and affine regularity on the short slab claimed.
