"""Reopen actual selected owner/package bindings after exact adoption."""
from adopt_capacity import *
import importlib.util,time
frozen()
for row in MANIFEST['changes']:
 assert ref(row['target'])['sha256']==row['sha256']
pre=json.loads((BASE/'maintenance-preimage-manifest.json').read_bytes())
assert ref('.agents/skills/agent-task/assets/task-capacity-exceptions.json')['sha256']==pre['.agents/skills/agent-task/assets/task-capacity-exceptions.json']['sha256']
from ontology_guards import _context,profile
_context(ROOT,profile(ROOT),{})
spec=importlib.util.spec_from_file_location('fresh_capacity_task_owner',ROOT/'.agents/skills/agent-task/scripts/task_state.py');owner=importlib.util.module_from_spec(spec);spec.loader.exec_module(owner)
s,t=owner.read_task_json(TASKDIR);assert owner.state_capacity(s,TASKDIR)==2000000
assert owner.MAX_JSON_BYTES==owner.MAX_PAYLOAD_BYTES==owner.TASK_ENCODING_CUTOVER_BYTES==1000000
assert owner.MAX_RESPONSE_BYTES==250000
assert owner.task_json_text(owner.canonical_state(s),TASKDIR).encode()==(TASKDIR/'task.json').read_bytes()
health=subprocess.run([PYTHON,str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(ROOT),'health'],capture_output=True,text=True);assert health.returncode==0;h=json.loads(health.stdout);assert h['ready'] is True
save('capacity-live-collaboration-health.json',h)
from ontology_explorer import prepare_package
package,assets=prepare_package(ROOT/'.agents/skills/ontology/scripts')
try:
 reader=package.modules['project_app_core'].ProjectReader(ROOT,package=package)
 started=time.monotonic();result=package.modules['project_app_work'].owner_read(reader,'task','show',TASK);elapsed=time.monotonic()-started
 assert result.get('mutated') is False and result.get('status')=='ok'
 package.verify()
 observed={'operation':'actual isolated app task show','status':result['status'],'seconds':elapsed,'result_json_bytes':len(json.dumps(result,ensure_ascii=False).encode()),'mutated':result['mutated'],'limits':{'input_bytes':2000000,'output_bytes':2000000,'cpu_seconds':4,'address_space_bytes':536870912}}
finally:package.close()
save('capacity-live-reader-check.json',observed)
validation=subprocess.run([PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','validate',TASK],capture_output=True,text=True);assert validation.returncode==0;save('capacity-live-task-validation.json',json.loads(validation.stdout))
for name,source in [('capacity-app-build-record.json',ROOT/'.agents/skills/ontology/explorer/dist/.explorer-build.json'),('capacity-app-runtime-manifest.json',ROOT/'.agents/skills/ontology/explorer/assets/manifest.json')]:
 (BASE/name).write_bytes(source.read_bytes())
asset_manifest=json.loads((ROOT/'.agents/skills/ontology/explorer/assets/manifest.json').read_bytes())
assets_root=ROOT/'.agents/skills/ontology/explorer/assets'
asset_refs=[ref(str((assets_root/r['path']).relative_to(ROOT))) for r in asset_manifest['assets']]
record('app-published',[ref('.agents/skills/ontology/explorer/assets/manifest.json'),*asset_refs],ref(str((BASE/'capacity-app-build-record.json').relative_to(ROOT))))
frozen()
report={'schema_version':1,'status':'passed','admitted_task_unchanged':True,'admitted_revision':268,'admitted_sha256':MANIFEST['admitted_sha256'],'selected_cap':2000000,'unchanged_default_cap':1000000,'unchanged_encoding_cutover':1000000,'reviewed_targets':len(MANIFEST['changes']),'guard':'actual public exact repair complete; fresh context matches','collaboration':ref(str((BASE/'capacity-live-collaboration-health.json').relative_to(ROOT))),'reader':ref(str((BASE/'capacity-live-reader-check.json').relative_to(ROOT))),'task_validation':ref(str((BASE/'capacity-live-task-validation.json').relative_to(ROOT))),'package_manifest':ref('.agents/skills/ontology/explorer/assets/manifest.json'),'build_record':ref(str((BASE/'capacity-app-build-record.json').relative_to(ROOT))),'adoption':ref(str(JOURNAL.relative_to(ROOT))),'limits':['Actual Task read only; maximally sized future2MB Task output is not promised within independent reader output budget.','No proof, manuscript or knowledge migration completion inferred.','Ordinary next Task event remains to be observed.']}
path=save('capacity-live-verification.json',report);print(json.dumps({'verification':ref(path),'reader':observed,'task_revision':s['revision'],'admitted_task_unchanged':True}))
