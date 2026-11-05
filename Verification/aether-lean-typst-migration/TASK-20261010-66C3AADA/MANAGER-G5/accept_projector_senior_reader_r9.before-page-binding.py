"""Conditional current board disposition and exact R9 synthesis acceptance."""
from team import *
initial_revision=state()['revision'];assert initial_revision>1510
ar=artifact_ref('G5-PROJECTOR-SEN-R9-SYNTHESIS');d=json.loads((ROOT/ar['path']).read_bytes())
ir=ref(BASE/'projector-senior-reader-r9-final-inspection.json');iv=json.loads((ROOT/ir['path']).read_bytes());assert iv['status']=='passed' and initial_revision==iv['task_revision']+3 and iv['synthesis']['sha256']==ar['sha256'] and ref(iv['synthesis']['path'])==iv['synthesis'] and (ROOT/iv['synthesis']['path']).read_bytes()==(ROOT/ar['path']).read_bytes()
assert d['round']==9 and d['baseline']['sha256']==state()['orchestration']['assignments']['G5-PROJECTOR-SEN']['baseline']
def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
assert len(sys.argv)==3, 'Provide exact actual final manager digest path and hash.'
digest_ref=ref(sys.argv[1]);assert digest_ref['sha256']==sys.argv[2] and (ROOT/digest_ref['path']).parent==BASE
digest=json.loads((ROOT/digest_ref['path']).read_bytes())
assert digest['remaining']==0 and len(digest['items'])==1
item=digest['items'][0];m=item['message'];assert m['message_id']==d['discussion']['message_id'] and item['source']==d['discussion']['source']
assert {json.dumps(x['target'],sort_keys=True) for x in d['discussion']['target_dispositions']}=={json.dumps(x,sort_keys=True) for x in m['targets']}
rows=[{'message_id':m['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'synthesis','decision_id':'G5-SYNTHESIS-PROJECTOR-R9','evidence':[ir,ar],'reason':'Exact current senior preserves historical R4 early Director viewing and reported transmission limits, current complete-set and mapped first-assessment provenance, actual native acknowledgement distinct from false store-reading status/two manager handling records and unpublished receipt failure. Both exact historical targets are addressed. Current R9 proposal selection and affected-runtime duties are coherent; genuine IMPL positive integrated typed/current-reader stop, same-RB integrated reviews and same-IMPL positive/intended negative acceptance, restoration and current resource judgment remain mandatory.'} for target in m['targets']]
payload=keep('projector-senior-reader-r9-final-manager-assessment-payload.json',{'subtask':'PROJECTOR','assessments':rows})
a=collab('G5-POLICY-PROJECTOR','assess',extra=('--payload-file',payload['path']));ass=keep('projector-senior-reader-r9-final-manager-assessment.json',a);assert a['eligible'] and not a['pending']
request={'label':'projector-senior-reader-r9-acceptance','kind':'acceptance.record','data':{'acceptance_id':'G5-ACCEPTANCE-PROJECTOR-R9','synthesis_id':'G5-SYNTHESIS-PROJECTOR-R9','inspection':[ir,ar,d['proposal_core'],ass,ref(BASE/'projector-senior-reader-r9-manager-page-observations.json'),d['delivery']['freshness']]},'summary':'Accept the exact coherent R9 senior proposal for the same distinct implementation and genuine final reviewer sequence.','evidence':['All three original criteria and full selected contribution/disposition sequence preserved. Exact source/current draft and all current native page observations inspected; actual owner and final writer terminal. Historical material notice/two targets currently assessed without pending disposition.',ir['path']+' SHA256 '+ir['sha256']],'current_summary':'PROJECTOR R9 proposal under active TASK-015 accepted for implementation; current integrated formal, causal-negative/restoration/resource acceptance remains unverified. All 33 requirements, 34 units and nine papers remain.','next_step':'Prepare actual accepted-synthesis material inputs for SAME G5-PROJECTOR-IMPL; current role/settings/capacity/grant/read/checkpoint gates and new release precede affected integrated work.'}
r=keep('projector-senior-reader-r9-acceptance-request.json',request)
out=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/r['path'])]);assert out.returncode==0,out.returncode
assert state()['revision']==initial_revision+1
print(json.dumps({'revision':state()['revision'],'acceptance':'G5-ACCEPTANCE-PROJECTOR-R9','assessment':ass,'next':'Same distinct IMPL positive integrated typed/current-reader handoff admission.'}),flush=True)
