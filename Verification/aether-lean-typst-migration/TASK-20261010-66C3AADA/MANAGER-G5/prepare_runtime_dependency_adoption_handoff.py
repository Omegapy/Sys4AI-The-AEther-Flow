"""Bind the actual new baseline before the same-native material message."""
from operate import *
from resume_from_r958 import keep
import copy
s=state();o=s['orchestration'];a=o['assignments']['G5-RUNTIME'];st=o['subtasks']['RUNTIME']
assert s['revision']==1061 and st['round']==6 and a['state']=='completed' and o['writer']=='/root/migration_manager_g5'
assert a['native_id']=='/root/migration_manager_g5/runtime_revalidation'
p=json.loads((BASE/'runtime-dependency-round6-adoption-prepared.json').read_bytes());cp=p['contract'];contract=json.loads((ROOT/cp['path']).read_bytes())
assert st['baseline']==json.loads((ROOT/p['definition']['path']).read_bytes())['baseline']
current_baseline=ref(TASKDIR/('artifacts/orchestration/baseline_'+st['digest']+'.json'))
replaced=[];context=[]
for x in a['context']:
 if x['path']==p['mutable_input_replacement']['old']['path']:
  assert x==p['mutable_input_replacement']['old'];context.append(p['mutable_input_replacement']['new']);replaced.append(x)
 else:context.append(x)
assert len(replaced)==1
context += [*p['source_refs'],cp,p['instructions'],current_baseline,ref(BASE/'runtime-dependency-r6-native-settings.json'),ref(BASE/'runtime-dependency-r6-awareness.json')]
context=list({(x['path'],x['sha256']):x for x in context}.values())
assert all(x['path']!=p['mutable_input_replacement']['old']['path'] for x in context)
for x in context:
 assert ref(x['path'])==x
 assert (ROOT/x['path']).stat().st_size<=250000,x['path']
fit=copy.deepcopy(a['fit']);fit.update(objective='Install the exact reviewed pinned runtime successor and observe separate minimal offline two-import compatibility.',deliverable='Exact coherent adoption receipt, complete preserved/added inventory, actual offline compatibility and original three criterion dispositions.',authority='Already authorized full-plan local provisioning, now limited to the committed 358 envelopes and closed 20,912-destination publisher; executable operations require exact new manager release.',stop='Return actual completed adoption/compatibility and all original criteria, or preserved exact failed partial state, then stop all helpers and writes.',writes=contract['writes'])
material=keep('runtime-dependency-round6-adoption-material-inputs.json',{'assignment_id':a['assignment_id'],'native_id':a['native_id'],'role':contract['role'],'fit':fit,'runtime':{'tools':a['runtime']['tools'],'depth':a['runtime']['depth'],'available_slots':2,'evidence':[p['observation'],ref(BASE/'runtime-dependency-r6-native-settings.json')]},'context':context,'contract':cp,'baseline':current_baseline,'round':6,'reason':'Same completed runtime owner receives the actual exact installed baseline, reviewed publisher/operation and frozen runtime-inputs preimage; genuine current read/admission and new executable release precede installation.','material_input_before_wake':True,'historical_context_disposition':'Prior contracts/results retain provenance. Current round 6 contract and baseline govern exact installed scope; no historical no-install scope is presented as current authority.'})
print(json.dumps({'material':material,'context_refs':len(context),'baseline':current_baseline,'replaced_live_inputs':replaced,'contract':cp}),flush=True)
