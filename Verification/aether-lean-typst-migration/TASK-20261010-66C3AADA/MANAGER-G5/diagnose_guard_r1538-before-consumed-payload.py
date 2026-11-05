"""One read-only Tasks snapshot profile; no guard dispatch or mutation."""
from operate import *
import cProfile,pstats,time,datetime,os
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
import ontology_guards as guards
before=ref(TASKDIR/'task.json');assert state()['revision']==1538
failure=json.loads((BASE/'native-reader-stage-pilot-r6-final-stop-execution.json').read_bytes())
actual=json.loads(failure['stdout']);assert actual['recovery_required'] is False and actual['errors'][0]['code']=='guard_timeout'
def paths(raw,revision,command):
 return sorted(guards._argument_paths(ROOT,guards.normalize(dict(command=command,project_root=ROOT,tasks_root=ROOT/'Tasks',selector=TASK,expected_revision=revision,raw_payload=raw))))
failure_payload_path=failure['argv'][failure['argv'].index('--payload-file')+1]
selected=paths(json.loads((ROOT/failure_payload_path).read_bytes()),1538,'orchestrate');comparisons=[]
for name in ['native-reader-stage-pilot-stage012-r6-snapshot-execution.json','native-reader-stage-pilot-stage012-r6-artifact-execution.json']:
 v=json.loads((BASE/name).read_bytes());d=json.loads(v['stdout']);g=d['ontology_guard'];argv=v['argv'];command='orchestrate' if 'orchestrate' in argv else 'record-response';revision=int(argv[argv.index('--expected-revision')+1]);payload_path=argv[argv.index('--payload-file')+1];q=paths(json.loads((ROOT/payload_path).read_bytes()),revision,command)
 comparisons.append(dict(source=ref(BASE/name),paths=q,same_selected_paths=q==selected,actual_guard_seconds=g['evaluation_seconds'],actual_budget=g['evaluation_budget_seconds'],lock_rechecked=g['lock_rechecked'],semantic_status=g['semantic_status']))
implementation=ref('.agents/skills/ontology/scripts/ontology_guards.py');assert implementation['sha256']=='8788af189da2a0bad97f527ebc4b913b0dfcd1f45bf5f6be7df7273126bc7199'
load=os.getloadavg();profiler=cProfile.Profile();start=time.monotonic();snapshot=profiler.runcall(guards._snapshot,ROOT,['Tasks'],task_store=True);elapsed=time.monotonic()-start
selected_functions=[]
for (filename,line,name),(primitive,calls,own,cumulative,callers) in pstats.Stats(profiler).stats.items():
 if filename.endswith(('ontology_guards.py','task_state.py','orchestration_state.py','ontology_core.py')):
  selected_functions.append(dict(source=filename.replace(str(ROOT)+'/', ''),line=line,function=name,calls=calls,own_seconds=own,cumulative_seconds=cumulative))
selected_functions.sort(key=lambda x:x['cumulative_seconds'],reverse=True)
assert ref(TASKDIR/'task.json')==before
out=dict(kind='bounded_read_only_guard_diagnosis',observed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task=before,task_revision=1538,failure=ref(BASE/'native-reader-stage-pilot-r6-final-stop-execution.json'),guard_implementation=implementation,selected_argument_paths=selected,actual_prior_successes=comparisons,host_load_average=load,snapshot=dict(calls=1,targets=['Tasks'],entries=len(snapshot),digest=guards.digest(snapshot),elapsed_profiled_seconds=elapsed,functions=selected_functions[:24]),canonical_writes=0,guard_decisions=0,worker_wakes=0,limitation='A profiled single snapshot includes profiling overhead, is not the whole production guard, and has no separate production5s allowance. The real Decision shares one5s budget across context, target snapshots, backend and full recheck. Failure output did not identify its phase. Historical successes do not prove current margin or transient load. No scientific/native validation or guard/limit change.')
p=BASE/'guard-r1538-read-only-diagnosis.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps(dict(result=ref(p),selected_argument_paths=selected,prior_successes=comparisons,snapshot_entries=len(snapshot),snapshot_profiled_seconds=elapsed,top_functions=selected_functions[:8],task_unchanged=True)),flush=True)
