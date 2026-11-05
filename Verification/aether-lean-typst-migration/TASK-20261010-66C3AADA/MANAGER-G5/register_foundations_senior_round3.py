"""Conditional serial senior registration; exact final inspection is required."""
from operate import *
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--inspection-sha256', required=True)
args = parser.parse_args()
inspection_ref = ref(BASE / 'foundations-manager-SEN-round3-inspection.json')
assert inspection_ref['sha256'] == args.inspection_sha256
inspection = json.loads((ROOT / inspection_ref['path']).read_bytes())
assert inspection['status'] == 'passed_for_current_proposal_acceptance_only'
source = inspection['handoff']
assert ref(source['path']) == source
assert source['path'].startswith(str((TASKDIR / 'artifacts/orchestration/work/G5-FOUNDATIONS-SEN/round3').relative_to(ROOT)) + '/')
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
a = o['assignments']['G5-FOUNDATIONS-SEN']
assert a['state'] == 'active' and a['round'] == 3
assert a['native_id'] == '/root/migration_manager_g5/foundations_senior'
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
st = owner.current_subtask(o, 'FOUNDATIONS', s, ROOT, TASKDIR)
candidates = owner.candidate_set(o, 'FOUNDATIONS', s, ROOT, TASKDIR)
reviews = owner.review_set(o, 'FOUNDATIONS', candidates, ROOT, TASKDIR)
assert st['round'] == 3 and not st['active_conflicts']
assert candidates == ['G5-CANDIDATE-FOUNDATIONS-A-R3','G5-CANDIDATE-FOUNDATIONS-B-R3']
assert reviews == ['G5-REVIEW-FOUNDATIONS-A-R3','G5-REVIEW-FOUNDATIONS-B-R3']
for side in ('A','B'):
    assert final['current_candidates'][side] == ref(TASKDIR / ('artifacts/orchestration/G5-FOUNDATIONS-'+side+'-R3-CANDIDATE.json'))
    assert final['current_mapped_reviews'][side] == ref(TASKDIR / ('artifacts/orchestration/G5-FOUNDATIONS-R'+side+'-R3-REVIEW.json'))
assert ref(final['contract']['path']) == final['contract']
contract = json.loads((ROOT / final['contract']['path']).read_bytes())
assert ref(contract['baseline']['path']) == contract['baseline']
assert contract['baseline']['sha256'] == st['digest']
assert contract['criteria'] == st['baseline']['criteria']
assert [r['criterion'] for r in final['criteria_proposal_assessment']] == st['baseline']['criteria']
assert all(r['status']=='passed_at_proposal_scope' for r in final['criteria_proposal_assessment'])
assert final['selected_implementer_contract'] == inspection['selected_contract']
assert final['target_premise_addendum'] == inspection['target_premise']
assert final['synthesis_id'] == 'G5-SYNTHESIS-FOUNDATIONS-R3'
dispositions = inspection['canonical_dispositions']
assert set(dispositions) == {'retained', 'omitted', 'differences', 'assumptions', 'interfaces', 'requirements', 'risks', 'verification', 'unresolved'}
# This installed field concerns unresolved core commitments, not properly retained individual mathematical obligations.
# Exact unclosed proof/definition/model/library duties and original arguments remain in the inspected proposal and dispositions.
assert dispositions['unresolved'] == []
artifact_id = 'G5-FOUNDATIONS-SEN-R3-SYNTHESIS'
steps = [
    ('observe-SEN-r3', 'assignment.observe', {'assignment_id':'G5-FOUNDATIONS-SEN', 'receipt':receipt, 'changes':[source,inspection_ref,terminal_ref]}),
    ('artifact-SEN-r3', 'artifact.register', {'artifact_id':artifact_id, 'assignment_id':'G5-FOUNDATIONS-SEN', 'source_path':source['path']}),
    ('synthesis-SEN-r3', 'synthesis.record', {'synthesis_id':final['synthesis_id'], 'assignment_id':'G5-FOUNDATIONS-SEN', 'candidate_ids':candidates, 'review_ids':reviews, 'baseline':st['digest'], 'round':3, 'artifact_id':artifact_id, 'dispositions':dispositions, 'resolved_conflicts':[]}),
]
for _, kind, data in steps:
    owner.validate_event_data(kind, data)
assert ref(TASKDIR / 'task.json') == inspection['task']
for label, kind, data in steps:
    before = state()['revision']
    request = BASE / ('foundations-' + label + '-request.json')
    spec = {'label':'foundations-round3-'+label, 'kind':kind, 'data':data,
            'summary':'Reconcile and register the exact completed foundations round3 senior synthesis.',
            'evidence':['Exact full final inspection ' + inspection_ref['path'] + ' SHA256 ' + inspection_ref['sha256'],
                        'Both current mapped passes, all three original criteria, complete source/obligation/contribution dispositions and every attributable exposure limitation remain explicit; actual writer/native stop and current draft delivery inspected.'],
            'current_summary':'Original015 foundations round3 continues under sole MANAGER-G5; all 33 requirements, 34 units and nine papers remain.',
            'next_step':'After actual registration terminal, inspect current collaboration/material disposition and accept the exact coherent proposal through the owner helper; distinct separate implementer remains unassigned until actual acceptance and independent target/operative trust preparation where required.'}
    with request.open('x') as f:
        json.dump(spec, f, indent=2)
        f.write('\n')
    run = subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(request.relative_to(ROOT))], capture_output=True, text=True)
    raw = BASE / ('foundations-' + label + '-wrapper-return.json')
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
print(json.dumps({'revision':state()['revision'],'scope':'Current synthesis registered only; no manager acceptance, independent target approval, implementation, original015 or full-plan completion.'}),flush=True)
