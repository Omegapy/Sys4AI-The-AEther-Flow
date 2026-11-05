"""Current recipient observation and accepted-design disposition; no Task writes."""
from team import *
import time
assert state()['revision'] == 1370
def keep(name,v):
    p=BASE/name
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
policy=artifact_ref('G5-POLICY-CORPUS-INVENTORY')
prefix=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256']]
def call(label,command,payload):
    pr=keep('corpus-IMPL-round4-'+label+'-payload.json',payload)
    started=time.monotonic();r=subprocess.run(prefix+[command,'--payload-file',pr['path']],capture_output=True,text=True)
    rr=keep('corpus-IMPL-round4-'+label+'-execution.json',{'argv':r.args,'returncode':r.returncode,'seconds':time.monotonic()-started,'stdout':r.stdout,'stderr':r.stderr})
    assert r.returncode==0 and not r.stderr,rr
    print(json.dumps({'operation':label,'receipt':rr}),flush=True)
    return json.loads(r.stdout),rr
digest=load_digest=json.loads((BASE/'corpus-manager-IMPL-round4-release-digest-aggregate.json').read_bytes())
assert len(digest['items'])==1 and digest['remaining']==0
item=digest['items'][0];m=item['message'];mid='G5-CORPUS-IMPL.impl_d02_status_r1'
assert m['message_id']==mid and m['version']==1 and len(m['targets'])==7
assert item['source']['sha256']=='49b03e1f2337ebfe1f1fb3bebad95bbd1bd4e84c44dc8e037079e4100041f2ac'
assert ref(ROOT/item['source']['path'])==item['source']
notification,nr=call('recipient-notification','delivery',{
    'operation_id':'corpus_r4_manager_observed_d02_notice','mid':mid,'state':'notified','recipient':'MANAGER-G5','receipt_version':2,'native_receipt':None,
    'evidence':'Actual current native mailbox MESSAGE addressed to /root/migration_manager_g5 was observed after the non-waking self-directed send_message, explicitly naming version1, exact source path and SHA25649b03e1f2337ebfe1f1fb3bebad95bbd1bd4e84c44dc8e037079e4100041f2ac. Empty sender return remains insufficient; original sender uncertainty and prior manager reading are not rewritten. This is current recipient observation only, not a new finding, assignment or authority.'})
ack,ar=call('recipient-acknowledgement','acknowledge',{
    'operation_id':'corpus_r4_manager_read_d02_notice','mid':mid,'state':'acknowledged','recipient':'MANAGER-G5',
    'evidence':'Actually read the full current digest item05583e and exact original messageff5c1c, version1/source49b03e1f. Original six D02 mirror discrepancy and seven exact targets remain history. Accepted R4 synthesis/current manager inspection preserve requires_specification, individual owner duty and all six corrected mirrors. A separate exact current acceptance assessment follows; acknowledgement alone is not resolution.'})
inspection=ref(BASE/'corpus-manager-SEN-round4-inspection.json')
syn=json.loads((ROOT/artifact_ref('G5-CORPUS-SEN-R4-SYNTHESIS')['path']).read_bytes())
evidence=[inspection,{k:syn['data_validation'][k] for k in ('path','sha256')},{k:syn['material_dispositions'][k] for k in ('path','sha256')}]
for r in evidence:assert ref(ROOT/r['path'])==r
assessments=[{'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'acceptance','decision_id':'G5-ACCEPTANCE-CORPUS-R4','evidence':evidence,'reason':'The actual current accepted R4 synthesis retains D02 requires_specification, its individual specification duty and accountable TASK-017 owner. All six originally affected mirrors and all452 mirrors plus16 typed consumers are preserved by the inspected selected inventory. Original failure/correction and seven target versions remain attributable. This is the accepted-design disposition for finite installation; actual post-write preservation checks remain required, with no mathematical credit.'} for target in m['targets']]
assessment,sr=call('release-assessment','assess',{'subtask':'CORPUS-INVENTORY','assessments':assessments})
assert assessment['eligible'] and assessment['pending']==[]
snapshot,rr=call('release-snapshot','snapshot',{'operation_id':'corpus_impl_round4_release','selected_ids':[mid],'assessments':assessments})
assert set(snapshot)=={'path','sha256'} and ref(ROOT/snapshot['path'])==snapshot
pending,pr=call('release-pending-after-recipient','pending',{'recipient':'MANAGER-G5'})
assert pending['requests']==[] and pending['remaining']==0
out=keep('corpus-IMPL-round4-release-board-disposition.json',{'task_revision':1370,'digest':ref(BASE/'corpus-manager-IMPL-round4-release-digest-aggregate.json'),'notification':nr,'acknowledgement':ar,'assessment':sr,'snapshot_receipt':rr,'snapshot':snapshot,'pending':pr,'scope':'Actual current recipient observation/read and genuine seven-target current acceptance disposition; historical sender/reading/failure states retained separately. Installation checks remain pending.'})
assert state()['revision']==1370
print(json.dumps({'disposition':out,'eligible':True,'pending':[]}),flush=True)
