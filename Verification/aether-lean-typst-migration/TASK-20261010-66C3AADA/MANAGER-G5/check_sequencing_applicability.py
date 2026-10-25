"""Reopen current owner evidence; no native execution or implementation changes."""
from team import *
sys.path.insert(0,str(ROOT/'tools/physics'));import source_records as sr;import run_confined as rc
from unittest.mock import patch
s=state();owner=sr.task_provider();verified={}
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Native execution forbidden for tracking applicability')) as launch:
 for sid in ('RUNTIME','NATIVE-TRUST','PROJECTOR-TARGETS'):
  v=owner.orch.versioned(lambda task:owner.orch.verified_current(task['orchestration'],sid,task,ROOT,TASKDIR))(s)
  verified[sid]={'result_id':v['result_id'],'baseline':v['baseline'],'round':v['round'],'inspection':v['inspection']}
  print(json.dumps({'current_owner_verification':sid,'result':v['result_id']}),flush=True)
 runtime=json.loads((BASE/'runtime-inspection.json').read_text());checked=[]
 for r in runtime['live_declarations']:
  assert ref(r['path'])==r;checked.append(r)
 ad=json.loads((BASE/'projector-target-adoption-round4.json').read_text())
 for r in ad['trusted_closure']:assert ref(r['path'])==r
 nr=json.loads((ROOT/artifact_ref('G5-NATIVE-R4-RESULT')['path']).read_text());profile=rc.native_profile(nr['current_profile']);assert profile['purpose']=='initial_qualification'
 assert launch.call_count==0
record={'status':'current_applicability_confirmed','task_revision':s['revision'],'approved_sequence':ref(str((BASE/'approved-sequencing-adoption.json').relative_to(ROOT))),'canonical_current_verifications':verified,'runtime_live_declarations':checked,'current_trusted_graph_references_rehashed':len(ad['trusted_closure']),'current_profile':nr['current_profile'],'native_calls':0,'technical_source_changes':[],'basis':'Installed owner verified_current gates pass for retained runtime and final native/target results. Current declared runtime source pins and all193 approved trusted graph refs match. Current native profile validates. The approved change affects plan sequencing and tracking context only.','limits':['Earlier failed observations remain history with their original status.','Initial profile is not final009 production calibration.','No new native probe, compile, export, replay, provisioning or PDF run was performed.','Actual later011 source/interface edits will be inspected for affected qualification/formal/target revalidation.']}
p=save('sequencing-current-applicability.json',record);print(json.dumps({'applicability':ref(p),'native_calls':0}))
