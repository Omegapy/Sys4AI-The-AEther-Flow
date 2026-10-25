"""Submit only uncommitted R6 events after exact evidence-shape correction."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
def keep(name,v):
    p=BASE/name
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();assert s['revision']==1066 and 'G5-RESULT-RUNTIME-R6' not in s['orchestration']['results']
assert s['orchestration']['assignments']['G5-RUNTIME']['state']=='completed'
for aid in ['G5-RUNTIME-R6-RESULT','G5-RUNTIME-R6-REVIEW-SNAPSHOT']:artifact_ref(aid)
original=json.loads((BASE/'runtime-r6-result-request.json').read_bytes())
corrected=copy.deepcopy(original);corrected['label']='runtime-r6-result-shape02'
corrected['data']['checks']=[{'path':x['path'],'sha256':x['sha256']} for x in original['data']['checks']]
assert all({k:v for k,v in a.items() if k!='bytes'}==b for a,b in zip(original['data']['checks'],corrected['data']['checks']))
W=BASE.parent/'work/G5-RUNTIME/dependency-runtime-v5';r=json.loads((W/'result.json').read_bytes())
inspection=ref(BASE/'runtime-dependency-round6-final-manager-inspection.json');snapshot=ref(BASE/'boards/RUNTIME/collaboration/snapshots/runtime_round6_final.json')
verification=copy.deepcopy(corrected);verification.update(label='runtime-r6-verify-shape02',kind='subtask.verify')
verification['data']=dict(subtask_id='RUNTIME',baseline=corrected['data']['baseline'],round=6,result_id='G5-RESULT-RUNTIME-R6',acceptance_id=None,
 artifacts=['G5-RUNTIME-R6-RESULT','G5-RUNTIME-R6-REVIEW-SNAPSHOT'],criteria=[dict(criterion=x['criterion'],evidence=x['disposition']+' Manager inspected the exact final result, actual current operations and 311 references with zero mismatches, and observed actual owner/native completion. Later native/PDF/scientific qualification remains separate.') for x in r['criteria']],
 inspection=[inspection,snapshot,ref(W/'result.json'),ref(W/'final-terminal-preservation-receipt.json')])
for spec in [corrected,verification]:owner.validate_event_data(spec['kind'],spec['data'])
keep('runtime-r6-evidence-shape-correction.json',dict(original=ref(BASE/'runtime-r6-result-request.json'),failure=ref(BASE/'native-reader-stage-runtime-r6-result-execution.json'),unchanged_revision=1066,
 scope='Only remove optional owner byte-size metadata from Task evidence objects. Exact path/hash identity unchanged; committed stop/artifacts not replayed. Both missing payloads pass installed schema validation.'))
for spec in [corrected,verification]:
    before=state()['revision'];request=keep(spec['label']+'-request.json',spec)
    p=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),request['path']],capture_output=True,text=True)
    out=keep(spec['label']+'-wrapper-return.json',dict(returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,revision_before=before,revision_after=state()['revision']))
    print(json.dumps(dict(event=spec['kind'],returncode=p.returncode,revision=state()['revision'],outcome=out)),flush=True)
    assert p.returncode==0,(p.stdout,p.stderr)
    assert state()['revision']==before+1
s=state();v=owner.verified_current(s['orchestration'],'RUNTIME',s,ROOT,TASKDIR)
assert v['result_id']=='G5-RESULT-RUNTIME-R6'
print(json.dumps(dict(status='verified_runtime_round6',revision=s['revision'],verification=v['result_id'])),flush=True)
