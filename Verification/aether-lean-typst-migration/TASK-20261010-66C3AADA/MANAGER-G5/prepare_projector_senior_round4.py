from team import *
s=state();o=s['orchestration'];st=o['subtasks']['PROJECTOR'];assert s['revision']==710 and st['round']==4
for letter in 'AB':
 assert o['assignments']['G5-PROJECTOR-R'+letter]['state']=='completed'
 r=o['reviews']['G5-REVIEW-PROJECTOR-'+letter+'-R4'];assert r['outcome']=='passed' and r['baseline']==st['digest'] and r['round']==4
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
cr=ref(save('catalog-projector-senior-round4.json',cat))
aid='G5-PROJECTOR-SEN';a=o['assignments'][aid];assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/projector_senior'
role=copy.deepcopy(a['role']);role['catalog']=cr;r=next(x for x in cat['valid_roles'] if x['name']==role['name'])
for key in ['agents_sha256','role_sha256']:assert r[key]==role[key]
assert ref(role['agents_path'])['sha256']==role['agents_sha256'] and ref(role['role_path'])['sha256']==role['role_sha256']
policy=json.loads((ROOT/artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes());assert policy['participants'][aid]['namespace']==a['fit']['writes'][0]+'/collaboration'
extra=[artifact_ref('G5-PROJECTOR-'+x+'-R4-CANDIDATE') for x in 'AB']+[artifact_ref('G5-PROJECTOR-R'+x+'-R4-REVIEW') for x in 'AB']
extra += [ref(str((BASE/n).relative_to(ROOT))) for n in ['projector-senior-instructions-round4.md','projector-reviews-manager-inspection-round4.json','projector-round4-first-assessment-barrier.json','projector-r4-director-read-timing-disposition.json','boards/PROJECTOR/collaboration/snapshots/projector_senior_r4_manager.json']]
extra += [ref(str((TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/synthesis-final.json').relative_to(ROOT)))]
for x in extra+st['baseline']['inputs']:assert ref(x['path'])==x
instructions=(BASE/'projector-senior-instructions-round4.md').read_text()
cp=json.loads((BASE/('contract-'+aid+'.json')).read_bytes())
cp.update(role=role,baseline=baseline_ref('PROJECTOR'),inputs=st['baseline']['inputs'],additional_context=extra,objective=st['baseline']['objective'],criteria=st['baseline']['criteria'],protected=st['baseline']['protected'],instructions=instructions,deliverable='Immutable synthesis-round4.json with full original three-criterion dispositions, exact source selection/current implementation procedure, all material timing dispositions and own current native research_draft PDF/all-page promotion. Original009 completion remains the separate implementer and final reviewer gates.')
cpath=save('contract-'+aid+'-round4.json',cp)
fit=copy.deepcopy(a['fit']);fit['deliverable']=cp['deliverable'];fit['stop']='Exact current senior synthesis and native draft handoff complete or a concrete preserved current defect; all owned handles terminal and writes stopped.'
runtime=copy.deepcopy(a['runtime']);runtime['available_slots']=2
runtime['evidence']=[ref(save('native-'+aid+'-round4.json',{'actual_observation':{'tool':'collaboration.list_agents','agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_ra','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/projector_rb','agent_status':'completed'}]},'scope':'Actual path-filtered roster confirms manager running and both current mapped reviewers terminal. Root remains coordinator. Old senior omission is not a new stop inference; its actual completed observations remain canonical. Restore the same native senior through supported material-input followup.','inheritance':'Exact original inherited model and reasoning effort retained, no override or fresh context fork; two slots available of four total.'}))]
payload={'assignment_id':aid,'role':role,'fit':fit,'runtime':runtime,'context':[baseline_ref('PROJECTOR'),*st['baseline']['inputs'],*extra,ref(cpath)],'reason':'Same original senior current-version synthesis after exact current candidates and mapped passing reviews. Preserve original full criteria, prior source selection where justified, actual early Director timing, current R8 qualification/R7 witness and final separate implementation/RB gates.'}
save('inputs-handoff-'+aid+'-round4-pending.json',payload)
print(json.dumps({'contract':ref(cpath),'context':payload['context'],'writes':fit['writes']}),flush=True)
