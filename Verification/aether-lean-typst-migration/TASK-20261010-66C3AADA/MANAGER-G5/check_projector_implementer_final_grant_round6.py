from team import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==975
adopt=json.loads((BASE/'projector-target-adoption-reader-r8.json').read_bytes())
a=s['orchestration']['assignments']['G5-PROJECTOR-IMPL']
assert a['state']=='active' and a['round']==6 and a['acceptance_id']=='G5-ACCEPTANCE-PROJECTOR-R6'
assert a['fit']['writes']==['Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-IMPL']
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('native forbidden')) as native,patch.object(rc,'_supervise_native',side_effect=AssertionError('supervisor forbidden')) as supervisor:
 closure=fc._trusted_references([adopt['frozen_target'],adopt['target_approval'],adopt['trust_review'],adopt['native_inventory']])
 assert closure==adopt['trusted_closure'] and len(closure)==205
 fc._exclude_trusted_writes(a,closure)
 assert native.call_count==supervisor.call_count==0
assert (TASKDIR/'task.json').read_bytes()==raw
aware=json.loads(json.loads((BASE/'projector-impl-final-r6-oct20-awareness.json').read_bytes())['stdout']);assert aware['curator_awareness']['state']=='clear' and not aware['mutated']
assert not (BASE/'projector-implementer-final-r6-committed-grant-exclusion.json').exists()
r=ref(save('projector-implementer-final-r6-committed-grant-exclusion.json',{'status':'passed','task_revision':975,'task_sha256':hashlib.sha256(raw).hexdigest(),'assignment':a['assignment_id'],'native_id':a['native_id'],'writes':a['fit']['writes'],'baseline':a['baseline'],'acceptance':a['acceptance_id'],'trusted_closure':closure,'trusted_closure_refs':205,'overlaps':[],'adoption':ref(str((BASE/'projector-target-adoption-reader-r8.json').relative_to(ROOT))),'awareness':ref(str((BASE/'projector-impl-final-r6-oct20-awareness.json').relative_to(ROOT))),'native_calls':0,'scope':'Actual committed current final-stage IMPL evidence-only grant checked against complete unchanged operative graph. Same exact workspace root retained; canonical Lean/Research remain protected. Fresh actual role/input reads and current own lease still required before work release.'}))
print(json.dumps(r),flush=True)
