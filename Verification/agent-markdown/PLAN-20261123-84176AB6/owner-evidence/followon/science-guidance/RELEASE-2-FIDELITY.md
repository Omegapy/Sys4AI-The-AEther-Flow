# Independent Release 2 science guidance fidelity verdict

All four exact candidates pass the static preservation review for Release 2.
The manifest SHA-256 is
`c9d5bd037a6f5d6a1a9a100fa3ac4c2823a25b211136b40b8d05ac59f9c84348`.
The frozen obligation map SHA-256 is
`a3be9e1c2e935df7cf2fcdff6ecfe1345a51598ce58c2fa6037d639d40238771`.
The prior verdict SHA-256 is
`e8e841e6cf4db70d67e8f33cc52677dd89284a9889f9f4a19d30ecac9a7ba0dd`.
[Release 2 manifest](../science-guidance/release-2/manifest.json) · [Frozen obligations](BASELINE-OBLIGATIONS.md) · [Release 1 verdict](RELEASE-1-FIDELITY.md)

| Candidate | Release 2 SHA-256 | Verdict |
| --- | --- | --- |
| Lean/Typst publication adapter | `dc09793361d7dc7787eeb019718beabe3796bda513a35cd29530abb8b5aabc8d` | Pass. Byte-identical to reviewed Release 1. |
| Physics builds and recovery | `0292553ff23fb4ecf39599310795e0359bc69d29801a3d6abf01a53437a00e51` | Pass. B1–B3 resolved. |
| Physics research records | `92f968a0b033b1dc807c54a7f2d6f3617f51b95c5c2d28fb76d491cfd7b7e9b8` | Pass. R1–R3 resolved. |
| Physics publication policy | `c00502e3d030900acf6f1a238f646537ad39c3ec903c7eaee6bf18617e78311c` | Pass. P1 resolved. |

| Finding | Replaced Release 1 lines | Release 2 lines | Preserved obligation |
| --- | ---: | ---: | --- |
| B1 | 10–11 | 10–12 | Status and receipts describe observed capability. Tool, package, proof and PDF acceptance require the actual owner gates. |
| B2 | 40–41 | 41–43 | Record the evidence class for each boundary property. The hold conditions for failed boundary or recovery cases still apply. |
| B3 | 201 | 203–204 | Require observed interrupted multi-document recovery for the recovery claim. Record fixture eligibility separately. |
| R1 | 6–7 | 6–7 | Adapters read the installed Task gates and create no Task, lease, knowledge publication or physics certification. |
| R2 | 120–121 | 120–121 | Run the specified semantic checks in addition to shape validation. Shape alone cannot establish a source label, proof, result or current owner. |
| R3 | 141–142 | 141–143 | Use `span.source` as the sole Typst source field and require the referenced source to belong to the named composition. Unique label and compiled/query checks still apply. |
| P1 | 155–156 | 155–156 | A readable PDF cannot repair an incomplete scientific argument. The handoff still records remaining limits. |

The four copied originals matched their exact manifest preimages and the
independently frozen originals byte for byte. The seven listed ranges are
the entire Release 1 to Release 2 diff. Ordered headings, fenced blocks,
link destinations, baseline inline code literals and embedded SHA-256
literals retain their verified coverage. The previously reviewed source
routes therefore carry forward at their corresponding Release 2 lines.
[Release 1 route evidence](RELEASE-1-FIDELITY.md#verified-reading-routes)

The staged texts total 72,785 UTF-8 bytes and 8,877 whitespace-delimited
words, down from 75,614 and 9,291 across the four originals. This verdict
covers text fidelity. Live adoption, owner acceptance, complete-route
correctness, model usage and decision time require their own evidence.
