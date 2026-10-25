"""Read-only phase observation of the exact failed resume guard; never dispatch."""
import ast, functools, importlib.util, json, pathlib, sys, time, hashlib
ROOT=pathlib.Path.cwd(); BASE=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
TASK=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
def ref(p):
 p=pathlib.Path(p); return {'path':str(p.relative_to(ROOT)), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
before=ref(TASK); s=json.loads(TASK.read_bytes())
assert s['revision']==814 and s['status']=='paused' and s['orchestration']['stage']=='stopped'
source=BASE/'resume_from_r814.py'; scope={'s':s,'inspection':ref(BASE/'resume-r814-authority-inspection.json')}
for n in ast.parse(source.read_text()).body:
 if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {'reason','response'}:
  exec(compile(ast.Module(body=[n],type_ignores=[]),str(source),'exec'),scope)
payload={'event':{'event_id':'G5-815','actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'kind':'execution.resume','data':{'settings':s['orchestration']['settings'],'reason':scope['reason']}},'response':scope['response']}
args={'command':'orchestrate','project_root':ROOT,'tasks_root':ROOT/'Tasks','selector':'TASK-20261010-66C3AADA','expected_revision':814,'raw_payload':payload}
def load(name,path):
 sys.path.insert(0,str(path.parent)); spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
o=load('guard_diagnostic_task_owner',ROOT/'.agents/skills/agent-task/scripts/task_state.py')
g=load('ontology_guards',ROOT/'.agents/skills/ontology/scripts/ontology_guards.py')
phases=[]
def wrap(obj,name):
 orig=getattr(obj,name)
 @functools.wraps(orig)
 def measured(*a,**kw):
  t=time.monotonic(); row={'phase':name}
  if name=='_snapshot': row.update(paths=list(a[1]),task_store=kw.get('task_store',False))
  if name=='evaluate': row['function']=a[1].__module__+'.'+a[1].__name__
  try:
   value=orig(*a,**kw);row['status']='returned'
   if name=='_snapshot':row['entries']=len(value)
   return value
  except BaseException as e:row.update(status='raised',error_type=type(e).__name__,code=getattr(e,'code',None));raise
  finally:row['seconds']=time.monotonic()-t;phases.append(row)
 setattr(obj,name,measured)
for name in ('_context','_snapshot','_semantic_triples','schema_check'):wrap(g,name)
wrap(g._GuardBudget,'evaluate');wrap(g.Decision,'_recheck')
result={'scope':'Exact-request read-only guard evaluation with unchanged installed sources and real 5-second budget. Timing wrappers observe phases; no dispatch or owner mutation. Not a publication authorization.','before':before,'sources':[ref(source),ref(pathlib.Path(o.__file__)),ref(pathlib.Path(g.__file__))],'phases':phases,'native_or_owner_dispatches':0}
t=time.monotonic()
try:
 facts=g.schema_check(vars(o),'task','response_transaction',ROOT,args)
 decision=g.begin_action(ROOT,'task','response_transaction',args,['Tasks'],_observed=facts)
 g.require_adapter(decision,o.__file__)
 result.update(status='conformant',evaluation_seconds=decision.evaluation_seconds,evaluation_budget_seconds=decision.evaluation_budget_seconds,backend=decision.backend)
except Exception as e:result.update(status='error',error_type=type(e).__name__,code=getattr(e,'code',None),message=str(e),details=getattr(e,'details',{}))
result.update(total_seconds=time.monotonic()-t,after=ref(TASK));assert result['before']==result['after']
path=BASE/'resume-r814-guard-phase-diagnosis01.json'
with path.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'result':ref(path),'status':result['status'],'phases':phases,'total_seconds':result['total_seconds'],'details':result.get('details')}))
