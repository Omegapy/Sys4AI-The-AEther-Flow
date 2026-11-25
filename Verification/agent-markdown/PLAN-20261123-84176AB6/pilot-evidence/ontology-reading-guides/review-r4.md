# Fidelity recheck of the three R4 Ontology guides

**The exact R4 candidates pass the bounded editorial recheck.** The 15 material
findings in the R2 review are resolved. The verification guide now records the
workbench fixture's setup failure and separately requires actual browser and
native-generation observations. The supplied run records setup errors in all
ten fixture cases. Advanced acceptance remains unestablished.

The 18 registered inputs in [this release](release.json) were displayed with
the selected project interpreter, `-B` and `read-input.py`. Release SHA-256 is
`4853c3372fd92ed8469d3a2ab481294ed194ba14d5ebb379018e7c6745a91dfa`.
The [independent R2 review](previous-review.md) has SHA-256
`bfb43bc2036600e7e6d44d50c90df2ff8c8eae29e8c535db41452ca9fedaa56f`.
The tables below carry the original maps forward to R4. The R2 bytes are under
`previous/` and the recheck targets are under `candidate/` in this release.
All line numbers below are one-based.

| Canonical file under `.agents/skills/ontology/references/` | Baseline SHA-256 | R2 SHA-256 | R4 SHA-256 |
| --- | --- | --- | --- |
| `knowledge-routing.md` | `f2a8e8821f305d97eef2eff9be33fb898701dde6e1f882e402958bb85ad0f567` | `b9b9b5c4ae3163b82307f1c35f900dc7af6cdd05163acd98debcb236c0b557be` | `cac1d8c04aa1c43e2b40f6001816b88acf2fdfcc743fae5d9cae8b0bfaaa2fb7` |
| `verification.md` | `c6f16adcb7fe56eb488bfb6ce22906cfc5754b680ad05faa28a575464a28f783` | `c2db8f8d48356cdc44a5e66f2c09c63d5fa876886ddbe28f5b37bf930248bde1` | `75dbe03b351f3e00927972d9ee825801831e0646272d27d645ffaab87470d762` |
| `proposal-generation.md` | `ee926362491ce86fa6210a86cf38fc0393d6882b55368a4f46a8f6882db5fa6b` | `76b6778432b065245c95f9d059d4a7ebea06b93b162e50d868903cc64a497038` | `c325c52f15e33a14ca4bbc466d51aba4ec9fcbd7e15a3adcb95877980910637e` |

## Knowledge routing

[Baseline](baseline/.agents/skills/ontology/references/knowledge-routing.md) · [R2](previous/.agents/skills/ontology/references/knowledge-routing.md) · [R4](candidate/.agents/skills/ontology/references/knowledge-routing.md)

| Baseline lines | R2 lines | R4 lines | Affected recheck |
| --- | --- | --- | --- |
| 1, 46 | 1, 45 | 1, 45 | Both heading texts, levels and order match. |
| 3–13 | 3–14 | 3–14 | Explicit intent, six ordinary modes, table headings and evidence/result meanings remain. New read-only sentence at line 3 follows commands lines 3–7 and 81–88. The advanced pointer still leads to the authorized query documentation. |
| 15–18 | 16–19 | 16–19 | Both exact examples and their fence match. |
| 20–26 | 21–25 | 21–25 | The same explicit bindings, permitted current excerpts first, changed-version literal, current operational precedence, direct conflict inspection and hash limit remain. |
| 28–34 | 27–32 | 27–32 | **Resolved.** Missing history, stale evidence or unavailable memory triggers reporting without inventing results or provisioning a backend. Ontology remains usable. The four exact evidence types, identity/digest evidence and evidentiary limits remain. |
| 35–38 | 34–38 | 34–38 | **Resolved.** Discovery expressly performs none of the named effects, including skill invocation, role assignment, Task creation, approval, gate installation and publication. Installed source/freshness and actual role pair remain. |
| 40–44 | 40–43 | 40–43 | Both global ontology packet flags and both frozen memory flags remain required, with live fallback excluded by frozen-only memory and current excerpts confined to the exact packet documents. |
| 48–51 | 47–50 | 47–50 | **Resolved.** Stale derived work with no new knowledge goes only to compile/wiki or its selected existing product owner. This restores the canonical-publication exclusion. All four proposal outcomes and retention of identity, lifecycle/replacement and authored/inferred provenance remain. |
| 52–54 | 50–53 | 50–53 | Canonical/history changes still precede recertification and derived maintenance. Required failure stays pending, optional disabled state stays disabled, and final source/product-input digests are rechecked after the stated changes. |

