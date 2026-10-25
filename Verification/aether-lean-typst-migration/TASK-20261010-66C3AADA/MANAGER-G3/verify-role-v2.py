from team import *
w='Verification/aether-lean-typst-migration/'+TASK+'/work/ROLE-PREP/v2';r=json.loads((ROOT/w/'result.json').read_text());m=json.loads((ROOT/w/'adoption-manifest.json').read_text());checked=[]
def check(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:assert ref(v['path'])==v,v['path'];checked.append(v['path'])
  else:
   for x in v.values():check(x)
 elif isinstance(v,list):
  for x in v:check(x)
check(r);check(m)
for e in m['entries']:assert ref(e['destination'])['sha256']==e['expected_before_sha256']
pre=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/ROLE-PREP/preimages/Roles';assert all((ROOT/'Roles'/p.relative_to(pre)).read_bytes()==p.read_bytes() for p in pre.rglob('*') if p.is_file())
q=subprocess.run([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT/w/'overlay'),'validate','--format','json'],capture_output=True,text=True,check=True)
board=collab('G3-POLICY-ROLE-PREP','list');print({'visible':board['total'],'checkpoint':board['checkpoint']})
insp={'manifest':ref(w+'/adoption-manifest.json'),'supersedes_review':ref(str(BASE.relative_to(ROOT))+'/role-cutover-inspection.json'),'exact_refs_rechecked':len(set(checked)),'live_role_files_unchanged':23,'read_review':'Full original pairs and candidate diffs inspected; exact v2 two-clause charter correction explicitly conditions selected charter on actual execution, retains mandatory v2 charter and uses baseline/contract for ordinary v1. All prior science/authority limits and five physics candidates preserved.','actual_overlay_validation':json.loads(q.stdout),'owner_dispositions':[{'message_id':i,'disposition':'addressed','reason':'Final v2 candidates resolve version-specific routing and charter ambiguity with no authority expansion; accepted for staged recovery only.'} for i in ['ROLE-PREP.role-route-proposal','ROLE-PREP.role-route-proposal-v2']],'live_adoption':'pending reconciled Director/bootstrap owner operation; TASK-028 remains pending'}
ir=ref(save('role-cutover-inspection-v2.json',insp));print(ir)
event('assignment.observe',{'assignment_id':'ROLE-PREP','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g3/role_cutover_prep','agent_status':'completed'}]}},'changes':r['changes']})
event('artifact.register',{'artifact_id':'G3-ROLE-PREP-V2','assignment_id':'ROLE-PREP','source_path':w+'/result.json'})
st=state()['orchestration']['subtasks']['ROLE-CUTOVER-PREP']
event('result.record',{'result_id':'G3-RESULT-ROLE-PREP-V2','assignment_id':'ROLE-PREP','baseline':st['digest'],'round':st['round'],'acceptance_id':None,'artifact_ids':['G3-ROLE-PREP-V2'],'changes':r['changes'],'checks':[ir],'limitations':['Final staged correction only; actual live catalog recovery and TASK-028 remain pending.']})
es=['All seven pairs assessed; five physics roles plus curator pair require changes. Manager pair already supplies accountable acceptance. Final curator clauses retain v2 mandatory charter and require no invented v1 charter.','Exact diffs replace active TeX/Biber clauses with scoped Lean/Typst/APA duties, preserving separately requested LaTeX and unchanged science, authority, settings and category limits.','All exact refs/preimages and23 live role files rechecked; installed owner independently validates11-role v2 overlay. All prior evidence remains unchanged.']
event('subtask.verify',{'subtask_id':'ROLE-CUTOVER-PREP','baseline':st['digest'],'round':st['round'],'result_id':'G3-RESULT-ROLE-PREP-V2','acceptance_id':None,'artifacts':['G3-ROLE-PREP-V2'],'criteria':[{'criterion':x,'evidence':y} for x,y in zip(st['baseline']['criteria'],es)],'inspection':[ir]})
ass=[]
for row in board['items']:
 msg=row['message']
 if msg['material']:
  for target in msg['targets']:ass.append({'message_id':msg['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G3','decision_kind':'verification','decision_id':'ROLE-CUTOVER-PREP','evidence':[ir],'reason':'Reviewed final v2 preserves version2 charter/Broker limits and supplies ordinary version1 exact baseline/contract route; staged recovery only.'})
print(collab('G3-POLICY-ROLE-PREP','snapshot',{'operation_id':'role-prep-verification-v2','selected_ids':[x['message']['message_id'] for x in board['items']],'assessments':ass}))
event('artifact.register',{'artifact_id':'G3-ROLE-PREP-DISPOSITIONS-V2','assignment_id':'MANAGER-G3','source_path':str(BASE.relative_to(ROOT))+'/ROLE-CUTOVER-PREP/collaboration/snapshots/role-prep-verification-v2.json'})
