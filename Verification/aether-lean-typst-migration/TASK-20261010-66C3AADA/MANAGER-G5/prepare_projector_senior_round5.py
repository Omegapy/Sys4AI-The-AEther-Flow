"""Prepare only after genuine current mapped passes and actual terminal handoffs."""
from team import *
s=state();o=s['orchestration'];st=o['subtasks']['PROJECTOR'];assert st['round']==5
roster=ref(str((BASE/'projector-r5-reviewer-terminal-roster.json').relative_to(ROOT)));observed=json.loads((ROOT/roster['path']).read_bytes())['receipt']['result']['agents']
for letter in 'AB':
 aid='G5-PROJECTOR-R'+letter;a=o['assignments'][aid];assert a['state']=='completed'
 row=next(x for x in observed if x['agent_name']==a['native_id']);status=row['agent_status'];assert status=='completed' or isinstance(status,dict) and set(status)=={'completed'}
 r=o['reviews']['G5-REVIEW-PROJECTOR-'+letter+'-R5'];assert r['outcome']=='passed' and r['baseline']==st['digest'] and r['round']==5
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True));cr=ref(save('catalog-projector-senior-round5.json',cat))
aid='G5-PROJECTOR-SEN';a=o['assignments'][aid];assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/projector_senior'
role=copy.deepcopy(a['role']);role['catalog']=cr;r=next(x for x in cat['valid_roles'] if x['name']==role['name'])
for key in ['agents_sha256','role_sha256']:assert r[key]==role[key]
assert ref(role['agents_path'])['sha256']==role['agents_sha256'] and ref(role['role_path'])['sha256']==role['role_sha256']
policy=json.loads((ROOT/artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes());assert policy['participants'][aid]['namespace']==a['fit']['writes'][0]+'/collaboration'
extra=[artifact_ref('G5-PROJECTOR-'+x+'-R5-CANDIDATE') for x in 'AB']+[artifact_ref('G5-PROJECTOR-R'+x+'-R5-REVIEW') for x in 'AB']
extra += [ref(str((BASE/n).relative_to(ROOT))) for n in ['projector-senior-instructions-round5.md','projector-reviews-manager-inspection-round5.json','projector-round5-first-assessment-barrier.json','projector-r4-director-read-timing-disposition.json','boards/PROJECTOR/collaboration/snapshots/projector_senior_r5_manager.json','projector-r5-candidate-operational-inspection.json','projector-round5-manager-page-observations.json']]
extra += [artifact_ref('G5-PROJECTOR-SEN-R4-SYNTHESIS'),artifact_ref('G5-PROJECTOR-IMPL-R4-RESULT'),artifact_ref('G5-PROJECTOR-RB-R4-INTEGRATED-REVIEW')]
terminal=json.loads((ROOT/extra[-2]['path']).read_bytes());assert terminal['result']['sha256']=='e9a484d70415131aa4ebf5870931777be8c3365a01feaff31113ee3af13a36c8';extra.append(terminal['result'])
for x in extra+st['baseline']['inputs']:assert ref(x['path'])==x
instructions=(BASE/'projector-senior-instructions-round5.md').read_text()
cp=json.loads((BASE/('contract-'+aid+'.json')).read_bytes());cp.update(role=role,baseline=baseline_ref('PROJECTOR'),inputs=st['baseline']['inputs'],additional_context=extra,objective=st['baseline']['objective'],criteria=st['baseline']['criteria'],protected=st['baseline']['protected'],instructions=instructions,deliverable='Immutable synthesis-round5.json with all original3criteria and full dispositions, exact unchanged source selection, concrete current pure implementation-applicability sequence for retained integrated positive/negative/review/resource evidence, and genuine current native research_draft/all-page promotion. Historical publication trees remain history; no blanket transitive current-source claim or new formal campaign without an actual affected gate.')
cpath=save('contract-'+aid+'-round5.json',cp);fit=copy.deepcopy(a['fit']);fit['deliverable']=cp['deliverable'];fit['stop']='Exact current senior synthesis and native draft handoff complete or a concrete preserved current defect; all owned handles terminal and writes stopped.'
runtime=copy.deepcopy(a['runtime']);runtime['available_slots']=2;runtime['evidence']=[ref(save('native-'+aid+'-round5.json',{'actual_observation':roster,'scope':'Actual current manager observation records both mapped reviewers terminal. Root/manager remain active, two of four slots available. Prior actual senior completion retained; omitted roster entries are not new stop observations. Same native identity restored only through material input/followup.','inheritance':'Exact original inherited model and reasoning effort retained; no override, replacement or context fork.'}))]
payload={'assignment_id':aid,'role':role,'fit':fit,'runtime':runtime,'context':[baseline_ref('PROJECTOR'),*st['baseline']['inputs'],*extra,ref(cpath)],'reason':'Same original senior current-version synthesis following exact current candidates and mapped passes. Preserve every original criterion, actual timing/provenance, exact original integrated science and genuinely affected publication update; distinct implementer must substantiate retained formal/review/negative/resource applicability with current readers.'}
save('inputs-handoff-'+aid+'-round5-pending.json',payload);print(json.dumps({'contract':ref(cpath),'context':payload['context'],'writes':fit['writes']}),flush=True)
