# Local Sys4AI runtime

The selected host is macOS arm64 with Python 3.12 available at
`/opt/homebrew/bin/python3.12`. The checked input inventory is
[`tools/runtime/runtime-inputs.json`](../tools/runtime/runtime-inputs.json).
The project owns four separate environments. Create them locally; installed
environments from another project are not portable setup inputs.

| Environment | Exact setup input | Purpose |
| --- | --- | --- |
| `.venv` | [`requirements-core.txt`](../tools/runtime/requirements-core.txt) | Standard-library core helpers and PyMuPDF 1.28.2 for authorized PDF normalization |
| `.venv-memory-pilot` | [memory lock](../.agents/skills/memory/requirements-backend-pilot.txt) and [Basic Memory profile](../reference-assets/MEMORY-depo/profiles/basic-memory-v0.23.0.json) | Separate Basic Memory 0.23.0 compatibility pilot, index build and local queries |
| `.venv-ontology-standards` | [standards lock](../.agents/skills/ontology/requirements-standards.txt) and [profile](../.agents/skills/ontology/profiles/standards-v1.json) | Local RDF, SHACL and finite inference |
| `.venv-ontology-semantic` | [semantic lock](../.agents/skills/ontology/requirements-semantic.txt) and [profile](../.agents/skills/ontology/profiles/semantic-v1.json) | Independent local ontology embedding runtime |

## Recorded setup checkpoint

At the October 3, 2026 recovery checkpoint, core Python 3.12.13 and PyMuPDF
1.28.2 were available in `.venv`. The separate Basic Memory environment and
eight exact model files were provisioned, and the mandatory isolated compatibility
checks passed. The standards environment passed its host certification. These
observations are recorded in the [memory provisioning receipt](../Verification/aether-complete-initialization/manager/g2/memory-provision.json),
[isolated compatibility assessment](../Verification/aether-complete-initialization/manager/g2/memory-isolated-assessment.json)
and [standards setup receipt](../Verification/aether-complete-initialization/manager/g2/standards-setup.json).

This checkpoint precedes root-memory qualification and final profile enablement.
It does not certify the complete initialization plan, a browser session or any
scientific result. `memory.yaml` and `ontology-advanced.yaml` select current
behavior; current health and operation receipts must confirm runtime readiness.
Installation, compatibility checks, profile selection and observed use are
separate evidence.

## Core setup and launch

From this project root, run the explicit setup only within authorized dependency
scope. It verifies host/interpreter boundaries, creates a missing environment and
installs only the hash-pinned extraction wheel. A repeat leaves canonical project
content and configuration alone.

```sh
/bin/zsh tools/runtime/setup-core.sh
.venv/bin/python -B .agents/skills/memory/scripts/memory.py --project-root "$PWD" validate
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" validate
```

Open `Launch Project.command`, or explicitly run:

```sh
.venv/bin/python -I -S -B .agents/skills/ontology/scripts/project_app.py --project-root "$PWD" --open
```

The launcher chooses the child `.venv/bin/python` before host fallback candidates
and requires Python 3.12. Launch and reader requests never install packages,
download models, build frontend assets or maintain knowledge products. Closing a
browser tab does not stop the service; use the existing app stop operation.

## Optional owner setup

These operations need their own current configuration and scoped authority.
Installed packages are separate from qualification and persistent enablement.
The ontology owner supplies exact provisioning and certification operations:

```sh
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" profile-setup standards --provision
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" profile-setup semantic --provision
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" prepare-model
```

The Basic Memory environment is created locally with the selected Python 3.12
interpreter. Resolve its build dependencies from the exact URLs and SHA-256
values in the profile's `build_dependencies`; install those verified artifacts
first. The actual provisioning used the [derived build requirements](../Verification/aether-complete-initialization/manager/g2/memory-build-requirements.txt)
and these commands after creating `.venv-memory-pilot`:

