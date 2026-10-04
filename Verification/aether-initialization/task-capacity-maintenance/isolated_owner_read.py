from pathlib import Path
import hashlib,json,sys,time
E=Path(__file__).resolve().parent;P=E.parents[2];S=P/'.agents/skills/ontology/scripts';sys.path.insert(0,str(S))
from project_app_core import ProjectReader
import project_app_work as work
child=P/'Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json'
expected='dfd67b3b6d8f57709e1864cc31e9259c8b4a108e27ddb90568fde6eaabea2eb6'
assert hashlib.sha256(child.read_bytes()).hexdigest()==expected
# Transparent read counter observes actual subprocess stdout; the unchanged bridge
# still owns its timeout, limit checks, process cleanup and read-only runner.
original_os=work.os
class CountReads:
    count=0
    def __getattr__(self,name):return getattr(original_os,name)
    def read(self,fd,count):
        raw=original_os.read(fd,count);self.count+=len(raw);return raw
counter=CountReads();work.os=counter;started=time.monotonic()
try:
    result=work.owner_read(ProjectReader(P),'task','show','TASK-20261002-B64A749D')
finally:
    work.os=original_os
elapsed=time.monotonic()-started
state=result['task'];assert state['revision']==244 and state['task_id']=='TASK-20261002-B64A749D';assert not result.get('mutated');assert not result.get('errors');assert hashlib.sha256(child.read_bytes()).hexdigest()==expected
receipt={'status':'passed','call':'project_app_work.owner_read(ProjectReader(target), task, show, TASK-20261002-B64A749D)','interpreter':sys.executable,'elapsed_seconds':round(elapsed,6),'actual_stdout_bytes':counter.count,'unchanged_bridge_bounds':{'wall_seconds':5,'stdout_bytes':2000000,'runner_cpu_seconds':4},'instrumentation':'Transparent os.read proxy counts actual stdout; all unchanged bridge limits, isolated -I -S -B runner and process cleanup execute normally.','child':{'task_id':state['task_id'],'revision':state['revision'],'sha256':expected,'bytes':len(child.read_bytes())},'owner_status':result.get('status'),'errors':result.get('errors',[]),'warnings':result.get('warnings',[]),'mutated':result.get('mutated',False),'bridge_sha256':hashlib.sha256((S/'project_app_work.py').read_bytes()).hexdigest(),'limits':['No browser or service session created','No child mutation or real transaction attempted','Tests reuse existing staged exact bytes']}
(E/'isolated-owner-read.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
