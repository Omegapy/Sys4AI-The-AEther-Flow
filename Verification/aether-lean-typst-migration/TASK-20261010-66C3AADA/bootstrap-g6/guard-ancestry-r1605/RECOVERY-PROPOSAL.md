# Exact guard repair for the pending generation 6 launch

The approved r1603 recovery is installed. Generation 5 has been reconciled and
revoked. Generation 6 is reserved at Task revision 1605 with the Plan at
revision 478. The one native manager, `/root/migration_manager_g6`, has been
launched and directly verified as `gpt-6.1-sol` with `max` reasoning. The
manager has acknowledged both role files and is waiting in bootstrap.

The native receipt write hit the five-second guard before dispatch on two
attempts. The Task is still paused and reserved with the Director as writer.
The guard's four independent filesystem snapshots repeatedly checked artifact
ancestry. The candidate replaces repeated path ancestry scans with membership
in a set of checked path prefixes. The path, symlink, directory identity,
independent snapshot and resource checks remain in force.

The ordinary read-only repair preview passed. Its Director authorizer rejected
the installation because the retained generation 6 reservation overlaps the
guard paths. The manager cannot authorize repairs before activation, which
requires the guarded receipt. This proposal requests a separate one-time
local approval for the exact three-file bundle below.

| Artifact | SHA-256 |
| --- | --- |
| [repair-manifest.json](repair-manifest.json) | `991509b6f6810075f50fa1a52155134ad2452c71d06650dda056d27719e0fcf6` |
| [changes.diff](changes.diff) | `d8c1a33bbcc85efb6c0ec1e0d8b378d403ff64deb7d5465a05e72179c83f5472` |
| [install_ancestry.py](install_ancestry.py) | `913362dd2403e61f09640c806144d952e366d3b43694c52721fbb74963cddadc` |
| [verify_installed.py](verify_installed.py) | `9e7435d97ee0d9c015619a1f7d8903cff305391ea128cd9f9a4451ac5b787313` |
| [installer-check-result.json](installer-check-result.json) | `f563825d4aff80494c35a83025942cc49dcd5dce1f7780965e1cf8c65ec325ae` |
| [ancestry-check-result.json](ancestry-check-result.json) | `e14fddf14058aa5739f8031f77bd6ca3ae9b95e36e40284b1e2c4c20f7ec5a9c` |
| [candidate-guard-decision.json](candidate-guard-decision.json) | `05588aa8db6887de82113ed820e0d6817a5c2b9e70164dc4833f2eb780ec293e` |
| [independent-source-review.json](independent-source-review.json) | `032dc9f4c74988861b523feb17b84fd3fc2e5da8806df0d48f01c3b194ff21bd` |
| [normal-authorization-result.json](normal-authorization-result.json) | `0c3e2fe1a8de4b84d92a67754003d8995c53661f8d8a4b283e3e98c3e4b9b801` |

The three reviewed destinations are:

- `.agents/skills/ontology/scripts/ontology_guards.py`
- `control_records/ontology/guard-bootstrap/ONTGUARD-AETHER-ANCESTRY-R1605-G6-bootstrap.json`
- `ontology-advanced.yaml`

The installer writes the two recovery records for `ONTGUARD-AETHER-ANCESTRY-R1605-G6` under
`control_records/ontology/guard-bootstrap/`. It reuses the tested exact
publisher and the existing publication lock. It retains the guard limits of
five seconds, 128 MiB and 10,000 entries, as well as the already approved Task
capacity and all existing guard rules.

Three complete live snapshot comparisons each matched all 2805
entries. The five isolated boundary cases matched exactly. Median snapshot
time changed from 1.1654 to
0.8832 seconds. Read-only candidate-instrumented
semantic decisions took 4.3345 and
4.3314 seconds with the actual selected standards
backend and five-second budget. The reserved manager independently reviewed
the exact source change. Live installation and native receipt publication
remain pending.

After approval, the Director rechecks the exact Task, Plan and source
preimages, both selected settings, and the original native manager's
bootstrap hold. The installer writes the exact postimages and selects
the guard companion last. A fresh process must confirm the enabled
installed guard before the recovery receipt is written. The Director then
records the original launch through the ordinary Task helper and confirms
activation. The same generation 6 manager resumes Foundations and the
complete migration.
