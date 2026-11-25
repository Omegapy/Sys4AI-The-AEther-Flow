# App Home migration evidence

Both installed Task readers stopped with `ORCH_EVIDENCE_CHANGED` before checking
App Home in recorded migration result `G6-RESULT-KNOWLEDGE-INTEGRATION-R1`.
The inspected Task is `TASK-20261010-66C3AADA` at revision 2716. Its exact bytes
matched before and after the inspection.
[Direct result and verification reads](current-owner.json)

The exception comes from verification of
`G6-RESULT-DELIVERY-READER-EDITION-R1`. It expects
`db06618bb85d5c43b08721e0d20311d2657fdc8c350d6effbafdcac3b807b081`
for `tools/physics/native_delivery.py`. The installed scientific archive reader
reopened that exact older file. The working tool matches the later committed
edition at `77c77ad64e33385638a9b0f75713f6a016d29455ee7e04c137fd18f7c31c5b8f`.
The Task owner needs a supported successor for the inspected dependency before
it can reopen the proposed App Home binding.
[Source versions and archive read](committed-active-source-versions.json)

All eight installed Project App reader tests passed in disposable projects.
The independent App Home content revision remains staged at its reviewed
version. This check made zero writes to the Task, current tool or App Home.
[Reader tests](current-app-tests.txt) · [Staged App Home](../physics-guides-app-home-staged-readback.json)
