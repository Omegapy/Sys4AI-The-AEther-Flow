"""Inspect actual admission/checkpoints and issue the bounded NEW012 release."""
from team import *
q=BASE.parent/'work/G5-PILOT-DELIVERY/round4'
def load(p):return json.loads(p.read_bytes())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
s=state();assert s['revision']==1160
assert ref(TASKDIR/'task.json')['sha256']=='f5918f0d0c658e7c4f178fd66faac3bddcb50150fd05536918ec462675fb3d02'
a=s['orchestration']['assignments']['G5-PILOT-DELIVERY'];assert a['state']=='active' and a['round']==4
ad=load(q/'admission-and-start-checkpoints.json');ob=load(q/'checkpoint-read-observation.json');returns=load(q/'checkpoint-shell-returns.json')
assert ref(q/'admission-and-start-checkpoints.json')['sha256']=='c5544d5d8a0b8dbe961e4c3ecee9d67ebbc326e3dba487ba1de936d7ff7173bc'
assert ref(q/'checkpoint-read-observation.json')['sha256']=='9b9e5e1bb25454ba6c30ba8c43b447f81e2dd0b5a85641a086c3d97578f53869'
assert ad['task_revision']==ob['current_task_revision']==1160 and ad['owner']['baseline']==a['baseline']
assert (ROOT/ad['admission']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
assert returns['session_id']==ob['actual_session']==86320 and returns['pid']==ob['actual_pid']==44419
terminal=returns['actual_returns'][-1];assert terminal['chunk_id']=='61359a' and terminal['exit_code']==0 and 'session_id' not in terminal
assert returns['terminal_observed'] and not returns['active_handles'] and not ob['active_handles'] and ob['writes_stopped']
assert ob['Research_changes']==ob['canonical_changes']==ob['pending']==[]
expected={(p,v) for p in ['before-resume','before-shared-interface'] for v in ['current','unread','pending']};actual=set();digests=[];refs={}
def add(r):
 assert ref(r['path'])==r,r;refs[(r['path'],r['sha256'])]=r
for r in ad['checkpoints']:
 add(r);e=load(ROOT/r['path']);actual.add((e['phase'],e['view']))
 assert e['returncode']==0 and e['stderr']==''
 value=json.loads(e['stdout'])
 if e['view']=='pending':assert value['requests']==[] and not value['wake'] and value['remaining']==0
 else:
  assert value['remaining']==0 and len(value['items'])==1;digests.append(value)
assert actual==expected and all(x==digests[0] for x in digests)
md=load(BASE/'pilot-round4-manager-start-digest.json');me=load(BASE/'pilot-round4-manager-start-digest-execution.json')
assert me['returncode']==0 and me['stderr']=='' and md['remaining']==0 and len(md['items'])==1
item=md['items'][0];wi=digests[0]['items'][0]
assert item['message']==wi['message'] and item['source']==wi['source'] and item['handling']==wi['handling']
assert item['reported_reading'] and not wi['reported_reading']
assert item['source']['sha256']=='da00dd9c8dc3633657dc3e21fd17b9eb6957bfc6b2011e5aac971cc0760cc374'
assert item['message']['version']==1 and item['message']['message_id']=='G5-PILOT-DELIVERY.apa_particle_pilot01'
assert item['message']['targets']==[{'path':'aether-flow-ontology/publication/shared/bibliography.yml','sha256':'bdb99b1c200dd9528ce75f660ef7beeada746fe053d34ac885819a506bb15560'}]
# The old target is historical issue identity, not a current bibliography ref.
bib=ref('aether-flow-ontology/publication/shared/bibliography.yml');assert bib['sha256']=='28cb37b30a50ec7a5b78a0d4d0a1acc9850c42697c0949d03cd1f2edbfc97acf'
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as osr
osr.require_input_packet(s['orchestration'],a,s,ROOT,TASKDIR)
verified=osr.verified_current(s['orchestration'],'PUBLICATION-INPUTS',s,ROOT,TASKDIR)
pub=artifact_ref('G5-PUBLICATION-INPUTS-R6-RESULT')
for r in [ad['admission'],ad['driver'],ad['read_acknowledgement'],ad['reads_terminal'],ref(q/'admission-and-start-checkpoints.json'),ref(q/'checkpoint-read-observation.json'),ref(q/'checkpoint-shell-returns.json'),ref(BASE/'pilot-delivery-read-inspection-round4.json'),ref(BASE/'pilot-round4-manager-start-digest.json'),ref(BASE/'pilot-round4-manager-start-digest-execution.json'),item['source'],*item['message']['evidence'],pub,bib,ref(BASE/'pilot-r2-manager-apa-assessment.json')]:add(r)
for row in ob['fresh_complete_guidance']+ob['fresh_interface_reads']:add(row['reference'])
for r in a['context']:add(r)
for r in load(BASE/'pilot-research-preimages-round4.json')['files']:add(r)
planp=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=load(planp)
assert plan['revision']==366 and plan['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34
units={r['task_id']:r for r in plan['tasks']};assert units['TASK-009']['status']=='completed' and units['TASK-012']['status']=='in_progress' and units['TASK-013']['status']=='blocked'
assert units['TASK-012']['acceptance_criteria']==s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria'][:3]
inspection=keep('pilot-delivery-round4-admission-inspection.json',{'status':'passed','task_revision':1160,'baseline':a['baseline'],'admission':ad['admission'],'admission_packet':ref(q/'admission-and-start-checkpoints.json'),'checkpoint_observation':ref(q/'checkpoint-read-observation.json'),'shell_returns':ref(q/'checkpoint-shell-returns.json'),'actual_terminal':terminal,'observation_writer_terminal':{'chunk_id':'5dc91f','exit_code':0,'attribution':'Actual same-native message after packet write; no producer outcome inferred.'},'driver_review':'Complete genuine admitted_scope/snapshot/task_record/current-owner and six subprocess loop read21d02a; complete packets6898a5/21b5e9; all child argv/returns/first full digest and remaining exact equality4d5c38. No duplicate native/formal validation.','admission_equal_current_task_bytes':True,'manager_digest':ref(BASE/'pilot-round4-manager-start-digest.json'),'historical_issue':'Exact old target/version retained; manager current reading distinct from original uncertain notification and worker reported_reading false. Current corrected bibliography and verified PublicationR6 remain current; selected pages still need real current review.','before_use_duties':ob['before_use_duties'],'read_only_locator_error':ob['read_only_locator_error'],'direct_refs':list(refs.values()),'reference_count':len(refs),'bytes':sum((ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[],'scope':'Current owner admission/checkpoints only, not original012/013 success.'})
release=keep('pilot-delivery-stage012-release-round4.json',{'assignment':a['assignment_id'],'native_id':a['native_id'],'task_revision':1160,'plan_revision':366,'baseline':a['baseline'],'contract':ref(BASE/'contract-G5-PILOT-DELIVERY-round4.json'),'read_acknowledgement':ref(q/'read-acknowledgement.json'),'manager_read_inspection':ref(BASE/'pilot-delivery-read-inspection-round4.json'),'reads_execution':ref(BASE/'native-reader-stage-pilot-delivery-round4-reads-execution.json'),'actual_reads_terminal':ref(BASE/'pilot-delivery-round4-reads-terminal.json'),'admission_inspection':inspection,'admitted_checkpoints':ad['checkpoints'],'admission_receipt':ref(q/'admission-and-start-checkpoints.json'),'actual_checkpoint_shell_returns':ref(q/'checkpoint-shell-returns.json'),'actual_checkpoint_terminal':terminal,'checkpoint_read_observation':ref(q/'checkpoint-read-observation.json'),'manager_digest':ref(BASE/'pilot-round4-manager-start-digest.json'),'historical_material_disposition':{'message_id':item['message']['message_id'],'version':1,'source':item['source'],'original_target':item['message']['targets'][0],'prior_owner_disposition':ref(BASE/'pilot-r2-manager-apa-assessment.json'),'current_publication_owner_result':pub,'current_bibliography':bib,'reason':'The exact historical APA issue is resolved by the unchanged corrected bibliography preserved in current genuinely verified PublicationR6. Original uncertain transport and distinct current manager reading remain attributable. Current pages require actual all-page inspection; no new issue was returned.'},'release':'NEW substantive release for original012 ONLY: preserve all ten Research preimages and all prior own evidence, finish affected before-use interface reads, perform exact current result/correspondence/composition/manifest refresh and accountable full eight-dimension/repeated-claim semantic correspondence, then qualified current research_draft delivery with actual every-page review and supported draft promotion. Preserve correct mathematics and protected source/framework/profile/shared bytes. Real producer decides any reuse; no fabricated or merely declared current delivery.','stable_window':'Canonical1160 remains stable during original012 capture/work unless a real required transition is coordinated.','stop':'Return immutable complete original012 handoff with actual operation terminals, separate writer return and stopped writes/processes, then remain live waiting for manager012 completion/013 activation and explicit NEW013 release. No original013 scientific acceptance or all-six completion yet.','scope':'Same owner, exact six criteria/two roots/all33requirements/34units/ninepapers. No proof/qualification rerun for pause/handoff bookkeeping, new science, Git mutation, external distribution or nested delegation. Native compile/query/PDF work needed for the actual affected delivery remains authorized.','remaining_checkpoints':['before candidate revision','before each stage final handoff'],'current_plan':ref(planp)})
assert state()['revision']==1160
print(json.dumps({'inspection':inspection,'release':release,'references':len(refs),'mismatches':0,'revision':1160}),flush=True)
