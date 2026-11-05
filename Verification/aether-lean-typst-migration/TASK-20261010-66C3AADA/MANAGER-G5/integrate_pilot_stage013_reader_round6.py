"""Serial current pilot integration after exact final inspection and native stop."""
from team import *
import argparse
import time

parser = argparse.ArgumentParser()
parser.add_argument('--inspection-sha256', required=True)
parser.add_argument('--task-revision', required=True, type=int)
args = parser.parse_args()
s = state()
assert s['revision'] == args.task_revision and s['status'] == 'open'
a = s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert a['state'] == 'active' and a['round'] == 6
ir = ref(BASE / 'pilot-stage013-manager-inspection-reader-round6.json')
assert ir['sha256'] == args.inspection_sha256
inspection = json.loads((ROOT / ir['path']).read_bytes())
assert inspection['status'] == 'six_criterion_pilot_inspection_passed_pending_canonical_verification'
hr = inspection['handoff']
h = json.loads((ROOT / hr['path']).read_bytes())
terminal_ref = inspection['actual_terminal_observation']
terminal = json.loads((ROOT / terminal_ref['path']).read_bytes())
assert terminal['handoff'] == hr and terminal['handoff_writer_exit_code'] == 0
assert terminal['remaining_owned_helpers'] == []
assert terminal['native_id'] == a['native_id'] == '/root/migration_manager_g5/pilot_delivery'
inventory_ref = inspection['reference_check']['inventory']
assert ref(inventory_ref['path']) == inventory_ref
inventory = json.loads((ROOT/inventory_ref['path']).read_bytes())
assert inventory['count'] == inspection['reference_check']['unique_refs'] == len(inventory['references'])
assert inventory['bytes'] == inspection['reference_check']['bytes']
for row in [ir, hr, terminal_ref, inventory_ref, *inventory['references']]:
    assert ref(row['path']) == row, row
assert h['all_six_criteria_supported'] and len(h['criteria']) == 6
assert [x['criterion'] for x in h['criteria']] == s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
policy = artifact_ref('G5-POLICY-PILOT-DELIVERY')


def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)


def board(command, label, payload=None, unread=False):
    prefix = [PYTHON, '-B', '.agents/skills/collaborate/scripts/collaborate.py',
            '--project-root', str(ROOT), '--task-path', str((TASKDIR / 'task.json').relative_to(ROOT)),
            '--assignment', 'MANAGER-G5', '--actor', '/root/migration_manager_g5',
            '--execution', 'EXEC-LEAN-TYPST-20261010', '--generation', '5',
            '--policy-path', policy['path'], '--policy-sha256', policy['sha256'], command]
    if payload is not None:
        pr = keep(label + '-input.json', payload)
        prefix += ['--payload-file', pr['path']]
    offset = 0
    items = []
    pages = []
    while True:
        argv = prefix + ((['--unread'] if unread else []) + ['--items', '20', '--offset', str(offset)] if command == 'digest' else [])
        start = time.monotonic()
        result = subprocess.run(argv, capture_output=True, text=True)
        process = keep(label + '-execution-page' + str(offset) + '.json', {
            'argv': argv, 'returncode': result.returncode, 'stdout': result.stdout,
            'stderr': result.stderr, 'seconds': time.monotonic() - start})
        assert result.returncode == 0 and not result.stderr, label
        value = json.loads(result.stdout)
        page = keep(label + '-page' + str(offset) + '.json', value)
        pages.append({'page': page, 'process': process})
        if command != 'digest':
            break
        items += value['items']
        if value['remaining'] == 0:
            break
        assert value['returned'] > 0
        offset += value['returned']
    if command == 'digest':
        assert len(items) == value['total']
        value = dict(value, items=items, offset=0, returned=len(items), remaining=0, pages=pages)
    return value, keep(label + '.json', value)


# Inspect the current digest directly; an empty unread view is valid, not a missing-history gate.
digest, digest_ref = board('digest', 'pilot-r6-final-manager-current-digest', unread=False)
assert digest['remaining'] == 0 and len(digest['items']) == 1
item = digest['items'][0]
assert item['message']['message_id'] == 'G5-PILOT-DELIVERY.apa_particle_pilot01'
assert ref(item['source']['path']) == item['source']
assert item['source']['sha256'] == 'da00dd9c8dc3633657dc3e21fd17b9eb6957bfc6b2011e5aac971cc0760cc374'
rows = copy.deepcopy(json.loads((BASE / 'pilot-stage012-manager-assess-reader-round6.json').read_bytes())['assessments'])
for row in rows:
    row['evidence'] += [ir, hr]
    row['reason'] = (
        'The exact current PUBLICATION-INPUTS R7 correction remains unchanged. The actual scientific pilot pages retain '
        'the corrected van Elst citation/reference and preserved credit. Genuine scientific promotion and separate final '
        'freshness now passed; the incomplete note remains a research draft. The original failed attempt and uncertain '
        'notification transport remain historical, without a fabricated worker receipt or new source correction.')
assessment, ar = board('assess', 'pilot-r6-final-manager-assessment', {
    'subtask': 'PILOT-DELIVERY', 'assessments': rows})
