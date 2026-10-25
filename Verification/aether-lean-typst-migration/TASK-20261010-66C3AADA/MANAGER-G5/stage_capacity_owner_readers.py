"""Stage only exact canonical-Task owner reads; no installed mutation."""
import copy
import difflib
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
OUT = BASE / 'capacity-owner-readers-r603'
OUT.mkdir(exist_ok=False)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def replace_once(text, before, after):
    if text.count(before) != 1:
        raise ValueError('expected-source-site-not-unique:' + before[:70])
    return text.replace(before, after)

def stage(target, text):
    before = (ROOT / target).read_bytes()
    path = OUT / 'candidates' / target
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return dict(target=target, expected_sha256=sha(before), candidate=str(path.relative_to(ROOT)),
                sha256=sha(path.read_bytes()), bytes=len(path.read_bytes()))

ontology = '.agents/skills/ontology/scripts/ontology_authority.py'
source = (ROOT / ontology).read_text()
source = source.replace('safe_path, read_json, sha256, canonical_bytes, require, exact, digest)',
                        'safe_path, read_json, read_bytes, decode_json, sha256, canonical_bytes, require, exact, digest)')
start = source.index('def read_task(root, path):')
end = source.index('\n\ndef active_managers(root):', start)
source = source[:start] + '''def task_bytes(root, path, helper=None):
    """Exact canonical Task bytes under the installed owner's selected bound."""
    require(path.startswith("Tasks/") and path.endswith("/task.json"), "invalid_task_path", "Expected an exact canonical Task record.")
    source = safe_path(root, path)
    require(source.parent.parent == Path(root) / "Tasks", "invalid_task_path", "Expected one canonical Task folder.")
    if helper is None:
        helper_path = safe_path(root, ".agents/skills/agent-task/scripts/task_state.py")
        sys.dont_write_bytecode = True
        spec = importlib.util.spec_from_file_location("_ontology_current_task", helper_path)
        helper = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = helper
        spec.loader.exec_module(helper)
    try:
        entry = helper.capacity_policy(source.parent)
        limit = entry["state_max_bytes"] if entry is not None else helper.MAX_JSON_BYTES
        raw = read_bytes(source, max_bytes=limit)
        helper.state_capacity(decode_json(raw, path=str(source)), source.parent)
    except helper.TaskError as exc:
        raise OntologyError("invalid_task", "Installed Task capacity/identity inspection failed.") from exc
    return raw, helper


def read_task(root, path, *, expected_sha256=None):
    raw, helper = task_bytes(root, path)
    if expected_sha256 is not None:
        require(sha256(raw) == expected_sha256, "task_changed", "Canonical Task changed after exact review.")
    source = safe_path(root, path)
    try:
        state, errors, _ = helper.validate_task_folder(source.parent)
    except (helper.TaskError, OSError) as exc:
        raise OntologyError("invalid_task", "Installed read-only Task inspection failed.") from exc
    require(not errors and state == decode_json(raw, path=str(source)), "invalid_task", "Canonical Task is not valid under its current installed helper.")
    require(task_bytes(root, path, helper)[0] == raw, "task_changed", "Canonical Task changed during owner inspection.")
    return state, helper
''' + source[end:]
source = replace_once(source, '        task = read_json(selected)\n', '        raw, _ = task_bytes(root, relative)\n        task = decode_json(raw, path=relative)\n')
source = replace_once(source, '    require(sha256(safe_path(project.root, binding["path"])) == binding["sha256"], "task_changed", "Canonical Task changed after exact review.")\n    state, helper = read_task(project.root, binding["path"])\n',
                      '    state, helper = read_task(project.root, binding["path"], expected_sha256=binding["sha256"])\n')
source = source.replace('from pathlib import Path\n', 'from pathlib import Path\n')
if 'from pathlib import Path\n' not in source:
    source = source.replace('from datetime import datetime, timezone\n', 'from datetime import datetime, timezone\nfrom pathlib import Path\n')
changes = [stage(ontology, source)]

