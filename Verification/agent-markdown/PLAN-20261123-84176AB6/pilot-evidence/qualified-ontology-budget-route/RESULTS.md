# Local Ontology budget and publication guide

The installed command guide distinguishes the shared release budgets from the
effective Æther-Flow budgets. With an empty companion limits map, query,
reasoning and guard each default to 60 seconds. The installed guard ceiling is
60 seconds. The shared guide describes its own 10-, 30- and 5-second defaults
and 5-second guard ceiling. The local publication entry now states that its owner
rechecks the reviewed preview, authority and required guard context under the
publication lock.
[Live guide](../../../../../.agents/skills/ontology/references/commands.md) · [Independent review](final/REVIEW.md) · [Exact adoption](../../adoption-ontology-budget-route-receipt.json)

The first draft added two required reads within the advanced budget route.
Independent review held it. The second restored the original read scope. Both
readers made three correct decisions, and each missed the lock-time recheck.
That revision used less delivered source text while increasing cumulative model
input and elapsed time. The final draft stated the existing lock-time check at
the publication command.
[First scope finding](first/READ-SCOPE-RECHECK.md) · [First comparison](first/route-measurement.json) · [Second comparison](second/route-measurement.json)

| Final comparison | Original | Adopted |
| --- | ---: | ---: |
| Correct first decisions | 3 of 4 | 4 of 4 |
| Guide text tokens | 4,307 | 4,401 |
| Unique delivered source-frame tokens | 41,353 | 38,402 |
| Submitted source-frame tokens | 41,353 | 50,296 |
| Native tool response text tokens | 43,897 | 48,128 |
| Cumulative native model input tokens | 2,877,011 | 1,990,242 |
| Native requests | 48 | 30 |
| Full handoff time | 264.744 s | 230.721 s |

Both final readers received each mandatory source in full before the first
decision. The adopted arm recorded the correct publication decision after
188.166 seconds. Its cumulative input fell 30.8% and its handoff took 34.023
fewer seconds. The record retains the extra submitted text, recovery and failed
reads. Source text uses the `o200k_base` encoding, while cumulative usage comes
from the observed native counters. Each arm is one fresh reader. Across all
three pairs, 19 of 24 decisions have a checksum-verified first correct clock.
[Final comparison](final/route-measurement.json) · [Frozen scoring key](answer-key.md)

Two live ASK queries completed with 8- and 11-second budgets. The Boolean
budget was rejected before a worker result. The installed resolver also
rejected an unknown key and an 11-second request under a hypothetical
10-second selection. Deadline termination remains unobserved. Selected live
health ran the guard validator in read-only mode. The separate disposable
publication check reached the installed guard owner. The valid request passed,
and the owner rejected a stale authority input under lock and preserved the exact
target bytes.
Three focused guard profile tests passed. A separate Curator integration test
stopped during fixture setup at its expected Template path.
[Live owner readback](../../owner-evidence/current-ontology-budget-route-live-readback.json) · [Resolver cases](limit-resolver-exact-cases.json) · [Publication lock check](guard-publication-lock.json) · [Guard profile tests](installed-guard-profile-tests.txt)

The shared budget reference retains its exact released bytes and host safeguards.
The local command guide was the sole operational incoming guide found in the
bounded reference scan. The release asset and historic installation inputs
retain their original provenance. The portable shared-guide successor remains
staged for its release owner.
[Local and shared provenance](review-scope-before.json) · [Shared candidates](../../owner-evidence/shared-guide-successors/RESULTS.md)
