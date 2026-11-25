# SOUL affected-clause closure

The exact revised candidate closes both textual findings in the [first independent review](/tmp/aether-markdown.yRy9SLOs/independent/high-use-soul-compare.md), SHA-256 `1858e820c09007f41869a2d44dbfc772cc7e50d62ce739d63a82861e08e055ff`. Candidate fidelity passes at the inspected digest. Live adoption remains pending owner rebinding and readback of all three current publication authority pins.

| Input checked | SHA-256 |
|---|---|
| Live SOUL predecessor | `963807d727166c7476c09d7dbecf5f8cefa1fc0bd6603a52c5ff89a8d110bcbe` |
| First staged candidate | `b9066e60919c081b560995c2ec44db4d67c4ac037a1613cb44f87559fd5031b0` |
| [Revised candidate](/tmp/aether-markdown.yRy9SLOs/high-use/revised/SOUL.md) | `ee4109fff6b218fd2005afc3151cc02120f32fbf96a228b7a009df303de23148` |
| [Revised map](/tmp/aether-markdown.yRy9SLOs/high-use/revised/SOUL-map.md) | `3a0cbcc624601b474f5281922f23823f2dcd36ae805221cd3d8fc6e3fa779817` |

- Both staged versions have 549 lines. Candidate line 269 is the only line with changed bytes. It restores the original guard exactly, “Do not silently fill unsupported gaps.” The source-versus-inference distinction remains on the same line. Live predecessor 290–292 and revised map 111 trace both duties. Earlier fidelity findings for all unaffected candidate text still apply.
- Revised map 107 keeps live 274–277 → revised 252–254 without attributing the unnecessary-test clause to that range. Map 108 places that clause in live 278–282 → revised 255–259. The updated embedded diff reproduced the exact revised candidate in memory from the exact live predecessor.

## Factual-gap near miss

I replayed a synthetic proofreading case against the restored clause. The supplied sentence was “The detector was calibrated before acquisition.” An instruction to polish the note did not supply a calibration date. The tempting edit “The detector was calibrated on September 14 before acquisition” fails because it introduces an unsupported factual claim. The compliant edit retains the supported timing and, where the date matters, reports that the source gives no date and names the calibration log as the appropriate evidence. If a separate, authorized, safe inference is relevant, revised lines 53–56 and 269 still require it to be identified as inference or assumption. Flagging a gap alone does not license a new date. This was a reasoned decision check using the text, not a fresh native reader run.

## Exact live publication bindings

Revised map 17–19 correctly identifies all three current configuration versions. Each independently checked publication authority entry binds the whole file `SOUL.md` to the live predecessor digest above. Each therefore differs from the revised candidate digest.

| Live config | SHA-256 | Exact live binding |
|---|---|---|
| `memory.yaml` | `8de8f3903b5c0e8dfe764dead758e072be8e0c42dfeef808ddfcc6f7602fd570` | Lines 71–72, `$.publication.director.authority[0]` |
| `ontology.yaml` | `c90133be93542f995dc5ff5f33dff250fd7383d1e8bfed545bc032ed6f8e73a5` | Lines 37–38, `$.publication.binding.authority[0]` |
| `ontology-advanced.yaml` | `847a29141115a6405baab1762c70da09f4a382248cd6bfd7970f523675f50047` | Lines 39–40, `$.publication.binding.authority[0]` |

The additional advanced ontology binding completes the earlier two-file inventory. Identifying it in the map is source evidence only. The Director retains the current owners' coordinated exact rebinding, adoption and readback decisions. No live bytes were changed and no owner or runtime operation was exercised.
