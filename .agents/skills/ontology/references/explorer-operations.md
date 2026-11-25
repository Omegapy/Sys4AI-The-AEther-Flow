# Project Knowledge Explorer operations

Use the selected project's Python 3.12 and resolved project root.

```sh
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" explore --open
```

The foreground reader binds loopback only. Ctrl-C stops it. Launch uses the
installed package without dependency installation, build or profile activation.
Restart a stopped process locally. Keep bootstrap links and private session
files out of logs, Git and shared evidence. [Commands](commands.md) covers
ports, sessions, bootstrap, reconnection and separate `explorer-health`.
[BUILD.md](../explorer/BUILD.md) owns package maintenance.

## Reading sessions

An active session has no automatic timeout. **Close reading session** revokes
it. Stopping the service invalidates that instance's sessions. Tab closure
leaves its server session valid, and reload can resume on the same live instance.
Use the new tab after restart. The earlier port and session belong to the
stopped service.

Use the one-use launch link within 60 seconds. Pagination cursors keep their own
bounded lifetime. Neither deadline ends an active session. Package changes
invalidate sessions and require local restart.

## Configuration and package adoption

`ontology.yaml` owns project identity and permitted knowledge. The optional
presentation-only `ontology-explorer.yaml` must match its project ID and the
closed `reference-assets/ONTOLOGY-depo/schema/explorer-v1.json` schema.
Absence uses bounded defaults. The neutral Template's `project_id: null`
reports `configuration_needed` and awaits specialization. The initializer
keeps its starter allowlist, including absent-file defaults for a new project.
For explicit presentation, copy the reference starter and set only the selected
project ID before launch. Existing projects need exact scoped adoption. Registration grants
no package update.

Missing bundle, schema, lock or notices reports `package_incomplete`.
Reinstall the complete exact reviewed package or use the authorized build
route. Use one build's chunks and keep rebuilds out of startup. Refresh knowledge
within unchanged executing package bytes, and restart locally after adoption.

`workbench` returns `workbench_retired`. It rejects former `--authority-file`,
`--session-file` and `--port` arguments. Trusted local proposal, publication,
recovery and agent retrieval remain. Old browser credentials stay retired.
Six old assets and trusted helper imports serve historical setup compatibility
only. Current HTTP serves none of those assets. Advanced health reports a
retained enabled workbench profile as retired. Its setting needs a separate scoped change.

Retain exact code, asset, config and guard preimages before adoption. Stop the
owned reader before restoring them. Use public guard repair to change the
enabled updater/helper and successor adapter, bootstrap and config together.
Change the companion config last. Restore only reviewed code/assets/config and
valid current guard bindings. Preserve ontology, memory, proposals, Tasks,
receipts and publication history. Hold the Template watcher through owner
approval of the complete distribution. Resuming it can apply all pending
source changes immediately.
