"""Track verified007/008 implementation and explicit future pilot checks."""
from track_progress import *
if __name__ == '__main__':
 r=json.loads((ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE/result.json').read_text())
 plan=call(['show',PLAN])['data']['canonical']
 locator='Verification/aether-lean-typst-migration/'+TASK+'/MANAGER-G5/native-inspection.json; Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/G5-NATIVE-RESULT.json'
 for sid,offset in [('TASK-007',0),('TASK-008',3)]:
  t=next(x for x in plan['tasks'] if x['task_id']==sid)
  if t['status']=='planned':progress('update-task',sid,{'patch':{'status':'in_progress'},'summary':'Record the already executed grouped implementation under current verified NATIVE-TRUST evidence.'})
  for i,row in enumerate(r['criteria'][offset:offset+3],1):
   progress('record-evidence',sid,{'evidence_type':'inspection','result_status':'passed','description':'Criterion: '+row['requirement'],'locator_or_command':locator,'observed_result':row['observation']+' Manager independently reopened current pure evidence with native execution forbidden, checked all48 direct references and47 preserved source bindings, and verified original scope at Task revision377. Scientific pilot acceptance remains TASK-009.','verification_level':'static_checks_passed','observation_source':'agent','summary':'Record implementation criterion '+str(i)+' with exact current scope and evidence.'})
  for i,step in enumerate(t['verification_steps']):
   future=(sid=='TASK-007' and i==2) or (sid=='TASK-008' and i==1)
   if future:
    result='Not yet exercised: this planned step explicitly depends on the real TASK-009 pilot and its new calibrated profile. Current007/008 implementation and operational qualification passed; scientific Gate A and production acceptance remain open under original009. Exact target/shared semantics and owner/current-input gates will be preserved.'
   else:
    result=('Actual selected-host boundary/read-write/socket/hardlink/cancellation observations and explicit unknown-child failures are retained; current exact profile and pure context checks passed.' if sid=='TASK-007' else 'Pinned version-specific trusted import/export and complete-module local-helper proof/replay were observed; exact source/object/dependency/schema freshness was inspected. Scientific acceptance is not claimed.')
   progress('record-evidence',sid,{'evidence_type':'not_exercised' if future else ('runtime' if i==0 else 'inspection'),'result_status':'not_exercised' if future else 'passed','description':'Planned verification step: '+step,'locator_or_command':locator,'observed_result':result,'verification_level':'not_exercised' if future else ('runtime_observed' if i==0 else 'static_checks_passed'),'observation_source':'agent','summary':'Record '+('explicit later pilot gate' if future else 'observed implementation check')+' for planned verification step '+str(i+1)+'.'})
  progress('update-task',sid,{'patch':{'status':'completed'},'summary':'All original implementation criteria verified under current exact native evidence. Explicit production checks delegated by this original unit to TASK-009 remain recorded as not yet exercised; no scientific acceptance or calibrated-limit claim.'})
