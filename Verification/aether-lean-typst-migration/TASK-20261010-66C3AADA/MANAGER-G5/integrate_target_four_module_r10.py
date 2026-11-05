"""Only remaining serial target result/approval/verification events after stop."""
from team import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
s=state();assert s['revision']==1276
assert s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state']=='completed'
w=BASE.parent/'work/G5-PROJECTOR-TARGETS/four-module-r10';r=json.loads((w/'result.json').read_bytes())
inspection=ref(BASE/'target-four-module-r10-final-manager-inspection.json');assert inspection['sha256']=='635b9c2853832dd5843af6a91cee7b1edea7a1db649dc27ac518bd789c8d7393'
i=json.loads((ROOT/inspection['path']).read_bytes());assert i['result']==ref(w/'result.json') and not i['mismatches']
adoption_ref=ref(BASE/'projector-target-adoption-four-module-r10.json');assert adoption_ref['sha256']=='a7de330c9edda036b8226aae57e291b3aeef174b86f4e0b226747c29dee0fdc3'
ad=json.loads((ROOT/adoption_ref['path']).read_bytes());assert ad['status']=='approved_exact_current_runtime_targets' and ad['trusted_closure_refs']==244 and not any(ad['forbidden_entry_counts'].values())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
terminal=ref(BASE/'target-four-module-r10-adoption-terminal.json')
actual_terminal=json.loads((ROOT/terminal['path']).read_bytes())
assert actual_terminal['actual_terminal']=={'session_id':85485,'initial_chunk':'d734e8','terminal_chunk':'fd85c4','exit_code':0} and actual_terminal['adoption']==adoption_ref
ack=collab('G5-POLICY-PROJECTOR-TARGETS','acknowledge',dict(operation_id='target_four_module_r10_current_handoff_read',mid='G5-PROJECTOR-TARGETS.target_four_module_r10',state='acknowledged',
 evidence='Exact current result, all three preparation criteria, actual six native and pure returns and stopped final writer inspected. Manager adoption a7de330c binds genuine review/policy/target/approval and 244-reference final graph with actual and future write exclusions. Original science remains pending.'))
keep('target-four-module-r10-handoff-read-receipt.json',ack)
pages=[];offset=0
while True:
 d=collab('G5-POLICY-PROJECTOR-TARGETS','digest',extra=('--items','20','--offset',str(offset)));pages.append(d)
 assert d['returned']>0 and len(pages)<=3
 if not d['remaining']:break
 offset+=d['returned']
items=[x for d in pages for x in d['items']];assert len(items)==13
keep('target-four-module-r10-manager-digest-pages.json',pages)
for x in items:assert ref(x['source']['path'])==x['source'] and json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-PROJECTOR-TARGETS','snapshot',dict(operation_id='target_four_module_r10_final',selected_ids=[x['message']['message_id'] for x in items]))
keep('target-four-module-r10-snapshot-receipt.json',snap)
sp=BASE/'boards/PROJECTOR-TARGETS/collaboration/snapshots/target_four_module_r10_final.json';assert ref(sp)==snap
baseline=s['orchestration']['subtasks']['PROJECTOR-TARGETS']['digest']
criteria=[dict(criterion=x['criterion'],evidence=x['evidence']+' Manager final inspection binds all native/type/preservation evidence and actual owner stop. Genuine current manager approval and the 244-reference full graph exclude actual A/B/IMPL plus prescribed future writes; changed grants require later actual checks. No independent scientific or full formal acceptance is inferred.') for x in i['criteria']]
events=[
 ('artifact','artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R10-RESULT',assignment_id='G5-PROJECTOR-TARGETS',source_path=ref(w/'result-leaf.json')['path'])),
 ('snapshot','artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R10-SNAPSHOT',assignment_id='MANAGER-G5',source_path=ref(sp)['path'])),
 ('adoption','artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R10-ADOPTION',assignment_id='MANAGER-G5',source_path=adoption_ref['path'])),
 ('result','result.record',dict(result_id='G5-RESULT-PROJECTOR-TARGETS-R10',assignment_id='G5-PROJECTOR-TARGETS',baseline=baseline,round=10,acceptance_id=None,
  artifact_ids=['G5-PROJECTOR-TARGETS-R10-RESULT'],changes=[r['serializer'],r['environment'],r['native_inventory'],r['admissibility'],r['question'],r['source_model'],*r['types']],
  checks=[inspection,i['core'],i['terminal'],r['pure_checks'],r['native_evidence'],r['preservation'],adoption_ref,terminal],limitations=r['limits'])),
 ('verify','subtask.verify',dict(subtask_id='PROJECTOR-TARGETS',baseline=baseline,round=10,result_id='G5-RESULT-PROJECTOR-TARGETS-R10',acceptance_id=None,
  artifacts=['G5-PROJECTOR-TARGETS-R10-RESULT','G5-PROJECTOR-TARGETS-R10-SNAPSHOT','G5-PROJECTOR-TARGETS-R10-ADOPTION'],criteria=criteria,
  inspection=[inspection,adoption_ref,terminal,ref(sp),r['pure_checks'],r['native_evidence']]))]
for _,kind,data in events:owner.validate_event_data(kind,data)
for label,kind,data in events:
 before=state()['revision'];spec=dict(label='target-four-module-r10-'+label,kind=kind,data=data,
  summary='Record independent target R10 '+label+' after exact current source/native/typed and genuine manager approval inspection.',
  evidence=[inspection['path']+' SHA256 '+inspection['sha256'],adoption_ref['path']+' SHA256 '+adoption_ref['sha256']],
  current_summary='Independent targets and current runtime approvals are renewed. Original009 still needs its same full scientific team and genuine integrated acceptance. All33 requirements,34 units and nine papers remain.',
  next_step='Finish only missing serial target records and current board dispositions, then prepare exact same-originator R8 inputs and normal current admission releases.')
 sr=keep('target-four-module-r10-'+label+'-request.json',spec);argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),sr['path']]
 started=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
 rr=keep('target-four-module-r10-'+label+'-outer-return.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-started,stdout=p.stdout,stderr=p.stderr))
 print(json.dumps(dict(operation=label,returncode=p.returncode,return_evidence=rr,task_revision=state()['revision'])),flush=True)
 assert p.returncode==0 and state()['revision']==before+1
reasons={
 'target_preparation':'Exact template02 is preserved; current R10 compile/export passes. Initial missing-import failure remains history.',
 'shared_namespace':'Current qualified object-view chain passes; original namespace failure remains preserved.',
 'exporter_output_bound':'Current222336422-byte template export fits exact human-authorized decimal2000000000 initial_qualification ceiling; original 128MiB failure remains history.',
 'target_metadata_refresh':'Current runtime-bound R10 typed and approved graph supersedes old applicability without changing science.',
 'target_native_context':'Six current qualified operations and genuine 244-ref approval graph verified; original science gates remain.'}
rows=[]
for x in items:
 m=x['message']
 for target in m['targets'] or [None]:rows.append(dict(message_id=m['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',
  decision_kind='verification',decision_id='PROJECTOR-TARGETS',evidence=[adoption_ref],reason=reasons[m['thread_id']]))
payload=keep('target-four-module-r10-manager-assessment-payload.json',dict(subtask='PROJECTOR-TARGETS',assessments=rows))
assessment=collab('G5-POLICY-PROJECTOR-TARGETS','assess',extra=('--payload-file',payload['path']));ar=keep('target-four-module-r10-manager-assessment.json',assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps(dict(task_revision=state()['revision'],assessment=ar,targets=len(rows),next='Current originating-team packet; no new plan transition needed.')),flush=True)
