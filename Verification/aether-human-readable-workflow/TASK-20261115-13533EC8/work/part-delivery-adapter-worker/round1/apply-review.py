"""Apply only the exact five locally reviewed files under the active assignment."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'tools/physics'))
from source_records import admitted_scope, local_path, task_record

p = argparse.ArgumentParser()
p.add_argument('approval')
p.add_argument('sha256')
args = p.parse_args()
stage_path = HERE / 'staged-adoption.json'
approval = local_path(args.approval, regular=True)


def ref(path):
    file = local_path(path, regular=True)
    return {'path': file.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(file.read_bytes()).hexdigest()}


def mode(path):
    return stat.S_IMODE(local_path(path, regular=True).stat().st_mode)


def exact(selected):
    path = local_path(ROOT / selected['path'], regular=True)
    assert ref(path) == selected, selected['path']
    return path


def sync_parent(path):
    fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def current_state(row):
    target = local_path(ROOT / row['live_path'])
    if not target.exists():
        assert not target.is_symlink(), row['live_path']
        return 'preimage' if row['expected'] == 'absent' else 'unexpected_absence'
    current, current_mode = ref(target), mode(target)
    if current['sha256'] == row['staged']['sha256'] and current_mode == row['target_mode']:
        return 'postimage'
    if row['expected'] == 'present' and current['sha256'] == row['preimage']['sha256'] and current_mode == row['preimage_mode']:
        return 'preimage'
    return 'unexpected_version_or_mode'


stage_ref = ref(stage_path)
stage = json.loads(stage_path.read_bytes())
approval_ref = ref(approval)
assert approval_ref['sha256'] == args.sha256
decision = json.loads(approval.read_bytes())
assert decision['staged_manifest'] == stage_ref
for key in ('task', 'execution', 'generation', 'round'):
    assert decision[key] == stage[key], key
assert decision['baseline'] == stage['baseline']['sha256']
assert decision['implementation_worker'] == {'assignment': stage['assignment'], 'actor': stage['native_id']}
assert decision['manager'] == {'assignment': stage['manager_assignment'], 'actor': stage['manager_native_id']}
assert decision['exact_targets'] == stage['files']
require_manager_area = HERE.parents[2] / 'manager'
assert approval.is_relative_to(require_manager_area)
task_path = next((ROOT / 'Tasks').glob('*13533EC8/task.json'))
binding = {'task_path': task_path.relative_to(ROOT).as_posix(), 'assignment': stage['assignment'],
           'actor': stage['native_id'], 'execution': stage['execution'], 'generation': stage['generation']}


def revalidate():
    task = task_record(binding)
    orch = task['orchestration']
    worker = orch['assignments'][stage['assignment']]
    assert admitted_scope(binding) == HERE.parent
    assert orch['writer'] == stage['manager_native_id'] and orch['manager_id'] == stage['manager_assignment']
    assert worker['baseline'] == stage['baseline']['sha256'] and worker['round'] == stage['round']
    assert worker['role_reads'] == stage['role_reads'] and worker['state'] == 'active'
    assert all(row['live_path'] in worker['fit']['writes'] for row in stage['files'])
    assert ref(approval) == approval_ref and ref(stage_path) == stage_ref
    return task['revision']


revision = revalidate()
exact(stage['baseline'])
for pin in stage['protected_pins']:
    exact(pin)
for pin in decision.get('protected', []):
    exact(pin)
for row in stage['files']:
    assert set(row) == {'live_path', 'expected', 'preimage', 'preimage_mode', 'staged', 'target_mode', 'route'}
    assert row['route'] == 'reviewed_local_source_adoption'
    assert row['expected'] in ('present', 'absent')
    assert mode(exact(row['staged'])) == row['target_mode']
    if row['preimage'] is not None:
        assert row['expected'] == 'present' and mode(exact(row['preimage'])) == row['preimage_mode']
    else:
        assert row['expected'] == 'absent' and row['preimage_mode'] is None

journal_path = HERE / 'adoption-journal.jsonl'
is_resume = journal_path.exists()
for row in stage['files']:
    observed = current_state(row)
    assert observed == 'preimage' or is_resume and observed == 'postimage', (row['live_path'], observed)
if is_resume:
    first = json.loads(journal_path.read_text().splitlines()[0])
    assert first == {'state': 'prepared', 'approval': approval_ref, 'stage': stage_ref}


def journal(row):
    with journal_path.open('a') as file:
        file.write(json.dumps(row, sort_keys=True) + '\n')
        file.flush()
        os.fsync(file.fileno())
    sync_parent(journal_path)


if not is_resume:
    journal({'state': 'prepared', 'approval': approval_ref, 'stage': stage_ref})
observed = []
for index, row in enumerate(stage['files']):
    relative = row['live_path']
    path = ROOT / relative
    revalidate()
    loaded = exact(row['staged'])
    state = current_state(row)
    assert state in ('preimage', 'postimage'), (relative, state)
    if state == 'preimage':
        temporary = HERE / 'prepared' / str(index)
        temporary.parent.mkdir(exist_ok=True)
        if temporary.exists():
            assert ref(temporary)['sha256'] == row['staged']['sha256'] and mode(temporary) == row['target_mode']
        else:
            fd = os.open(temporary, os.O_WRONLY | os.O_NOFOLLOW | os.O_EXCL | os.O_CREAT, row['target_mode'])
            with os.fdopen(fd, 'wb') as writer:
                writer.write(loaded.read_bytes())
                writer.flush()
                os.fchmod(writer.fileno(), row['target_mode'])
                os.fsync(writer.fileno())
        assert temporary.stat().st_dev == path.parent.stat().st_dev
        assert current_state(row) == 'preimage'
        if row['expected'] == 'absent':
            os.link(temporary, path)
            temporary.unlink()
        else:
            os.replace(temporary, path)
        sync_parent(path)
    assert current_state(row) == 'postimage'
    item = {'ref': ref(path), 'mode': mode(path), 'observed': 'postimage'}
    journal(item)
    observed.append(item)
for pin in stage['protected_pins']:
    exact(pin)
receipt = {'state': 'installed_read_back', 'task': stage['task'], 'execution': stage['execution'],
           'generation': stage['generation'], 'assignment': stage['assignment'], 'revision': revision,
           'approval': approval_ref, 'stage': stage_ref, 'targets': observed}
path = HERE / 'adoption-readback.json'
with path.open('x') as out:
    out.write(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
    out.flush()
    os.fsync(out.fileno())
sync_parent(path)
print(json.dumps(ref(path), sort_keys=True))
