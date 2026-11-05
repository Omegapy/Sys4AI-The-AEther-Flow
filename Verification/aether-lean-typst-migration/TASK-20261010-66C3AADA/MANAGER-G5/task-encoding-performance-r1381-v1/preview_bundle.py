"""Use the installed normal read-only repair preview with exact candidates."""
from pathlib import Path
import hashlib
import json
import os
import sys
import time

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
from ontology_guard_setup import preview_repair

def ref(path): return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
manifest_path = STAGE / 'bundle-manifest.json'
assert ref(manifest_path)['sha256'] == '595a37ddb92aac58f0bd766d8692e9096479fc4f28c71520f49fefb49f65d544'
assert ref(STAGE / 'provider-bundle-result.json')['sha256'] == '977fe68be2f7309e67564d23b665ec4ea43c4c1f34a795cb51ac11d8ce9fa3d4'
manifest = json.loads(manifest_path.read_bytes())
for binding in [manifest['task_boundary'], manifest['plan_boundary'], *manifest['preserved']]:
    assert ref(ROOT / binding['path']) == binding
changes = []
for row in manifest['changes']:
    assert ref(ROOT / row['candidate']['path']) == row['candidate']
    path = ROOT / row['path']
    assert (ref(path)['sha256'] if path.exists() else None) == row['expected_sha256']
    if row['phase'] == 'normal_guard_repair':
        changes.append({key: row[key] for key in ('path', 'expected_sha256', 'sha256')})
        changes[-1]['content'] = (ROOT / row['candidate']['path']).read_text()
started = time.monotonic()
print(json.dumps({'stage': 'normal_read_only_preview', 'pid': os.getpid(), 'changes': len(changes)}), flush=True)
preview = preview_repair(ROOT, operation_id=manifest['operation_id'], changes=changes)
path = STAGE / 'supported-preview.json'
with path.open('x') as stream:
    json.dump(preview, stream, indent=2); stream.write('\n')
for binding in [manifest['task_boundary'], manifest['plan_boundary'], *manifest['preserved']]:
    assert ref(ROOT / binding['path']) == binding
for row in manifest['changes']:
    path = ROOT / row['path']
    assert (ref(path)['sha256'] if path.exists() else None) == row['expected_sha256']
result = {'status': 'preview_complete_not_applied', 'preview': ref(STAGE / 'supported-preview.json'),
          'preview_sha256': preview['preview_sha256'], 'manifest': ref(manifest_path),
          'source': ref(Path(__file__)), 'seconds': time.monotonic() - started, 'pid': os.getpid(),
          'task_and_installed_preimages_unchanged': True, 'changes': len(changes)}
path = STAGE / 'preview-result.json'
with path.open('x') as stream:
    json.dump(result, stream, indent=2); stream.write('\n')
print(json.dumps({'status': result['status'], 'result': ref(path), 'preview': result['preview'], 'seconds': result['seconds']}), flush=True)
