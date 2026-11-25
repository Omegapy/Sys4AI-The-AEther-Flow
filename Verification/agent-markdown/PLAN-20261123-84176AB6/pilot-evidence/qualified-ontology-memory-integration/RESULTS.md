# Ontology and Memory integration guide

Two independent native readers used the same 17 inputs apart from the one
guide. Each got all six decisions right. The cases covered lexical retrieval,
soft unavailability, propagated errors, frozen packet rejection, historical
qualification and explicit stale-link recovery. The review mapped the original
12 obligation groups and cleared six wording findings on the exact R6 bytes.
[Independent baseline](INDEPENDENT-BASELINE.md) · [R4 review](REVIEW-R4.md) · [R6 recheck](RECHECK-R6.md)

| Measure | Original | R6 |
| --- | ---: | ---: |
| Correct decisions | 6 of 6 | 6 of 6 |
| Guide text tokens | 502 | 587 |
| Cumulative native input tokens | 1,608,864 | 1,599,765 |
| Time to complete handoff | 201.334 s | 198.944 s |
| Native tool calls | 26 | 26 |
| Compactions | 0 | 0 |

The explicit adapter distinctions add 85 guide tokens. Complete unique
source frames rose by 84 tokens in `o200k_base`. The observed R6 reader used
0.57% less cumulative model input and finished 2.39 seconds earlier. Its first
correct recorded decisions came 3.95–9.47 seconds sooner across the six cases.
These are one cold observation per version. The case clocks measure a
recorded decision from turn start. They describe a modeled operation.
[Measured route costs and first decisions](qualified-reading-costs.json) · [Decision criteria](score-key.md)

All 15 installed Memory integration, packet and mixed-query tests passed.
The installed adapter confirmed absent and rejected frozen packet outcomes in
a disposable project. Fixture subprocess responses separately exercised
unavailability, propagated errors and structured result validation.
[Installed tests](installed-memory-tests.txt) · [Error behavior](adapter-failures.json) · [Candidate interfaces](staged-guide-interfaces.json)

The scoped owner installed the exact R6 file. The live interface check reopened
its literals without findings. The installed setup reader preserved the original
starter receipt and accepted the local source successor. Actual lexical history
returned eligible results. Installed Ontology compile, wiki and Memory links
are current.
[Owner adoption](../../adoption-ontology-memory-guide-receipt.json) · [Live readback](../../owner-evidence/ontology-memory-guide-live-readback.json)
