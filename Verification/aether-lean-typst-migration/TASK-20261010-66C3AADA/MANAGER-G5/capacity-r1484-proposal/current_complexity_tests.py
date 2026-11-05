"""Finite isolated exact-current-complexity and fixed-pin transition checks."""
from pathlib import Path
import copy
import hashlib
import importlib.util
import json
import resource
import tempfile
import time

STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
TASK='.agents/skills/agent-task/scripts/task_state.py'
POLICY='.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json'
def sha(raw): return hashlib.sha256(raw).hexdigest()
def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module
def timed(name,fn,*args):
    start=time.perf_counter();value=fn(*args)
    timings.append({'name':name,'seconds':time.perf_counter()-start})
    return value
def rejected(module,code,fn,*args):
    try:fn(*args)
    except module.TaskError as exc:
        assert exc.code==code,(code,exc.code)
        return exc.code
    raise AssertionError('Missing expected refusal: '+code)

manifest=json.loads((STAGE/'candidate-manifest.json').read_bytes())
for edition in ('bridge','final'):
    assert sha((STAGE/edition/TASK).read_bytes())==manifest[edition+'_helper']['sha256']
base=(STAGE/'task-r1484.json').read_bytes();source=json.loads(base)
assert len(base)==5999149 and sha(base)=='e09736a3318f6298a1314dad5294d85878622320723da401dde1200884ce2c52'
final=load(STAGE/'final'/TASK,'capacity_final_current_complexity')
bridge=load(STAGE/'bridge'/TASK,'capacity_bridge_current_complexity')
timings=[];results=[]
with tempfile.TemporaryDirectory(dir=STAGE/'scratch',prefix='current-complexity-') as temporary:
    root=Path(temporary)
    (root/'project.json').write_text('{"project_id":"sys4ai-the-aether-flow"}\n')
    folder=root/'Tasks'/final.MIGRATION_CAPACITY_TASK_FOLDER;folder.mkdir(parents=True)
    path=folder/'task.json'
    for label,raw in [('current1484',base)]:
        path.write_bytes(raw)
        state,text=timed(label+'_read_task_json',final.read_task_json,folder)
        assert timed(label+'_validate_state_shape',final.validate_state_shape,state,folder,text)==[]
        encoded=timed(label+'_canonical_encoding',final.task_json_text,final.canonical_state(state),folder).encode()
        assert encoded==raw
        results.append({'case':label,'bytes':len(raw),'sha256':sha(raw),'shape':True,'byte_equal':True})
    # Preserve every current orchestration/event/authority field; add only
    # explicitly synthetic bounded thread metadata inside this disposable fixture.
    padded=copy.deepcopy(source);original_threads=copy.deepcopy(source['thread_refs'])
    stamp=source['created_at'];target=8000000
    def trial(count):
        padded['thread_refs']=original_threads+[{'thread_id':'isolated-capacity-fixture-'+str(i),
            'title':'x'*180,'first_seen_at':stamp,'last_seen_at':stamp} for i in range(count)]
        return len(final.task_json_encoding(final.canonical_state(padded)).encode())
    lo,hi=0,(target-len(base))//200+10
    while lo<hi:
        mid=(lo+hi+1)//2
        if trial(mid)<=target:lo=mid
        else:hi=mid-1
    trial(lo);remaining=target-len(final.task_json_encoding(final.canonical_state(padded)).encode())
    for row in reversed(padded['thread_refs'][len(original_threads):]):
        count=min(remaining,500-len(row['title']));row['title']+='z'*count;remaining-=count
        if not remaining:break
    assert remaining==0 and padded['orchestration']==source['orchestration']
    raw=final.task_json_text(final.canonical_state(padded),folder).encode();assert len(raw)==target
    path.write_bytes(raw)
    state,text=timed('current1484_plus_thread_metadata_to8M_read_task_json',final.read_task_json,folder)
    assert timed('current1484_plus_thread_metadata_to8M_validate_state_shape',final.validate_state_shape,state,folder,text)==[]
    assert timed('current1484_plus_thread_metadata_to8M_canonical_encoding',final.task_json_text,final.canonical_state(state),folder).encode()==raw
    results.append({'case':'current1484_plus_synthetic_threads_to8M','bytes':len(raw),'sha256':sha(raw),
        'shape':True,'byte_equal':True,'original_orchestration_exact':True,'added_thread_refs':lo})
    path.write_bytes(raw+b' ')
    results.append({'case':'8M_plus1_actual_read','error':rejected(final,'JSON_TOO_LARGE',final.read_task_json,folder)})
    path.write_bytes(base)
    # Change only fixture asset locations; actual module code and predicates stay real.
    mirror=root/'mirror/.agents/skills/agent-task';(mirror/'assets').mkdir(parents=True)
    asset=mirror/'assets'/Path(POLICY).name
    old_bridge_path=bridge.__file__;old_final_path=final.__file__
    try:
        bridge.__file__=final.__file__=str(mirror/'scripts/task_state.py')
        old=(ROOT/POLICY).read_bytes();new=(STAGE/'final'/POLICY).read_bytes()
        for label,raw,expected in [('bridge_old',old,6000000),('bridge_successor',new,8000000)]:
            asset.write_bytes(raw);assert bridge.state_capacity(source,folder)==expected
            assert bridge.task_json_text(bridge.canonical_state(source),folder).encode()==base
            results.append({'case':label,'selected_limit':expected,'current_bytes_preserved':True})
        assert final.state_capacity(source,folder)==8000000
        results.append({'case':'final_successor','selected_limit':8000000})
        asset.write_bytes(old)
        results.append({'case':'final_rejects_old','error':rejected(final,'TASK_CAPACITY_POLICY',final.capacity_policy,folder)})
        asset.write_bytes(new+b' ')
        results.append({'case':'bridge_rejects_unknown','error':rejected(bridge,'TASK_CAPACITY_POLICY',bridge.capacity_policy,folder)})
    finally:bridge.__file__=old_bridge_path;final.__file__=old_final_path
actual=ROOT/'Tasks'/final.MIGRATION_CAPACITY_TASK_FOLDER/'task.json'
assert actual.read_bytes()==base
out={'status':'passed_isolated_owner_and_transition_cases','cases':results,'timings':timings,
     'peak_process_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     'source_task':manifest['task_preimage'],'candidate_manifest_sha256':sha((STAGE/'candidate-manifest.json').read_bytes()),
     'whole_guard_executed':False,'installed_mutations':0,'canonical_mutations':0,'live_task_preserved':True,
     'scope':'Real candidate owner predicates on exact current1484 complexity and a structurally valid8M descendant fixture preserving its complete orchestration. Pure operation times/RSS only; not full guard timing or future workload guarantee.'}
p=STAGE/'current-complexity-tests-result.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'result':{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p.read_bytes())},'cases':len(results),'timings':timings,'peak_rss':out['peak_process_rss_bytes']}),flush=True)
