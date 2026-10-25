"""Actual committed final-review grant against the current complete trusted graph."""
from team import *
from contextlib import ExitStack
from unittest.mock import patch
import os
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);o=s['orchestration']
assert s['revision']==1148 and o['writer']=='/root/migration_manager_g5' and o['stage']=='active'
a=o['assignments']['G5-PROJECTOR-RB'];assert a['state']=='active' and a['round']==7 and a['native_id']=='/root/migration_manager_g5/projector_rb'
assert a['fit']['writes']==[str((TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RB').relative_to(ROOT))]
owner.role(a['role'],ROOT);owner.require_input_packet(o,a,s,ROOT,TASKDIR)
owner.acceptance_current(o,'G5-ACCEPTANCE-PROJECTOR-R7',s,ROOT,TASKDIR)
assert owner.verified_current(o,'PROJECTOR-TARGETS',s,ROOT,TASKDIR)['result_id']=='G5-RESULT-PROJECTOR-TARGETS-R9'
adref=ref(BASE/'projector-target-adoption-runtime-r9.json');assert adref['sha256']=='731b896b9d2d68443008f0271166e8fb06cc46bd12317bf6461f8c65ac417920';ad=json.loads((ROOT/adref['path']).read_bytes())
with ExitStack() as stack:
 guards=[(name,stack.enter_context(patch.object(obj,name,side_effect=AssertionError('Native/process entry forbidden in grant inspection')))) for obj,name in [(rc.NativeSession,'run'),(rc,'_supervise_native'),(subprocess,'Popen'),(os,'system')]]
 closure=fc._trusted_references([ad['frozen_target'],ad['target_approval'],ad['trust_review'],ad['native_inventory']]);assert closure==ad['trusted_closure'] and len(closure)==234
 fc._exclude_trusted_writes(a,closure);counts={name:m.call_count for name,m in guards};assert not any(counts.values())
assert (TASKDIR/'task.json').read_bytes()==raw
v={'status':'passed','task_revision':1148,'task_sha256':hashlib.sha256(raw).hexdigest(),'assignment':a['assignment_id'],'native_id':a['native_id'],'baseline':a['baseline'],'acceptance':'G5-ACCEPTANCE-PROJECTOR-R7','writes':a['fit']['writes'],'role':a['role'],'context':a['context'],'adoption':adref,'trusted_closure':closure,'trusted_closure_refs':234,'overlaps':[],'forbidden_entry_counts':counts,'scope':'Actual committed same-reviewer grant checked through the unchanged full trusted traversal/exclusion and current owner/target/acceptance APIs. Participant acknowledgement, public admission/checkpoints and NEW release remain separate. No semantic/native rerun or fabricated owner admission.'}
p=BASE/'projector-final-RB-runtime-round7-committed-grant-exclusion.json'
with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps(ref(p)),flush=True)
