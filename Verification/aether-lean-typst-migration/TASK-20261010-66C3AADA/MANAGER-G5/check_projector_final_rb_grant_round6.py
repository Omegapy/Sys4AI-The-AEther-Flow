from team import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==971
adopt=json.loads((BASE/'projector-target-adoption-reader-r8.json').read_bytes())
a=s['orchestration']['assignments']['G5-PROJECTOR-RB']
assert a['state']=='active' and a['round']==6 and a['function']=='reviewer'
assert a['fit']['writes']==[str(TASKDIR.relative_to(ROOT))+'/artifacts/orchestration/work/G5-PROJECTOR-RB']
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('native forbidden')) as native,patch.object(rc,'_supervise_native',side_effect=AssertionError('supervisor forbidden')) as supervisor:
 closure=fc._trusted_references([adopt['frozen_target'],adopt['target_approval'],adopt['trust_review'],adopt['native_inventory']])
 assert closure==adopt['trusted_closure'] and len(closure)==205
 fc._exclude_trusted_writes(a,closure)
 assert native.call_count==supervisor.call_count==0
assert (TASKDIR/'task.json').read_bytes()==raw
aware=json.loads(json.loads((BASE/'projector-rb-integrated-r6-oct20-awareness.json').read_bytes())['stdout']);assert aware['curator_awareness']['state']=='clear' and not aware['mutated']
assert not (BASE/'projector-final-rb-r6-committed-grant-exclusion.json').exists()
r=ref(save('projector-final-rb-r6-committed-grant-exclusion.json',{'status':'passed','task_revision':971,'task_sha256':hashlib.sha256(raw).hexdigest(),'assignment':a['assignment_id'],'native_id':a['native_id'],'writes':a['fit']['writes'],'baseline':a['baseline'],'acceptance':a['acceptance_id'],'trusted_closure':closure,'trusted_closure_refs':205,'overlaps':[],'adoption':ref(str((BASE/'projector-target-adoption-reader-r8.json').relative_to(ROOT))),'awareness':ref(str((BASE/'projector-rb-integrated-r6-oct20-awareness.json').relative_to(ROOT))),'native_calls':0,'scope':'Actual committed current designated final RB grant checked against complete unchanged operative graph. Same exact fixed reviewer workspace root retained; canonical Lean/Research remain protected. Fresh actual role/input reads and current own lease still required before work release.'}))
print(json.dumps(r),flush=True)