evidence = '.agents/skills/memory/scripts/memory_evidence.py'
source = (ROOT / evidence).read_text()
start = source.index('def read_task(root, path):')
end = source.index('\n\ndef check_role(root, role):', start)
old = source[start:end]
new = '''def task_bytes(root, path, helper=None):
    """Bound only an exact canonical Task through its installed selected owner."""
    require(path.startswith("Tasks/") and path.endswith("/task.json"), "invalid_task_path", "Expected exact canonical Task path.")
    folder = safe_path(root, path).parent
    require(folder.parent == Path(root) / "Tasks", "invalid_task_path", "Expected one canonical Task folder.")
    helper = installed_helper(root, "task") if helper is None else helper
    try:
        entry = helper.capacity_policy(folder)
        limit = entry["state_max_bytes"] if entry is not None else helper.MAX_JSON_BYTES
        raw = safe_read_bytes(root, path, max_bytes=limit)
        helper.state_capacity(decode_json_yaml(raw), folder)
    except helper.TaskError as exc:
        raise MemoryError("invalid_task", "Installed Task capacity/identity inspection failed.") from exc
    return raw, helper


def read_task(root, path, *, expected_sha256=None):
    raw, helper = task_bytes(root, path)
    if expected_sha256 is not None:
        require(sha256(raw) == expected_sha256, "task_changed", "Canonical Task changed after review.")
    canonical = decode_json_yaml(raw)
    try:
        state, errors, _ = helper.validate_task_folder(safe_path(root, path).parent)
    except helper.TaskError as exc:
        raise MemoryError("invalid_task", "Installed Task inspection is unavailable or reports invalid state.") from exc
    require(not errors and state == canonical, "invalid_task", "Canonical Task fails the installed read-only validator.", {"codes": [e.get("code") for e in errors]})
    require(task_bytes(root, path, helper)[0] == raw, "task_changed", "Canonical Task changed during owner inspection.")
'''
# Preserve the native-v2 provenance checks verbatim.
native = old[old.index("    if state.get('orchestration'"):]
source = source[:start] + new + native + source[end:]
changes.append(stage(evidence, source))

publisher = '.agents/skills/memory/scripts/memory_publish.py'
source = (ROOT / publisher).read_text()
source = replace_once(source, 'from memory_evidence import read_task, validate_publication_evidence',
                      'from memory_evidence import read_task, task_bytes, validate_publication_evidence')
source = replace_once(source, '        state = decode_json_yaml(safe_read_bytes(root, relative, max_bytes=2_000_000))',
                      '        raw, _ = task_bytes(root, relative)\n        state = decode_json_yaml(raw)')
source = replace_once(source, '        require(sha256(safe_read_bytes(root, binding["path"], max_bytes=2_000_000)) == binding["sha256"], "task_changed", "Canonical Task changed after review.")\n        state, helper = read_task(root, binding["path"])',
                      '        state, helper = read_task(root, binding["path"], expected_sha256=binding["sha256"])')
changes.append(stage(publisher, source))

previous = BASE / 'capacity-successor-final-r603/adoption-manifest.json'
manifest = json.loads(previous.read_bytes())
app = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
app_row = next(r for r in manifest['changes'] if r['target'] == app)
text = (ROOT / app_row['candidate']).read_text()
for row in changes:
    if row['target'].startswith('.agents/skills/memory/'):
        text = replace_once(text, row['expected_sha256'], row['sha256'])
new_app = stage(app, text)
manifest['changes'] = [new_app if r['target'] == app else r for r in manifest['changes']] + changes
manifest['status'] = 'supplemental-owner-readers-pending-independent-review'
manifest['predecessor_manifest'] = dict(path=str(previous.relative_to(ROOT)), sha256=sha(previous.read_bytes()))
manifest['additional_scope'] = 'Only exact canonical Task owner read/hash sites; generic ontology/memory bounds and publication authority remain unchanged.'
(OUT / 'adoption-manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
diff = ''
for row in changes + [new_app]:
    before = (ROOT / row['target']).read_text()
    after = (ROOT / row['candidate']).read_text()
    diff += ''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True), fromfile='before/'+row['target'], tofile='after/'+row['target']))
(OUT / 'owner-readers.diff').write_text(diff)
print(json.dumps(dict(manifest_sha256=sha((OUT/'adoption-manifest.json').read_bytes()),
                     diff_sha256=sha((OUT/'owner-readers.diff').read_bytes()), changes=changes+[new_app])))
