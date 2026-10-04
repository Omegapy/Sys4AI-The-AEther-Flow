from task_ops import *
post=OUT/'post-normalization';(ROOT/post).mkdir(exist_ok=True)
commands=[('build-wiki',[]),('build-semantic-index',[]),('link-memory',[]),('health',['--scope','selected','--level','operational','--require','compile','--require','build-wiki','--require','link-memory']),('advanced-health',['--scope','selected','--level','operational','--require','standards','--require','inference','--require','semantic','--require','guards'])]
for cmd,args in commands:
 cp=subprocess.run([PYTHON,'.agents/skills/ontology/scripts/ontology.py','--project-root',str(ROOT),cmd,*args],cwd=ROOT,capture_output=True,text=True);r=json.loads(cp.stdout);save(post/(cmd+'.json'),r);assert cp.returncode==0,(cmd,r);print(cmd,r.get('status',r.get('aggregate')),flush=True)
cp=subprocess.run([PYTHON,'.agents/skills/memory/scripts/memory.py','--project-root',str(ROOT),'health','--scope','selected','--level','operational'],cwd=ROOT,capture_output=True,text=True);r=json.loads(cp.stdout);save(post/'memory-health.json',r);assert cp.returncode==0,r;print('memory-health ready',flush=True)
