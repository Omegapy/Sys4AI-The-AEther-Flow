# Runtime guide R2 recheck

**Pass.** R2 resolves all three findings from the exact R1 review.

| Input | SHA-256 |
| --- | --- |
| R2 review release | `228b058b35aa10b231d75fe26ae25c339a4c9003c4bcd2ea37b0c1af96e8c347` |
| Baseline `docs/sys4ai-runtime.md` | `42870fd14680c7e73b264d0fd58879ab4ea8ddce92cab6dcd395c418662ed2c7` |
| R1 candidate | `0c117507b8c294cd221e1d59827f2fa193a5fdf936e5f649ad2e76d88bde6b84` |
| R1 `REVIEW.md` | `accdb02628fbbc5ec59128731c6980608140b3545129e5aac6cd734e144c6312` |
| R2 candidate | `710a3545d08994ae3aafe7f03c31a094c199a07bf010414e8b46336b8e250d35` |

| Baseline → R2 | Result |
| --- | --- |
| 77–80 → 77–80 | The launcher requires Python 3.12 and chooses the eligible child `.venv/bin/python` before host fallbacks. That restores the selection rule when both are available. The read-only launch effects and stop route are preserved. |
| 167–173 → 169–176 | `link-memory --record MEMORY/SELECTED.md --concept EXACT_ID` requires a reviewed record/concept selection on first use and retains it on refresh. The owner write, reader boundary and post-edit health check remain explicit. |
| 210–218 → 213–221 | Lookup requires current project, source, producer and extractor pins and the exact product hash in a completed current-configuration reindex receipt. An existing product without qualifying evidence cannot satisfy this gate. The limits of 200 receipts and 2 MB each and the authorized rebuild condition are preserved. |

R2 lines 137–154 match R1 byte for byte. They preserve the obligation to explicitly require each selected product or profile, identify the original Memory example as inspecting the default selected components, and document the existing repeatable selector. The frozen Memory contract gives the exact supported names. The frozen owner brief records acceptance of three repeat flags on one selected/static call whose aggregate was `degraded` with `ready: false`. The example still invokes selected/operational health. The clarification applies to read-only assessment scope and leaves provisioning and owner write authority with their existing routes.

Read receipts matched all 20 inputs in the frozen release. Static comparison found exactly three R1-to-R2 edits, on lines 77–78, 170–171 and 217. All nine headings, 29 links and 19 shell example lines in seven blocks matched the baseline and R1 byte for byte. Every baseline inline code span is present. The selector is the sole added inline span relative to baseline. R2 measures 17,619 bytes against 17,609 bytes for the baseline. This check establishes frozen-text fidelity and interface preservation. Live behavior, adoption and complete-route reading cost have separate evidence requirements.
