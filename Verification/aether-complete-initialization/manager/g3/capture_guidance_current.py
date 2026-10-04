from task_ops import *
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_generation import read_request,capture
from ontology_core import canonical_bytes,sha256
q=read_request(ROOT,'ONTGEN-AETHER-G3-GUIDANCE-003')
refs={s['path']:{k:s[k] for k in ('path','sha256','locator')} for s in q['sources']}
selected={
 'research-workflow':['docs/physics-research-records.md','docs/physics-status-and-capabilities.md'],
 'research-review':['docs/physics-research-records.md','Verification/aether-initialization/RESULT.md'],
 'manuscript-delivery':['docs/physics-builds-and-recovery.md','docs/physics-status-and-capabilities.md','Verification/aether-initialization/RESULT.md'],
 'memory-knowledge':['docs/sys4ai-runtime.md'],
 'ontology-knowledge':['docs/sys4ai-runtime.md']}
target=next(t for t in q['target_documents'] if t['path']=='ONTOLOGY/bindings/bindings.jsonld');graph=json.loads(target['content']);affected=[]
for record in graph['@graph']:
 name=record['@id'].split(':binding-')[-1]
 if name not in selected:continue
 affected.append(record['@id'])
 for path in selected[name]:
  if refs[path] not in record['sources']:record['sources'].append(refs[path])
content=canonical_bytes(graph).decode()
candidate={'schema_version':1,'operation_id':'ONTOP-AETHER-G3-GUIDANCE-003','operation':'publish','reason':'Bind existing operational research, delivery, memory and ontology processes to the current reviewed project guides and completed historical qualification, preserving every scientific definition and prior source.','changes':[{'path':target['path'],'expected_sha256':target['sha256'],'content':content,'sha256':sha256(content.encode())}]}
result={'request_sha256':q['request_sha256'],'candidate':candidate,'rationale':'The final research-record guide defines native admission and source/output freshness; the completed initialization result retains exact historical audit/delivery limits. The build guide explains current bibliography, all-page review, promotion and recovery, and the status guide separates completed qualification from later operational initialization. The runtime guide supplies current memory/ontology ownership, derived refresh, guarded publication and recovery boundaries. Appending these exact references repairs discoverability and source guidance without changing definitions, scientific claims or canonical workflow authority.','uncertainty':['These references support their named current documentation and historical operation scopes; final generation3 freshness, browser acceptance and overall completion remain separate evidence.'],'supporting_references':list(refs.values()),'affected_ids':sorted(affected),'addressed_findings':[]}
save(OUT/'guidance-native-current-result.json',result)
receipt={'tool':'native-current-agent','agent_id':ACTOR,'status':'complete','request_sha256':q['request_sha256'],'result_sha256':sha256(canonical_bytes(result)),'settings':q['runtime']['settings'],'evidence_kind':'native_observation','observation_reference':'Current generation3 manager read the immutable request and selected complete source/context content, then authored this exact bounded binding-only result in the native agent turn; no prewritten fixture.'}
save(OUT/'guidance-native-current-receipt.json',receipt);r=capture(ROOT,q['request_id'],result,receipt)
save(OUT/'guidance-capture-current-summary.json',{'status':r['status'],'actual_native_evidence':r['actual_native_evidence'],'proposal_id':r['proposal']['head']['proposal_id'],'revision':r['proposal']['head']['revision'],'revision_sha256':r['proposal']['head']['revision_sha256'],'result':ref(OUT/'guidance-native-current-result.json'),'receipt':ref(OUT/'guidance-native-current-receipt.json'),'affected_ids':sorted(affected),'candidate_bytes':len(content.encode()),'published':False})
print(json.dumps(json.loads((ROOT/OUT/'guidance-capture-current-summary.json').read_text()),indent=2))
