# Changed guidance review

Review an addition or change to agent-facing Markdown. Keep routine outcomes
quiet. Follow the [Compact English policy](../../../../Policies/agent-markdown.md)
for the affected readers. Treat changed-path observations as triage evidence.
Within the current scope, identify the source, baseline digest, exact affected
ranges, audience, owner, downstream reads and bindings. Preserve the original work. For a new source, use the authorized brief
and owning route.

Record a proposed diff, checked change in complete reading cost, uncovered
obligations, interface results and next action. For an existing source, run
[the project report helper](../../../../tools/agent_markdown.py) with the current
project root, exact original and candidate SHA-256, the same relative path in the
candidate root and the verified stable owner ID.

```text
.venv/bin/python -B tools/agent_markdown.py --project-root . review --path PATH --candidate-root COPY --owner-id ID --baseline-sha256 BEFORE --candidate-sha256 AFTER --audience AUDIENCE
```

Use `--reader`, `--uncovered` and `--cost-evidence` for checked details.
The report classifies actual changed byte ranges and proposes an owner route.
Treat any unbound, stale, mixed-owner, concurrent or unauthorized change as
pending. A protected interface or fidelity failure holds the candidate. Route
generated output and retained history to their source owners. An authorized owner
checks the exact current version, applies through its existing operation and
verifies the receiving route. Report an applied correction after the owner's
receipt and readback.
