from operate import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
w=BASE.parent/'work/G5-PROJECTOR-TARGETS/four-module-r10'
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
s=state();assert s['revision']==1275
core=load(BASE/'target-four-module-r10-core-inspection.json');assert ref(BASE/'target-four-module-r10-core-inspection.json')['sha256']=='3dd40b09fd4b42cced9c9931641f015cb129b3d5e210ae572c5b3b53ab685bae'
r=load(w/'result.json');leaf=load(w/'result-leaf.json');t=load(w/'final-terminal-receipt.json')
assert ref(w/'result.json')['sha256']=='944bc54543fd79ee13fdcae602eed00f37e6f1e02e405faddbf0ec56819232a6'
assert ref(w/'result-leaf.json')['sha256']=='5cb3b554b5cc9947665c85f0ab07e051b7d4d9eb13c7fa6a76e3ac2c91495fc4'
assert ref(w/'final-terminal-receipt.json')['sha256']=='23a67adf1a664c5c0fb46151cba52ffb5e087e36ba6874ebdc1a99107cfb9ff5'
assert r['baseline']==s['orchestration']['subtasks']['PROJECTOR-TARGETS']['digest'] and r['round']==10
assert [x['criterion'] for x in r['criteria']]==s['orchestration']['subtasks']['PROJECTOR-TARGETS']['baseline']['criteria']
assert all(x['status']=='satisfied_at_independent_preparation_boundary' for x in r['criteria'])
assert t['final_writer']['session_id']==94878 and t['final_writer']['terminal_chunk']=='f0e1c2' and t['final_writer']['exit_code']==0
assert not t['active_native_or_shell_handles'] and t['writes_stopped_after_this_receipt']
assert t['final_checkpoint_child_exits']==[0,0,0,0] and t['receipt_writer_pid']==43422
assert leaf['result']==t['result']==ref(w/'result.json') and t['leaf']==ref(w/'result-leaf.json')
assert r['manager_assembly']==core['assembly'] and r['pure_checks']==core['checks'] and r['typed_field_deltas']==core['deltas']
assert r['selected_output_bytes']==2000000000 and r['profile_purpose']=='initial_qualification' and not r['pilot_calibration_claim'] and not r['original_foundations_complete_export_credit']
cp=load(w/'final-handoff-checkpoint.json');start=load(w/'start-resume-checkpoint.json')
pages=[json.loads(x['stdout']) for x in cp['pages']]
assert len(pages)==2 and pages[-1]['remaining']==0 and pages[0]['offset']==0 and pages[1]['offset']==pages[0]['returned']
assert all(x['returncode']==0 and x['stderr']=='' for x in cp['pages']+[cp['digest'],cp['pending']])
items=[i for p in pages for i in p['items']];olditems=[i for p in start['pages'] for i in json.loads(p['stdout'])['items']]
assert len(items)==13 and len(olditems)==12
for i in olditems:
 current=next(x for x in items if x['message']['message_id']==i['message']['message_id'])
 assert current['message']==i['message'] and current['source']==i['source']
notice=load(w.parent/'collaboration/messages/target_four_module_r10.json')['payload']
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
native=keep('target-four-module-r10-native-terminal-observation.json',dict(receipt=receipt,result=ref(w/'result.json'),terminal=ref(w/'final-terminal-receipt.json'),
 attribution='Manager directly observed completed native status with the exact final result. Original owner reports actual 76230/5a0816, 49177/c1fdf5 and 94878/f0e1c2 exits 0. Receipt writer PID43422/b81431 exit0 separately reported in native final; no manager-consumed worker session.',remaining_handles=[]))
inspection=keep('target-four-module-r10-final-manager-inspection.json',dict(status='passed_exact_preparation_pending_genuine_manager_adoption',task_revision=1275,
 core=ref(BASE/'target-four-module-r10-core-inspection.json'),result=ref(w/'result.json'),leaf=ref(w/'result-leaf.json'),terminal=native,assembly=r['manager_assembly'],
 references=list(refs.values()),reference_count=len(refs),reference_bytes=total,mismatches=[],criteria=[dict(criterion=x['criterion'],evidence=x['disposition']) for x in r['criteria']],
 final_checkpoint=dict(covered=13,retained_exact=12,new_notice=new['source'],pending=0,child_exits=[0,0,0,0],checkpoint=pages[0]['checkpoint']),
 reading='Complete immutable result/terminal bfb87e, three unchanged source texts56a309, leaf/question/model/admissibility/inventory/new notice64e8c4 and final checkpoint operational fields read; full retained message payloads compared exactly. Detailed current native/source/type/declared-delta inspection is bound by the core record. No formal/native reader rerun.',
 limits=r['limits'],remaining=['Genuine manager trust/policy/target/approval with current full graph and write exclusions.','Same original scientific team and all later full-plan work.']))
data=dict(assignment_id='G5-PROJECTOR-TARGETS',receipt=receipt,changes=[ref(w/'result-leaf.json')]);owner.validate_event_data('assignment.observe',data)
request=keep('target-four-module-r10-stop-request.json',dict(label='target-four-module-r10-stop',kind='assignment.observe',data=data,
 summary='Reconcile the same target owner after current qualified preparation and actual stopped terminal handoff.',
 evidence=[inspection['path']+' SHA256 '+inspection['sha256'],native['path']+' SHA256 '+native['sha256']],
 current_summary='Current target R10 preparation passed and the original owner is stopped; genuine manager approval and original009 scientific team renewal remain. All 33 requirements, 34 units and nine papers retained.',
 next_step='Create genuine current manager approval graph, then serial target result/verification and originating-team material handoffs.'))
print(json.dumps(dict(inspection=inspection,native=native,request=request,references=len(refs),bytes=total)),flush=True)
