# Corrected Explorer contract fidelity review

**Passed editorial fidelity.** The corrected candidate closes the prior findings. All 13 protected sections match byte for byte. The exact ownership and registry integrity tables and the scoped literals also match.

| Input | SHA-256 |
| --- | --- |
| Current `release.json` | `0ab4b9e91973ea53c567646730c0a6a30472564a252f5370cd72047dea004c6f` |
| Original guide | `052101262ca6e070326137009287b227b88ca1ccd81778c809dc7dfd58cff4b9` |
| Corrected candidate guide | `13b15ac0e0a43a6246e73ace437abcfb92934baed82f701438de7fafcac763ad` |
| `scope.json` | `d33fadf93f71288ebb8901db247b6bd1996a48231017a893a9e0cc02eab3d9bd` |
| `independent-baseline.md` | `8a269e6bd3d0350f61133c537b18ca7aa4687417b933a4625dc579a1aac26cec` |
| Prior independent `CHECK.md` | `f7e95d8abfebc97c42b147c4f70059b648e4248605f97e273496f7791347036a` |

## Introductory and architecture findings

Line numbers identify the two frozen copies of `.agents/skills/ontology/references/explorer-contract.md`.

| Original | Corrected | Finding disposition |
| --- | --- | --- |
| 1–3 | 1–3 | Closed. Presentation configuration is the top-level schema subject. Named `$defs` are selected explicitly for wire and package data. Semantic checks remain required, and each of the five named qualities requires evidence beyond schema validation. The title, v1 and normative scope remain exact in substance. |
| 5 | 5 | Prior pass confirmed. Runtime activation, publication, canonical mutation and adoption remain outside the guide's authority. Readiness still depends on the installed notices and selected release's actual artifact, license, compiler, build and runtime evidence. |
| 9 | 9 | Prior pass confirmed for Python 3.12, the static frontend stack, Cytoscape rendering only and every exclusion. |
| 11 | 11–16 | Closed. Explorer's request-path prohibition explicitly governs imports and retains every excluded capability. Both dependency directions, the List and renderer HTTP restriction, and the narrow pure journal observer and publishing denials remain. |
| 13–29 | 18–34 | Prior pass confirmed byte for byte. Owners, grouped fetch ownership, reader command names and restrictions, trusted interface retention and the canonical record schema boundary all match. |
| 31, rationale and worker | 36–38 | Closed. Existing parsing, validation and file enumeration have non-cancellable portions. A post-`load_project` deadline check is insufficient. Exactly one trusted local Python worker starts at explicit service startup. That worker retains the bounded immutable view and accepts bounded JSON through private pipes. The browser operation and arbitrary selector exclusions remain. |
| 31, supervisor and standards worker | 39–40 | Prior pass confirmed. Fixed installed paths, sanitized environment, `PYTHONDONTWRITEBYTECODE=1`, exclusions, and kill-and-reap on deadline or observed memory exhaustion remain. `run_worker` stays excluded and supervised pipe pattern reuse still requires isolation. |
| 31, restart and replacement | 41 | Closed. One is an upper bound, triggered by a later explicit read/reconnect after error. Replacement independently requires an explicit later request/reconnect, at most one per 30 seconds, reaping first and re-verifying the same epoch. Those constraints rule out background retries and leave the original lifetime ambiguity intact. The protected recovery rule at corrected 143 remains consistent. |
| 31, platform reporting and RSS | 42 | Closed. Unsupported resource enforcement requires reporting the limitation and withholding a gate pass. The 50-ms observation remains a detection bound, with transient overshoot possible and actual peak, overshoot and verified controls reported. |

## Build and dependency findings

