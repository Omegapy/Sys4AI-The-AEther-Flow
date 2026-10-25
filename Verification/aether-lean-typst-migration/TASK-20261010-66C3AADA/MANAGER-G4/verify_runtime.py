from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G4-RUNTIME';r=json.loads((w/'result.json').read_text())
assert ref(w/'result.json')['sha256']=='44da402dec4393dd2098dd81a54d780b5c664ad15b11b6020a50b52932dcfaff'
def walk(d):
 if isinstance(d,dict):
  if set(d)=={'path','sha256'}:yield d
  else:
   for x in d.values():yield from walk(x)
 elif isinstance(d,list):
  for x in d:yield from walk(x)
for x in walk(r):assert ref(x['path'])==x,x
for x in r['collaboration_checkpoints']:
 d=json.loads((ROOT/x['path']).read_text());d=json.loads(d['stdout']) if 'stdout' in d else d;assert d['total']==0
supp=BASE/'runtime-manager-preservation-supplement.json';d=json.loads(supp.read_text())
for x in d['current_refs']:assert ref(x['path'])==x
app=json.loads((w/'applicability.json').read_text());prepared=json.loads((w/'prepared-files-current.json').read_text());assert app['drift']==[] and all(not x['mismatches'] and not x['additional_files'] for x in prepared['roots'])
for x in app['official_installed_source_matches']:
 assert ref(x['installed_source']['path'])==x['installed_source'] and x['installed_source']['sha256']==x['retained_source']['sha256']
board=collab('G4-POLICY-RUNTIME','digest',extra=('--unread','--items','20'));assert board['remaining']==0;save('runtime-board.json',board)
inspection=save('runtime-inspection.json',{'result':ref(w/'result.json'),'live_declarations':r['changes'],'checks':r['checks'],'manager_two_input_check':ref(supp),'board':ref(BASE/'runtime-board.json'),'inspection':'Read complete checker, applicability, full prepared-tree observations, versions and ignore checks; rehashed all returned refs and eight installed source pairs. Complete selected47554-entry worker inventory reports zero drift/additions; nine package pins/cleanliness and17 fonts match. Manager separately verifies two excluded Python inputs; all10 are covered. No repeated proof/reprovision required. Four empty checkpoints and manager digest.','limit':'Provisioning compatibility only. Retained probe log lacked independent source/object hashes; current observation does not backdate proof authentication. Host confinement/exporter/environment/axiom/target/calibrated limits/native publication remain unqualified.'})
event('assignment.observe',{'assignment_id':'G4-RUNTIME','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g4/runtime_revalidation','agent_status':'completed'}]}},'changes':[]})
event('artifact.register',{'artifact_id':'G4-RUNTIME-RESULT','assignment_id':'G4-RUNTIME','source_path':str((w/'result.json').relative_to(ROOT))})
st=state()['orchestration']['subtasks']['RUNTIME'];selected=[x for x in r['checks'] if not x['path'].endswith('.py')]
event('result.record',{'result_id':'G4-RESULT-RUNTIME','assignment_id':'G4-RUNTIME','acceptance_id':None,'baseline':st['digest'],'round':st['round'],'artifact_ids':['G4-RUNTIME-RESULT'],'changes':r['changes'],'checks':selected,'limitations':['Prepared compatibility only; confinement, trusted proof acceptance, production bounds and native publication remain pending.']})
texts=['Pinned Lean4.34/mathlib/Typst0.15.1,17fonts and47554 prepared entries match. Eight installed sources equal official snapshots. Prior observed compile/replay remains compatibility evidence, not authenticated proof.','Nine package revisions and tracked cleanliness pass; eight ignore assertions preserve canonical research. No fetch, update or compile repeated.','Python3.12.13/PyMuPDF1.28.2 and prior declarations preserved; eight worker and two manager input checks cover all10. No environment or provisioning change.']
event('subtask.verify',{'subtask_id':'RUNTIME','baseline':st['digest'],'round':st['round'],'result_id':'G4-RESULT-RUNTIME','acceptance_id':None,'artifacts':['G4-RUNTIME-RESULT'],'criteria':[{'criterion':c,'evidence':e} for c,e in zip(st['baseline']['criteria'],texts)],'inspection':[ref(inspection)]})
print('revision',state()['revision'],'compact',len((json.dumps(state(),ensure_ascii=False,separators=(',',':'))+'\n').encode()))
