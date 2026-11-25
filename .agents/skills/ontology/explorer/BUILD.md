# Build the local Explorer package

Launch serves the reviewed static package. A missing or invalid package reports
`package_incomplete`. Run build, dependency installation and profile setup
only through their explicit authorized routes.

Use Node **25.9.0**, npm **11.12.1**, the checked-in lock and Python **3.12**.
The lock pins TypeScript **7.0.2**, Vite **8.3.0** and Cytoscape **3.34.3**.
Review the exact dependency archives, licenses and hooks before installation.
In an authorized build workspace, use `npm ci --ignore-scripts --no-audit --no-fund`.
Launch provisions nothing. The publisher has no `npx` fallback or update step.

From here, set `EXPLORER_PYTHON` to the selected interpreter. If the standard
source/installed layout is unavailable, set `EXPLORER_SCHEMA` to the exact
selected `explorer-v1.json`. The build reads the exact selected `project-app-v1.json`
beside that schema.

```sh
npm run build && npm run package:runtime
```

Strict TypeScript checks precede the Vite production build. Vite targets
Chrome/Edge 111, Firefox 114 and Safari 16.4. It uses relative local paths,
disables dotenv loading, public-file copying and source maps, and writes
excluded `dist/`. Report actual browser versions separately. Load Cytoscape
via a lazy `import('cytoscape')` renderer boundary. Test that boundary and actual
CSP in production. Browser targets are compilation settings.

Use injected `import.meta.env.EXPLORER_BUILD_ID` and
`import.meta.env.EXPLORER_SCHEMA_SHA256`. Generate no source identity stub.
Exclude time, absolute paths, Git status and secrets from build identity.

## Exact build identity

Retain `dist/.explorer-build.json` as release evidence. This exact dirty-input
receipt binds every output path, size and hash and rejects stale or tampered
outputs. Keep it outside publication and serving. Its `inputs.record` is exactly `{domain:"sys4ai-explorer-sources-v1",
files,toolchain}`.

Sort logical path, byte length and SHA256 triples for `index.html`, package,
lock, notices, this BUILD document, Vite and TypeScript config, publisher, all
authored `src/` files, `$schema/explorer-v1.json`,
`$schema/project-app-v1.json` and `$tooling/ontology_explorer_assets.py`. Hash exact authored bytes including
line endings while normalizing logical path and order. Accept `.ts`, `.css`,
`.html` and `.json` sources. Reject symlinks/hardlinks, hidden, oversized and
unsupported files and generated identity stubs. Keep output outside `src/`.

`source_digest` hashes that record via core `canonical_bytes`: sorted keys,
unescaped UTF-8 Unicode, two-space indent, finite numbers and one final newline.
`build_id` hashes exactly
`{domain:"sys4ai-explorer-build-v1",source_digest,lock_sha256,notices_sha256,
node:"25.9.0",npm,api_version:1,schema_sha256}` the same way. Exclude generated
asset hashes from the identity. Compare exact inputs before and after build
and before publishing.

## Publication and runtime validation

The plain JS publisher prepares a private complete stage and closed manifest.
It invokes one fixed standard-library body via `python -I -B -c` with bounded
JSON and no shell. Its only project import is the selected pure asset validator.
Keep publication out of runtime. Validate all bytes, prior manifest and owned files. Use one writer
and descriptor-relative no-follow writes. Replace only prior owned or absent
destinations. Retire only unchanged obsolete manifest members, then replace
the manifest atomically last. Preserve unmanifested files and hold on an
unowned conflict. An interrupted incomplete output fails validation. Inspect
the failure and rerun explicit maintenance. Automatic repair and broad directory
cleanup stay outside this publisher.

The non-HTTP manifest includes one HTML entry and local JS/CSS only. Excluded
inputs include itself, lock/package metadata, notices sources, TypeScript,
maps, node_modules, tests, fixtures and repo trees. Before bounded reads, check
64 files, 8 MiB/file, 16 MiB total and 128 KiB manifest caps. Validate closed
keys, JSON token types, duplicate keys/paths, MIME, hashes, reachable local
imports, regular single-link files and no-follow parents. The lexer accepts
the bundled ESM subset and rejects computed or escaped imports. HTML contains no inline script, style
or event attributes.

Use `load_assets(root, schema_sha256=..., lock_path=...,
notices_path=...)` and retain its immutable `AssetPackage`.
`read_asset(package, request_target)` returns bytes and exact MIME for GET or
HEAD. HEAD omits the body. Accept only `/`, `/index.html` and manifested paths.
Resolve imports from the exact HTML entry directory. Redirect aliases to that
entry when nesting would change relative browser resolution. Real service
callers supply the schema digest, lock and notices. Optional bindings are for
isolated validator fixtures.

The service owns complete pinned executing-closure revalidation, sticky
`package_changed`, Host/Origin checks, no-store, nosniff, referrer policy,
CSP and HTTP sessions. The validator has no HTTP or session effects.
Neutral `ontology-explorer.yaml` with `project_id:null` supports static
inspection only. Reader activation requires specialization. Template discovery,
root adoption, full production frontend/CSP checks and live browser acceptance
each require separate current evidence.

## Shared Project app

One build serves standalone Explorer and Project app. The App identity adds
seven reader/entry modules, shared transport, worker and snapshot, content
schema, reviewed owner compatibility manifest, neutral content, launcher and
setup guide under `$project-app/` logical paths. Rebuild and publish explicitly
after any input changes. Project-owned Home prose remains runtime data.
