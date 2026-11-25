# R4 BUILD inventory recheck

**The remaining material wording hold is resolved.** R4 adds `$schema/project-app-v1.json` to the literal list under **Exact build identity**. The byte comparison confirms this is the sole edit, with the other text, headings and command block identical to R3. [Prior review](previous-review.md), [R4 exact build identity](candidate/.agents/skills/ontology/explorer/BUILD.md#exact-build-identity)

The publisher selects `explorer-v1.json`, reads the sibling `project-app-v1.json` from that same directory and records the sibling path, length and SHA-256 under `$schema/`. The R4 receipt contains that logical path with 10,343 bytes and SHA-256 `830474e8afea9aff66c89c0684f77f849cfc472d46f8bc1b3be640eb2f240c9d`. The separate Home content schema stays under `$project-app/assets/project-app.schema.json`. The revised list matches that distinction. [Publisher source excerpt](schema-selection-source.txt), [R4 build receipt](build-inputs.json)

| Edition | BUILD.md SHA-256 | Recorded build ID |
| --- | --- | --- |
| R3 | `72d612b4d29fa80bbd911962474fda3188be6d0b9130cb723252116f12449679` | `75c245432a98d5317d643ca6aaf45b0c5be2905b9eddcb315e8b8b69bbf8012e` |
| R4 | `de96b608b955a9874a97bd71ef70c697a0651e4e1acd4eaba42cf71d2fa0cd7e` | `14ce6eb64a01d92faac62b5dbbafa1acce266dff5f1d8cd94007679b55129de4` |

The R4 receipt lists 47 source inputs and binds the exact 5,719-byte BUILD guide. Canonical recomputation matched source digest `f00b3c25f7c258574a5e9edb928e19bd8de964a7cd43af3eb7c32ed2ff596e5a` and the R4 build ID. The receipt SHA-256 `560cc6bb8116702b4ba2180cc763f18156059ba5ad6a4d4d289afa3bc8f38b03` and publisher's reported manifest SHA-256 `afac67088b731263bccdb63304bc91ef96fffd40617a7cda495f095f0765fcb5` match the R4 identity summary. Both edition summaries compare against the same baseline build ID and list BUILD.md as the changed source input. [R3 identity summary](r3-exact-build-identity.json), [R4 identity summary](r4-exact-build-identity.json), [Publisher log](r4-package.txt)

The isolated logs report `tsc --noEmit`, a Vite 8.3.0 production build with 25 transformed modules, and a runtime publisher result for the same five asset paths listed in the receipt. Those records cover the staged build and package operation. Live browser loading, CSP behavior and installed adoption need separate evidence. [Build log](r4-build.txt), [Publisher log](r4-package.txt), [R4 build receipt](build-inputs.json)

The frozen manifest and all 14 named source digests matched. This completes the affected-clause review. [Release manifest](release.json)
