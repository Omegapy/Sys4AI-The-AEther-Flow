"""Inspect returned R9 read evidence after the actual capacity-only adoption."""
from operate import *
from collections import Counter

def two(row):return {k:row[k] for k in ('path','sha256')}
def collect(value,rows):
 if isinstance(value,dict):
  if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):rows[(value['path'],value['sha256'])]=two(value)
  for item in value.values():collect(item,rows)
 elif isinstance(value,list):
  for item in value:collect(item,rows)
def put(name,value):
 path=BASE/name
 with path.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(path)
s=state();task_before=ref(TASKDIR/'task.json');assert s['revision']==1486
common_ref=ref(BASE/'inputs-G5-PROJECTOR-round9.json')
assert common_ref['sha256']=='1a3ef1cb56f9f974945adfc0b7242c2c4206902f644abadd3ac558fa5b733132'
common=json.loads((ROOT/common_ref['path']).read_bytes())
stage=BASE/'capacity-r1484-proposal'
adoption_ref=ref(stage/'adoption-result.json');adoption=json.loads((ROOT/adoption_ref['path']).read_bytes())
assert adoption_ref['sha256']=='a674c33024c1775d74d47d75d7bb7998978f4c3250730f9f983f50cdcbd6fc12'
assert adoption['status']=='completed_exact_selected_capacity_adoption'
changed={r['path'] for r in adoption['postimages']}|{adoption['installation']['path']}
historical_task=ref(stage/'task-r1484.json')
for letter,expected,termname,writer,receipt_writer in [
 ('A','d576a1f8e488eaf6337c406fef816bf575a57dea6dd8e68ac46aafb255557504','read-ack-terminal.json','df3de7','48fbb4'),
 ('B','ada867b2a0d1be43bd26523365dc4adc5e40159b6f32fa3b90241f0fe28a721b','read-acknowledgement-terminal.json','ce6096','775332')]:
 aid='G5-PROJECTOR-'+letter;assignment=s['orchestration']['assignments'][aid]
 own=TASKDIR/'artifacts/orchestration/work'/aid/'round9';ackref=ref(own/'read-acknowledgement.json')
 assert ackref['sha256']==expected
 ack=json.loads((ROOT/ackref['path']).read_bytes());terminal_ref=ref(own/termname);terminal=json.loads((ROOT/terminal_ref['path']).read_bytes())
 assert assignment['state']=='completed' and assignment['round']==9
 assert ack['native_identity']==assignment['native_id'] and ack['round']==9 and ack['generation']==5
 assert [two(r) for r in ack['context']]==assignment['context']
 assert [two(r) for r in ack['selected_inputs']]==common['selected_inputs']
 assert (len(ack['context']),len(ack['selected_inputs']),len(ack['guidance']))==(9,52,18)
 assert ack.get('baseline',ack.get('own_assignment_fields_read',{}).get('baseline'))==assignment['baseline']
 settings=ack.get('settings',ack.get('effective_settings'))
 assert settings['model']=='gpt-6-astra' and settings['reasoning_effort']=='xhigh'
 prior_ref=two(ack.get('prior_provenance',ack.get('prior_read_provenance')))
 assert ref(prior_ref['path'])==prior_ref
 prior=json.loads((ROOT/prior_ref['path']).read_bytes());prior_refs={};collect(prior,prior_refs)
 for row in ack['context']+ack['selected_inputs']+ack['guidance']:
  mode=row.get('read',row.get('reading',''));assert mode
  if 'retained' in mode:assert (row['path'],row['sha256']) in prior_refs,(letter,row['path'])
  assert row['path'] not in changed,(letter,'affected direct read',row['path'])
 role=assignment['role'];guidance={r['path']:r['sha256'] for r in ack['guidance']}
 assert guidance[role['agents_path']]==role['agents_sha256'] and guidance[role['role_path']]==role['role_sha256']
 actual=terminal.get('writer_tool_return',terminal.get('acknowledgement_writer_tool_result'))
 assert actual['exit_code']==0 and actual['chunk_id']==writer and not actual.get('session_id')
 assert two(json.loads(actual['output'])['acknowledgement'])==ackref
 assert not terminal.get('live_handles',terminal.get('active_handles',[]))
 refs={};collect(ack,refs);collect([ackref,terminal_ref],refs)
 current=[];historical=[];total=0
 for row in refs.values():
  if row['path']==str((TASKDIR/'task.json').relative_to(ROOT)):
   assert row['sha256']==historical_task['sha256']
   assert ref(historical_task['path'])==historical_task
   historical.append({'observed_live_path':row,'preserved_observation':historical_task,'scope':'Exact1484 historical observation; not current lease.'})
  else:
   raw=(ROOT/row['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256'],row['path'];total+=len(raw);current.append(row)
 coverage={k:dict(Counter(row.get('read',row.get('reading')) for row in ack[k])) for k in ('context','selected_inputs','guidance')}
 exposure={'owner_report':ack.get('disclosures',ack.get('provenance',{})),
  'manager_disposition':'Same originating current-version renewal, no pristine independent initial-pass claim. Retain supplied closed common historical descriptions and stated prior disclosures as provenance, not new scientific inputs. A additionally reports one bounded platform-memory registry search for administrative stop/reader context; exact omitted registry content was not recovered or certified clean. No reported current peer candidate/verdict or Foundations body access. Frozen empty project-memory packet and exact released common sources govern scientific work.',
  'scope_limit':'This inspects supplied acknowledgement and provenance records, not undisplayed global history or raw tool transcripts.'}
 inspection=put(f'projector-{letter}-reader-round9-read-inspection.json',{'status':'passed_retained_read_commit_preconditions_after_capacity_only_adoption',
  'acknowledgement':ackref,'actual_acknowledgement_terminal':terminal_ref,'actual_writer_chunk':writer,
  'receipt_writer_actual_external_chunk':receipt_writer,'receipt_writer_exit_code':0,
  'task_revision':1486,'task_at_inspection':task_before,'baseline':assignment['baseline'],'common_packet':common_ref,
  'current_reference_count':len(current),'current_reference_bytes':total,'current_references':current,
  'historical_task_observations':historical,'coverage':coverage,'mismatches':[],
  'reading_inspection':'Context/selected order and all79 named reads match current bindings; fresh versus retained modes and exact predecessor provenance remain distinct. Complete changed-reader/ordered-writing coverage and repaired-display claims are attributable to original owners. No recursive export/semantic/public-result claim from hashing.',
  'capacity_applicability':{'adoption':adoption_ref,'direct_changed_read_matches':[],
   'limitation':'No whole-graph exemption: genuine fresh public admission/provider checks and affected operation applicability remain before substantive use.'},
  'exposure_disposition':exposure,'role_reads':{k:role[k] for k in ('agents_sha256','role_sha256')},
  'remaining':'Same-owner assignment.resume, actual current read commitment, fresh admission/checkpoints and NEW substantive release. No native/scientific replay solely for capacity bookkeeping.'})
 request=put(f'projector-{letter}-reader-round9-reads-request.json',{'label':f'projector-{letter}-reader-round9-reads',
  'kind':'assignment.reads','data':{'assignment_id':aid,'role_reads':{**{k:role[k] for k in ('agents_sha256','role_sha256')},
   'evidence':f'Actual own R9 acknowledgement {expected}; exact manager inspection {inspection["sha256"]} verifies9contexts/52selected/18guidance, retained/fresh provenance and bounded disclosures. Capacity-only adoption preserved these bytes; fresh current admission/checkpoints remain.'}},
  'summary':f'Record same solver {letter} actual R9 reads with honest retained coverage and exposure attribution.',
  'evidence':[inspection['path']+' SHA256 '+inspection['sha256']],
  'current_summary':'Original015 active. R9 common scientific inputs unchanged; same six-function workflow and all33requirements/34units/ninepapers retained.',
  'next_step':'Finish both read commitments at a stable revision, then obtain genuine current participant admission/checkpoints and issue new substantive releases.'})
 print(json.dumps({'owner':letter,'inspection':inspection,'request':request,'current_refs':len(current),'bytes':total,'coverage':coverage}),flush=True)
assert ref(TASKDIR/'task.json')==task_before and state()==s
