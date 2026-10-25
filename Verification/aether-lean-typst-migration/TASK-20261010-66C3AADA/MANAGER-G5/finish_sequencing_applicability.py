"""Finish exact path checks after the three observed owner gates passed."""
from team import *
sys.path.insert(0,str(ROOT/'tools/physics'));import run_confined as rc
from unittest.mock import patch
s=state();assert s['revision']==440
save('sequencing-applicability-path-check-disposition.json',{'status':'manager_check_path_assumption_corrected','source':ref(str((BASE/'check_sequencing_applicability.py').relative_to(ROOT))),'observed_passes':['RUNTIME G5-RESULT-RUNTIME','NATIVE-TRUST G5-RESULT-NATIVE-R4','PROJECTOR-TARGETS G5-RESULT-PROJECTOR-TARGETS-R4'],'failure':'Manager project-relative ref helper rejected the legitimate absolute /usr/bin/sandbox-exec reference in the previously approved native closure. No digest mismatch or product validator failure occurred.','scope':'Continue only remaining path hashing/current-profile checks on unchanged Task440. Do not rerun already passed owner gates or native commands.'})
verified={sid:{k:s['orchestration']['subtasks'][sid]['verified'][-1][k] for k in ('result_id','baseline','round','inspection')} for sid in ('RUNTIME','NATIVE-TRUST','PROJECTOR-TARGETS')}
runtime=json.loads((BASE/'runtime-inspection.json').read_text());checked=[]
for r in runtime['live_declarations']:assert ref(r['path'])==r;checked.append(r)
ad=json.loads((BASE/'projector-target-adoption-round4.json').read_text())
for r in ad['trusted_closure']:
 p=pathlib.Path(r['path']);p=p if p.is_absolute() else ROOT/p
 assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],r['path']
nr=json.loads((ROOT/artifact_ref('G5-NATIVE-R4-RESULT')['path']).read_text())
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('No native launch for tracking applicability')) as launch:
 profile=rc.native_profile(nr['current_profile']);assert profile['purpose']=='initial_qualification' and launch.call_count==0
record={'status':'current_applicability_confirmed','task_revision':440,'approved_sequence':ref(str((BASE/'approved-sequencing-adoption.json').relative_to(ROOT))),'canonical_current_verifications':verified,'owner_gate_observation':'All three installed verified_current calls actually passed in the initial check before its separate absolute-path hashing error. Task440 remained unchanged; only the failed remaining path/check stage was corrected.','runtime_live_declarations':checked,'current_trusted_graph_references_rehashed':len(ad['trusted_closure']),'current_profile':nr['current_profile'],'native_calls':0,'technical_source_changes':[],'basis':'Current canonical verification, exact declared runtime source pins, all193 approved trusted graph refs and current native profile remain valid. The approved change affects plan sequencing/tracking only.','manager_check_disposition':ref(str((BASE/'sequencing-applicability-path-check-disposition.json').relative_to(ROOT))),'limits':['Earlier failures remain history with their original status.','Initial profile is not final009 production calibration.','No new native probe, compile, export, replay, provisioning or PDF run.','Actual later011 source/interface edits require affected revalidation through existing owners.']}
p=save('sequencing-current-applicability.json',record);print(json.dumps({'applicability':ref(p),'native_calls':0,'refs':len(ad['trusted_closure'])}))
