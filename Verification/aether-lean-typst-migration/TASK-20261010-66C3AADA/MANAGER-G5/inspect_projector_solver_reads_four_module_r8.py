from operate import *
import hashlib

def two(r):return {k:r[k] for k in ('path','sha256')}
def collect(x, rows):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):
   k=(x['path'],x['sha256']); rows[k]=two(x)
  for v in x.values():collect(v,rows)
 elif isinstance(x,list):
  for v in x:collect(v,rows)
def put(name,data):
 p=BASE/name
 with p.open('x') as f:json.dump(data,f,indent=2);f.write('\n')
 return ref(str(p.relative_to(ROOT)))
s=state();assert s['revision']==1284
common=json.loads((BASE/'inputs-G5-PROJECTOR-round8.json').read_bytes())
for letter,expected,termname in [('A','71d7df72120df5289f9c72591c22fd4bce2afe04f37026eb16ce67e5fd0cad59','read-ack-terminal.json'),('B','3525715c328d4b7017e813061069d2dc012a3287d7a03e980ac8d9039b5697b5','read-acknowledgement-terminal.json')]:
 aid='G5-PROJECTOR-'+letter; own=TASKDIR/'artifacts/orchestration/work'/aid/'round8'; ap=own/'read-acknowledgement.json'; ar=ref(str(ap.relative_to(ROOT)));assert ar['sha256']==expected
 ack=json.loads(ap.read_bytes()); assignment=s['orchestration']['assignments'][aid]
 assert assignment['state']=='active' and assignment['round']==8
 assert ack['native_identity']==assignment['native_id'] and ack['round']==8 and ack['generation']==5
 assert [two(x) for x in ack['context']]==assignment['context']
 assert [two(x) for x in ack['selected_inputs']]==common['selected_inputs']
 assert (len(ack['context']),len(ack['selected_inputs']),len(ack['guidance']))==(9,52,18)
 assert ack.get('baseline',ack.get('own_assignment_fields_read',{}).get('baseline'))==assignment['baseline']
 sett=ack.get('settings',ack.get('effective_settings')); assert sett['model']=='gpt-6-astra' and sett['reasoning_effort']=='xhigh'
 priorref=ack.get('prior_provenance',ack.get('prior_read_provenance'));prior=json.loads((ROOT/priorref['path']).read_bytes());priorrefs={};collect(prior,priorrefs)
 for x in ack['guidance']+ack['context']+ack['selected_inputs']:
  mode=x.get('read',x.get('reading',''));assert mode
  if 'retained' in mode and x['path'] not in ['tools/physics/run_confined.py','tools/physics/native_pdf.py']:
   assert (x['path'],x['sha256']) in priorrefs,(letter,x['path'])
 role=assignment['role'];g={x['path']:x['sha256'] for x in ack['guidance']}
 assert g[role['agents_path']]==role['agents_sha256'] and g[role['role_path']]==role['role_sha256']
 tp=own/termname; tr=ref(str(tp.relative_to(ROOT)));term=json.loads(tp.read_bytes());actual=term.get('actual_exec_return',term.get('result'));assert actual['exit_code']==0 and 'session_id' not in actual
 out=json.loads(actual['output']);assert two(out.get('acknowledgement',out))==ar
 refs={};collect(ack,refs);collect([ar,tr],refs); total=0
 for r in refs.values():
  data=(ROOT/r['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==r['sha256'],r['path'];total+=len(data)
 inspection=put(f'projector-{letter}-four-module-round8-read-inspection.json',{'status':'passed_for_read_commit','acknowledgement':ar,'actual_acknowledgement_terminal':tr,'actual_terminal_chunk':actual['chunk_id'],'task_revision':1284,'baseline':assignment['baseline'],'references':list(refs.values()),'reference_count':len(refs),'bytes':total,'mismatches':[],'coverage':{'context':9,'selected':52,'guidance':18,'fresh_selected':28,'source_diffs':2,'retained_selected':22},'inspection':'All acknowledgement semantic/provenance/limit fields inspected, selected coverage recovered in bounded path/read rows, every exact reference rehashed. Current ordered contexts and selected sources exactly equal canonical owner/common bindings. Every retained unchanged row matches exact prior acknowledgement provenance. Source diffs are honestly attributed rather than fresh full-file reads. This is current required-reading acceptance only. No scientific/native/typed/recursive closure result is inferred.','disclosures':ack.get('disclosures',{'common_authority':ack['provenance']['human_authority']} if letter=='A' else {}),'before_use':'Stable committed reads, genuine current public admission/collaboration checkpoints and new substantive release remain required; inspect exact operative closure and operation source before affected use.','role_reads':{k:role[k] for k in ['agents_sha256','role_sha256']}})
 request=put(f'projector-{letter}-four-module-round8-reads-request.json',{'label':f'projector-{letter}-four-module-round8-reads','kind':'assignment.reads','data':{'assignment_id':aid,'role_reads':{'agents_sha256':role['agents_sha256'],'role_sha256':role['role_sha256'],'evidence':f'Actual same-native R8 acknowledgement {expected}; exact manager inspection {inspection["sha256"]} validates 9 current contexts, 52 selected and 18 guidance records with fresh/retained/diff provenance and ordered writing reads. No substantive/native operations; current admission/checkpoints/new release pending.'}},'summary':f'Record solver {letter} exact current reading with retained/fresh/diff attribution.','evidence':[inspection['path']+' SHA256 '+inspection['sha256']],'current_summary':'Both original solvers completed required reading of the same R8 common packet. Serial read commitments precede stable-revision participant admission/checkpoints and new substantive releases. All 33 requirements, 34 units and nine papers remain.','next_step':'Observe this actual helper exit, finish both read commitments, then request current admission/checkpoints at the stable revision.'})
 print(json.dumps({'solver':letter,'inspection':inspection,'references':len(refs),'bytes':total,'request':request}),flush=True)
