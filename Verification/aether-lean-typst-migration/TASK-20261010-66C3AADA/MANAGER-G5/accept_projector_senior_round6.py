"""Actual current material-thread disposition and exact synthesis acceptance."""
from team import *
assert state()['revision']==965
ar=artifact_ref('G5-PROJECTOR-SEN-R6-SYNTHESIS');assert ar['sha256']=='c2e981293ccd0f73a93145aba444ad348c7a7e2934bdeb1fd4db4cf769caa1ec'
d=json.loads((ROOT/ar['path']).read_bytes());ir=ref(BASE/'projector-senior-manager-inspection-round6.json')
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
digest=collab('G5-POLICY-PROJECTOR','digest',extra=('--items','20'));keep('projector-senior-manager-final-digest-round6.json',digest)
assert digest['remaining']==0 and len(digest['items'])==1
item=digest['items'][0];m=item['message'];assert m['message_id']==d['discussion']['message_id'] and item['source']==d['discussion']['message_source']
assert {json.dumps(x['target'],sort_keys=True) for x in d['discussion']['target_dispositions']}=={json.dumps(x,sort_keys=True) for x in m['targets']}
rows=[{'message_id':m['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'synthesis','decision_id':'G5-SYNTHESIS-PROJECTOR-R6','evidence':[ir,ar],'reason':'Exact current senior preserves historical R4 Director early view, reported no scientific relay, current complete-set and mapped first-assessment provenance, and genuine same-owner acknowledgements distinct from unpublished COLLAB_SCOPE receipt. No incompatible scientific commitment remains. New integrated target/export bindings still require separate IMPL typed stop, genuine final RB reviews and same IMPL actual positive/causal-negative acceptance; draft delivery is not scientific acceptance.'} for target in m['targets']]
payload=keep('projector-senior-manager-assessment-round6-payload.json',{'subtask':'PROJECTOR','assessments':rows})
a=collab('G5-POLICY-PROJECTOR','assess',extra=('--payload-file',payload['path']));ass=keep('projector-senior-manager-assessment-round6.json',a);assert a['eligible'] and not a['pending']
request={'label':'projector-senior-r6-acceptance-oct20','kind':'acceptance.record','data':{'acceptance_id':'G5-ACCEPTANCE-PROJECTOR-R6','synthesis_id':'G5-SYNTHESIS-PROJECTOR-R6','inspection':[ir,ar,d['proposal_core'],d['discussion']['manager_snapshot'],ass,ref(BASE/'projector-senior-r6-manager-page-observations.json'),d['native_delivery']['current_check'],ref(BASE/'projector-senior-r6-core-inspection-oct20.json')]},'summary':'Accept exact complete coherent R6 senior proposal for the same distinct integrated implementation and genuine reviewer sequence.','evidence':['All three original criteria and eight-step owner sequence preserved;381 exact selected references/34,120,245 bytes reopened with zero mismatch. Current research draft and all five exact page observations supported. One historical material message/two exact targets currently assessed with no pending disposition.',ir['path']+' SHA256 '+ir['sha256']],'current_summary':'TASK-009 R6 proposal accepted for implementation, not yet verified as current integrated proof acceptance. Full original scope and separate owner gates remain.','next_step':'Prepare exact accepted-synthesis inputs for SAME G5-PROJECTOR-IMPL, verify actual settings/grant exclusion, commit material handoff before wake, then fresh reads and release.'}
r=keep('projector-senior-r6-acceptance-oct20-request.json',request)
out=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/r['path'])]);assert out.returncode==0,out.returncode
assert state()['revision']==966
print(json.dumps({'revision':966,'acceptance':'G5-ACCEPTANCE-PROJECTOR-R6','assessment':ass,'next':'Same distinct IMPL first-stage material admission'}),flush=True)
