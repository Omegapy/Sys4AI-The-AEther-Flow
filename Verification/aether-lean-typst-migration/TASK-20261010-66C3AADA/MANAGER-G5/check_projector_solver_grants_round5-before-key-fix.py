from team import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==776
adopt=json.loads((BASE/'projector-target-adoption-round7.json').read_bytes())
rows=[]
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('native forbidden')) as native,patch.object(rc,'_supervise_native',side_effect=AssertionError('supervisor forbidden')) as supervisor:
 closure=fc._trusted_references([adopt['frozen_target'],adopt['target_approval'],adopt['trust_review'],adopt['native_inventory']])
 assert closure==adopt['trusted_closure'] and len(closure)==205
 for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B']:
  a=s['orchestration']['assignments'][aid];assert a['state']=='active' and a['round']==5
  fc._exclude_trusted_writes(a,closure)
  rows.append({'assignment':aid,'native_id':a['native_id'],'writes':a['fit']['writes'],'baseline':a['baseline_sha256']})
 assert native.call_count==supervisor.call_count==0
assert (TASKDIR/'task.json').read_bytes()==raw
aware=json.loads((BASE/'projector-team-round5-awareness.json').read_bytes());assert aware['awareness']['state']=='clear' and not aware['canonical_writes']
r=ref(save('projector-solvers-r5-committed-grant-exclusion.json',{'status':'passed','task_revision':776,'task_sha256':hashlib.sha256(raw).hexdigest(),'assignments':rows,'trusted_closure':closure,'trusted_closure_refs':205,'overlaps':[],'adoption':ref(str((BASE/'projector-target-adoption-round7.json').relative_to(ROOT))),'awareness':ref(str((BASE/'projector-team-round5-awareness.json').relative_to(ROOT))),'native_calls':0,'scope':'Actual committed R5 grants checked against complete current operative graph before work release. Historical provenance stays separately retained. Future actual implementer grant requires its own check.'}))
print(json.dumps(r))
