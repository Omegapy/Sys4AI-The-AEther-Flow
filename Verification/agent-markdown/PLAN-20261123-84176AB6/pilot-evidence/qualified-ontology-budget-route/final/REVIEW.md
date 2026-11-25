# R3 affected-clause review

**Pass for both hunks at `24d2874cabd76b03c76fdfa649b5b6293fbb28affb5e3eb45b23fa6a6aee1357`.** The direct diff confirmed the publication sentence at candidate lines 125–126 and the budget paragraph at lines 178–182. Each addition has a current owning source.

## Publication and recovery

- Candidate lines 122–124 and 127–132 preserve read-only preview, the exact reviewed proposal and preview grant, the scoped Director or current manager, the durable receipt location, and recovery limited to the recorded transaction. The exact owner and permission requirements come from `publication-and-recovery.md:3–31,46–77,82–96`.
- The new sentence describes the owner's publish path. Before first acceptance, the publisher computes the preview and checks authority, then takes `control_records/ontology/publication.lock`. Inside the lock it rechecks the guard decision, recomputes and compares the reviewed preview, and rechecks authority before storing the immutable intent. See `ontology_publication.py:229–255` and `publication-and-recovery.md:9–11,25–31,72–77`.
- “Required guard context” preserves the enabled-guard condition. The owner delegates the recheck to the guard decision. When the guard is absent or disabled, the decision confirms that selection is still absent. An enabled guard revalidates the selected context and arguments, and the owner rechecks applicable context before each pending replacement. Ownership of authorization and exact target checks remains with the publisher. See `ontology_publication.py:15–32,178–211`, `ontology_guards.py:1016–1054`, and `publication-and-recovery.md:72–77`.
- Replay and recovery use the original accepted proposal and preview. The owner checks the accepted intent, requires fresh authority for its payload and reviewed preview, and under the same lock checks retained inputs, guard requirements and exact pre/post target states. Unknown intervening bytes block the action. The summary adds no new recovery step. See `ontology_publication.py:161–198,235–239,258–264` and `publication-and-recovery.md:25–31,66–77`.
- The mandatory read of the applicable complete publication contract remains in `.agents/skills/ontology/SKILL.md:16`. The command-guide pointer reaches the same installed adopted contract. The new summary neither changes the trigger nor supplies a substitute for that contract.

## Advanced budgets and reading scope

The exact lower-only request limits, four supported commands, query protections, non-complete outcomes, and adjacent configuration authority remain in the candidate. The advanced profile and shared safeguards links are declarative source pointers. The selected companion and limit-helper links identify the resolver inputs. All four resolve at the intended live document location. The Ontology skill retains the core syntax route at line 10 and the conditional `advanced-health` check at line 20. These changes add no mandatory read for bounded advanced requests, ordinary core work, or unrelated advanced requests.

| Exact key | Shared default / ceiling | Installed default / ceiling | Effective with empty companion limits and no request override |
| --- | ---: | ---: | ---: |
| `query_seconds` | 10 / 60 s | 60 / 60 s | 60 s |
| `reasoning_seconds` | 30 / 120 s | 60 / 120 s | 60 s |
| `guard_seconds` | 5 / 5 s | 60 / 60 s | 60 s |

The local guard cap is the installed helper's numeric ceiling, inherited from its default. The selected companion has `"limits": {}`. The helper applies project values before lower-only request values, where supported by the command. See `advanced-limits.md:3–22`, `ontology-advanced.yaml:3`, and `ontology_limits.py:4–23`. These are static source findings. Host qualification and actual publication or recovery require their own evidence.

## Exact current sources

| Source | SHA-256 |
| --- | --- |
| Live `.agents/skills/ontology/references/commands.md` | `6c839b30e2e23b51d9d12b3dcf3a30e44e9ce1d3325959f4944c760ca37f133e` |
| Live `.agents/skills/ontology/SKILL.md` | `6b8c22d082031a46c7cf702f6e40f4ea33537c8dad2e3bd08cfd91614676f4a7` |
| `reference-assets/ONTOLOGY-depo/publication-and-recovery.md` | `acb2041d501a18698884d4828c8fcb3541220d4fe6ed40d912887427394091c4` |
| `.agents/skills/ontology/scripts/ontology_publication.py` | `98edba94ccab38da7a4c7e3549e44fd91c479616829da5ad04ecb9d7d8a3da8d` |
| `.agents/skills/ontology/scripts/ontology_guards.py` | `a770f310d8e5622a9f5b34e2c3f2805ae71a13eae7ea806431ce68dc636dd628` |
| `reference-assets/ONTOLOGY-depo/advanced-profile.md` | `87f49e88a24931a8f5ef88de9ee20d3084090624065471d05868d2f11fa5361c` |
| `reference-assets/ONTOLOGY-depo/advanced-limits.md` | `8d4d6bf54ec0ab59368ad31051e4dd6fa6d7372c4732da055239bdba9dea53b3` |
| `ontology-advanced.yaml` | `5b1f6d9d7d1af461116bdc12599442c88461a5a558eb83aad0ed4428553037f7` |
| `.agents/skills/ontology/scripts/ontology_limits.py` | `71b8788f5945b707555da922a5570a8a7c5823de717d093f21a3fb81a0609123` |
