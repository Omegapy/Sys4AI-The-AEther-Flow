"""Only remaining serial target result/approval/verification events after actual R11 stop/adoption."""
from team import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
s=state();assert s['revision']==1476
assert len(sys.argv)==3, 'Exact actual adoption and adoption-terminal SHA256 required.'
assert s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state']=='completed'
w=BASE.parent/'work/G5-PROJECTOR-TARGETS/reader-r11';r=json.loads((w/'result.json').read_bytes())
inspection=ref(BASE/'target-reader-r11-final-manager-inspection.json');assert inspection['sha256']=='014a439a86be0c9e664ed7bd4f6d3d3595d7dcc3168580a544a671f3c922e4b2'
i=json.loads((ROOT/inspection['path']).read_bytes());assert i['result']==ref(w/'result.json') and not i['mismatches']
adoption_ref=ref(BASE/'projector-target-adoption-reader-r11.json');assert adoption_ref['sha256']==sys.argv[1]
ad=json.loads((ROOT/adoption_ref['path']).read_bytes());assert ad['status']=='approved_exact_current_runtime_targets' and ad['trusted_closure_refs']==len(ad['trusted_closure'])>0 and not any(ad['forbidden_entry_counts'].values())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
terminal=ref(BASE/'target-reader-r11-adoption-terminal.json')
actual_terminal=json.loads((ROOT/terminal['path']).read_bytes())
assert terminal['sha256']==sys.argv[2]
assert actual_terminal['actual_terminal']['session_id']==98937 and actual_terminal['actual_terminal']['exit_code']==0 and actual_terminal['adoption']==adoption_ref
ack=collab('G5-POLICY-PROJECTOR-TARGETS','acknowledge',dict(operation_id='target_reader_r11_current_handoff_read',mid='G5-PROJECTOR-TARGETS.target_reader_r11',state='acknowledged',
 evidence='Exact R11 result/three criteria, six retained R10 native operations, current complete reader returns and stopped final writer inspected. Genuine current manager adoption binds approved target/trust graph and all actual/future peer write exclusions. Current science remains pending.'))
keep('target-reader-r11-handoff-read-receipt.json',ack)
pages=[];offset=0
while True:
 d=collab('G5-POLICY-PROJECTOR-TARGETS','digest',extra=('--items','20','--offset',str(offset)));pages.append(d)
 assert d['returned']>0 and len(pages)<=3
 if not d['remaining']:break
 offset+=d['returned']
items=[x for d in pages for x in d['items']];assert len(items)==14
keep('target-reader-r11-manager-digest-pages.json',pages)
for x in items:assert ref(x['source']['path'])==x['source'] and json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-PROJECTOR-TARGETS','snapshot',dict(operation_id='target_reader_r11_final',selected_ids=[x['message']['message_id'] for x in items]))
keep('target-reader-r11-snapshot-receipt.json',snap)
sp=BASE/'boards/PROJECTOR-TARGETS/collaboration/snapshots/target_reader_r11_final.json';assert ref(sp)==snap
baseline=s['orchestration']['subtasks']['PROJECTOR-TARGETS']['digest']
criteria=[dict(criterion=x['criterion'],evidence=x['evidence']+' Manager final inspection binds retained native/current reader/type/preservation evidence and actual owner stop. Genuine current manager approval and the full current graph exclude actual A/B/IMPL plus prescribed future writes; changed grants require later actual checks. No independent scientific or full formal acceptance is inferred.') for x in i['criteria']]
events=[
 ('artifact','artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R11-RESULT',assignment_id='G5-PROJECTOR-TARGETS',source_path=ref(w/'result-leaf.json')['path'])),
 ('snapshot','artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R11-SNAPSHOT',assignment_id='MANAGER-G5',source_path=ref(sp)['path'])),
 ('adoption','artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R11-ADOPTION',assignment_id='MANAGER-G5',source_path=adoption_ref['path'])),
 ('result','result.record',dict(result_id='G5-RESULT-PROJECTOR-TARGETS-R11',assignment_id='G5-PROJECTOR-TARGETS',baseline=baseline,round=11,acceptance_id=None,
  artifact_ids=['G5-PROJECTOR-TARGETS-R11-RESULT'],changes=[r['environment'],r['native_inventory'],r['manager_assembly']],
  checks=[inspection,i['core'],i['terminal'],r['checks'],r['retained_native_applicability'],r['preservation'],adoption_ref,terminal],limitations=r['limits'])),
 ('verify','subtask.verify',dict(subtask_id='PROJECTOR-TARGETS',baseline=baseline,round=11,result_id='G5-RESULT-PROJECTOR-TARGETS-R11',acceptance_id=None,
  artifacts=['G5-PROJECTOR-TARGETS-R11-RESULT','G5-PROJECTOR-TARGETS-R11-SNAPSHOT','G5-PROJECTOR-TARGETS-R11-ADOPTION'],criteria=criteria,
  inspection=[inspection,adoption_ref,terminal,ref(sp),r['checks'],r['retained_native_applicability']]))]
for _,kind,data in events:owner.validate_event_data(kind,data)
for label,kind,data in events:
 before=state()['revision'];spec=dict(label='target-reader-r11-'+label,kind=kind,data=data,
  summary='Record independent target R11 '+label+' after exact retained-source/native applicability, current reader/typed and genuine manager approval inspection.',
  evidence=[inspection['path']+' SHA256 '+inspection['sha256'],adoption_ref['path']+' SHA256 '+adoption_ref['sha256']],
  current_summary='Independent reader-dependent targets are renewed. Original015 remains active while its upstream scientific records return through the same full team and genuine current acceptance. All33 requirements,34 units and nine papers remain.',
  next_step='Finish only missing serial target records and current board dispositions, then prepare exact same-originator R9 inputs and normal current admission releases.')
 sr=keep('target-reader-r11-'+label+'-request.json',spec);argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),sr['path']]
 started=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
 rr=keep('target-reader-r11-'+label+'-outer-return.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-started,stdout=p.stdout,stderr=p.stderr))
 print(json.dumps(dict(operation=label,returncode=p.returncode,return_evidence=rr,task_revision=state()['revision'])),flush=True)
 assert p.returncode==0 and state()['revision']==before+1
reasons={
 'target_preparation':'Exact template02 is preserved; current R11 readers accept original R10 compile/export records. Initial missing-import failure remains history.',
 'shared_namespace':'Current reader accepts the retained qualified object-view chain; original namespace failure remains preserved.',
 'exporter_output_bound':'Retained222336422-byte complete template export currently accepted by the reader fits exact human-authorized decimal2000000000 initial_qualification ceiling; original 128MiB failure remains history.',
 'target_metadata_refresh':'Current reader-bound R11 typed and approved graph supersedes old applicability without changing science.',
 'target_native_context':'Six retained qualified R10 operations and current R11 reader/complete approval graph verified; original science gates remain.'}
rows=[]
for x in items:
 m=x['message']
 for target in m['targets'] or [None]:rows.append(dict(message_id=m['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',
  decision_kind='verification',decision_id='PROJECTOR-TARGETS',evidence=[adoption_ref],reason=reasons[m['thread_id']]))
payload=keep('target-reader-r11-manager-assessment-payload.json',dict(subtask='PROJECTOR-TARGETS',assessments=rows))
assessment=collab('G5-POLICY-PROJECTOR-TARGETS','assess',extra=('--payload-file',payload['path']));ar=keep('target-reader-r11-manager-assessment.json',assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps(dict(task_revision=state()['revision'],assessment=ar,targets=len(rows),next='Current originating-team packet; no new plan transition needed.')),flush=True)
