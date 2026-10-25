"""Conditional current board disposition and exact R7 synthesis acceptance."""
from team import *
assert state()['revision']==1142
ar=artifact_ref('G5-PROJECTOR-SEN-R7-SYNTHESIS');d=json.loads((ROOT/ar['path']).read_bytes())
ir=ref(BASE/'projector-senior-runtime-r7-final-inspection.json');iv=json.loads((ROOT/ir['path']).read_bytes());assert iv['status']=='passed' and iv['synthesis']['sha256']==ar['sha256']
assert d['round']==7 and d['baseline']['sha256']==state()['orchestration']['assignments']['G5-PROJECTOR-SEN']['baseline']
def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
digest_ref=ref(BASE/'projector-senior-runtime-r7-manager-final-digest.json');assert digest_ref['sha256']=='d40ffb5f6bd90b5bc31ab2d6fd27f35c8241ac9612147cacacd4166c72f0218e'
digest=json.loads((ROOT/digest_ref['path']).read_bytes())
assert digest['remaining']==0 and len(digest['items'])==1
item=digest['items'][0];m=item['message'];assert m['message_id']==d['discussion']['message_id'] and item['source']==d['discussion']['source']
assert {json.dumps(x['target'],sort_keys=True) for x in d['discussion']['target_dispositions']}=={json.dumps(x,sort_keys=True) for x in m['targets']}
rows=[{'message_id':m['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'synthesis','decision_id':'G5-SYNTHESIS-PROJECTOR-R7','evidence':[ir,ar],'reason':'Exact current senior preserves historical R4 early Director viewing and reported transmission limits, current complete-set and mapped first-assessment provenance, actual native acknowledgement distinct from false store-reading status/two manager handling records and unpublished receipt failure. Both exact historical targets are addressed. Current R7 proposal selection and affected-runtime duties are coherent; genuine IMPL positive native/typed stop, same-RB integrated reviews and same-IMPL positive/intended negative acceptance, restoration and current resource judgment remain mandatory.'} for target in m['targets']]
payload=keep('projector-senior-runtime-r7-final-manager-assessment-payload.json',{'subtask':'PROJECTOR','assessments':rows})
a=collab('G5-POLICY-PROJECTOR','assess',extra=('--payload-file',payload['path']));ass=keep('projector-senior-runtime-r7-final-manager-assessment.json',a);assert a['eligible'] and not a['pending']
request={'label':'projector-senior-runtime-r7-acceptance','kind':'acceptance.record','data':{'acceptance_id':'G5-ACCEPTANCE-PROJECTOR-R7','synthesis_id':'G5-SYNTHESIS-PROJECTOR-R7','inspection':[ir,ar,d['proposal_core'],ass,ref(BASE/'projector-senior-runtime-r7-manager-page-observations.json'),d['delivery']['freshness']]},'summary':'Accept the exact coherent R7 senior proposal for the same distinct implementation and genuine final reviewer sequence.','evidence':['All three original criteria and full selected contribution/disposition sequence preserved. Exact source/current draft and all five native page observations inspected; actual owner and final writer terminal. Historical material notice/two targets currently assessed without pending disposition.',ir['path']+' SHA256 '+ir['sha256']],'current_summary':'TASK-009 R7 proposal accepted for implementation; current integrated formal, causal-negative/restoration/resource acceptance remains unverified. All 33 requirements, 34 units and nine papers remain.','next_step':'Prepare actual accepted-synthesis material inputs for SAME G5-PROJECTOR-IMPL; current role/settings/capacity/grant/read/checkpoint gates and new release precede affected integrated work.'}
r=keep('projector-senior-runtime-r7-acceptance-request.json',request)
out=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/r['path'])]);assert out.returncode==0,out.returncode
assert state()['revision']==1143
print(json.dumps({'revision':1143,'acceptance':'G5-ACCEPTANCE-PROJECTOR-R7','assessment':ass,'next':'Same distinct IMPL positive native/typed handoff admission.'}),flush=True)
