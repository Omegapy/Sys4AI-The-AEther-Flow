"""Measure unchanged Task snapshot logic in finite, complete owned fixtures."""
from pathlib import Path
import copy
import hashlib
import importlib.util
import json
import resource
import shutil
import sys
import tempfile
import time

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
import ontology_guards as guard

def sha(raw): return hashlib.sha256(raw).hexdigest()
def reference(path): return {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha(path.read_bytes())}
def normalized(snapshot):
    return {k: ({p:v for p,v in value.items() if p not in ('device','inode')} if isinstance(value,dict) else value)
            for k,value in snapshot.items()}

task_relative = 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
base = (STAGE/'task-r1484.json').read_bytes()
assert sha(base) == 'e09736a3318f6298a1314dad5294d85878622320723da401dde1200884ce2c52'
assert (ROOT/task_relative).read_bytes() == base
manifest = json.loads((STAGE/'candidate-manifest.json').read_bytes())
helper = '.agents/skills/agent-task/scripts/task_state.py'
assert sha((STAGE/'final'/helper).read_bytes()) == manifest['final_helper']['sha256']
observations = []
start = time.perf_counter()
source = guard._snapshot(ROOT, ['Tasks'], task_store=True)
source_seconds = time.perf_counter()-start
source_digest = sha(json.dumps(normalized(source),sort_keys=True,separators=(',',':')).encode())
copied_bytes = 0
with tempfile.TemporaryDirectory(dir=STAGE/'scratch',prefix='guard-snapshot-') as temporary:
    fixture = Path(temporary)
    shutil.copytree(STAGE/'final/.agents/skills/agent-task', fixture/'.agents/skills/agent-task')
    for name in ('project.json','ontology-advanced.yaml'):
        (fixture/name).write_bytes((ROOT/name).read_bytes())
    for relative,value in source.items():
        path = fixture/relative
        if isinstance(value,str):
            raw=(ROOT/relative).read_bytes(); assert sha(raw)==value
            path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(raw);copied_bytes+=len(raw)
        elif isinstance(value,dict):
            path.mkdir(parents=True,exist_ok=True)
            for name,kind in value.get('members',[]):
                child=path/name
                if kind=='directory':child.mkdir(exist_ok=True)
                elif not child.exists():child.touch()
        elif (ROOT/relative).is_dir():path.mkdir(parents=True,exist_ok=True)
    spec=importlib.util.spec_from_file_location('snapshot_capacity_owner',fixture/helper)
    owner=importlib.util.module_from_spec(spec);spec.loader.exec_module(owner)
    folder=(fixture/task_relative).parent
    source_state=json.loads(base)
    padded=copy.deepcopy(source_state);threads=copy.deepcopy(padded['thread_refs'])
    target=8000000;stamp=padded['created_at']
    def trial(count):
        padded['thread_refs']=threads+[{'thread_id':'isolated-capacity-fixture-'+str(i),'title':'x'*180,
          'first_seen_at':stamp,'last_seen_at':stamp} for i in range(count)]
        return len(owner.task_json_encoding(owner.canonical_state(padded)).encode())
    low,high=0,(target-len(base))//200+10
    while low<high:
        mid=(low+high+1)//2
        if trial(mid)<=target:low=mid
        else:high=mid-1
    trial(low);remaining=target-len(owner.task_json_encoding(owner.canonical_state(padded)).encode())
    for row in reversed(padded['thread_refs'][len(threads):]):
        n=min(remaining,500-len(row['title']));row['title']+='z'*n;remaining-=n
        if not remaining:break
    assert remaining==0 and padded['orchestration']==source_state['orchestration']
    larger=owner.task_json_text(owner.canonical_state(padded),folder).encode();assert len(larger)==target
    for label,raw in [('exact_current1484',base),('current1484_with_bounded_synthetic_thread_metadata_to8M',larger)]:
        (fixture/task_relative).write_bytes(raw)
        budget=guard._GuardBudget(fixture)
        begin=time.perf_counter();observed=guard._snapshot(fixture,['Tasks'],task_store=True)
        seconds=time.perf_counter()-begin
        expected=normalized(source);expected[task_relative]=sha(raw)
        assert normalized(observed)==expected
        budget.check()
        observations.append({'case':label,'task_bytes':len(raw),'task_sha256':sha(raw),'snapshot_seconds':seconds,
          'snapshot_entries':len(observed),'same_complete_membership':True,'exact_expected_keys_values':True,
          'single_snapshot_budget_seconds':budget.seconds,'single_snapshot_budget_passed':True})
assert (ROOT/task_relative).read_bytes()==base
result={'status':'passed_finite_snapshot_measurement','guard_source':reference(Path(guard.__file__)),
 'candidate_manifest':reference(STAGE/'candidate-manifest.json'),'source_task':reference(STAGE/'task-r1484.json'),
 'source_snapshot_seconds':source_seconds,'source_snapshot_entries':len(source),'source_normalized_digest':source_digest,
 'copied_canonical_bytes':copied_bytes,'observations':observations,
 'peak_process_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 'inventory_byte_limit':guard.MAX_BYTES,'inventory_file_limit':guard.MAX_FILES,
 'limits_note':'128 MiB is inventory/read accounting, not an RSS limit. Actual RSS is reported separately.',
 'scope':'Exact unchanged guard snapshot implementation and complete discovered canonical membership in owned fixtures. All current orchestration/history/authority retained, only synthetic bounded thread metadata added in the 8 MB fixture. No production Decision/backend/dispatch, whole-guard timing guarantee, native/scientific operation or installed mutation.',
 'live_task_preserved':True,'fixture_removed':True}
out=STAGE/'guard-snapshot-measurement-result.json'
with out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'result':reference(out),'source_seconds':source_seconds,'entries':len(source),
 'copied_bytes':copied_bytes,'observations':observations,'peak_rss':result['peak_process_rss_bytes']}),flush=True)
