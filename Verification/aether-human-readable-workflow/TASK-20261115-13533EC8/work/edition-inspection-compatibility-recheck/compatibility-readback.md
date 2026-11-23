# Isolated inspection compatibility readback

The installed Task reader reopened the sealed r395 snapshot and the exact
retained EDITION-ADMISSION and PART-DELIVERY-ADAPTER verifications. The sealed
mirror has 112 exact files totaling 4,030,675 bytes. Inventory, lengths, modes
and SHA-256 values agreed with the registered manager manifest on copy and
on final readback. The test process started from the mirror with a host
sandbox denying reads into the live project tree and network access. A live
Task open was denied and the Python audit observed no project operand open
outside the fixture. The three bytecode requests in the unchanged log
were probes for nonexistent caches.

The patch adds a read-only branch for the r242 inspection of EDITION-ADMISSION
inside the exact staged mirror. It binds the selected project and Task path,
generation 2 execution and writer, current original assignment, complete
original r88 result and r242 verification bodies, and both exact events.
The r242 inspection contains 18 references. Six can be tested for exact
replacement coverage. They are the Task helper and orchestration script,
the collaboration provider and installation scripts, the App owner compatibility
file and the Explorer asset manifest. The collaboration installation receipt
does not appear in r242. The 12 other references follow the existing integrity
checks. The older migration reader, generic evidence route, result/change checks
and dependency identity remain byte-exact outside the isolated branch and call.

The staged proof tests the patched orchestration source and an additional
comment-only byte change to the staged Task helper. Both must be named by the
same complete technical outcome, each with its old Ref, retained original
bytes, reviewed postimage and current postimage. The candidate uses the actual
Task provider and its ordinary strict reader and verifier. The simulated
technical reservation was seeded because the sealed reader closure has
no live role-catalog helper or fresh runtime grant evidence. The real pure
Task transform processed the staged definition, receipt, role read,
artifact registration, result, terminal observation and verification using
explicitly synthetic inputs. The mirror has no live technical owner or receipt
for this proof.

Before that closure, the actual dependent read returned
ORCH_EDITION_INSPECTION_PROOF with the diagnostic "The selected replacements
have no closed independent technical verification." The staged owner
registered the completed outcome after the two provider files had stable final
bytes. The artifact SHA comes from the verified current Task record. The source
has no embedded outcome digest. This ordering allows the report to attest the
actual digest of the reader that will consume it. The technical subtask has
zero dependencies, so checking its result cannot depend on satisfying r242.

After the closure, the r88 result body kept SHA-256
283e3c26574e859402a75fe36d6e7f201ec1dc0bfc3544d7fbc1282b72cc04a2.
The r242 verification and the existing dependent's bound verification
identity both kept 20cab9b07ef9ec869810868523d328bc7f99d14a8f8a32cffb28693c3f96c213.
PART-DELIVERY-ADAPTER reopened with 3d9e8ac17c6634d4c63720262007221f968be101485707f7c94fa3dd93d3d82d.
All prior events, result and assignment records, verification bodies, and
dependency bindings remained identical in the staged ledger. The ordinary
EDITION-RECORDS verification succeeded with its exact prior body and rejected
ordinary operand drift. The 27 negative controls and observed diagnostics are
in [staged-readback.json](staged-readback.json). [reviewed-delta.json](reviewed-delta.json)
lists all seven extra fixture leaves, all three intentionally changed
mirror leaves, and the six exact nominated original Refs.

## Reproduction

Use the sealed fixture manifest at manager/g2-capacity-proof-curated-r395/manifest.json
and the local scripts under this directory. The fixture verifier uses regular
files and compares the complete file membership, bytes and modes. Rebuild the
candidate from a fresh copy of this assignment directory at the same relative
workspace location. The stage builder requires an absent candidate-mirror
directory and applies only [inspection-reader.patch](inspection-reader.patch)
plus the comment-only test operand and two exact preimage and postimage pairs.

From the project root, use these commands after pointing work at the selected
assignment directory and stage at its candidate-mirror. The shell redirection
creates log evidence outside the reader sandbox, in the assigned work directory.

    python3.12 -I -B "$work/verify_fixture.py" "$manifest" "$work/mirror"
    python3.12 -I -B "$work/stage_candidate.py"
    sandbox-exec -D PROJECT="$PWD" -D FIXTURE="$stage" \
      -D HARNESS="$work/readback.py" -D WRITE_SCOPE="$stage" \
      -f "$work/reader-confinement.sb" /opt/homebrew/bin/python3.12 \
      -I -B "$work/readback.py" "$PWD" "$stage" --staged

Run the same readback without --staged against mirror to reopen the original
unchanged predecessor. The staged runner appends only the synthetic
deterministic fixture events. Its revision 402 refers to the mirror only.

## Gates for a separately selected live cutover

If measurement after the original pilot warrants a provider change, reopen
the exact live selected lineage and regenerate the installed change inventory.
Check current live bytes, complete pilot-team and publication costs, finite
observed retry headroom, and the largest separate transaction intent. The proof
reused the installed r128 selected state and intent policy. It supplies no new
limit or forecast. Record every later changed inspection operand and its exact
preimage, independently reviewed postimage and installed Ref. Keep the original
r88 and r242 bodies and every existing dependency-version binding.

A fresh, separately authorized package needs exact reviewed provider source,
a live root and new technical closure binding, current scope and rollback
evidence. Preserve the installed version across pilot correction and
publication. Rebind collaboration_task.py and collaboration_install.py as an
atomic reviewed owner profile when their pins are affected. Use the existing
Director installation renewal for the collaboration receipt and validate
the current board using the complete installed provider before relying on it.
Reopen the full App owner compatibility and asset-manifest pins and exercise
the bounded App route. Its raw-result bound has a separate owner. A later family
scale claim needs measured native and App reads of the actual expanded Task,
plus proof that earlier admitted Task snapshots still work.

After an individually authorized installation, a distinct current technical
owner without a dependency on r242 must reopen the complete installed provider,
retained and reviewed bytes, handoff evidence and exact current replacements.
The Task manager must register and verify that outcome before a retained
dependent read can pass. Any interval without completed proof must retain the
observed refusal. The existing supported recovery route needs exact preserved
provider preimages and the same unchanged original record lineage.

Then use validate_delivery.freshness at final_delivery through native_delivery
and the edition publication owner. Reopen the original builder and publisher
with their exact historical admissions and current owner/provider, and the
original review, promotion, journal, prior/current references and alias state.
Reopen the current dependency chain and the actual collaboration board before
launching family work. The sealed fixture proves the direct dependent Task
reader. Complete collaboration and App preflights, the actual final-delivery
facade, publication receipts and family-scale operation are unexercised in
this assignment.
