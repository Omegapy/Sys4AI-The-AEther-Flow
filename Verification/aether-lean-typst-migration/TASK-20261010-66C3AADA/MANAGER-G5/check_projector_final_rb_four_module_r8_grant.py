"""Actual committed final-review grant against the current complete trusted graph."""
from team import *
from contextlib import ExitStack
from unittest.mock import patch
import os
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);o=s['orchestration']
assert s['revision']==int(sys.argv[1]) and o['writer']=='/root/migration_manager_g5' and o['stage']=='active'
a=o['assignments']['G5-PROJECTOR-RB'];assert a['state']=='active' and a['round']==8 and a['native_id']=='/root/migration_manager_g5/projector_rb'
assert a['fit']['writes']==[str((TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RB').relative_to(ROOT))]
owner.role(a['role'],ROOT);owner.require_input_packet(o,a,s,ROOT,TASKDIR)
assert ref(BASE/'contract-G5-PROJECTOR-RB-integrated-four-module-round8.json') in a['context']
owner.acceptance_current(o,'G5-ACCEPTANCE-PROJECTOR-R8',s,ROOT,TASKDIR)
assert owner.verified_current(o,'PROJECTOR-TARGETS',s,ROOT,TASKDIR)['result_id']=='G5-RESULT-PROJECTOR-TARGETS-R10'
adref=ref(BASE/'projector-target-adoption-four-module-r10.json');assert adref['sha256']=='a7de330c9edda036b8226aae57e291b3aeef174b86f4e0b226747c29dee0fdc3';ad=json.loads((ROOT/adref['path']).read_bytes())
with ExitStack() as stack:
 guards=[(name,stack.enter_context(patch.object(obj,name,side_effect=AssertionError('Native/process entry forbidden in grant inspection')))) for obj,name in [(rc.NativeSession,'run'),(rc,'_supervise_native'),(subprocess,'Popen'),(os,'system')]]
 closure=fc._trusted_references([ad['frozen_target'],ad['target_approval'],ad['trust_review'],ad['native_inventory']]);assert closure==ad['trusted_closure'] and len(closure)==244
 fc._exclude_trusted_writes(a,closure);counts={name:m.call_count for name,m in guards};assert not any(counts.values())
assert (TASKDIR/'task.json').read_bytes()==raw
v={'status':'passed','task_revision':s['revision'],'task_sha256':hashlib.sha256(raw).hexdigest(),'assignment':a['assignment_id'],'native_id':a['native_id'],'baseline':a['baseline'],'acceptance':'G5-ACCEPTANCE-PROJECTOR-R8','writes':a['fit']['writes'],'role':a['role'],'context':a['context'],'adoption':adref,'trusted_closure':closure,'trusted_closure_refs':244,'overlaps':[],'forbidden_entry_counts':counts,'scope':'Actual committed same-reviewer grant checked through the unchanged full trusted traversal/exclusion and current owner/target/acceptance APIs. Participant acknowledgement, public admission/checkpoints and NEW release remain separate. No semantic/native rerun or fabricated owner admission.'}
p=BASE/'projector-final-RB-four-module-round8-committed-grant-exclusion.json'
with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps(ref(p)),flush=True)