The only added target link remains `commands.md#trusted-proposal-commands`.
The unchanged sibling source, SHA-256
`6c839b30e2e23b51d9d12b3dcf3a30e44e9ce1d3325959f4944c760ca37f133e`,
has the exact heading at line 194 and documents advanced inference, unpublished
proposals, advanced mixed and frozen proposal exclusion at lines 225–231.
The exact owner dispatch cited in the R2 review established those branches.
The general read-only rule is supported in the recheck packet by commands
lines 3–7 and 81–88. [Commands reference](.agents/skills/ontology/references/commands.md) · [R2 intent reconciliation](previous-review.md#intent-scope-reconciliation)

## Verification and competency checks

[Baseline](baseline/.agents/skills/ontology/references/verification.md) · [R2](previous/.agents/skills/ontology/references/verification.md) · [R4](candidate/.agents/skills/ontology/references/verification.md)

| Baseline lines | R2 lines | R4 lines | Affected recheck |
| --- | --- | --- | --- |
| 1, 37 | 1, 32 | 1, 34 | Both heading texts, levels and order match. |
| 3–11, 14–15 | 3–11, 12–13 | 3–11, 13–14 | Exact root command, environment setting, two depot paths, exit and version rules, and scope regarding external dependencies remain. |
| 12–14 | 12 | 12–13 | **Resolved.** Unsafe or unparseable inputs must prevent graph loading to trigger explicit competency unavailability, and unavailability cannot count as an empty pass. |
| 17–25 | 15–21 | 16–23 | **Resolved.** A selected module owns its manifest-declared suite. Extensions may add exact local files via the `ontology.yaml` `competency_files` array while preserving the core. Exact schema, question and expectation fields, observable results, truncation failure and the LLM boundary remain. |
| 27–35 | 23–30 | 25–32 | Structural and query checks, actual installed bindings and separate observed native dispatch are retained as in R2. The R2 wording choices about freshness and generated links introduce no additional revision. |
| 39–45 | 34–40 | 36–42 | **Resolved.** Explicit preparation and certification precede running the complete suite, which includes actual standards workers. The two exact commands and their order remain. |
| 47–50, 63–66 | 42–46, 53 | 44–48, 55 | **Resolved with owner evidence.** Pinned setup, optional separate selections, core independence and missing backend limit remain. R4 reports retired CLI and a setup stop at `workbench_retired`. HTTP assertions are retained source, and the guide requires separate observed browser operation and native generation for acceptance. See the fixture result below. |
| 52–58 | 48–51 | 50–53 | **Resolved.** All declared owning-helper boundaries, eight action families and existing lock changes are named. Synthetic fixtures remain distinct from required exact installed adapter evidence and a separate current real native authorizer. The standards tests keep their original coverage. |
| 60–62 | 52 | 54 | The original three proposal test names and their grouped coverage remain, including exact approval, rejection and partial recovery. |
| 68–76 | 55–63 | 57–65 | The exact opt-in command and fence remain. It copies a prepared local model runtime to a disposable project without download or enablement, registers identical captured vectors through the existing Task interface, and checks that frozen queries use no live model. |
| 77–80 | 64–67 | 66–69 | Actual inference, memory v1, advanced mixed query, four separately evidenced types and process module identity preservation remain. |
| 82–86 | 69–73 | 71–75 | **Resolved.** Release evidence now explicitly binds current exact source/root/Template versions, actual backend and native/browser observations, exact adoption/publication receipts and protected before/after state. The host and cooperative dispatch limits and distinct evidence classes remain. |

### Retired workbench boundary

The constructor excerpt at lines 8–12 shows the retained `Workbench` name and
its unconditional `require(False, "workbench_retired", …)` in `__init__`.
The excerpt SHA-256 is
`731c4e4fff8c7e280c96aad1e6f940154abf457aa3a57bc56aa86a7831dca4a4`.
It identifies the owning `ontology_workbench.py` SHA-256 as
`012dfc24c134963bcb72018695a7043b0178ef997c88e83d40a63d46d4fb159e`.
Commands lines 34–37 and 213–216 independently document the retired CLI and
the separate supported read and authoring routes.
[Constructor excerpt](workbench-owner-excerpt.txt) · [Commands reference](.agents/skills/ontology/references/commands.md)

The raw fixture result SHA-256 is
`1c59c291e256fd890abae6a1f8ad9f1ea5c0a6a9766bf3d221572c20dfb4eb5c`.
All ten error stacks show `test_workbench_security.py` line 49 in `setUp`
calling the constructor, then `ontology_workbench.py` line 189 requiring
`workbench_retired` and raising. The output ends with ten tests in 0.247 s and
`FAILED (errors=10)` on lines 132–135. The setup call never gets to `.start()`
or reaches the assertions. R4 lines 47–48 and 55 state the observed boundary
and preserve the retained assertion categories. The status came from the
supplied prior run. [Raw fixture result](workbench-fixtures.txt)

## Native ontology proposal generation

[Baseline](baseline/.agents/skills/ontology/references/proposal-generation.md) · [R2](previous/.agents/skills/ontology/references/proposal-generation.md) · [R4](candidate/.agents/skills/ontology/references/proposal-generation.md)

| Baseline lines | R2 lines | R4 lines | Affected recheck |
| --- | --- | --- | --- |
| 1 | 1 | 1 | Heading matches and the ordered generation sequence remains exactly 1–5. |
| 3–10 | 3–9 | 3–9 | **Resolved.** The selected project's currently permitted native agent, current owner and ontology source allowlist are explicit. No provisioning, separate immutable preparation and capture, selected module evidence, exact reference fields and the 100-context bound remain. |
| 11–16 | 10–15 | 10–15 | Prepare API and command, full runtime descriptor, all three tool literals, exact settings and the unknown/null observation fallback remain. |
| 17–20 | 16–19 | 16–19 | Immutable request digest check precedes delivery of only that selected packet. Source text remains data and the actual native result and identity are retained. |
| 21–25 | 20–23 | 20–23 | All exact response fields, canonical candidate, packet-bound source hashes and locators, and actual semantic-diff affected IDs remain. |
| 26–32, 38–39 | 24–31, 36–37 | 24–31, 36–37 | The API and CLI capture signatures, actual/optional evidence fields, settings agreement, canonical UTF-8 hash with newline, observed output comparison, fixture exclusion and receipt-authentication limit remain. |
| 34–37 | 33–37 | 33–37 | **Resolved.** Each request permits one immutable capture in `result.json`. Only the captured candidate becomes the numbered `ONTPROP` revision. Fixture-only testing and `actual_native_evidence: false` remain explicit. |
| 41–46 | 39–44 | 39–44 | **Resolved.** An eligible report must pass the core, current source/lifecycle, competency and each applicable configured real backend check. Evidence, diff, wiki/query impact, conflicts and regressions stay in inspection scope. Acceptance still needs the exact displayed validation digest; publication retains its current ontology grant, actual receipt and reopened targets. |
| 48–54 | 46–50 | 46–51 | **Resolved.** Exact proof/conflict counts and digests are retained without proof arrays or full proof delivery. The separate `infer` keeps its full-output bound and `output_limit`. The complete selected closure, exact overrides, existing bounds, all three success literals and all five blocking diagnostic states stay explicit. |
| 56–64 | 52–58 | 53–60 | **Resolved.** The response explicitly addresses every supplied finding ID. The 1–100 observed finding constraint, exact fields, original source/version scope, prior candidate, earlier revisions, two-revision limit, identical-fingerprint and exhaustion stops, and validation/review provenance for new findings remain. |
| 66–69 | 60–62 | 62–65 | **Resolved.** Comparison reports the same supported outcomes and explicitly excludes a percentage promise, canonical rewrite, training and runtime modification. |

The unchanged owning commands bind the exact proposal/revision and validation
digest for review and the separate exact v2 grant and review digest for
publication with readback. The R4 text retains that authority chain.
[Commands, lines 122–130 and 194–211](.agents/skills/ontology/references/commands.md)

## Checks and remaining observations

Static comparison confirmed five exact headings in order, four exact fenced
blocks with six shell examples, all baseline inline-code literals, six
ordinary modes in order, five ordered proposal steps, and the unchanged
canonical proposal link. The only added code literal relative to baseline is the
evidenced `workbench_retired` in verification. The only added outbound target
is the resolved advanced query section link. These exact R4 copies total
12,267 bytes against 13,045 baseline bytes. That comparison measures file
size alone.

The retired fixture report supplies a recorded setup failure. A passing
advanced suite, actual browser operation and actual native generation remain
unestablished by this evidence. Matched-reader benefit, owning-loader checks
and live adoption remain outside the assigned editorial recheck. This pass
supplies source fidelity for the three exact candidate digests and closes the
requested recheck.
