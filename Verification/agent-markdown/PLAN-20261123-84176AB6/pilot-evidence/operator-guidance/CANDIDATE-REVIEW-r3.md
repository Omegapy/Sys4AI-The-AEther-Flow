# Targeted independent fidelity recheck

All three selected files pass the targeted r3 source-fidelity check. Both open r2 findings are closed. Their fixes introduce no new decision, authority or recovery branch.

The recheck used the verified r2 report, SHA-256 `275135d348e3e8b5647359f0e20ab001224844292e849e406e526ec19d1d87e3`, and the sealed inventory, SHA-256 `d3384ff841207127420b28797627e3b64b2b08824d07ca81fbbdfa7d990967c3`.

| Selected file | Observed SHA-256 | Result |
| --- | --- | --- |
| `.agents/skills/agent-task/SKILL.md` | `3502e6f738ac04b669f94b077aadf594762f0139f068792ab708af1840c2a3a3` | Both revisions pass against the affected baseline. |
| `.agents/skills/curate/ACTIONS.md` | `f27cf3f7fc12c5cb3570487d22093a1a0c1474237e68fe5497194f728ab626fa` | Exact reviewed r2 bytes. |
| `.agents/skills/ontology/SKILL.md` | `6b8c22d082031a46c7cf702f6e40f4ea33537c8dad2e3bd08cfd91614676f4a7` | Exact reviewed r2 bytes and exact sealed original. |

## Reciprocal disposition of the two revised spans

| Finding | r2 → r3 lines | Baseline | Disposition |
| --- | --- | --- | --- |
| AT-R2-01 | 8–11 → 8–11 | AT-014–026 | Closed. The authorized bootstrap and inspection actor is the host Project Director. The exact confirmed manager uses the workflow to maintain its assigned Task. Ordinary workers, solvers, reviewers, seniors and implementers return evidence without canonical state, final Task Response or role-index writes. |
| AT-R2-02 | 86–88 → 86–88 | AT-169–175 | Closed. Bounded recovery may restore bootstrap ownership. The permission still requires confirmed reconciliation of the old manager and required workers. Actual native reconciliation evidence remains in adjacent lines 84–86. Uncertain owners still block transfer and dependent dispatch. Actor fields remain cooperative checks without OS authentication. |

The r2-to-r3 diff contains only those two replacement spans. The frontmatter, headings and order, link labels and targets, fenced command, backticked literals and comments match r2 exactly. The binding marker `<!-- sys4ai:collaboration-owner-gates-v1 -->` remains exact. The Curator action names and order, and all Ontology interfaces, are preserved by the exact byte matches.

The unchanged verified release manifest, SHA-256 `e218ff6e47c9a5eabfb5cb3276a0c81b772911f5ce268e64929de31ffa600dc5`, retains the independently verified role files.

- `Roles/project-sub-agent/AGENTS.md` SHA-256 `78e62b15fe5d3179f349bfd8394308796486bb72c03200ca2fec3b9d562d0e72`
- `Roles/project-sub-agent/ROLE.md` SHA-256 `fbea91bafacc0dec9b18bbc770af7032c74af25510e8c1f78113c5fd4a9222d5`

The review stops at verified source fidelity and protected interfaces for these exact selected files. Loader execution and adoption are outside this check.
