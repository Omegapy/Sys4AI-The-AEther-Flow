<!-- Generated from task.json revision 123. Do not edit directly. -->

# Task: Test vacuum coverage of the affine flow model

## Identity

| Field | Value |
| --- | --- |
| Task ID | TASK-20261203-26E40CC5 |
| Status | completed |
| Created | 2026-12-03T16:52:37-07:00 |
| Updated | 2026-12-03T23:08:08-07:00 |
| Parent | None |
| Revision | 123 |

## Description

Execute the first GR recovery study. Determine whether the specified incremental affine source can represent a curved vacuum and a physically fixed metric scale, including along a constrained positive-density family, and test one continuation of the source variables.

## Definition of done

- Freeze a versioned candidate and GR target. State the primitive variables, action, intrinsic-order interpretation, branch, observables, assumed and derived structures and nonempty conditions.
- Vary the declared fields before taking the zero-field sector. Establish the fixed-curvature dilution laws and where the density, momentum, volume and metric cease to be defined.
- Check one solution-family dilution on a common slab with fixed identification, the full affine lift, all dynamical and constraint residuals, convergence and a nonflat Ricci-flat endpoint. State the first unsupported step for any unresolved lift.
- Compare the full endpoint data, including potential, oscillator and calibration, allowable gauge and observables. Test one continuation for overlap, variational vacuum equations, physical scale and a control not used to select it. Scope any obstruction or unresolved claim.
- Produce independently assessed, reproducible scientific findings and readable current editable Typst/PDF evidence, complete the required reader, technical and visual review and return the applicable accepted local publication evidence through its owners.

## Current summary

The vacuum-coverage research Task and local publication are complete.

## Blockers

None

## Open questions

None

## Next step

None

## Latest Task Response

[RESP-0122](responses/Task-Response-0122-2026-12-03T23-08-08-07-00.md)

## Orchestration

Execution: EXEC-GR-VACUUM-20261203; generation: 1; stage: finished.
Writer: /root/gr_vacuum_science_manager; manager assignment: MGR-GR-VAC-01.
Subtasks: 5; artifacts: 27; accepted solutions: 1.
- MGR-GR-VAC-01: manager, active, native /root/gr_vacuum_science_manager.
- calibration: solver, completed, native /root/gr_vacuum_science_manager/calibration.
- fidelity: worker, completed, native /root/gr_vacuum_science_manager/fidelity.
- formal_kernel: worker, completed, native /root/gr_vacuum_science_manager/formal_kernel.
- formal_target: worker, completed, native /root/gr_vacuum_science_manager/formal_target.
- geometry: solver, completed, native /root/gr_vacuum_science_manager/geometry.
- implement: implementer, completed, native /root/gr_vacuum_science_manager/implement.
- reader: worker, completed, native /root/gr_vacuum_science_manager/reader.
- review_calibration: reviewer, completed, native /root/gr_vacuum_science_manager/review_calibration.
- review_geometry: reviewer, completed, native /root/gr_vacuum_science_manager/review_geometry.
- senior: senior, completed, native /root/gr_vacuum_science_manager/senior.
