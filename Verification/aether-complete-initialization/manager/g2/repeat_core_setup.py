from task_ops import *
from datetime import datetime,timezone
paths=['project.json','project-app.json','ontology.yaml','ontology-advanced.yaml','memory.yaml']
paths += [p.relative_to(ROOT).as_posix() for d in ['MEMORY','ONTOLOGY/modules','ONTOLOGY/bindings','Research','aether-flow-ontology'] for p in sorted((ROOT/d).rglob('*')) if p.is_file()]
before={p:ref(p)['sha256'] for p in paths};when=datetime.now(timezone.utc).isoformat()
run=subprocess.run(['/bin/zsh','tools/runtime/setup-core.sh'],cwd=ROOT,capture_output=True,text=True);save(OUT/'core-repeat-setup-output.json',{'exit_code':run.returncode,'stdout':run.stdout,'stderr':run.stderr});assert run.returncode==0
assert before=={p:ref(p)['sha256'] for p in paths}
save(OUT/'core-repeat-setup.json',{'status':'passed','command':'/bin/zsh tools/runtime/setup-core.sh','observed_at':when,'before_after_equal':True,'checked_files':len(paths),'selected':before,'result':ref(OUT/'core-repeat-setup-output.json'),'boundary':'Explicit repeat of already authorized bounded child core setup; no other environment copied or owner product rebuilt.'});print('repeat core setup preserved',len(paths))
