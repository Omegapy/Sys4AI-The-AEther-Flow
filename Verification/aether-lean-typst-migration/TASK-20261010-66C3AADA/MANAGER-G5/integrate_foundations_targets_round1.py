"""Missing serial target registration and preparation verification after actual stop."""
from operate import *
import time
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner


def keep(name, value):
    p = BASE / name
    with p.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(p)


def load(reference):
    assert ref(reference['path']) == reference
    return json.loads((ROOT / reference['path']).read_bytes())


s = state()
assert s['revision'] == 1417 and s['orchestration']['stage'] == 'active'
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
a = s['orchestration']['assignments']['G5-FOUNDATIONS-TARGETS']
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/foundations_targets'
inspection_ref = ref(BASE / 'foundations-target-r1-final-manager-inspection-v2.json')
assert inspection_ref['sha256'] == 'dd818d22a061675a185ca120cd87c6a69b157e30a55c4d4b3ab83cb4fdc860f5'
inspection = load(inspection_ref)
assert inspection['status'] == 'passed_exact_target_preparation_pending_manager_adoption'
adoption_ref = ref(BASE / 'foundations-target-r1-manager-adoption.json')
assert adoption_ref['sha256'] == '8a6bec7a7b8be198468934a5ba3ca66c61fe42a9e486e4e7ac8a755ad89a5ffb'
adoption = load(adoption_ref)
assert adoption['task_revision'] == 1417 and adoption['manager_inspection'] == inspection_ref
assert adoption['native_calls'] == 0 and len(adoption['decisions']) == 3
assert [(r['component'], r['declaration_kind']) for r in adoption['decisions']] == [
    ('logic', 'theorem'), ('logic', 'mixed_statement'), ('decomposition', 'theorem')]
adoption_terminal = ref(BASE / 'foundations-target-r1-manager-adoption-terminal.json')
assert adoption_terminal['sha256'] == '43c33c6582659e6a3b5df3e0d2089cecbc643199d1442d68f741d9ab5d83218c'
terminal = load(adoption_terminal)
assert terminal['actual_outer'] == {'session_id': 75316, 'launch_chunk': 'a3aba0',
                                    'terminal_chunk': 'a16b94', 'exit_code': 0}
assert terminal['adoption'] == adoption_ref
result = load(inspection['result'])
baseline = s['orchestration']['subtasks']['FOUNDATIONS-TARGETS']['digest']
assert baseline == inspection['assignment_baseline'] == a['baseline']

policy = TASKDIR / 'artifacts/orchestration/G5-POLICY-FOUNDATIONS-TARGETS.json'
prefix = [PYTHON, '-B', '-u', '.agents/skills/collaborate/scripts/collaborate.py',
          '--project-root', str(ROOT), '--task-path', str((TASKDIR / 'task.json').relative_to(ROOT)),
          '--assignment', 'MANAGER-G5', '--actor', '/root/migration_manager_g5',
          '--execution', 'EXEC-LEAN-TYPST-20261010', '--generation', '5',
          '--policy-path', str(policy.relative_to(ROOT)), '--policy-sha256', ref(policy)['sha256']]


def board(label, argv):
    started = time.monotonic()
    run = subprocess.run(prefix + argv, capture_output=True, text=True)
    rr = keep('foundations-target-r1-manager-' + label + '-execution.json', {
        'argv': run.args, 'returncode': run.returncode, 'stdout': run.stdout,
        'stderr': run.stderr, 'seconds': time.monotonic() - started})
    assert run.returncode == 0 and run.stderr == '', rr
    return rr, json.loads(run.stdout)


pages = []
items = []
offset = 0
while True:
    process, page = board('digest-' + str(offset), [
        'digest', '--subtask', 'FOUNDATIONS-TARGETS', '--items', '20', '--offset', str(offset)])
    pages.append({'process': process, 'value': page})
    items.extend(page['items'])
    if not page['remaining']:
        break
    assert page['returned'] > 0
    offset += page['returned']