```sh
.venv-memory-pilot/bin/python -I -m pip install --disable-pip-version-check --require-hashes --no-deps -r Verification/aether-complete-initialization/manager/g2/memory-build-requirements.txt
.venv-memory-pilot/bin/python -I -m pip install --disable-pip-version-check --no-build-isolation --require-hashes -r .agents/skills/memory/requirements-backend-pilot.txt
.venv-memory-pilot/bin/python -I -m pip check
```

Compare the build requirements with the current exact profile before reuse.
Do not replace a failed pinned artifact with a newer package. Preserve a failed
environment and report the exact unresolved input before rebuilding.

Memory model setup reads the profile's `model.files` list: fetch only those exact
URLs into staging, verify every `sha256` and `bytes` value, then place the verified
files beneath `.sys4ai/memory/model-cache/<model.revision>/`. Preserve unknown or
changed existing files for owner review. The ontology `prepare-model` operation
uses its own profile and cache. Both profiles pin revision
`52398278842ec682c6f32300af41344b1c0b0bb2`; that common model version does not merge
their environments, certificates, indexes or ownership.

Follow the [memory pilot contract](../.agents/skills/memory/references/basic-memory-pilot.md)
for mandatory qualification, exact-grant reindex and recovery. Obtain the concrete
request using `memory.py --project-root "$PWD" reindex-payload`; bind its exact
digest and state paths in the current owner's maintenance grant, then use
`reindex --grant-file GRANT --actor CURRENT_OWNER --expected-payload-sha256 DIGEST`.
Configuration or producer changes require the owner to refresh affected products.
Recovery uses the original operation and current grant, never a normal read.

For ontology enablement, `profile-configure REQUEST.json` accepts the exact
`profile`, `enabled`, `expected_config_sha256` and `authority` fields. The
[owner contract](../.agents/skills/ontology/references/commands.md) defines the
current Director or confirmed Task-manager binding, including exact Task bytes,
execution, generation, native observation and write scope. A saved request does
not renew that authority. Replay or partial receipt completion uses the same
request and fresh current authority. Enabled guards require a current guard
adapter and standards backend. Changed helper, source, package, model or
configuration versions require affected owner refresh before current-readiness
claims; retain durable journals and previous accepted products for recovery.

Read current selected runtime state without provisioning:

```sh
.venv/bin/python -B .agents/skills/memory/scripts/memory.py --project-root "$PWD" health --scope selected --level operational
.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" advanced-health --level operational
```

Operational memory health starts a bounded local query worker; it starts no
service and performs no model download or index build. A disabled profile or
missing/stale product remains an explicit limitation. Use the memory owner's
`backend-recover` with the original operation ID and current exact maintenance
grant for interrupted reindex work. Never delete unresolved journals or treat
the entire `.sys4ai` tree as disposable.

## Recall and source boundaries

Lessons requests `search --mode lexical --selection saved-notes --limit 15`.
Selection occurs before scoring and truncation, and remains attached to the
exact-note reopening query. Mixed source search keeps `--selection all`.

The app owner runs with `-I -S`, verified helper bytes, bounded execution, denied
network and denied writes. It imports no arbitrary site packages. Permitted TeX
is parsed literally; macros and included files are not executed. PDF text comes
from explicit maintenance in the extraction environment. Isolated lookup accepts
it only with current project, source, producer and extractor pins plus the exact
product hash in a completed current-configuration reindex receipt. Missing or
stale products remain unavailable until an authorized rebuild. Receipt lookup is
bounded to 200 records and each receipt to 2 MB; exceeding a bound is unavailable,
not implicit pruning or maintenance.

Saved-note coverage is independent of corpus extraction limitations. PDF text
order, equations, figures and layout still need visual confirmation. Text recall
does not establish mathematical understanding, all-page review or global PDF
body indexing.

## External prerequisites and evidence limits

The standards owner requires Darwin `/usr/bin/sandbox-exec`. The reviewed app
frontend is a separate packaged build; rebuilding it requires the existing
Node/npm lock and build instructions. Manuscript delivery additionally requires
the selected TeX/Biber runtime and all-page rendering/review under
[the publication policy](../Policies/physics-publication.md). Core environment
setup installs none of those host tools. Linux, Windows and another Python or
architecture are not qualified by this host's receipts.
