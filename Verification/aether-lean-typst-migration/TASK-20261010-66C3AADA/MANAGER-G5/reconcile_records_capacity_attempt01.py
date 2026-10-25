"""Exact terminal records inspection and compact ordinary owner bookkeeping."""
from team import *

w = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-RECORDS/round4/'
assert state()['revision'] == 606
r = json.loads((ROOT / (w + 'result.json')).read_bytes())
leaf = json.loads((ROOT / (w + 'result-leaf.json')).read_bytes())
assert ref(w + 'result.json')['sha256'] == '895e49f58f38e05c61f06b31bac24d5e87ea5d7bb471dea1a7f7232491d13b9a'
assert ref(w + 'result-leaf.json')['sha256'] == 'e4ed2fa7be5ac379c319f4140bfa984193a4f582fd90eba4aa0753e4f14c7937'
assert len((ROOT / (w + 'result-leaf.json')).read_bytes()) <= 2000
refs = {}
def collect(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            refs[value['path']] = value
        else:
            for item in value.values(): collect(item)
    elif isinstance(value, list):
        for item in value: collect(item)
for obj in [r, leaf, *[json.loads((ROOT / (w + name + '.json')).read_bytes()) for name in ('criteria','preservation-and-scope','retained-evidence','owner-checks')]]:
    collect(obj)
total = 0
for raw, expected in refs.items():
    assert ref(raw) == expected, raw
    total += (ROOT / raw).stat().st_size
assert [x['criterion'] for x in r['criteria']] == state()['orchestration']['subtasks']['RECORDS-ADMISSION']['baseline']['criteria']
assert all(x['status'] == 'passed_for_pure_records_scope' for x in r['criteria'])
digest = json.loads((BASE / 'records-capacity-manager-digest.json').read_bytes())
assert digest['remaining'] == 0 and len(digest['items']) == 1
message = digest['items'][0]['message']
assert json.loads((ROOT / digest['items'][0]['source']['path']).read_bytes())['payload'] == message
snapshot = collab('G5-POLICY-RECORDS-ADMISSION', 'snapshot', {'operation_id':'records_capacity_r4_review','selected_ids':[message['message_id']]})
save('records-capacity-snapshot-receipt.json', snapshot)
sp = str((BASE / 'boards/RECORDS-ADMISSION/collaboration/snapshots/records_capacity_r4_review.json').relative_to(ROOT))
inspection = dict(status='passed', result=ref(w+'result.json'), leaf=ref(w+'result-leaf.json'),
    verified_references=list(refs.values()), reference_count=len(refs), reference_bytes=total,
    criteria=r['criteria'], snapshot=ref(sp),
    independent_inspection='Manager read complete result/leaf, adopt.py, verify.py, current owner observations, preservation, pure-test output and retained failure attribution. Exact sources equal reviewed postimages. Root independently inspected same implementation and64 refs without mismatch.',
    native_observation='Actual collaboration.list_agents path-filter returned records_revalidation completed, full result/leaf hashes, writes stopped and all owned shells exited. This is a new terminal observation, not inferred from Task state.',
    limits=r['limits'],
    preserved_manager_failure='First digest requested50 items and was rejected COLLAB_BOUND without mutation. Default20-item query returned complete one-message coverage. No policy change.',
    source_boundary='Only two records readers adopted. Old runner adjacent source_records pin remains intentionally stale; Native owner must adopt and qualify before native work. No native reruns by manager.')
ir = ref(save('records-capacity-inspection.json', inspection))

def bounded_event(kind, data):
    before = (TASKDIR/'task.json').stat().st_size
    payload_bytes = len(json.dumps(data, separators=(',',':'), ensure_ascii=False).encode())
    assert before + payload_bytes * 2 + 1600 < 2000000, (kind,before,payload_bytes)
    result = event(kind,data,evidence=['Exact current records result and manager inspection; no native execution.'])
    save('records-capacity-'+str(state()['revision'])+'-receipt.json',result)
    after = (TASKDIR/'task.json').stat().st_size
    assert after < 2000000
    print(json.dumps({'revision':state()['revision'],'bytes':after,'growth':after-before}),flush=True)

bounded_event('assignment.observe',dict(assignment_id='G5-RECORDS',receipt=dict(tool='collaboration.list_agents',result={'agents':[{'agent_name':r['native_id'],'agent_status':'completed'}]},evidence='Actual native completion; result895e49f5, leaf e4ed2fa7; writes and shells stopped.'),changes=leaf['changes']))
bounded_event('artifact.register',dict(artifact_id='G5-RECORDS-CAPACITY-RESULT',assignment_id='G5-RECORDS',source_path=w+'result-leaf.json'))
bounded_event('artifact.register',dict(artifact_id='G5-RECORDS-CAPACITY-SNAPSHOT',assignment_id='MANAGER-G5',source_path=sp))
bounded_event('result.record',dict(result_id='G5-RESULT-RECORDS-CAPACITY',assignment_id='G5-RECORDS',baseline=r['baseline']['sha256'],round=4,acceptance_id=None,artifact_ids=['G5-RECORDS-CAPACITY-RESULT'],changes=leaf['changes'],checks=[ir],limitations=['Pure records scope; retained fixture failures and separate native qualification gap remain explicit in full result.']))
bounded_event('subtask.verify',dict(subtask_id='RECORDS-ADMISSION',baseline=r['baseline']['sha256'],round=4,result_id='G5-RESULT-RECORDS-CAPACITY',acceptance_id=None,artifacts=['G5-RECORDS-CAPACITY-RESULT','G5-RECORDS-CAPACITY-SNAPSHOT'],criteria=[dict(criterion=x['criterion'],evidence='Current exact owner result and independent inspection substantiate this criterion; full attribution and limits retained.') for x in r['criteria']],inspection=[ir]))
rows = [dict(message_id=message['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='RECORDS-ADMISSION',evidence=[ir],reason='Exact two-file records adoption and all six pure criteria verified; separate Native owner retains the runner pin and operational qualification gate.') for target in message['targets']]
assessment = collab('G5-POLICY-RECORDS-ADMISSION','assess',dict(subtask='RECORDS-ADMISSION',assessments=rows))
save('records-capacity-manager-assessment.json',assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision':state()['revision'],'bytes':(TASKDIR/'task.json').stat().st_size,'inspection':ir,'eligible':True}),flush=True)