digest_ref = keep('foundations-target-r1-manager-final-digest.json', {
    'pages': pages, 'items': items, 'remaining': 0, 'total': len(items)})
assert items == [], 'Read and reconcile an actual nonempty board before continuing this tail.'
pending_payload = keep('foundations-target-r1-manager-pending-payload.json', {'subtask': 'FOUNDATIONS-TARGETS'})
pending_process, pending = board('pending', ['pending', '--payload-file', pending_payload['path']])
assert not pending['requests'] and pending['remaining'] == 0
snapshot_payload = keep('foundations-target-r1-manager-snapshot-payload.json', {
    'operation_id': 'foundations_target_r1_verified_preparation', 'selected_ids': []})
snapshot_process, snapshot = board('snapshot', ['snapshot', '--payload-file', snapshot_payload['path']])
assert set(snapshot) == {'path', 'sha256'} and ref(snapshot['path']) == snapshot
assert snapshot['path'].endswith('/snapshots/foundations_target_r1_verified_preparation.json')
disposition_ref = keep('foundations-target-r1-manager-final-board-disposition.json', {
    'task_revision': 1417, 'digest': digest_ref, 'pending_process': pending_process,
    'snapshot_process': snapshot_process, 'snapshot': snapshot,
    'current_material_threads': [], 'inspection': inspection_ref, 'adoption': adoption_ref,
    'source_dispositions': inspection['manager_dispositions'],
    'mixed_statement_correction': inspection['manager_assembly_disposition'],
    'limits': 'Empty current board does not erase scientific/source obligations, retained '
              'failures or exposure history. Exact manager integration dispositions and '
              'the original full scope remain preserved; no integrated proof acceptance.'})
assert state()['revision'] == 1417

criteria = [{
    'criterion': row['criterion'],
    'evidence': row['disposition'] + ' Exact final inspection and actual stopped-owner/writer '
                'evidence are retained. Genuine manager adoption fixes the two eligible '
                'environments and three targets, including the corrected mixed statement '
                'comparison context, with complete final actual/prescribed write exclusion. '
                'Individual refusals and all later implementation/scientific duties remain.',
} for row in result['criteria']]
limits = list(adoption['limitations']) + [
    'The independent worker assembly/result is preserved unchanged. Its definition-only '
    'Logic proposal is superseded for adoption by the explicit manager mixed statement '
    'target, using the same independently typed entries and no native/source replay.'
]
events = [
    ('artifact', 'artifact.register', {
        'artifact_id': 'G5-FOUNDATIONS-TARGETS-R1-RESULT',
        'assignment_id': 'G5-FOUNDATIONS-TARGETS', 'source_path': inspection['result']['path']}),
    ('snapshot', 'artifact.register', {
        'artifact_id': 'G5-FOUNDATIONS-TARGETS-R1-SNAPSHOT',
        'assignment_id': 'MANAGER-G5', 'source_path': snapshot['path']}),
    ('adoption', 'artifact.register', {
        'artifact_id': 'G5-FOUNDATIONS-TARGETS-R1-ADOPTION',
        'assignment_id': 'MANAGER-G5', 'source_path': adoption_ref['path']}),
    ('result', 'result.record', {
        'result_id': 'G5-RESULT-FOUNDATIONS-TARGETS-R1', 'assignment_id': 'G5-FOUNDATIONS-TARGETS',
        'baseline': baseline, 'round': 1, 'acceptance_id': None,
        'artifact_ids': ['G5-FOUNDATIONS-TARGETS-R1-RESULT'],
        'changes': [result['registry'], result['registry_applicability'], result['eligible_assembly']],
        'checks': [inspection_ref, inspection['terminal'], result['actual_assembly_check'],
                   result['terminal_evidence'], result['preservation'], adoption_ref,
                   adoption_terminal, disposition_ref, inspection['manager_assembly_disposition']],
        'limitations': limits}),
    ('verify', 'subtask.verify', {
        'subtask_id': 'FOUNDATIONS-TARGETS', 'baseline': baseline, 'round': 1,
        'result_id': 'G5-RESULT-FOUNDATIONS-TARGETS-R1', 'acceptance_id': None,
        'artifacts': ['G5-FOUNDATIONS-TARGETS-R1-RESULT', 'G5-FOUNDATIONS-TARGETS-R1-SNAPSHOT',
                      'G5-FOUNDATIONS-TARGETS-R1-ADOPTION'],
        'criteria': criteria,
        'inspection': [inspection_ref, adoption_ref, adoption_terminal, snapshot,
                       disposition_ref, result['actual_assembly_check'], result['terminal_evidence']]}),
]
for _, kind, data in events:
    owner.validate_event_data(kind, data)
