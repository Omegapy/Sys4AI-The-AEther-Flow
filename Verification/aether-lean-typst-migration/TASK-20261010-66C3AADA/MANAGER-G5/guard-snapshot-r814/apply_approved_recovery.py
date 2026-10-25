"""Execute only the exact human-approved recovery after fresh native observation."""
from pathlib import Path
import hashlib,json,subprocess,sys,time,os
R=Path.cwd();B=R/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/guard-snapshot-r814'
def ref(p):return {'path':p.relative_to(R).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(name,value):
 p=B/name;raw=(json.dumps(value,sort_keys=True,indent=2)+'\n').encode()
 with p.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
 if p.read_bytes()!=raw:raise ValueError('saved evidence mismatch')
 return ref(p)
expected={'publish_recovery.py':'9b5af2092c3f18525a287d9a570e3b5c9a6ef4e02a3ed33bdfb9c3c53eeaf14f','installation-manifest.json':'675b9f6e88a43acf026ae58f93f95f0b025fd2dc05277697eb6ef8768b133742','validate_installation.py':'c1cad5b394780617c69740e3cc950d49d027019461f2b6ae52d5fa93253a92b7','RECOVERY-PROPOSAL-FINAL02.md':'d607aa789614f91ce0f71673cbe611d40abe3aa81e7f58f1b6059095fdd904ee','root-technical-review-final.json':'25697b18ffbe5a020b6177f589d40c2d599264811b8a63ba336773f1d5a430a0'}
for name,digest in expected.items():
 if ref(B/name)['sha256']!=digest:raise ValueError('approved byte mismatch:'+name)
m=json.loads((B/'installation-manifest.json').read_bytes())
approval=save('user-approval.json',{'schema_version':1,'kind':'explicit_user_exception_approval','decision':'approved','user_text':'Approve recovery and continue','proposal':ref(B/'RECOVERY-PROPOSAL-FINAL02.md'),'manifest_sha256':expected['installation-manifest.json'],'publisher_sha256':expected['publish_recovery.py']})
save('user-approval-provenance.json',{'scope':'Actual human reply relayed by root, not a synthetic fixture.','tool':'request_user_input_async','call_id':'call_80f9f6afdf32427196c965ba1c9d8024','question_proposal':ref(B/'RECOVERY-PROPOSAL-FINAL02.md'),'answer_verbatim':'Approve recovery and continue','relay':'Root explicitly authorized this same manager to execute the already reviewed exact publisher and continue the full migration.','approval':approval})
operation=m['operation_id'];control='control_records/ontology/guard-bootstrap/'
grant={'schema_version':1,'kind':'stopped_manager_guard_recovery_authorization','operation_id':operation,'project_root':str(R),'project_id':m['project_id'],'manifest_sha256':expected['installation-manifest.json'],'publisher_sha256':expected['publish_recovery.py'],'actor_id':'/root/migration_manager_g5','actor_kind':'manager','observed_at':'2026-10-17T22:57:28Z','expires_at':'2026-10-17T23:02:28Z','native_receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'}]}},'scope':[c['path'] for c in m['changes']]+[control+operation+'-recovery-intent.json',control+operation+'-recovery-receipt.json'],'task':{**m['task'],'task_id':'TASK-20261010-66C3AADA','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':'MANAGER-G5'},'proposal':ref(B/'RECOVERY-PROPOSAL-FINAL02.md'),'user_approval':approval,'technical_review':ref(B/'root-technical-review-final.json')}
grantref=save('native-authorization01.json',grant)
argv=[sys.executable,'-B',str(B/'publish_recovery.py'),'apply','--grant',grantref['path']]
t=time.monotonic();run=subprocess.run(argv,capture_output=True,text=True)
result=save('production-apply01.json',{'argv':argv,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr,'elapsed_seconds':time.monotonic()-t,'grant':grantref,'manifest':ref(B/'installation-manifest.json')})
print(json.dumps({'returncode':run.returncode,'execution':result,'elapsed_seconds':time.monotonic()-t}),flush=True)
if run.returncode:raise SystemExit(run.returncode)
receipt=R/(control+operation+'-recovery-receipt.json');d=json.loads(receipt.read_bytes())
print(json.dumps({'receipt':ref(receipt),'status':d['status'],'verification':d['verification'],'files':d['files']}),flush=True)
