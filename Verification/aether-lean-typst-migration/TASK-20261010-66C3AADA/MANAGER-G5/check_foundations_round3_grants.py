"""Current committed solver grants against the complete adopted target graph."""
from team import *
from contextlib import ExitStack
from unittest.mock import patch
import os
sys.path.insert(0,str(ROOT/'tools/physics'))
import formal_check as fc
import run_confined as rc
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

expected=int(sys.argv[1]);raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);o=s['orchestration']
assert s['revision']==expected and o['writer']=='/root/migration_manager_g5' and o['stage']=='active'
st=owner.current_subtask(o,'FOUNDATIONS',s,ROOT,TASKDIR);assert st['round']==3
adoption_ref=ref(BASE/'projector-target-adoption-four-module-r10.json')
assert adoption_ref['sha256']=='a7de330c9edda036b8226aae57e291b3aeef174b86f4e0b226747c29dee0fdc3'
ad=json.loads((ROOT/adoption_ref['path']).read_bytes())
assert owner.verified_current(o,'PROJECTOR-TARGETS',s,ROOT,TASKDIR)['result_id']=='G5-RESULT-PROJECTOR-TARGETS-R10'
assignments={}
for aid in ['G5-FOUNDATIONS-A','G5-FOUNDATIONS-B']:
 a=owner.producer(o,aid)
 assert a['round']==3 and a['baseline']==st['digest'] and a['function']=='solver'
 owner.role(a['role'],ROOT);owner.role_reads(a,a['role_reads'],current_input=True)
 owner.require_input_packet(o,a,s,ROOT,TASKDIR)
 assert a['fit']['writes']==[str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT))]
 assignments[aid]=dict(native_id=a['native_id'],writes=a['fit']['writes'],baseline=a['baseline'],role_reads=a['role_reads'])
with ExitStack() as stack:
 guards=[(name,stack.enter_context(patch.object(obj,name,side_effect=AssertionError('Native/process launch forbidden in grant check'))))
         for obj,name in [(rc.NativeSession,'run'),(rc,'_supervise_native'),(subprocess,'Popen'),(os,'system')]]
 closure=fc._trusted_references([ad['frozen_target'],ad['target_approval'],ad['trust_review'],ad['native_inventory']])
 assert closure==ad['trusted_closure'] and len(closure)==244
 for aid in assignments:fc._exclude_trusted_writes(o['assignments'][aid],closure)
 counts={name:m.call_count for name,m in guards};assert not any(counts.values())
packet=json.loads((BASE/'inputs-G5-FOUNDATIONS-round3.json').read_bytes())
for item in packet['selected_inputs']:
 assert ref(item['path'])==item
 for row in assignments.values():
  for write in row['writes']:
   assert item['path']!=write and not item['path'].startswith(write.rstrip('/')+'/')
assert (TASKDIR/'task.json').read_bytes()==raw
report=dict(status='passed',task_revision=expected,task_sha256=hashlib.sha256(raw).hexdigest(),assignments=assignments,
 common_packet=ref(BASE/'inputs-G5-FOUNDATIONS-round3.json'),common_input_count=len(packet['selected_inputs']),adoption=adoption_ref,trusted_closure=closure,trusted_closure_refs=len(closure),overlaps=[],forbidden_entry_counts=counts,
 scope='Actual committed current Foundations round3 A/B grants and exact current read bindings checked against the complete adopted graph. No current owner lease or native validation is fabricated; each owner must separately complete genuine public admission and checkpoints before its new release.')
p=BASE/'foundations-round3-committed-grant-exclusion.json'
with p.open('x') as f:json.dump(report,f,indent=2);f.write('\n')
print(json.dumps(ref(p)),flush=True)
