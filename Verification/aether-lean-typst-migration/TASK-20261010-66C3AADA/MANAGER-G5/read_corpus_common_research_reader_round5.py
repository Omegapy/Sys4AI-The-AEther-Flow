"""One genuine public Research observation, attributed to the current manager."""
from operate import *
import datetime
import os
import time
import traceback

OUT = BASE / 'corpus-reader-round5-common-reader'
operation = json.loads((OUT / 'operation.json').read_bytes())
release = json.loads((OUT / 'release.json').read_bytes())
assert release['operation'] == ref(OUT / 'operation.json')
assert operation['driver'] == ref(pathlib.Path(__file__).resolve())
assert release['status'] == 'released_after_current_checkpoint_content_inspection'
binding = operation['binding']
sys.path.insert(0, str(ROOT / '.agents/skills/collaborate/scripts'))
sys.path.insert(0, str(ROOT / 'tools/physics'))
from collaboration_task import Context
from source_records import sha
import records_v2

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def identities():
    total = 0; count = 0
    for shard in operation['immutable_identity_shards']:
        assert ref(shard['path']) == shard
        rows = json.loads((ROOT / shard['path']).read_bytes())
        for row in rows:
            path = ROOT / row['path']
            assert not path.is_symlink()
            assert path.resolve().is_relative_to(ROOT) or row['path'] == '/usr/bin/sandbox-exec'
            assert sha(path) == row['sha256'], row
            total += path.stat().st_size; count += 1
    assert count == operation['identity_count']
    return {'refs': count, 'bytes': total, 'mismatches': []}

record = {'kind': operation['kind'], 'binding': binding, 'started_at': now(),
          'pid': os.getpid(), 'argv': sys.argv, 'cwd': str(ROOT),
          'operation_manifest': ref(OUT / 'operation.json'),
          'release': ref(OUT / 'release.json'),
          'operation': operation['operation'], 'arguments': operation['arguments'],
          'native_jobs_requested': 0, 'status': 'running'}
print(json.dumps({'pid': os.getpid(), 'status': 'checking_current_manager_and_exact_identities'}), flush=True)
started = time.monotonic(); code = 0
try:
    context = Context(ROOT, binding['task_path'], binding['assignment'], binding['actor'],
                      binding['execution'], binding['generation'], operation['policy'])
    context.writable(str(OUT.relative_to(ROOT)))
    assert context.task['revision'] == operation['observed_task_revision']
    assert context.task_sha256 == release['task_sha256']
    record['pre_identity_check'] = identities()
    for row in operation['root_manifests']: assert ref(row['path']) == row
    print(json.dumps({'pid': os.getpid(), 'status': 'inside_original_public_records_v2_validate'}), flush=True)
    start = time.monotonic()
    record['result'] = records_v2.validate(operation['arguments'])
    record['public_call_seconds'] = time.monotonic() - start
    assert record['result']['status'] == 'valid_source_linked_records'
    assert record['result']['schema_version'] == 2
    record['post_identity_check'] = identities()
    assert record['pre_identity_check'] == record['post_identity_check']
    context.current()
    record['status'] = 'passed'
except Exception:
    code = 1; record['status'] = 'failed'; record['traceback'] = traceback.format_exc()
record.update(completed_at=now(), exit_code=code, wrapper_seconds=time.monotonic() - started)
path = OUT / 'result.json'
with path.open('x') as stream:
    json.dump(record, stream, indent=2); stream.write('\n')
print(json.dumps({'result': ref(path), 'status': record['status'], 'exit_code': code}), flush=True)
sys.exit(code)
