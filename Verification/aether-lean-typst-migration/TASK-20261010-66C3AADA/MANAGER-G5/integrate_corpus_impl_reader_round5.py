"""Conditional serial integration from the exact manager-inspected stopped handoff."""
from team import *
import argparse
import time

parser = argparse.ArgumentParser()
parser.add_argument('--inspection-sha256', required=True)
args = parser.parse_args()
ir = ref(BASE / 'corpus-manager-IMPL-reader-round5-inspection.json')
assert ir['sha256'] == args.inspection_sha256
inspection = json.loads((ROOT / ir['path']).read_bytes())
assert inspection['status'] == 'passed' and inspection['owned_processes_stopped'] is True
s = state(); o = s['orchestration']
assert s['revision'] == inspection['task_revision'] and ref(TASKDIR / 'task.json') == inspection['task']
assert s['status'] == 'open' and o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
a = o['assignments']['G5-CORPUS-IMPL']
assert a['state'] == 'active' and a['round'] == 5 and a['native_id'] == '/root/migration_manager_g5/corpus_impl'
assert a['acceptance_id'] == 'G5-ACCEPTANCE-CORPUS-R5'
source = inspection['handoff']; term = inspection['terminal_observation']; live_map = inspection['installed_map']
for r in [source,term,live_map,*inspection['result_checks']]:
    assert ref(r['path']) == r
terminal = json.loads((ROOT / term['path']).read_bytes())
assert terminal['writer_terminal']['exit_code'] == 0
receipt = terminal['receipt']
assert receipt['tool'] == 'collaboration.list_agents'
native = next(r for r in receipt['result']['agents'] if r['agent_name'] == a['native_id'])
assert set(native['agent_status']) == {'completed'}
assert str(ROOT/source['path']) in native['agent_status']['completed']
assert terminal['source'] == source and terminal['writes_stopped']
assert terminal['manager_process_observation']['returncode'] == 1 and not terminal['manager_process_observation']['stdout']
# Actual completed prose abbreviates hashes; exact handoff identity is reopened above.
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
st = owner.current_subtask(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR)
syn = owner.acceptance_current(o,a['acceptance_id'],s,ROOT,TASKDIR)
assert syn['synthesis_id'] == 'G5-SYNTHESIS-CORPUS-R5'
assert st['round'] == 5 and [r['criterion'] for r in inspection['criteria']] == st['baseline']['criteria']
assert all(isinstance(r['evidence'],str) and r['evidence'] for r in inspection['criteria'])

def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