assert assessment['eligible'] and not assessment['pending']
snapshot, snapshot_receipt = board('snapshot', 'pilot-r6-final-manager-snapshot', {
    'operation_id': 'pilot_stage013_final_r6', 'selected_ids': [item['message']['message_id']]})
assert set(snapshot) == {'path', 'sha256'} and ref(snapshot['path']) == snapshot
snapshot_ref = snapshot
assert snapshot_ref == ref(BASE / 'boards/PILOT-DELIVERY/collaboration/snapshots/pilot_stage013_final_r6.json')


def commit(kind, data, label, summary):
    before = state()['revision']
    spec = keep(label + '-spec.json', {
        'label': label, 'kind': kind, 'data': data, 'summary': summary,
        'evidence': [ir['path'] + ' SHA256 ' + ir['sha256'],
                     hr['path'] + ' SHA256 ' + hr['sha256']],
        'current_summary': 'Current original012/013 pilot evidence is being integrated after genuine scientific delivery, final freshness and observed native completion. All 33 requirements, 34 units and nine papers remain in scope.',
        'next_step': 'Finish serial current pilot verification and append observed original013 renewal evidence without lifecycle replay; original015 stays active and affected original014 team renewal follows.'
    })
    argv = [PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'), spec['path']]
    started = time.monotonic()
    result = subprocess.run(argv, capture_output=True, text=True)
    keep(label + '-wrapper-return.json', {
        'argv': argv, 'returncode': result.returncode, 'stdout': result.stdout,
        'stderr': result.stderr, 'seconds': time.monotonic() - started})
    assert result.returncode == 0, label
    assert state()['revision'] == before + 1
    print(json.dumps({'kind': kind, 'revision': before + 1, 'actual_helper_exit_code': result.returncode}), flush=True)


checks = [ir, terminal_ref, ar, snapshot_ref, *h['evidence']]
# Large raw admission captures remain transitively bound through the inspected
# immutable handoff and bounded checks, within the unchanged evidence-file cap.
assert len(checks) <= 200
for row in checks:
    assert (ROOT / row['path']).stat().st_size <= 250_000, row

commit('assignment.observe', {'assignment_id': 'G5-PILOT-DELIVERY',
       'receipt': terminal['receipt'], 'changes': h['changes']},
       'pilot-r6-final-stop', 'Recorded the actual completed pilot native, exact changes and successful terminal helper receipts.')
assert ref(hr['path']) == hr
commit('artifact.register', {'artifact_id': 'G5-PILOT-DELIVERY-R6-RESULT',
       'assignment_id': 'G5-PILOT-DELIVERY', 'source_path': hr['path']},
       'pilot-r6-final-artifact', 'Registered the exact six-criterion round6 pilot handoff with its genuine worker attribution.')
registered = artifact_ref('G5-PILOT-DELIVERY-R6-RESULT')
assert registered['sha256'] == hr['sha256'] and (ROOT / registered['path']).read_bytes() == (ROOT / hr['path']).read_bytes()
commit('artifact.register', {'artifact_id': 'G5-PILOT-DELIVERY-FINAL-SNAPSHOT-R6',
       'assignment_id': 'MANAGER-G5', 'source_path': snapshot_ref['path']},
       'pilot-r6-final-snapshot', 'Registered the exact final collaboration snapshot and current manager disposition.')
a = state()['orchestration']['assignments']['G5-PILOT-DELIVERY']
commit('result.record', {'result_id': 'G5-RESULT-PILOT-DELIVERY-R6',
       'assignment_id': 'G5-PILOT-DELIVERY', 'acceptance_id': None,
       'baseline': a['baseline'], 'round': a['round'],
       'artifact_ids': ['G5-PILOT-DELIVERY-R6-RESULT'], 'changes': h['changes'],
       'checks': checks, 'limitations': h['limits'] + [
           'Actual pure build/promotion/freshness wrapper times retain their own measured scope, separate from native operation limits. The incomplete note remains unproved and no later corpus/Foundation unit is discharged.']},
       'pilot-r6-final-result', 'Recorded performed current pilot delivery, preserved history, actual checks and full remaining scope.')
commit('subtask.verify', {'subtask_id': 'PILOT-DELIVERY',
       'baseline': a['baseline'], 'round': a['round'],
       'result_id': 'G5-RESULT-PILOT-DELIVERY-R6', 'acceptance_id': None,
       'artifacts': ['G5-PILOT-DELIVERY-R6-RESULT', 'G5-PILOT-DELIVERY-FINAL-SNAPSHOT-R6'],
       'criteria': [{'criterion': row['criterion'], 'evidence': row['finding']}
                    for row in inspection['criteria']],
       'inspection': [ir, hr, terminal_ref, ar, snapshot_ref]},
       'pilot-r6-final-verify', 'Verified all six original pilot criteria from exact current owner evidence and direct manager inspection.')
print(json.dumps({'task_revision': state()['revision'], 'inspection': ir,
                  'assessment': ar, 'snapshot': snapshot_ref,
                  'next': 'Observe this integration wrapper terminal, append current original013 evidence while preserving completed012/013/014 and active015, then prepare affected same-corpus renewal.'}), flush=True)
