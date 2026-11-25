# Ontology integration R2 fidelity recheck

Both R2 candidates close the R1 fidelity holds. Every R1-to-R2 change falls
within the four passages below. The source wording of the query limit is
preserved, including its existing ambiguity.

| Frozen input | SHA-256 |
| --- | --- |
| [R2 release](release.json) | `f6c3dcd05fdb730f0d103e085602c419b1bc13d724d81e71da99d31f25fb2b95` |
| [Independent R1 review](REVIEW.md) | `458eb14fa2394a1ae29795f0fe28c3bf42489875ee87cf89b2c2fe546d2c9d20` |
| [Original Task guide](baseline/.agents/skills/ontology/references/task-integration.md) | `920997249363a6bc3a46ebc8db0f410990a190bbac1675d37af0dbbaeac5f889` |
| [R1 Task guide](previous/.agents/skills/ontology/references/task-integration.md) | `c2d8ecbf93f9a0f28ed79c598fa305eefb96d22837520b8588201444d69cad35` |
| [R2 Task guide](candidate/.agents/skills/ontology/references/task-integration.md) | `57068f703542acce464446a02896abc24fd37debc43b9409f826ffaf1820cff6` |
| [Original Memory guide](baseline/.agents/skills/ontology/references/memory-integration.md) | `9fe98edb75d3deb2d57b01faf1d0c648db3572c737f51b8507393de5d20f13f7` |
| [R1 Memory guide](previous/.agents/skills/ontology/references/memory-integration.md) | `fd429d58b99ef20691b07392e28314d1562ac1da97a48864c6a76f43c679290e` |
| [R2 Memory guide](candidate/.agents/skills/ontology/references/memory-integration.md) | `3698fb2b11a9b74721f5ed777bfb319df01fd9e126079efe48439bbc8547bebd` |
| [Interface inventory](interfaces.json) | `e91422cead44ee209d5c953864c0488b1a995b6ad2df896b0c2276d719f3a861` |

## Affected decisions

| Guide and decision | Original | R1 changed lines | R2 changed lines | Recheck |
| --- | --- | --- | --- | --- |
| Task selected-input change | 19–23 | 23 | 23 | A change to a selected canonical source, permitted document, module manifest, config or helper independently requires reassessment. R2 expressly bars silent substitution. The informational initial snapshot, selected-record boundary and exact manager-controlled rebind remain in place. |
| Task native evidence | 41–45 | 45–46 | 45–46 | R2 restores “Ontology does not manufacture those receipts.” The host or manager separately verifies native context independence and unchanged inherited model settings. Exact Task helper, registration, manager producer, execution, generation, baseline digest, round and equal-reference checks remain in the surrounding text. |
| Memory import process | 3–9 | 4–8 | 4–7 | The adapter locates the selected project's installed Memory package and calls its four actual public interfaces in a separate Python import process. R2 restores the original phrasing of the process boundary without a new assertion about placement of package location. Frozen searches still use `memory_packet.search_packet` through `memory_search.search(packet=...)`. The same adapter ownership and no-alternate-store rules apply. |
| Memory mode and unavailable branches | 11–16 | 12–15 | 11–15 | Project IDs must agree. The text explicitly requires reporting the deterministic lexical memory mode and excludes optional backend startup or certification. The unavailable branch specifies failed **memory** inspection alongside absent package or configuration, identity mismatch and rejected Memory evidence. Independent ontology results remain usable. Frozen packet errors still bar live fallback at R2 lines 16–17. |

## Static comparisons

The complementary R1-to-R2 byte-exact ranges are Task lines 1–22, 24–44 and
47–94 in both files, and Memory R1 lines 1–3, 9–11 and 16–43 paired with
R2 lines 1–3, 8–10 and 16–43. They retain the existing Task authority and
no-activation boundary, freeze inputs and limits, native rebind order,
fixture/native evidence distinction, advanced packet and retrieval rules,
historical eligibility, derived build, stale sidecar treatment and separate
publication scopes.

All three headings and all 25 Task and 16 Memory code spans match the
originals in exact bytes and order. Links, frontmatter and fenced examples
remain absent from the two guides. The Memory query-expansion and
`link-memory` paragraphs match the original bytes. The query wording leaves
open whether the original counts toward the stated eight-query total.
The R2 sizes are 5,921 bytes for Task and 2,611 bytes for Memory.

All 13 registered sources and the manifest were displayed using the
release reader and project interpreter with `-B`. Source and delivered
stream digests match the read trace. This is a documentary fidelity result.
Owning-loader behavior, actual packet bytes, native delivery and
matched-reader benefit remain unverified.
