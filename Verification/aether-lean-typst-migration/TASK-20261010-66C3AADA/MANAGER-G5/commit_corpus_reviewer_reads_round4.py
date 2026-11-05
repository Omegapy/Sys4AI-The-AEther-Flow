"""Commit two actual mapped read acknowledgements through serial public events."""
from team import *
import time

assert state()['revision'] == 1354
for offset, slot in enumerate(('RA', 'RB')):
    assert state()['revision'] == 1354 + offset
    spec = BASE / ('corpus-' + slot + '-round4-reads-spec.json')
    argv = [PYTHON, '-B', str(BASE / 'native_reader_event.py'), str(spec)]
    started = time.monotonic()
    result = subprocess.run(argv, capture_output=True, text=True)
    path = BASE / ('corpus-' + slot + '-round4-reads-outer-return.json')
    with path.open('x') as stream:
        json.dump({'argv': argv, 'returncode': result.returncode,
                   'duration_seconds': time.monotonic() - started,
                   'stdout': result.stdout, 'stderr': result.stderr}, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'slot': slot, 'returncode': result.returncode,
                      'revision': state()['revision'], 'outer': ref(path)}), flush=True)
    assert result.returncode == 0, result.stdout or result.stderr
    assert state()['revision'] == 1355 + offset
print(json.dumps({'status': 'both_actual_current_reads_recorded', 'revision': 1356,
                  'substantive_release': False}), flush=True)
