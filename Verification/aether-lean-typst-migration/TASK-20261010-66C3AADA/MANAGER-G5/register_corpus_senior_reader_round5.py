"""Conditional serial senior registration; exact final inspection is required."""
from operate import *
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--inspection-sha256', required=True)
args = parser.parse_args()
inspection_ref = ref(BASE / 'corpus-manager-SEN-reader-round5-inspection.json')
assert inspection_ref['sha256'] == args.inspection_sha256
inspection = json.loads((ROOT / inspection_ref['path']).read_bytes())
assert inspection['status'] == 'passed_for_current_proposal_acceptance_only'
source = inspection['handoff']
assert ref(source['path']) == source
assert source['path'].startswith(str((TASKDIR / 'artifacts/orchestration/work/G5-CORPUS-SEN/round5').relative_to(ROOT)) + '/')
final = json.loads((ROOT / source['path']).read_bytes())
terminal_ref = inspection['terminal_observation']
assert ref(terminal_ref['path']) == terminal_ref
terminal = json.loads((ROOT / terminal_ref['path']).read_bytes())
assert terminal['writer_terminal']['exit_code'] == 0
assert inspection['owned_processes_stopped'] is True
assert inspection['all_selected_pages_inspected'] is True
s = state()
assert s['revision'] == inspection['task_revision']
assert ref(TASKDIR / 'task.json') == inspection['task']
o = s['orchestration']
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
a = o['assignments']['G5-CORPUS-SEN']
assert a['state'] == 'active' and a['round'] == 5
assert a['native_id'] == '/root/migration_manager_g5/corpus_senior'
receipt = terminal['receipt']
assert receipt['tool'] == 'collaboration.list_agents'
native = [r for r in receipt['result']['agents'] if r['agent_name'] == a['native_id']]
assert len(native) == 1 and isinstance(native[0]['agent_status'], dict)
assert set(native[0]['agent_status']) == {'completed'}
assert str(ROOT / source['path']) in native[0]['agent_status']['completed']
assert terminal['source'] == source
assert terminal['owner_completion_message']['artifact'] == source
assert terminal['owner_completion_message']['terminal_chunk'] == terminal['writer_terminal']['chunk_id']
assert terminal['owner_completion_message']['exit_code'] == terminal['writer_terminal']['exit_code'] == 0
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
st = owner.current_subtask(o, 'CORPUS-INVENTORY', s, ROOT, TASKDIR)
candidates = owner.candidate_set(o, 'CORPUS-INVENTORY', s, ROOT, TASKDIR)
reviews = owner.review_set(o, 'CORPUS-INVENTORY', candidates, ROOT, TASKDIR)
assert st['round'] == 5 and not st['active_conflicts']
assert set(candidates) == set(final['candidate_ids'])
assert set(reviews) == set(final['review_ids'])
assert final['baseline']['sha256'] == st['digest']
assert [r['criterion'] for r in final['criteria']] == st['baseline']['criteria']
assert final['synthesis_id'] == 'G5-SYNTHESIS-CORPUS-R5'
dispositions = inspection['canonical_dispositions']
assert set(dispositions) == {'retained', 'omitted', 'differences', 'assumptions', 'interfaces', 'requirements', 'risks', 'verification', 'unresolved'}
assert dispositions['unresolved'] == []
artifact_id = 'G5-CORPUS-SEN-R5-SYNTHESIS'
steps = [
    ('observe-SEN-reader-r5', 'assignment.observe', {'assignment_id':'G5-CORPUS-SEN', 'receipt':receipt, 'changes':[source,inspection_ref,terminal_ref]}),
    ('artifact-SEN-reader-r5', 'artifact.register', {'artifact_id':artifact_id, 'assignment_id':'G5-CORPUS-SEN', 'source_path':source['path']}),
    ('synthesis-SEN-reader-r5', 'synthesis.record', {'synthesis_id':final['synthesis_id'], 'assignment_id':'G5-CORPUS-SEN', 'candidate_ids':candidates, 'review_ids':reviews, 'baseline':st['digest'], 'round':5, 'artifact_id':artifact_id, 'dispositions':dispositions, 'resolved_conflicts':[]}),
]
for label, kind, data in steps:
    before = state()['revision']
    assert ref(source['path']) == source
    if kind == 'synthesis.record':
        canonical = TASKDIR / ('artifacts/orchestration/' + artifact_id + '.json')
        assert ref(canonical)['sha256'] == source['sha256'] and canonical.read_bytes() == (ROOT/source['path']).read_bytes()
    request = BASE / ('corpus-' + label + '-request.json')
    spec = {'label':label, 'kind':kind, 'data':data,
            'summary':'Reconcile and register the exact completed corpus round5 senior synthesis.',
            'evidence':['Exact full final inspection ' + inspection_ref['path'] + ' SHA256 ' + inspection_ref['sha256'],
                        'Both current mapped passes, all three original criteria, complete material dispositions and three distinct exposure limitations remain attributable; actual writer/native stop and current draft delivery inspected.'],
            'current_summary':'Original014 corpus round5 continues under sole MANAGER-G5; all 33 requirements, 34 units and nine papers remain.',
            'next_step':'After actual registration terminal, inspect current collaboration/material disposition and accept the exact coherent proposal through the owner helper; same separate implementer remains unawakened.'}
    with request.open('x') as f:
        json.dump(spec, f, indent=2)
        f.write('\n')
    run = subprocess.run([PYTHON,'-B','-u',str(BASE/'corpus_event.py'),str(request.relative_to(ROOT))], capture_output=True, text=True)
    raw = BASE / ('corpus-' + label + '-wrapper-return.json')
    with raw.open('x') as f:
        json.dump({'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr}, f, indent=2)
        f.write('\n')
    print(run.stdout, run.stderr, flush=True)
    assert run.returncode == 0, str(raw)
    assert state()['revision'] == before + 1
    if kind == 'artifact.register':
        canonical = TASKDIR / ('artifacts/orchestration/' + artifact_id + '.json')
        assert ref(canonical)['sha256'] == source['sha256']
        assert canonical.read_bytes() == (ROOT / source['path']).read_bytes()
print(json.dumps({'revision':state()['revision'],'scope':'Current synthesis registered only; no manager acceptance, implementation, original014 or full-plan completion.'}),flush=True)
