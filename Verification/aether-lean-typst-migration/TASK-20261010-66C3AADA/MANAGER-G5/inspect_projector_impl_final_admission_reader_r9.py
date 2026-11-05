"""Current final IMPL admission receipt inspection, without replay."""
from team import *
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1529
a=s['orchestration']['assignments']['G5-PROJECTOR-IMPL'];seen={}
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL/round9-final'
def check(r):
    data=(ROOT/r['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==r['sha256'],r
    seen[(r['path'],r['sha256'])]=len(data);return data
def read(r):return json.loads(check(r))
def walk(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):check({'path':v['path'],'sha256':v['sha256']})
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
hr=ref(w/'admission-handoff.json');assert hr['sha256']=='376eabbb6d1c57186b23378d72830dc81fd8624029a6d5e9695fb7cc270b6a73'
h=read(hr);walk(h);assert h['task_revision']==1529 and h['assignment']==a['assignment_id'] and h['native']==a['native_id']
assert check(h['public_provider_capture'])==raw
ad=read(h['current_admission']);own=ad['owner'];assert ad['status']=='admitted' and ad['task_revision']==1529 and ad['writes']==a['fit']['writes']
assert ad['acceptance']==a['acceptance_id']=='G5-ACCEPTANCE-PROJECTOR-R9' and own['baseline']==a['baseline'] and own['admission']==h['public_provider_capture']
assert own['binding']=={'task_path':str((TASKDIR/'task.json').relative_to(ROOT)),'assignment':a['assignment_id'],'actor':a['native_id'],'execution':'EXEC-LEAN-TYPST-20261010','generation':5}
assert h['provider_attribution']==ad['provider_attribution'] and ad['calls']==['source_records.admitted_scope','source_records._task_snapshot','source_records.task_record exact saved reopen','records_v2.owner current=True']
assert h['provider_attribution']['snapshot_entrypoint']=='source_records._task_snapshot' and h['provider_attribution']['provider_entrypoint']=='collaboration_task.task_module' and h['provider_attribution']['provider_profile']=='current'
assert ref(h['provider_attribution']['owner_source']['path'])==h['provider_attribution']['owner_source']
terms=read(h['actual_outer_returns']);assert terms[0]['session_id']==14022 and terms[-1]['chunk_id']=='77d780' and terms[-1]['exit_code']==0 and 'session_id' not in terms[-1]
emitted=[json.loads(line) for t in terms for line in t['output'].splitlines() if line.strip()]
assert emitted[0]['admission']==h['current_admission'] and emitted[0]['capture']==h['public_provider_capture'] and emitted[-1]['result']==h['command_result']
assert len(h['actual_child_content'])==6
for row in h['actual_child_content']:
    e=read(row['command_envelope']);v=json.loads(e['stdout']);assert e['exit_code']==0 and e['stderr']=='' and v==row['decoded_actual_stdout']
    actual=next(x for x in emitted if x.get('reference')==row['command_envelope'])
    assert all(actual[k]==e[k] for k in ['command','exit_code','stdout','stderr','elapsed_seconds'])
    assert v['remaining']==0 and not v.get('items',[]) and not v.get('requests',[])
for r in h['checkpoints']:
    cp=read(r);assert cp['admission']==h['current_admission'] and cp['native_production_calls']==0 and len(cp['children'])==3
    assert all(x['pages']==1 and x['returned']==x['remaining']==0 for x in cp['coverage'].values())
    assert all(any(row['command_envelope']==x for row in h['actual_child_content']) for x in cp['children'])
assert h['required_receipts']==h['posts']==h['live_helpers']==[] and h['formal_consumer_calls']==h['native_production_calls']==0 and not h['temporary_mutation']
wr=ref(w/'admission-handoff-writer-terminal.json');wt=read(wr);assert wt['chunk_id']=='24c207' and wt['exit_code']==0 and 'session_id' not in wt
assert json.loads(wt['output'].splitlines()[-1])['handoff']==hr
mr=ref(BASE/'projector-IMPL-final-reader-round9-manager-start-interface-checkpoint.json');m=read(mr);assert m['task_revision']==1529 and m['task_sha256']==hashlib.sha256(raw).hexdigest() and len(m['items'])==1 and not m['pending']['requests']
before=read(h['before_use_reading']);walk(before);assert before['driver']==h['driver']
assert (TASKDIR/'task.json').read_bytes()==raw
p=BASE/'projector-IMPL-final-reader-round9-admission-inspection.json'
x={'status':'passed','task_revision':1529,'task_sha256':hashlib.sha256(raw).hexdigest(),'handoff':hr,'admission':h['current_admission'],'public_capture':h['public_provider_capture'],'owner':own,'actual_returns':h['actual_outer_returns'],'writer_terminal':wr,'checkpoints':h['checkpoints'],'complete_empty_child_views':6,'manager_checkpoint':mr,'driver':h['driver'],'reference_count':len(seen),'reference_bytes':sum(seen.values()),'mismatches':[],'provider_attribution':h['provider_attribution'],'manager_wording_correction':'Earlier manager message called the positive snapshot function collaboration_task._task_snapshot. Actual positive and final source both call source_records._task_snapshot, which uses task_provider and collaboration_task.task_module. Exact current source read confirms this; no worker/provider defect or replay.','read_scope':'Complete current handoff/admission, both outer returns, all six command stdout/result objects, exact current driver and before-use/actual writer records inspected. Provider capture equals current1529 bytes. No semantic/native validation or temporary mutation by manager.','next':'NEW final substantive release under exact accepted contract; positive publication/validation first, then only two minimal temporary variants and exact restorations, final positive/resource judgment.'}
with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
print(json.dumps(ref(p)),flush=True)
