"""One current-input revision of the existing stopped Foundations team."""
from team import *
import time

s=state();assert s['revision']==1374
prepared_ref=ref(BASE/'foundations-definition-prepared-round3.json')
assert prepared_ref['sha256']=='5d371c87f732f7338943336306988732572fd99174e125a97d06d0130122f5e3'
p=json.loads((ROOT/prepared_ref['path']).read_bytes());bl=p['baseline']
packet=json.loads((ROOT/p['packet']['path']).read_bytes())
old=s['orchestration']['subtasks']['FOUNDATIONS']
assert old['round']==2
assert {k:v for k,v in bl.items() if k!='inputs'}=={k:v for k,v in old['baseline'].items() if k!='inputs'}
for aid in ['G5-FOUNDATIONS-A','G5-FOUNDATIONS-B']:
    assert s['orchestration']['assignments'][aid]['state']=='completed'
refs=[]
for r in packet['selected_inputs']:
    assert ref(r['path'])==r
    assert '/work/G5-FOUNDATIONS-' not in r['path'], 'Private partial candidate is not a common input.'
    refs.append(dict(r,bytes=(ROOT/r['path']).stat().st_size))
assert len(refs)==155
prior=json.loads((ROOT/packet['historical_predecessor']['path']).read_bytes())
assert len(packet['prior_input_dispositions'])==len(prior['selected_inputs'])==154
assert [r['historical_reference'] for r in packet['prior_input_dispositions']]==prior['selected_inputs']
assert all(r['current_reference'] in packet['selected_inputs'] for r in packet['prior_input_dispositions'])
paper=json.loads((ROOT/packet['paper_packet']['path']).read_bytes())
index=json.loads((ROOT/packet['accepted_inventory']['path']).read_bytes())
claims={row['claim_id']:row for r in index['claims'] for row in json.loads((ROOT/r['path']).read_bytes())['claims']}
assert set(paper['claims'])==set(paper['source_occurrence_claims'])|set(paper['home_owner_claims'])
assert set(paper['home_owner_claims'])=={cid for cid,r in claims.items() if r['responsible_later_unit']=='TASK-015'}
assert set(paper['owned_obligations'])=={r['obligation']['id'] for r in claims.values() if r['responsible_later_unit']=='TASK-015' and (r.get('obligation') or {}).get('status')=='open'}
assert (len(paper['claims']),len(paper['home_owner_claims']),len(paper['owned_obligations']))==(63,41,21)
assert bl['writes']==paper['proposed_exclusive_writes']+['Verification/aether-lean-typst-migration/'+TASK+'/work/G5-FOUNDATIONS-IMPL']
assert packet['instructions']==(BASE/'foundations-instructions-round3-preparation.md').read_text()
for sid,v in packet['current_prerequisite_verifications'].items():
    assert v==s['orchestration']['subtasks'][sid]['verified'][-1]

def keep(name,value):
    path=BASE/name
    with path.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(path)

ir=keep('foundations-round3-preparation-inspection.json',{
    'status':'passed_for_existing_definition_input_revision','task_revision':1374,'prepared':prepared_ref,'packet':p['packet'],
    'baseline_changes':['inputs'],'criteria_category_slots_read_write_protected_authority_equal':True,
    'selected_refs':refs,'selected_reference_count':len(refs),'selected_reference_bytes':sum(r['bytes'] for r in refs),'mismatches':[],
    'prior_input_dispositions':{'total':154,'retained_exact':80,'superseded_current_input':74,'all_current_destinations_selected':True},
    'actual_workload':{'selected_claims':63,'home_owner_claims':41,'open_owner_obligations':21,'complete_union_and_owner_resolution_checked':True},
    'current_prerequisite_count':len(packet['current_prerequisite_verifications']),
    'reading':'Full prepared baseline, packet small fields and all74 changed source mappings read696cad; full exact common instructionsdaf92d and policy/empty memorycf9a43. Selected refs verified, not falsely described as fresh semantic rereads of all historical evidence. No partial candidate body parsed or displayed.',
    'limits':'Existing current-input revision only. Same A/B actual material inputs/continuation, current role/settings/capacity, reads, public admission/checkpoints and NEW releases remain required.'})
aw=[]
for scope in ['aether-flow-ontology/lean/AEtherFlow','aether-flow-ontology/publication',str((TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-A').relative_to(ROOT)),str((TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-B').relative_to(ROOT))]:
    argv=[PYTHON,'-B','.agents/skills/agent-task/scripts/task_state.py','--project-root',str(ROOT),'--format','json','curator-awareness','--scope',scope]
    run=subprocess.run(argv,capture_output=True,text=True)
    aw.append({'argv':argv,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
    assert run.returncode==0 and not run.stderr
    value=json.loads(run.stdout);assert value['status']=='ok' and value['curator_awareness']['state']=='clear'
ar=keep('foundations-scoped-awareness-round3.json',aw)
assert state()['revision']==1374
spec=keep('foundations-revise-round3-request.json',{
    'label':'foundations-revise-round3','kind':'subtask.revise',
    'data':{'subtask_id':'FOUNDATIONS','baseline':bl,'reason':'Actual runtime, qualified Native/PDF consumers, target/projector/pilot and current accepted separately installed corpus successors replace stale input bindings. Same stopped originating solvers and sealed partial history, original criteria/category/six slots/authority/read-write/protected scope preserved. Only common baseline inputs change.'},
    'summary':'Refresh the complete existing Foundations input packet after genuine current original014 verification and Plan457 activation.',
    'current_summary':'Original015 resumes its full63/41/21 scientific/native workload; all33 requirements,34units and nine papers retained.',
    'evidence':[ir['path']+' SHA256 '+ir['sha256'],ar['path']+' SHA256 '+ar['sha256'],'Actual current eight prerequisite verifications and exact installed map4bf7ac62/accepted inventory349745a5. Existing sealed partials and early manager diagnostic exposure remain attributable.'],
    'next_step':'After actual revision terminal, materially rebind SAME originating A/B with identical common inputs plus only own partial-stop history, fresh role/settings/capacity, exact input-before-wake, committed reads/current admission/checkpoints and NEW substantive release.'})
run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),spec['path']],capture_output=True,text=True)
out=keep('foundations-revise-round3-wrapper.json',{'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
print(run.stdout,run.stderr,flush=True)
assert run.returncode==0,out
assert state()['revision']==1375 and state()['orchestration']['subtasks']['FOUNDATIONS']['round']==3
print(json.dumps({'task_revision':1375,'baseline':baseline_ref('FOUNDATIONS'),'packet':p['packet'],'inspection':ir,'native_dispatches':0}),flush=True)
