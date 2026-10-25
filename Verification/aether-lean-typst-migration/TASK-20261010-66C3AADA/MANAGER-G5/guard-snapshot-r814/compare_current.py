"""Read-only current snapshot comparison; no guard dispatch/native work."""
import pathlib,sys,importlib.util,time,json,hashlib
B=pathlib.Path(__file__).resolve().parent;R=B.parents[4];sys.path.insert(0,str(R/'.agents/skills/ontology/scripts'))
def ref(p):return {'path':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
task=R/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json';before=ref(task)
results=[];snapshots=[]
for name,path in [('installed',R/'.agents/skills/ontology/scripts/ontology_guards.py'),('candidate',B/'candidates/ontology_guards.py')]:
 spec=importlib.util.spec_from_file_location('snapshot_'+name,path);m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)
 original=m.checked_path;calls=[0]
 def counted(*a,**kw):calls[0]+=1;return original(*a,**kw)
 m.checked_path=counted;t=time.monotonic();snapshot=m._snapshot(R,['Tasks'],task_store=True);elapsed=time.monotonic()-t
 snapshots.append(snapshot);results.append({'kind':name,'source':ref(path),'seconds':elapsed,'checked_path_calls':calls[0],'entries':len(snapshot),'snapshot_sha256':m.digest(snapshot)})
assert snapshots[0]==snapshots[1];assert ref(task)==before
result={'scope':'One installed and one staged current filesystem snapshot, no dispatch or native invocation; not full guard/backend admission or installed qualification. Each invocation independently rereads current bytes.','task_before':before,'task_after':ref(task),'results':results,'exact_snapshot_equal':True}
p=B/'current-comparison01.json';p.open('x').write(json.dumps(result,indent=2)+'\n');print(json.dumps({'result':ref(p),**result}))
