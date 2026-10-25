"""Assemble finite staged publication metadata only; never apply."""
from pathlib import Path
import ast,hashlib,json,sys
B=Path(__file__).resolve().parent;R=B.parents[4];M=B.parent

def ref(p):return {'path':p.relative_to(R).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(path,data):path.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n');return ref(path)
core=json.loads((B/'manifest.json').read_bytes());s=json.loads((R/core['task_boundary']['path']).read_bytes())
need=lambda x:None if x else (_ for _ in ()).throw(ValueError('boundary'))
need(s['revision']==814 and ref(R/core['task_boundary']['path'])==core['task_boundary'])
(B/'preimages').mkdir(exist_ok=True)
for target in ['ontology-advanced.yaml','.agents/skills/ontology/scripts/ontology_guards.py']:
 p=B/'preimages'/Path(target).name
 if not p.exists():p.write_bytes((R/target).read_bytes())
scope={'s':s,'inspection':ref(M/'resume-r814-authority-inspection.json')}
source=M/'resume_from_r814.py'
for n in ast.parse(source.read_text()).body:
 if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {'reason','response'}:exec(compile(ast.Module(body=[n],type_ignores=[]),str(source),'exec'),scope)
request={'command':'orchestrate','project_root':str(R),'tasks_root':str(R/'Tasks'),'selector':s['task_id'],'expected_revision':814,'raw_payload':{'event':{'event_id':'G5-815','actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'kind':'execution.resume','data':{'settings':s['orchestration']['settings'],'reason':scope['reason']}},'response':scope['response']}}
req=save(B/'resume-request.json',request)
closure={}
def visit(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:closure[v['path']]=v
  else:
   for x in v.values():visit(x)
 elif isinstance(v,list):
  for x in v:visit(x)
visit(core);visit(json.loads((B/'verification.json').read_bytes()));visit(scope['inspection']);visit(core['preview']);visit(req)
# Live preimages belong in preconditions, not a closure requiring old engine after replacement.
pre={v['path']:v for v in core['preserved_bindings']}
for glob in ['.agents/skills/ontology/scripts/ontology*.py','.agents/skills/agent-task/scripts/*.py']:
 for p in R.glob(glob):pre[str(p.relative_to(R))]=ref(p)
for path in ['ontology-advanced.yaml','ontology.yaml','project.json','SOUL.md','AGENTS.md','ROLE.md','control_records/ontology/publication.lock','reference-assets/ONTOLOGY-depo/actions/action-shapes-v1.ttl','Roles/task-manager/AGENTS.md','Roles/task-manager/ROLE.md','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','.agents/skills/agent-task/assets/task-capacity-exceptions.json','.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json']:
 pre[path]=ref(R/path)
preview=json.loads((R/core['preview']['path']).read_bytes());context=preview['backend_context']
for name,value in context['inputs'].items():
 need(isinstance(value,str) and len(value)==64);pre[name]={'path':name,'sha256':value}
for name,value in context['helpers'].items():pre['.agents/skills/ontology/scripts/'+name]={'path':'.agents/skills/ontology/scripts/'+name,'sha256':value}
for v in [*preview['inputs'].values(),*preview['governance']]:pre[v['path']]=v
adapters=json.loads((R/json.loads((R/'ontology-advanced.yaml').read_bytes())['profiles']['guards']['adapters']['path']).read_bytes())
for family in adapters['families'].values():
 for adapter in family:pre[adapter['path']]={k:adapter[k] for k in ('path','sha256')}
sys.path.insert(0,str(R/'.agents/skills/ontology/scripts'))
from ontology_standards import contract_asset
selection={'profile':{'path':'.agents/skills/ontology/profiles/standards-v1.json','sha256':context['standards_profile_sha256']},'contracts':{}}
for name,value in context['contracts'].items():selection['contracts'][name]={'path':contract_asset(name).relative_to(R).as_posix(),'sha256':value}
for v in [selection['profile'],*selection['contracts'].values()]:pre[v['path']]=v
for name,value in context.get('advanced_inputs',{}).items():pre[name]={'path':name,'sha256':value}
for key in list(closure):
 if key in pre:del closure[key]
for v in [ref(B/'preimages/ontology-advanced.yaml'),ref(B/'preimages/ontology_guards.py')]:closure[v['path']]=v
m={'schema_version':1,'kind':'stopped_manager_guard_recovery','operation_id':core['operation_id'],'project_root':str(R),'project_id':'sys4ai-the-aether-flow','core':ref(B/'manifest.json'),'task':core['task_boundary'],'plan':core['plan_boundary'],'checkpoint':core['checkpoint'],'preconditions':list(pre.values()),'closure':list(closure.values()),'changes':core['changes'],'verification':core['verification'],'publisher':ref(B/'publish_recovery.py'),'validator':ref(B/'validate_installation.py'),'request':req,'standards_selection':selection}
print(json.dumps({'manifest':save(B/'installation-manifest.json',m),'publisher':m['publisher'],'validator':m['validator'],'preconditions':len(pre),'closure':len(closure)}))