| Original | Corrected | Finding disposition |
| --- | --- | --- |
| 387 | 398 | Closed. The exact Node pin is the locally observed build executable. Its availability makes installation or replacement unnecessary. The declaration, license and engine literals remain exact. Metadata compatibility and actual build verification remain distinct. Production serving uses no Node process. |
| 389, declaration and type fallback | 400 | Closed. The fallback condition applies to the installed Cytoscape package. The rule bars silent additions of unreviewed `@types` packages, preserving the original qualifier. Private ESM, package version, dependency roles and exact version strings match. |
| 389, scripts and acceptance | 402–406 | Closed. All three literal scripts match. At lock/install inspection, verify the exact TypeScript package executable before accepting declarations. Keep the global npx fallback prohibited and record observed npm before contract-package acceptance. The plain-JS publisher source and production bundle generation belong to the later packaging task outside the contract-only package. |
| 391 | 408 | Closed. The approved package manager and dedicated implementer, lockfile v3, exact tarballs/integrities, complete optional/platform closure and optional lock-only command remain. After inspection of every resolved license, source and hook, run the exact `npm ci` command in the build workspace under existing scoped authorization. Inspect and document each necessary native postinstall before execution. Actual npm recording and explicit lock maintenance remain. |
| 393–397 | 410–414 | Prior pass confirmed byte for byte for names, versions, official registry URLs and supplied integrities. |
| 399 | 416 | Closed. Actual artifacts support each corresponding acceptance claim under current scoped authority. Report concrete incompatibilities and prohibit silent version changes. This resolves the prior candidate's added review condition. |
| 401, build | 418 | Closed. The actual Vite production build follows typecheck. The exact target/base literals, exclusions, private staging, HTML/import/CSP inspection, reviewed manifest publication, manifest-last order and lazy local renderer chunk remain. The remote polyfill service and automatic legacy-plugin addition prohibitions apply to the intended actions. Tested browser versions remain separate from configured targets. |
| 401, package drift | 418 | Closed. The descriptive closure is bound to the protected startup code-epoch rule. At corrected 139, that rule makes `package_changed` sticky, revokes sessions and cursors, cancels reads, terminates and reaps the owned worker, and stops knowledge/assets. The minimal health response remains possible. Service process exit remains unspecified. |
| 403, path and manifest | 420 | Closed. Asset paths again require safe nonempty segments in addition to their ASCII, relative, uniqueness, 240-byte and dot/parent constraints. The original `RelativePath` literal and the named `AssetPath` restrictions remain distinct. The exact non-HTTP manifest, observed npm semver, sole HTML entry, closed local imports, manifest exclusion and all pre-allocation ceilings remain. |
| 403, source record | 420 | Closed. BUILD/decisions still binds either source revision or exact dirty-source manifest. The restriction on recorded Git commits preserves factual provenance and leaves the dirty-source route available. |
| 405 | 422 | Closed. Both identifiers are injected into the frontend before building. The publisher validates all members' paths, bytes and MIME plus import closure before replacement. The `source_digest` inputs and exclusions, exact identity object, circularity break, startup code-epoch binding and constrained retirement of old hashed members remain. |
| 407 | 424 | Prior pass confirmed for actual license and copyright text, shipped Cytoscape versus build-only tools/transitives, exact repositories and tarballs, all applicable notices, the relabeling prohibition and the inspection gate before consumer work. Bundle generation belongs to the later build task. |

## Exact sections and retained evidence

The three edited sections span original 1–6, 7–32 and 385–408 and corrected 1–6, 7–43 and 396–425. The line comparison reproduced the 13 original lines listed in `scope.json`. All 16 headings and the original section digests match the baseline inventory. Across the edited sections, 70 distinct inline literals and all 72 of their occurrences match. Both scoped tables compare equal as raw bytes.

| Protected section | Original lines | Corrected lines |
| --- | --- | --- |
| Configuration contract | 33–67 | 44–78 |
| Numeric resource contract | 68–104 | 79–115 |
| Transaction coordination and immutable snapshots | 105–121 | 116–132 |
| Startup code epoch and drift | 122–133 | 133–144 |
| Closed wire and scalar definitions | 134–299 | 145–310 |
| Oversized-item progression | 300–313 | 311–324 |
| Pagination and source-reference identity | 314–334 | 325–345 |
| Process contract | 335–340 | 346–351 |
| Session, paths, assets and health | 341–358 | 352–369 |
| Reading semantics and truthful status | 359–366 | 370–377 |
| Shared frontend state and equivalent List | 367–384 | 378–395 |
| Distribution, adoption, compatibility and rollback | 409–420 | 426–437 |
| Verification requirements | 421–427 | 438–444 |

All 17 current release input hashes verified. The same reader retained the eleven previously displayed startup inputs and the inspected extent of the baseline, original guide, operations and BUILD. The prior check's exact bytes were verified. Only `scope.json` and the candidate guide changed between the two release manifests. This release's `reads.jsonl` records those two inputs. The complete affected sections were displayed from the hash-verified candidate in bounded output.

| Local receipt | Input | Framed SHA-256 |
| --- | --- | --- |
| 1 | Scope | `be8c35e8deb174e5cebbc3b14a3e9899fe415ba87e28e2092f7433a141afbf7f` |
| 2 | Corrected candidate guide | `aa91d9a00e794e0f3a0a4ae004c4bba5fd3938d22de95c4b2a57d3b2131a75d3` |

The pass covers the corrected bytes and their editorial fidelity. The guide's build, runtime and adoption gates retain their separate evidence requirements.
