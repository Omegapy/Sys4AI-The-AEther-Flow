from operate import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
w=BASE.parent/'work/G5-PROJECTOR-TARGETS/runtime-r9'
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
s=state();assert s['revision']==1103
core=load(BASE/'target-runtime-r9-core-inspection.json');assert ref(BASE/'target-runtime-r9-core-inspection.json')['sha256']=='669fcb52f91515d960cea408afbe0bb604645007bdb413e72165bb789c38e2ef'
r=load(w/'result.json');leaf=load(w/'result-leaf.json');t=load(w/'final-terminal-receipt.json')
assert ref(w/'result.json')['sha256']=='a8e087af49afef24ce02943d1e5e9355645080f1815b5b083f2782b85db05714'
assert ref(w/'result-leaf.json')['sha256']=='8792bb3535936409e3d2de51379e72393edc7652d4120adb05a9fa3293735b4d'
assert ref(w/'final-terminal-receipt.json')['sha256']=='fc3f6d6ad93b2731e62da4183bbceba75e0ffe5144d392d4c014eb90bf236151'
assert r['baseline']==s['orchestration']['subtasks']['PROJECTOR-TARGETS']['digest'] and r['round']==9
assert [x['criterion'] for x in r['criteria']]==s['orchestration']['subtasks']['PROJECTOR-TARGETS']['baseline']['criteria']
assert all(x['status']=='satisfied_at_independent_preparation_boundary' for x in r['criteria'])
assert t['final_writer']['session_id']==28752 and t['final_writer']['terminal_chunk']=='af8e67' and t['final_writer']['exit_code']==0
assert not t['active_native_or_shell_handles'] and t['writes_stopped_after_this_receipt']
assert t['four_final_checkpoint_child_exits']==[0,0,0,0] and t['receipt_writer_pid']==20521
assert leaf['result']==t['result']==ref(w/'result.json') and t['leaf']==ref(w/'result-leaf.json')
assert r['manager_assembly']==core['assembly'] and r['pure_checks']==core['checks'] and r['typed_field_deltas']==core['deltas']
cp=load(w/'final-handoff-checkpoint.json');start=load(w/'start-resume-checkpoint.json')
pages=[json.loads(x['stdout']) for x in cp['pages']]
assert len(pages)==2 and pages[-1]['remaining']==0 and pages[0]['offset']==0 and pages[1]['offset']==pages[0]['returned']
assert all(x['returncode']==0 and x['stderr']=='' for x in cp['pages']+[cp['digest'],cp['pending']])
items=[i for p in pages for i in p['items']];olditems=[i for p in start['pages'] for i in json.loads(p['stdout'])['items']]
assert len(items)==12 and len(olditems)==11
for i in olditems:
 current=next(x for x in items if x['message']['message_id']==i['message']['message_id'])
 assert current['message']==i['message'] and current['source']==i['source']
notice=load(w.parent/'collaboration/messages/target_runtime_r9.json')['payload']
new=next(x for x in items if x['message']['message_id']==notice['message_id'])
assert new['message']==notice and new['source']==t['notice']
post=load(w/'affected-version-post-execution.json')
assert post['joined'] and post['returncode']==0 and post['stderr']==''
assert json.loads(post['stdout'])['source']==new['source']
pending=json.loads(cp['pending']['stdout']);assert pending['requests']==[] and pending['remaining']==0
refs={(x['path'],x['sha256']):x for x in core['references']}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for doc in [r,leaf,t,notice]:walk(doc)
for item in items:walk(item['source'])
for n in ['result.json','result-leaf.json','final-terminal-receipt.json','final-handoff-summary.json','final-handoff-checkpoint.json','affected-version-post-execution.json','affected-version-notice-payload.json','final-driver.py']:
 walk(ref(w/n))
total=0
for rr in refs.values():
 p=ROOT/rr['path']
 with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
 assert actual==rr['sha256'],rr
 total+=p.stat().st_size
receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/projector_targets','agent_status':'completed'}]}}
native=keep('target-runtime-r9-native-terminal-observation.json',dict(receipt=receipt,result=ref(w/'result.json'),terminal=ref(w/'final-terminal-receipt.json'),
 attribution='Manager directly observed completed native status with the exact final result. Original owner reports actual 25169/84d18f, 85601/77bf0b and 28752/af8e67 exits 0. Receipt writer PID20521/39d3b0 exit0 separately reported in native final; no manager-consumed worker session.',remaining_handles=[]))
inspection=keep('target-runtime-r9-final-manager-inspection.json',dict(status='passed_exact_preparation_pending_genuine_manager_adoption',task_revision=1103,
 core=ref(BASE/'target-runtime-r9-core-inspection.json'),result=ref(w/'result.json'),leaf=ref(w/'result-leaf.json'),terminal=native,assembly=r['manager_assembly'],
 references=list(refs.values()),reference_count=len(refs),reference_bytes=total,mismatches=[],criteria=[dict(criterion=x['criterion'],evidence=x['disposition']) for x in r['criteria']],
 final_checkpoint=dict(covered=12,retained_exact=11,new_notice=new['source'],pending=0,child_exits=[0,0,0,0],checkpoint=pages[0]['checkpoint']),
 reading='Complete immutable result/terminal/leaf/new notice and final checkpoint operational fields read; full retained message payloads compared exactly. Detailed current native/source/type/declared-delta inspection is bound by the core record. No formal/native reader rerun.',
 limits=r['limits'],remaining=['Genuine manager trust/policy/target/approval with current full graph and write exclusions.','Same original scientific team and all later full-plan work.']))
data=dict(assignment_id='G5-PROJECTOR-TARGETS',receipt=receipt,changes=[ref(w/'result-leaf.json')]);owner.validate_event_data('assignment.observe',data)
request=keep('target-runtime-r9-stop-request.json',dict(label='target-runtime-r9-stop',kind='assignment.observe',data=data,
 summary='Reconcile the same target owner after current qualified preparation and actual stopped terminal handoff.',
 evidence=[inspection['path']+' SHA256 '+inspection['sha256'],native['path']+' SHA256 '+native['sha256']],
 current_summary='Current target R9 preparation passed and the original owner is stopped; genuine manager approval and original009 scientific team renewal remain. All 33 requirements, 34 units and nine papers retained.',
 next_step='Create genuine current manager approval graph, then serial target result/verification and originating-team material handoffs.'))
print(json.dumps(dict(inspection=inspection,native=native,request=request,references=len(refs),bytes=total)),flush=True)
