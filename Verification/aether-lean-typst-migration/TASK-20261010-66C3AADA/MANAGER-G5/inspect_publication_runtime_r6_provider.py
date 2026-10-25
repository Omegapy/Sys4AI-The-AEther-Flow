"""Observe exact references checked by the installed owner; no gate replacement."""
from operate import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();assert s['revision']==1078
a=s['orchestration']['assignments']['G5-PUBLICATION-INPUTS'];assert a['round']==6 and a['state']=='active'
seen={}
def observe(frame,event,arg):
 if event=='call' and frame.f_code is owner.evidence.__code__:
  value=frame.f_locals.get('value')
  if isinstance(value,dict) and set(value)=={'path','sha256'}:seen[(value['path'],value['sha256'])]=dict(value)
try:
 sys.setprofile(observe)
 owner.current_subtask(s['orchestration'],'PUBLICATION-INPUTS',s,ROOT,TASKDIR)
 owner.evidence_list(a['context'],ROOT,True)
finally:sys.setprofile(None)
refs=list(seen.values());old=[r for r in refs if r['path']=='aether-flow-ontology/publication/shared/pins.json']
assert not old
pre=ref(BASE/'publication-runtime-successor-r6-preimages/pins.json');assert pre in refs
assert state()['revision']==1078
v=dict(kind='actual_current_provider_reference_binding_check',task_revision=1078,scope='Real installed current_subtask including current dependent verification/acceptance/result gates and all current assignment context evidence. Call profiling observes evidence arguments only; no reader replacement.',reference_count=len(refs),operative_old_live_pins_refs=old,selected_pins_preimage=pre,orchestration_owner=ref('.agents/skills/agent-task/scripts/orchestration_state.py'),source_records=ref('tools/physics/source_records.py'),references=refs,native_calls=0,canonical_writes=0,limits='Actual owner admission and live pins pre/postimage checks still required; historical JSON is not recursively reinterpreted beyond the public owner semantics.')
p=BASE/'publication-runtime-r6-provider-binding-inspection.json'
with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps(dict(result=ref(p),reference_count=len(refs),operative_old_live_pins_refs=old)),flush=True)
