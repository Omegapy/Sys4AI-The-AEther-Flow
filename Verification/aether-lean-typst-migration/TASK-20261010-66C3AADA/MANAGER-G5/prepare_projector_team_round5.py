"""Prepare a genuine originating-team refresh only after delivery is current."""
from team import *
s=state();o=s['orchestration'];old=o['subtasks']['PROJECTOR']
assert old['round']==4 and o['stage']=='active'
assert old['verified'][-1]['result_id']=='G5-RESULT-PROJECTOR-R4'
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
for dep in old['baseline']['dependencies']:owner.verified_current(o,dep,s,ROOT,TASKDIR)
for sid,rid in [('PUBLICATION-INPUTS','G5-RESULT-PUBLICATION-INPUTS-R5'),('NATIVE-DELIVERY','G5-RESULT-NATIVE-DELIVERY-R6'),('DELIVERY-CHECK','G5-RESULT-DELIVERY-CHECK-R3')]:
 assert owner.verified_current(o,sid,s,ROOT,TASKDIR)['result_id']==rid
for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-RA','G5-PROJECTOR-RB','G5-PROJECTOR-SEN','G5-PROJECTOR-IMPL']:
 assert o['assignments'][aid]['state']=='completed'
plan=json.loads((ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_bytes())
live=next(x for x in plan['tasks'] if x['task_id']=='TASK-009')
unit=copy.deepcopy(json.loads((BASE/'projector-source-context.json').read_bytes())['original_unit'])
assert plan['status']=='in_progress' and live['status']=='in_progress'
assert unit['acceptance_criteria']==live['acceptance_criteria']==old['baseline']['criteria']
unit.update(dependencies=live['dependencies'],phase_id=live['phase_id'],pause_reason=None,status='in_progress')
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
catref=ref(save('catalog-projector-round5.json',cat))
for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-RA','G5-PROJECTOR-RB','G5-PROJECTOR-SEN','G5-PROJECTOR-IMPL']:
 a=o['assignments'][aid];rr=next(x for x in cat['valid_roles'] if x['name']==a['role']['name'])
 assert rr['agents_sha256']==a['role']['agents_sha256'] and rr['role_sha256']==a['role']['role_sha256']
prior=json.loads((BASE/'inputs-G5-PROJECTOR-round4.json').read_bytes())
replacements={artifact_ref('G5-PUBLICATION-INPUTS-R2-RESULT')['path']:artifact_ref('G5-PUBLICATION-INPUTS-R5-RESULT'),artifact_ref('G5-NATIVE-DELIVERY-R5-RESULT')['path']:artifact_ref('G5-NATIVE-DELIVERY-R6-RESULT')}
replacements[str((BASE/'projector-team-instructions-round4.md').relative_to(ROOT))]=ref(str((BASE/'projector-team-instructions-round5.md').relative_to(ROOT)))
pub=json.loads((ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PUBLICATION-INPUTS/round5/result.json').read_bytes())
assert len(pub['changes'])==3
for rr in pub['changes']:replacements[rr['path']]=rr
selected=[replacements.get(rr['path'],rr) for rr in prior['selected_inputs']]
selected.append(artifact_ref('G5-DELIVERY-CHECK-R3-RESULT'))
assert len({rr['path'] for rr in selected})==len(selected)
for rr in selected:assert ref(rr['path'])==rr,rr
adoption=json.loads((BASE/'projector-target-adoption-round7.json').read_bytes())
instructions=(BASE/'projector-team-instructions-round5.md').read_text()
packet=ref(save('inputs-G5-PROJECTOR-round5.json',{'original_unit':unit,'selected_inputs':selected,'target_approval':adoption['target_approval'],'frozen_target':adoption['frozen_target'],'instructions':instructions,'scope':'All three original009criteria and originating six-role extra-complex team preserved. Only actual publication/dependency applicability changed. Pure current checks substantiate unchanged R8/R7 formal/native evidence; genuinely affected current draft PDFs rebuilt. Original012/013/full corpus remain later.','history':'Original completed R4 science, actual integrated positive/two causal negatives/restorations/resources and historical independence remain attributable. Same-originator current-version refresh, not new independent initial passes. Each solver receives only own prior candidate; disclosed Director early-view history remains preserved for later review/senior.'}))
bl=copy.deepcopy(old['baseline']);oldpacket=str((BASE/'inputs-G5-PROJECTOR-round4.json').relative_to(ROOT))
assert sum(rr['path']==oldpacket for rr in bl['inputs'])==1
bl['inputs']=[packet if rr['path']==oldpacket else rr for rr in bl['inputs']]
assert bl['category']=='extra-complex' and len(bl['slots'])==6
prepared=save('projector-team-round5-definition-prepared.json',{'prior_task':ref(str((TASKDIR/'task.json').relative_to(ROOT))),'packet':packet,'baseline':bl,'current_plan_revision':plan['revision'],'source_count':len(selected)})
event('subtask.revise',{'subtask_id':'PROJECTOR','baseline':bl,'reason':'Genuine current PublicationR5 and delivery/consumer applicability verified; unchanged R7/R8 science/native evidence retained. Rebind same full originating six-role team to exact common current sources and affected drafts, with actual pure checks before any formal rerun.'})
for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B']:
 a=o['assignments'][aid];contract=json.loads((BASE/('contract-'+aid+'-round4.json')).read_bytes());role=copy.deepcopy(a['role']);role['catalog']=catref
 own_prior=artifact_ref(aid+'-R4-CANDIDATE')
 suffix='\nFunction boundary: Same originating solver revalidates only own full proposal. Preserve exact Lean bytes and argument. Substantiate current applicability of unchanged qualified formal evidence using current pure owner/record readers; no formal native rerun absent a reported concrete affected binding. Rebuild genuinely affected native research_draft with corrected bibliography and actual all-page review. Return complete candidate-round5.json, original3criteria and retained final implementation duties, exact current references and accurate historical/current limits. Only own prior candidate beyond common inputs; no sibling/peer verdict reads. Fresh exact read acknowledgement, committed reads, checkpoints and explicit release precede work. No nested agents or canonical writes.\n'
 contract.update(role=role,baseline=baseline_ref('PROJECTOR'),inputs=bl['inputs'],additional_context=[own_prior],deliverable='Complete candidate-round5.json with unchanged own proof/argument, current pure formal applicability and genuine current reviewed native draft; all original criteria and later owner gates retained.',instructions=instructions+suffix)
 cp=ref(save('contract-'+aid+'-round5.json',contract));fit=copy.deepcopy(a['fit']);fit['stop']='Complete exact same-originator current evidence/draft handoff or preserved concrete current reader/interface failure; no repeated unchanged formal campaign.'
 runtime=copy.deepcopy(a['runtime']);runtime['available_slots']=2
 # Actual current native observation must be supplied by the manager before this
 # prepared payload is committed; no live/stopped receipt is manufactured here.
 save('inputs-handoff-'+aid+'-round5-pending.json',{'assignment_id':aid,'role':role,'fit':fit,'runtime':runtime,'context':[baseline_ref('PROJECTOR'),*bl['inputs'],own_prior,cp],'reason':'Same originating solver, identical current R5 packet, unchanged mathematics/R8/R7 and genuine affected publication refresh. Actual native runtime evidence and material receipt required before commit.'})
 print(json.dumps({'assignment':aid,'contract':cp,'packet':packet,'baseline':baseline_ref('PROJECTOR'),'own_prior':own_prior}),flush=True)
