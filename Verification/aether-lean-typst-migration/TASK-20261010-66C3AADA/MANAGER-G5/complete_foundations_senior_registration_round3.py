"""Only the uncommitted synthesis event after actual 1401/1402 prefix."""
from operate import *
inspection_ref=ref(BASE/'foundations-manager-SEN-round3-inspection-v2.json')
inspection=json.loads((ROOT/inspection_ref['path']).read_bytes())
assert inspection['status']=='passed_for_current_proposal_acceptance_only'
s=state();o=s['orchestration'];assert s['revision']==1402
assert o['assignments']['G5-FOUNDATIONS-SEN']['state']=='completed'
assert 'G5-SYNTHESIS-FOUNDATIONS-R3' not in o['syntheses']
canonical=TASKDIR/'artifacts/orchestration/G5-FOUNDATIONS-SEN-R3-SYNTHESIS.json'
assert ref(canonical)['sha256']==inspection['handoff']['sha256']
assert canonical.read_bytes()==(ROOT/inspection['handoff']['path']).read_bytes()
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
c=owner.candidate_set(o,'FOUNDATIONS',s,ROOT,TASKDIR);r=owner.review_set(o,'FOUNDATIONS',c,ROOT,TASKDIR)
st=owner.current_subtask(o,'FOUNDATIONS',s,ROOT,TASKDIR)
data={'synthesis_id':'G5-SYNTHESIS-FOUNDATIONS-R3','assignment_id':'G5-FOUNDATIONS-SEN','candidate_ids':c,'review_ids':r,'baseline':st['digest'],'round':3,'artifact_id':'G5-FOUNDATIONS-SEN-R3-SYNTHESIS','dispositions':inspection['canonical_dispositions'],'resolved_conflicts':[]}
assert set(data['dispositions']['differences'])=={'complementary','terminology','scope','evidence','exclusive'}
spec={'label':'foundations-round3-synthesis-SEN-r3-classified','kind':'synthesis.record','data':data,
 'summary':'Record only missing current Foundations senior synthesis with exact required five-way difference classification.',
 'evidence':['Actual 8703 terminal21280d preserved successful stop1401/artifact1402 and the refused original synthesis event.','Exact final inspection '+inspection_ref['path']+' SHA256 '+inspection_ref['sha256']+'; unchanged selected source, original criteria and all individual unresolved obligations retained.'],
 'current_summary':'Original015 remains active under sole MANAGER-G5 with all33requirements/34units/ninepapers.',
 'next_step':'After actual synthesis terminal, perform current board disposition and exact proposal acceptance; no independent target or implementation credit yet.'}
request=BASE/'foundations-synthesis-SEN-r3-classified-request.json'
with request.open('x') as f:json.dump(spec,f,indent=2);f.write('\n')
run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(request.relative_to(ROOT))],capture_output=True,text=True)
out=BASE/'foundations-synthesis-SEN-r3-classified-wrapper-return.json'
with out.open('x') as f:json.dump({'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr},f,indent=2);f.write('\n')
print(run.stdout,run.stderr,flush=True);assert run.returncode==0
assert state()['revision']==1403
