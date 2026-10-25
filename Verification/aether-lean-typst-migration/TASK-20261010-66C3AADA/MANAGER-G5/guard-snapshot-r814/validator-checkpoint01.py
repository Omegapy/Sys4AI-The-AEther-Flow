"""Fresh, read-only post-install owner/real-budget guard verification. No dispatch."""
from pathlib import Path
import hashlib,importlib.util,json,sys,time
sys.dont_write_bytecode=True
root=Path(sys.argv[1]);path=sys.argv[2]
def need(ok,message):
    if not ok:raise ValueError(message)
def sha(raw):return hashlib.sha256(raw).hexdigest()
need(root.is_absolute() and root.resolve()==root,'root_alias')
sys.path.insert(0,str(root/'.agents/skills/ontology/scripts'))
import ontology_guards as g
raw=g.read_bound(root,{'path':path,'sha256':sha(g.checked_path(root,path).read_bytes())});m=json.loads(raw)
need(m['project_root']==str(root) and m['kind']=='stopped_manager_guard_recovery','manifest_identity')
need(m['validator']=={'path':str(Path(__file__).relative_to(root)),'sha256':sha(Path(__file__).read_bytes())},'validator_binding')
for row in m['changes']:need(sha(g.checked_path(root,row['path']).read_bytes())==row['sha256'],'postimage_changed')
from ontology_authority import read_task
state,owner=read_task(root,m['task']['path'],expected_sha256=m['task']['sha256'])
g.read_bound(root,m['plan']);g.read_bound(root,m['checkpoint'])
need(state['status']=='paused' and state['orchestration']['stage']=='stopped','authority_boundary')
request=json.loads(g.read_bound(root,m['request']));need(request['expected_revision']==state['revision'],'request_revision')
request['project_root']=root;request['tasks_root']=root/'Tasks'
start=time.monotonic();facts=g.schema_check(vars(owner),'task','response_transaction',root,request)
decision=g.begin_action(root,'task','response_transaction',request,['Tasks'],_observed=facts)
g.require_adapter(decision,owner.__file__)
need(decision.evaluation_budget_seconds==5 and decision.evaluation_seconds<=5,'guard_budget')
selected=g.profile(root);bootstrap=json.loads(g.read_bound(root,selected['bootstrap']))
need(bootstrap['engine']['sha256']==g.ENGINE_SOURCE_SHA256==m['changes'][0]['sha256'],'engine_binding')
# The operation is still only inspection: no dispatch, Task or plan write.
g.read_bound(root,m['task']);g.read_bound(root,m['plan']);g.read_bound(root,m['checkpoint'])
need(sha(g.checked_path(root,path).read_bytes())==sha(raw),'manifest_changed')
print(json.dumps({'status':'passed','manifest_sha256':sha(raw),'engine_sha256':g.ENGINE_SOURCE_SHA256,'validator_sha256':m['validator']['sha256'],'task':m['task'],'plan':m['plan'],'guard_evaluation_seconds':decision.evaluation_seconds,'guard_budget_seconds':decision.evaluation_budget_seconds,'total_validation_seconds':time.monotonic()-start,'semantic_status':decision.backend['status'],'authority_entries':len(decision.context),'native_proof_or_PDF_calls':0,'owner_dispatches':0},sort_keys=True))
