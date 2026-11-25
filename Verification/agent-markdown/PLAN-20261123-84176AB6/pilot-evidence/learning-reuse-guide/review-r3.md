# Exact R3 learning guide recheck

**R3 passes the scoped fidelity recheck.** Line 20 now states “Managed Tasks
and TRDs retain their own explicit activation contracts.” This matches the
exact correction in the R2 review, closes its remaining hold, and preserves
the adjacent restriction against implementation scope from a review or
published lesson. [R2 review](previous-review.md#reciprocal-recheck)

| Frozen evidence | SHA-256 |
| --- | --- |
| [R3 release](release.json) | `a8b827ce40fd8e98d06f84df45231b66a256b736125486bca379c431f64163f0` |
| [R2 review](previous-review.md) | `96117dd89ec20872e9ba1034788dc330c195e357ca20a034557b04da6bb3e7af` |
| [Exact R2 guide](previous/.agents/skills/what-did-you-learn/references/improvement-and-reuse.md) | `9098fc7c4e89aae9492b8c31d22d21de36cadee7541b7b299dfa2165bca8d92e` |
| [Exact R3 guide](candidate/.agents/skills/what-did-you-learn/references/improvement-and-reuse.md) | `845c22231340eec9d0296952267d4c1ed0f2cda8b2ca83cccd88502a35e5664d` |

All seven registered sources were displayed through the release helper with
the selected project interpreter and `-B`. Replacing the one occurrence of
“Task and TRD activation remain separate.” in verified R2 bytes with the
required sentence reproduces every R3 byte. Line 20 is the sole changed line.
All 78 other lines and the rest of line 20 are exact, including line endings.
The two files have 79 lines each. The six headings, both relative links and
their labels, and all four inline code literals match exactly.

The prior reciprocal map carries forward with the line-20 hold closed.
This is a source fidelity finding for the exact R3 digest. Live owner,
runtime and adoption evidence remain separate.
