from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G4-FORMAT';r=json.loads((w/'result.json').read_text())
assert ref(w/'result.json')['sha256']=='bf208d15b1d455688c719e2123fdc0abaf0bc6f0fad51876ab81af3099109765'
def walk(d):
 if isinstance(d,dict):
  if set(d)=={'path','sha256'}:yield d
  else:
   for x in d.values():yield from walk(x)
 elif isinstance(d,list):
  for x in d:yield from walk(x)
for x in walk(r):assert ref(x['path'])==x,x
c=json.loads((w/'checks.json').read_text());assert c['outcome']=='passed'
for x in c['exact_reference_checks']:assert ref(x['path'])==x,x
board=collab('G4-POLICY-FORMAT-POLICY','digest',extra=('--unread','--items','20'));assert board['remaining']==0;save('format-board.json',board)
inspection=save('format-inspection.json',{'result':ref(w/'result.json'),'live_files':r['changes'],'checks':r['checks'],'board':ref(BASE/'format-board.json'),'inspection':'Read complete result and checker; rehashed all43 checked refs and every returned ref. Inspected exact format mentions against full unchanged scoped source guidance. Owner receipt/preimages, current validator/classifications,28 links and five outputs agree; root/original skills preserved. Role recovery checked as journal/catalog provenance only, with live pairs reserved for dedicated revalidation. No new material issue.','limit':'TASK005 only; final028/029 and runtime/proof/PDF gates remain pending.'})
event('assignment.observe',{'assignment_id':'G4-FORMAT','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g4/format_revalidation','agent_status':'completed'}]}},'changes':[]})
event('artifact.register',{'artifact_id':'G4-FORMAT-RESULT','assignment_id':'G4-FORMAT','source_path':str((w/'result.json').relative_to(ROOT))})
st=state()['orchestration']['subtasks']['FORMAT-POLICY'];selected=[x for x in r['checks'] if pathlib.Path(x['path']).name in ['checks.json','collaboration-checkpoints.json']]
event('result.record',{'result_id':'G4-RESULT-FORMAT','assignment_id':'G4-FORMAT','acceptance_id':None,'baseline':st['digest'],'round':st['round'],'artifact_ids':['G4-FORMAT-RESULT'],'changes':r['changes'],'checks':selected,'limitations':['Scoped format005 revalidation; final028/029 integration and native qualification remain pending.']})
texts=['Complete parent, unchanged specialization, adapter and exact edit/evidence order retained; scientific, citation and five edit-mode duties preserved.','Five current outputs select Lean/Typst and distinguish historical TeX/standalone work. Full final029 cutover remains separate.','Four adopted destinations match retained owner receipt/candidates/preimages; current ownership validator and classifications pass. Root/original skills unchanged; seven-file role recovery journal/catalog agree.']
event('subtask.verify',{'subtask_id':'FORMAT-POLICY','baseline':st['digest'],'round':st['round'],'result_id':'G4-RESULT-FORMAT','acceptance_id':None,'artifacts':['G4-FORMAT-RESULT'],'criteria':[{'criterion':c,'evidence':e} for c,e in zip(st['baseline']['criteria'],texts)],'inspection':[ref(inspection)]})
print('revision',state()['revision'],'compact',len(json.dumps(state(),separators=(',',':')).encode()))