policy = artifact_ref('G5-POLICY-CORPUS-INVENTORY')
prefix = [PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256']]
def board(label, tail):
    run = subprocess.run(prefix+tail,capture_output=True,text=True)
    rr = keep('corpus-manager-IMPL-reader-round5-final-'+label+'.json',{'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
    assert run.returncode == 0 and not run.stderr, rr
    return json.loads(run.stdout),rr

pages = []; items = []; offset = 0
while True:
    value, page_ref = board('digest-page-' + str(offset), ['digest','--subtask','CORPUS-INVENTORY','--items','20','--offset',str(offset)])
    pages.append(page_ref); items.extend(value['items'])
    if value['remaining'] == 0: break
    assert value['returned'] > 0
    offset += value['returned']
assert len(items) == value['total']
digest = dict(value, items=items, returned=len(items), remaining=0, offset=0, pages=pages)
digest_ref = keep('corpus-manager-IMPL-reader-round5-final-digest-aggregate.json', digest)
assert len(digest['items']) <= 1
for item in digest['items']:
    message = item['message']
    assert message['message_id'] == 'G5-CORPUS-IMPL.impl_d02_status_r1' and message['version'] == 1
    assert item['source']['sha256'] == '49b03e1f2337ebfe1f1fb3bebad95bbd1bd4e84c44dc8e037079e4100041f2ac'
payload = keep('corpus-manager-IMPL-reader-round5-final-snapshot-payload.json',{'operation_id':'corpus_impl_round5_final','selected_ids':[i['message']['message_id'] for i in digest['items']]})
snapshot,snapshot_receipt_ref = board('snapshot',['snapshot','--payload-file',payload['path']])
assert set(snapshot) == {'path','sha256'} and ref(snapshot['path']) == snapshot
snapshot_ref = snapshot

def event(label,kind,data,summary):
    before = state()['revision']
    request = keep('corpus-'+label+'-request.json',{'label':label,'kind':kind,'data':data,'summary':summary,
        'evidence':[ir['path']+' SHA256 '+ir['sha256'],'Exact accepted finite map changes, current leaves/pointers, nine-document preservation and all three original criteria inspected; actual writer/native stop separately observed.','All three distinct incidents, current and historical failures/corrections, all open mathematical/specification duties and complete 33/34/nine-paper scope retained.'],
        'current_summary':'Original014 current corpus integration under sole MANAGER-G5. No expanded scientific or publication credit.',
        'next_step':'After actual integration terminal, use genuine current verification to append current original014 evidence through the Plan owner, retaining completed012/013/014 and active015; then continue affected Foundations and all later scope.'})
    run = subprocess.run([PYTHON,'-B','-u',str(BASE/'corpus_event.py'),request['path']],capture_output=True,text=True)
    rr = keep('corpus-'+label+'-wrapper.json',{'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
    print(run.stdout,run.stderr,flush=True)
    assert run.returncode == 0,rr
    assert state()['revision'] == before+1

checks = [ir,term,*inspection['result_checks'],digest_ref,snapshot_ref,snapshot_receipt_ref]
assert len(checks) <= 200 and all((ROOT/r['path']).stat().st_size <= 250000 for r in checks)

event('observe-IMPL-reader-round5','assignment.observe',{'assignment_id':'G5-CORPUS-IMPL','receipt':receipt,'changes':[source,live_map,ir,term]},'Reconcile the same actual completed implementer and exact current installed map with observed terminal writers.')
assert ref(source['path']) == source
event('artifact-IMPL-reader-round5','artifact.register',{'artifact_id':'G5-CORPUS-IMPL-R5-RESULT','assignment_id':'G5-CORPUS-IMPL','source_path':source['path']},'Register the exact immutable current implementation handoff and all preserved limits.')
canonical = TASKDIR/'artifacts/orchestration/G5-CORPUS-IMPL-R5-RESULT.json'
assert ref(canonical)['sha256'] == source['sha256'] and canonical.read_bytes() == (ROOT/source['path']).read_bytes()
event('result-IMPL-reader-round5','result.record',{'result_id':'G5-RESULT-CORPUS-R5','assignment_id':'G5-CORPUS-IMPL','acceptance_id':a['acceptance_id'],'baseline':a['baseline'],'round':5,'artifact_ids':['G5-CORPUS-IMPL-R5-RESULT'],'changes':[live_map],'checks':checks,'limitations':inspection['limitations']},'Record the current accepted corpus installation with complete preservation and bounded current evidence.')
assessments = []
for item in digest['items']:
    message = item['message']
    for target in message['targets']:
        assessments.append({'message_id':message['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'acceptance','decision_id':a['acceptance_id'],'evidence':[ir,source,live_map],
            'reason':'The exact current accepted R5 proposal and separately inspected installation preserve D02 requires_specification in all six affected mirrors and all452 current mirrors, with full sixteen consumer routes. Original notice version/targets and correction history remain attributable. This current acceptance disposition uses actual installed evidence and grants no new mathematical result.'})
if assessments:
    payload = keep('corpus-manager-IMPL-reader-round5-final-assessment-payload.json',{'subtask':'CORPUS-INVENTORY','assessments':assessments})
    result,assessment_ref = board('assessment',['assess','--payload-file',payload['path']])
    assert result['eligible'] and not result['pending']
else:
    assessment_ref = keep('corpus-manager-IMPL-reader-round5-final-material-disposition.json',{'digest':digest_ref,'snapshot_receipt':snapshot_receipt_ref,'snapshot':snapshot_ref,'inspection':ir,'current_messages':[],'disposition':'Complete current eligible digest empty. Exact accepted senior material dispositions retain all three incidents, prior D02 correction and all remaining obligations; empty reading does not erase history.'})
event('verify-CORPUS-reader-round5','subtask.verify',{'subtask_id':'CORPUS-INVENTORY','baseline':a['baseline'],'round':5,'result_id':'G5-RESULT-CORPUS-R5','acceptance_id':a['acceptance_id'],'artifacts':['G5-CORPUS-IMPL-R5-RESULT'],'criteria':inspection['criteria'],'inspection':[ir,term,source,live_map,*inspection['result_checks'],assessment_ref,snapshot_ref]},'Verify all three original014 criteria from current mapped reviews, accepted synthesis, separate installed map and exact manager inspection; later mathematics remains required.')
owner.verified_current(state()['orchestration'],'CORPUS-INVENTORY',state(),ROOT,TASKDIR)
print(json.dumps({'task_revision':state()['revision'],'verified':'CORPUS-INVENTORY','result':'G5-RESULT-CORPUS-R5','scope':'Current inventory unit only; plan tracking and original015/later work remain.'}),flush=True)
