# Current family reading packages

Follow the exact per-work owner calls, package index, scope audits and board
checkpoint formats in `g2-family-typography-package-format.md`. Prepare all nine
current bound works in order. Use `g3-family-package-build-selection.json` and
the current generation 3 binding. Keep the Task revision fixed across the nine
owner handoffs and record that exact revision and digest for every receipt.

Use the standard current Task worker fields in `result.json`: `task`,
`assignment`, `generation`, `baseline`, `round`, `changes`, `checks`, and
`limitations`. The exact expected `changes` and `checks` retain the existing
package, observation, audit and board formats. `assignment` names the admitted
preparer. It replaces the historical `assignment_id` field in the wrapper.

The preparer can inspect the technical operands needed to form the exact typed
handoff. The independent first readers receive the selected public files. Keep
the candidate and logical composition subjects digest-only in the public audit,
and keep raw admissions, original author operands and private operational
evidence outside that public file selection.

Each per-work audit has `schema_version` 1 and kind
`family_reading_package_scope_audit`. Bind `position`, `work_id`, `package`,
`observed`, `task_revision`, and `task_sha256` to the current original owner
receipt. Use these exact field names in its four sections.

```text
public
  declared_context, digest_only, guide, guide_links, ordered_pdfs, prerequisites,
  reader_profile, refs, section_anchors
technical
  author_argument_operands, candidate, explanation, layout, logical_composition, manifest
withheld
  author, private_native, raw_admissions
checks
  anchor_count, note, pdf_parts, prerequisite_count, public_private_path_intersection
```

Record `ordered_pdfs` and `prerequisites` with their exact `table`, `nodes`
and ordered `rows`. Use `position`, `part_id` and `pdf` in the publicly read
PDF rows. Use `position` and `document` in the prerequisite rows and record the
Dynamics `literal_alias` separately. For `section_anchors`, record the exact
`table`, `nodes`, locator Refs and `count`. The sorted unique public `refs`
carry the actual package, context, ordered table, guide, reader profile, PDF,
prerequisite and neutral anchor files. `guide_links` record the literal
destination, resolved project path and access disposition. The current packet's
`digest_only` object carries `candidate_sha256` and `logical_composition_sha256`.

Use the exact author argument Ref list in both `author_argument_operands` and
`withheld.author`. Include the original per-work `observed` Ref and candidate
Ref in `withheld.private_native`, together with the private build inputs and
operation records you can identify from the bound metadata. Record raw owner
and package admission Refs under `withheld.raw_admissions`. Reopen only granted
exact paths and record which nested Refs remain metadata. The manager checks
the complete public closure with a separate direct installed reader.