committed = []
for label, kind, data in events:
    before = state()['revision']
    spec = {
        'label': 'foundations-target-r1-' + label, 'kind': kind, 'data': data,
        'summary': 'Record independent Foundations target round 1 ' + label +
                   ' after actual final inspection, stop and genuine scoped manager adoption.',
        'evidence': [inspection_ref['path'] + ' SHA256 ' + inspection_ref['sha256'],
                     adoption_ref['path'] + ' SHA256 ' + adoption_ref['sha256']],
        'current_summary': 'Original 015 remains active. Two eligible target environments '
                           'are prepared and approved; the separate implementer and genuine '
                           'integrated scientific/formal gates remain. All 33 requirements, '
                           '34 units, nine papers and individual unresolved obligations remain.',
        'next_step': 'Finish only missing canonical preparation records; then prepare the '
                     'first distinct original Foundations implementer with exact current '
                     'targets, closed grants, role/settings/capacity and current admission.'}
    request = keep('foundations-target-r1-' + label + '-request.json', spec)
    started = time.monotonic()
    run = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'), request['path']],
                         capture_output=True, text=True)
    rr = keep('foundations-target-r1-' + label + '-outer-return.json', {
        'argv': run.args, 'returncode': run.returncode, 'stdout': run.stdout,
        'stderr': run.stderr, 'seconds': time.monotonic() - started})
    print(json.dumps({'operation': label, 'returncode': run.returncode,
                      'return_evidence': rr, 'task_revision': state()['revision']}), flush=True)
    assert run.returncode == 0 and state()['revision'] == before + 1
    committed.append({'operation': label, 'revision': before + 1, 'return': rr})

current = state()
owner.verified_current(current['orchestration'], 'FOUNDATIONS-TARGETS', current, ROOT, TASKDIR)
for identity, original in [('G5-FOUNDATIONS-TARGETS-R1-RESULT', inspection['result']),
                           ('G5-FOUNDATIONS-TARGETS-R1-ADOPTION', adoption_ref)]:
    registered = current['orchestration']['artifacts'][identity]
    canonical = TASKDIR / registered['path']
    assert ref(canonical)['sha256'] == original['sha256']
    assert canonical.read_bytes() == (ROOT / original['path']).read_bytes()
assessment_payload = keep('foundations-target-r1-manager-assessment-payload.json', {
    'subtask': 'FOUNDATIONS-TARGETS', 'assessments': []})
assessment_process, assessment = board('assessment', ['assess', '--payload-file', assessment_payload['path']])
assert assessment['eligible'] and not assessment['pending']
outcome = keep('foundations-target-r1-canonical-integration.json', {
    'task_revision': current['revision'], 'events': committed, 'inspection': inspection_ref,
    'adoption': adoption_ref, 'snapshot': snapshot, 'board_disposition': disposition_ref,
    'assessment_process': assessment_process, 'assessment': assessment,
    'verified_current': True, 'scope': 'Independent preparation only; original 015 remains active.'})
print(json.dumps({'outcome': outcome, 'task_revision': current['revision']}), flush=True)
