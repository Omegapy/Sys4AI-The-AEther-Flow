# Project app operations

Open **Launch Project.command** in Finder for the selected project. It starts or
reopens the compatible local reader and opens Home after readiness. Missing
prerequisites open **Project App Setup.html**. Launch performs no installation,
optional backend startup or Home drafting.

Use the project's Python 3.12 for explicit terminal launch.

```sh
.venv/bin/python -I -S -B .agents/skills/ontology/scripts/project_app.py --project-root . --open
```

**Close reading session** revokes that session. Tab closure leaves it valid.
**Stop app** ends the selected project's owned reader and its sessions. Trusted
local stop checks the same authenticated ownership.

```sh
.venv/bin/python -I -S -B .agents/skills/ontology/scripts/project_app.py --project-root . --stop
```

Reopen the local launcher for a fresh session. Browsers cannot restart a stopped
service. Keep bootstrap links and private service receipts out of reports,
shared links and Git. Copy controls copy logical references or instructions
without executing them.

## Project content and available readers

`project-app.json` holds project-owned Home prose, selected documents and
reviewed source hashes. Match the `project.json` project ID. The depot may use its exact registry self
entry. The neutral Template has no project ID or depot identity.

The owner drafts and reviews purpose, scope, audience and Start here against
permitted documents. Record exact text and source digests and review time in `project-app.json`
using the [content contract](project-app-contract.md). Empty sections show gaps.
Changed source bytes mark review needed. Revoked or unavailable sources
withhold dependent prose. Browsing performs no edits. Keep project prose out
of shared builds and the Template.

Work reports canonical Tasks and links, with requirements approval, plan state, assignments,
completion and release evidence distinct. Project knowledge uses Explorer.
Lessons and decisions searches permitted memory. Missing or incompatible
owners affect only their integration. Health reports static capability,
recorded notices and check limits without repairs or backend startup.

## Build and delivery

[BUILD.md](../explorer/BUILD.md) owns the exact locked toolchain, source inventory
and publisher. Separately select restoration of missing prerequisites. Launch
performs no build. After authorized source changes, run strict build and runtime
publication, retain `.explorer-build.json` and distribute one complete reviewed
build through the Template updater.

The `governance-starter-v14` initializer supplies static app capability to new
and first-prepared projects. For a selected completed earlier setup, use the installed
depot initializer and the existing recorded identity.

```sh
.venv/bin/python .agents/skills/init-new-project/scripts/init_new_project.py prepare-existing \
  --destination /absolute/depot/Projects/SelectedProject \
  --project-id selected-project --project-name 'Selected Project' \
  --purpose 'The existing recorded project purpose' --adopt-module project-app
```

Use the actual selected path and recorded identity within Projects. The depot
root requires separate exact manifest adoption. The setup receipt retains its
original edition and app module source, target, config and executable modes.
Preserve Home prose and launcher files. An unchanged complete receipt-owned shared reader
package may update as a unit. Customized or incomplete copies need separate
reviewed adoption. An ordinary completed rerun does not refresh source bytes.

## Recovery

For interrupted setup, preserve working files, resolve the conflict and repeat
the exact module request with frozen Template inputs. Preserve receipts and
newer edits. Stop the owned reader before relaunching a changed package.
For an incomplete package, restore the exact reviewed complete package
through its owner.

Before package rollback, retain current preimages and stop the owned service.
Restore only reviewed operation-owned package/config bytes and modes. First
require current bytes and modes to match the recorded postimages. Use public exact guard repair and coherent adapter,
bootstrap and config bindings for enabled guards. Keep current Task, ontology,
memory, setup and publication records. Hold conflicting files for review.

Standalone Knowledge Explorer remains available.

```sh
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root . explore --open
```

The depot's `Verification/shared-project-app/RELEASE.md` records current delivery
checks and limits. Static capability, fixtures and observed browser sessions
require separate evidence, as do Git publication, deployment and other-project
adoption.
