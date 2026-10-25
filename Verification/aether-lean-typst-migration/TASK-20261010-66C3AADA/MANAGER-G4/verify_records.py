from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G4-RECORDS';r=json.loads((w/'result.json').read_text())
assert ref(w/'result.json')['sha256']=='29e50e9ad4e949cc14bdbc3a93a2e8193b10985a0fe970a07c93f4cae49b79e9'
def walk(d):
 if isinstance(d,dict):
  if set(d)=={'path','sha256'}:yield d
  else:
   for x in d.values():yield from walk(x)
 elif isinstance(d,list):
  for x in d:yield from walk(x)
for x in walk(r):assert ref(x['path'])==x,x
for x in r['collaboration_checkpoints']:
 d=json.loads((ROOT/x['path']).read_text());d=json.loads(d['stdout']);assert d['remaining']==0 and not d['items']
board=collab('G4-POLICY-RECORDS-ADMISSION','digest',extra=('--unread','--items','20'));assert board['remaining']==0;save('records-board.json',board)
health=json.loads((w/'health.json').read_text());tests=json.loads((w/'focused-tests.json').read_text());assert tests['returncode']==0 and 'Ran 7 tests' in tests['stderr']
# Keep direct live implementation checks; optional immutable collection scripts
# and diagnostics remain fully hash-bound in the registered result artifact.
selected=[x for x in r['checks'] if pathlib.Path(x['path']).name in ['health.json','actual-owner-checks.json','source-and-schema-checks.json','focused-tests.json','original-record-preservation.json']]
inspection=save('records-inspection.json',{'result':ref(w/'result.json'),'live_files':r['changes'],'all_returned_checks_rehashed':r['checks'],'board':ref(BASE/'records-board.json'),'inspection':'Read complete result, both current collection scripts and actual owner/test observations; verified every result reference. All9 retained live files match prior implementation; actual current G4 admission, historical rejection and seven focused tests pass. Empty four checkpoints and board. Corrected collector errors are preserved and do not change product code.','scope':'Record/admission revalidation only. Missing formal/native providers remain fail closed; no theorem/runtime/PDF acceptance.'})
event('assignment.observe',{'assignment_id':'G4-RECORDS','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g4/records_revalidation','agent_status':'completed'}]}},'changes':[]})
event('artifact.register',{'artifact_id':'G4-RECORDS-RESULT','assignment_id':'G4-RECORDS','source_path':str((w/'result.json').relative_to(ROOT))})
st=state()['orchestration']['subtasks']['RECORDS-ADMISSION']
event('result.record',{'result_id':'G4-RESULT-RECORDS','assignment_id':'G4-RECORDS','acceptance_id':None,'baseline':st['digest'],'round':st['round'],'artifact_ids':['G4-RECORDS-RESULT'],'changes':r['changes'],'checks':selected,'limitations':['Retained records/admission only; actual formal/native producers and integrated acceptance remain pending.']})
texts=['Exact50 schema definitions and typed locators retained; tests reject narrative/provenance proof promotion.','Seven focused tests cover mode/premise/model/cycle/type/finite-JSON gates; current native admission passes. Production formal trust remains separate and fail closed.','Frozen v1 schemas, seven audit files and family preserved; actual historical readers report zero current deliveries and import no retired runner.','Real G4-RECORDS exact namespace admitted; forged actor/assignment rejected. Isolated actual-state grant-shape negatives reject broad and ambiguous grants.','Actual historical admission resolves provenance and rejects current lease; two-key references unchanged.','All three packet functions retain shared frozen_context and owner gates; current generic workflow_chain observed read-only. Full scientific integration remains later scope.']
event('subtask.verify',{'subtask_id':'RECORDS-ADMISSION','baseline':st['digest'],'round':st['round'],'result_id':'G4-RESULT-RECORDS','acceptance_id':None,'artifacts':['G4-RECORDS-RESULT'],'criteria':[{'criterion':c,'evidence':e} for c,e in zip(st['baseline']['criteria'],texts)],'inspection':[ref(inspection)]})
print('revision',state()['revision'],'compact',len(json.dumps(state(),separators=(',',':')).encode()))
