# Memory package

This reusable capability contains [skill](SKILL.md), standard-library core, source retrieval/normalization, guarded backend integration and behavior tests.
Installation occurs through explicit Sys4AI Template/adoption workflow.
Copying skill grants no publication or backend provisioning.

Run focused tests from owning depot with `PYTHONDONTWRITEBYTECODE=1` and its `.venv/bin/python`.
`MEMORY-depo/` separately owns canonical contracts and empty starter content; they are adopted at `reference-assets/MEMORY-depo/`.

[Automatic capture](references/automatic-capture.md): single shared entry for completion and optional `what-did-you-learn` module's explicit review.
Compatible learning module supplies review and improvement disposition; this package still owns every retrieval, publication and recovery operation.
Memory-only installations retain their existing workflow.
Review-only mode makes no writes.
Capture off prevents automatic persistence; explicitly requested authorized saves stay available.
Neither review-only mode nor capture off refreshes indexes.
Missing learning dependency: reported without silently installing or repairing it.
