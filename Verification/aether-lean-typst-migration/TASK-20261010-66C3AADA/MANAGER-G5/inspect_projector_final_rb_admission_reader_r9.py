"""Inspect actual current RB admission and child returns without replay."""
from team import *
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1525
sha=hashlib.sha256(raw).hexdigest();a=s['orchestration']['assignments']['G5-PROJECTOR-RB'];seen={}
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RB/round9-integrated'
def read(r):
    data=(ROOT/r['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==r['sha256'],r
    seen[(r['path'],r['sha256'])]=len(data);return json.loads(data)
hr=ref(w/'admission-checkpoint-handoff.json');assert hr['sha256']=='ec2adaadfbb4d1a1dc3dfcbdb4afb92066815d82463520e3ac7b6dc2ccb3d0c0'
h=read(hr);assert h['task_revision']==1525 and h['task_sha256']==sha and h['assignment_id']==a['assignment_id']
assert (ROOT/h['admission']['path']).read_bytes()==raw
own=read(h['owner']);ad=read(h['admission_report']);terms=read(h['actual_outer_returns'])
assert own['binding']=={'task_path':str((TASKDIR/'task.json').relative_to(ROOT)),'assignment':a['assignment_id'],'actor':a['native_id'],'execution':'EXEC-LEAN-TYPST-20261010','generation':5}
assert own['admission']==h['admission'] and own['baseline']==a['baseline']
assert ad['admitted_scope']==a['fit']['writes'][0] and ad['owner_current_verified'] and ad['producer_snapshot_return_observed'] and ad['retained_scope_matches_current']
assert ad['task_before_sha256']==ad['task_after_sha256']==sha and not ad['scientific_audit_or_review_performed'] and ad['native_calls']==0
assert len(ad['public_operations'])==6 and all(x['success'] and x['task_before_sha256']==x['task_after_sha256']==sha for x in ad['public_operations'])
known={'admission':(10866,'91702f'),'before_start_resume':(10203,'867778'),'before_shared_interface':(86064,'4957ec')}
for key,(sid,chunk) in known.items():
    v=terms[key]['returns'];assert v[0]['session_id']==sid and v[-1]['chunk_id']==chunk and v[-1]['exit_code']==0 and 'session_id' not in v[-1]
events=[json.loads(line) for v in terms['admission']['returns'] for line in v['output'].splitlines() if line.strip()]
assert events[:-1]==ad['public_operations'] and events[-1]['record']==h['admission_report'] and events[-1]['admission']==h['admission'] and events[-1]['owner']==h['owner']
count=0
for row,key in zip(h['checkpoints'],['before_start_resume','before_shared_interface']):
    cp=read(row['checkpoint']);assert cp['phase']==row['phase'] and cp['children_all_waited'] and cp['task_sha256']==cp['task_after_sha256']==sha and cp['native_calls']==0
    assert row['pages_read']==len(cp['results'])==3 and not row['receipt_required'] and row['pending_requests']==0
    emitted=[json.loads(line) for v in terms[key]['returns'] for line in v['output'].splitlines() if line.strip()]
    assert emitted[-1]['checkpoint']==row['checkpoint']
    for child in cp['results']:
        e=read(child['reference']);v=json.loads(e['stdout']);assert e['exit_code']==0 and e['stderr']=='' and e['task_before_sha256']==e['task_after_sha256']==sha
        assert child['result']==v and child['page']==0 and v['remaining']==0 and not v.get('items',[]) and not v.get('requests',[])
        actual=next(x for x in emitted[:-1] if x['record']==child['reference']);assert actual['result']==v and actual['exit_code']==0 and actual['mode']==child['mode']
        count+=1
assert count==6 and h['genuine_public_snapshot_and_current_owner'] and h['task_unchanged_through_all_calls']
assert h['remaining_owned_handles']==[] and h['native_or_scientific_calls']==h['review_leaves_authored']==h['draft_builds']==h['pending_requests']==0
for r in h['driver_sources']:assert ref(r['path'])==r
wr=ref(w/'admission-checkpoint-writer-terminal.json');wt=read(wr);assert wt['chunk_id']=='4037c8' and wt['exit_code']==0 and wt['handoff_sha256']==hr['sha256'] and wt['remaining_owned_handles']==[]
mr=ref(BASE/'projector-reader-r9-integrated-rb-manager-start-interface-checkpoint.json');m=read(mr);assert m['task_revision']==1524 and len(m['items'])==1 and m['pending']['requests']==[] and m['pending']['remaining']==0
read(ref(BASE/'projector-final-RB-reader-round9-reads-terminal.json'))
assert (TASKDIR/'task.json').read_bytes()==raw
v={'status':'passed','task_revision':1525,'task_sha256':sha,'handoff':hr,'public_task_capture':h['admission'],'owner':h['owner'],'public_admission':h['admission_report'],'actual_returns':h['actual_outer_returns'],'writer_terminal':wr,'checkpoints':[r['checkpoint'] for r in h['checkpoints']],'manager_checkpoint':mr,'actual_public_operations':6,'complete_empty_child_views':count,'reference_count':len(seen),'reference_bytes':sum(seen.values()),'mismatches':[],'driver_sources':h['driver_sources'],'read_scope':'Complete actual handoff/outer returns and both exact driver sources read. Genuine snapshot/current owner and all six child body/exit/Task identities matched to emitted terminal outputs; no public/native/scientific replay. Manager1524 board checkpoint remains exact prior-step observation, not reviewer lease. Current1525 scope unchanged after read commitment.','next':'NEW substantive release to same integrated reviewer only.'}
p=BASE/'projector-final-RB-reader-round9-admission-inspection.json'
with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps(ref(p)),flush=True)
