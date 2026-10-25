from team import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==717
a=s['orchestration']['assignments']['G5-PROJECTOR-IMPL'];assert a['state']=='reserved' and a['acceptance_id']=='G5-ACCEPTANCE-PROJECTOR-R4'
adopt=json.loads((BASE/'projector-target-adoption-round7.json').read_bytes())
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('native forbidden')) as native,patch.object(rc,'_supervise_native',side_effect=AssertionError('supervisor forbidden')) as supervisor:
 closure=fc._trusted_references([adopt['frozen_target'],adopt['target_approval'],adopt['trust_review'],adopt['native_inventory']])
 assert closure==adopt['trusted_closure'] and len(closure)==205
 fc._exclude_trusted_writes(a,closure)
 assert native.call_count==supervisor.call_count==0
assert (TASKDIR/'task.json').read_bytes()==raw
r=ref(save('projector-impl-r4-committed-grant-exclusion.json',{'status':'passed','task_revision':717,'task_sha256':hashlib.sha256(raw).hexdigest(),'assignment':'G5-PROJECTOR-IMPL','acceptance':a['acceptance_id'],'actual_committed_writes':a['fit']['writes'],'trusted_closure':closure,'trusted_closure_refs':205,'overlaps':[],'adoption':ref(str((BASE/'projector-target-adoption-round7.json').relative_to(ROOT))),'native_calls':0,'stage':'Actual committed reservation inspected before native launch/work. Full operative closure traversed without skipped references; prior history/derivation remain separate inspection data.'}))
fit=ref(save('projector-impl-r4-role-fit-clarification.json',{'selected_role':a['role'],'selected_pair_read':'Both complete physics-mathematics-researcher files read; bounded formal construction/verification fits this exact accepted mathematical-physics implementation, with no framework or independent-review authority.','alternative':{'name':'project-sub-agent','agents':ref('Roles/project-sub-agent/AGENTS.md'),'role':ref('Roles/project-sub-agent/ROLE.md'),'disposition':'Both complete files read. Suitable for general bounded implementation but expressly excludes unsupported specialized domain work; narrower physics mathematics role retained.'},'wording_correction':'The recorded fit rationale used implementation-engineer as an informal alternative label. There is no valid catalog role with that name; the actual general alternative is project-sub-agent. This clarification changes no selected pair, function, input, scope, criterion or settings.'}))
print(json.dumps({'exclusion':r,'role_fit_clarification':fit}),flush=True)
