# Reconstruction record format

The exact assigned PDF package, declared reading prerequisites and the
independent reconstruction rubric provide the scientific inputs. This file
provides only the editable note and native record format.

After both current native dispatches are bound, use the assigned
`capture_g2_analytical_reconstruction_admission.py` with the exact Task path,
assignment ID and native actor ID. It checks the actual installed Task's
read-only result, writes its exact bytes under the current assignment's
`candidate-r3/admission.json`, and shows only your own grant and binding.
Use the capture command for the Task admission read. Keep that admission and
the manager's exact dispatch reference.

Write the original substantive reconstruction as an editable `.typ` note
inside the same owned folder. Give every declared neutral locator one ordered
assessment with part and section, the exact supported transition, stated
premises and limits. A coverage row uses `position`, `locator`, `basis`,
`source`, `account`, and `finding`. Copy `locator` from the corresponding
neutral anchor and preserve the provided 1-based order. Use `paper`,
`declared_prerequisite`, or `reviewer_supplied` for `basis`. For paper, `source`
is the exact selected PDF for that part. For an outside prerequisite, use its
exact declared source Ref.
`account` is a Ref to the editable owned note. `finding` is null for a passing
row. If you supplied any needed reasoning, record the scoped finding by Ref and
hold the whole record as `defect` or `incomplete`.

A Ref contains `path` and the file's lowercase `sha256`. Use project-relative
paths. For each ordered table, put the current package Ref in `subject`,
`schema_version` 2, `kind` `ordered_table`, the total `count`, `row_kind`,
and `root_node`. Nonempty tables of this size have one leaf containing
`kind` `leaf`, `first` 1, `count`, and the ordered `rows`. Set `root_node`
to the leaf's exact Ref. Empty tables have zero `count` and null `root_node`.
Coverage uses `row_kind` `reconstruction`. Findings and correction rechecks
use `row_kind` `source`, with each row carrying `position` and a `source` Ref.
Use separately owned bounded files for any finding and retain the original
assessment before exchanging its content.

The closed `review.json` contains these exact fields.

| Field | Value |
| --- | --- |
| `schema_version`, `kind`, `function` | `2`, `review`, `reconstruction` |
| `package`, `candidate` | Exact selected public package and its candidate Ref |
| `reviewer` | `task_path`, `assignment`, `actor`, `execution`, `generation` from the current admission |
| `admission`, `context_isolation`, `role_reads` | Saved current admission Ref, the original assigned dispatch Ref, and exact role reads from the current own binding |
| `prior_review` | null for this clean first read of the current delivered package |
| `disposition` | `passed`, `defect`, or `incomplete` based on the actual independent result |
| `coverage`, `findings`, `corrections_rechecked` | Exact Refs to the current ordered tables |
| `note`, `limitations` | Original `.typ` note Ref and bounded list of limits |

Write these files without loading a private owner manifest, author or proof
map, or other candidate. The manager and assigned separate technical reviewer
reopen the exact first result through the installed typed reader.
