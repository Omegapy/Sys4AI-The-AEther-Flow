"""Read-only exact sequencing proposal; no canonical plan or Task mutation."""
from operate import *
import copy,difflib
sys.path.insert(0,str(ROOT/'.agents/skills/to-implementation-plan/scripts'));import plan_state as ps
rel='Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
raw=(ROOT/rel).read_bytes();old=json.loads(raw);assert old['revision']==83
new=copy.deepcopy(old);ph={p['phase_id']:p for p in new['phases']};ts={t['task_id']:t for t in new['tasks']}
p3,p4=ph['PHASE-003'],ph['PHASE-004']
p3.update(title='Pinned tools and native delivery prerequisites',objective='Establish the qualified Lean proof route and native delivery needed for retained scientific candidates and reviews.',scope=[ts[i]['title'] for i in ['TASK-006','TASK-007','TASK-008','TASK-010','TASK-011']],task_ids=['TASK-006','TASK-007','TASK-008','TASK-010','TASK-011'],exit_criteria=[old['phases'][2]['exit_criteria'][0],'Native template, bibliography, notation and retained delivery lifecycle support current context-sufficient candidate and review PDFs through the admitted owner.'])
p4.update(title='Projector proof and native publication pilot',objective='Accept the exact projector proof and Gate A evidence, then deliver its understandable, traceable, TeX-free pilot PDF.',scope=[ts[i]['title'] for i in ['TASK-009','TASK-012','TASK-013']],task_ids=['TASK-009','TASK-012','TASK-013'],entry_conditions=['Phase 3 complete; qualified formal route, native publication inputs and delivery lifecycle, and adopted writing rules are current.'],exit_criteria=[*old['phases'][2]['exit_criteria'][1:],*old['phases'][3]['exit_criteria']])
ts['TASK-009']['phase_id']='PHASE-004';ts['TASK-009']['dependencies']=['TASK-008','TASK-011']
for i in ('TASK-010','TASK-011'):ts[i]['phase_id']='PHASE-003'
assert len(old['requirements'])==len(new['requirements'])==33 and len(old['tasks'])==len(new['tasks'])==34
assert old['requirements']==new['requirements'] and old['coverage']==new['coverage']
for before,after in zip(old['tasks'],new['tasks']):
 for key in before:
  if key not in ('phase_id','dependencies'):assert before[key]==after[key],(before['task_id'],key)
assert old['history']==new['history']
changes=[]
for collection,key in [('phases','phase_id'),('tasks','task_id')]:
 for before,after in zip(old[collection],new[collection]):
  for field in before:
   if before[field]!=after[field]:changes.append({'collection':collection,'id':before[key],'field':field,'before':before[field],'after':after[field]})
graphs={collection:{x[key]:x[edge] for x in new[collection]} for collection,key,edge in [('phases','phase_id','depends_on_phase_ids'),('tasks','task_id','dependencies'),('requirements','requirement_id','dependencies')]}
cycles={k:ps._graph_cycles(g.keys(),g) for k,g in graphs.items()};assert not any(cycles.values())
for g in graphs.values():assert all(d in g for ds in g.values() for d in ds)
pos={p['phase_id']:i for i,p in enumerate(new['phases'])}
assert all(pos[d]<pos[p['phase_id']] for p in new['phases'] for d in p['depends_on_phase_ids'])
assert all(pos[ts[d]['phase_id']]<=pos[t['phase_id']] for t in new['tasks'] for d in t['dependencies'])
assert sorted(t['task_id'] for t in new['tasks'])==sorted(tid for p in new['phases'] for tid in p['task_ids'])
assert all(t['phase_id']==p['phase_id'] for p in new['phases'] for t in new['tasks'] if t['task_id'] in p['task_ids'])
digests=[]
for before,after in zip(old['tasks'],new['tasks']):
 a=ps.target_definition_digest(before,'task',old);b=ps.target_definition_digest(after,'task',new)
 if a!=b:digests.append({'task':before['task_id'],'status':before['status'],'old_digest':a,'proposed_digest':b,'old_evidence_ids':[e['evidence_id'] for e in before['evidence']],'prior_current_evidence_ids':[e['evidence_id'] for e in before['evidence'] if e['target_digest']==a]})
stat=ROOT.stat();ctx=ps.Context(ROOT,ROOT/'Implementation_Plans',(stat.st_dev,stat.st_ino));preview=copy.deepcopy(new);ps.recompute_phase_statuses(preview)
structural=ps.validate_plan_structure(preview,ctx,directory_name=pathlib.Path(rel).parent.name)
proposal={'status':'proposed_not_applied_not_approved','base_plan':ref(rel),'base_revision':83,'current_task_revision':state()['revision'],'changes':changes,'requirements_preserved':33,'original_units_preserved':34,'all_original_unit_criteria_actions_verification_artifacts_and_evidence_preserved':True,'all_task_category_teams_preserved':True,'no_phase_policy_or_owner_code_change':True,'graph_validation':{'cycles':cycles,'all_references_resolve':True,'phase_order_valid':True,'task_phase_order_valid':True,'unique_membership_valid':True},'tracking_digest_changes':digests,'unchanged_task_digests':[t['task_id'] for t in old['tasks'] if t['task_id'] not in {x['task'] for x in digests}],'raw_content_preview_lifecycle_findings':structural,'preconditions':['Preserve/reconcile unlaunched PROJECTOR reservations through a supported route before changing their affected Task baseline; no fabricated native receipts or revocation.','Before material managed-plan mutation, block active009 and use supported status operations for affected completed006–008 whose phase context changes; preserve all prior evidence and completion history.','The helper returns a material baseline to draft. Exact approval/implementation authority for the resulting revision must be resolved through the current Director; this proposal makes no user reapproval claim.','Reappend only current applicability evidence for006–008 under new tracking digests after the authorized lifecycle transition. Reuse actual unchanged canonical Task verification/runtime evidence; do not rerun successful native checks solely because of phase text.','010 then011 can execute inPHASE003 after existing dependencies.009 beginsPHASE004 only after the native delivery prerequisites, with both original independent solver identities, identical current packets and full category team.'],'reusable_technical_evidence':{'NATIVE_TRUST':'Canonical verification421, exact final source/test results and unchanged runner/profile/qualifications. No technical evidence is invalidated by proposed scheduling alone.','PROJECTOR_TARGETS':'Canonical verification430 and genuine current193-reference graph/adoption425 remain exact; final actual assignment grants and any later touched interface still require current checks.','RUNTIME':'Canonical retained verification358 and prepared pins/inventories remain exact; no fetch/reprovision or compatibility rerun.','earlier_units':'All existing source/preservation/interface/record/format evidence remains retained;001–005 tracking definitions are unchanged.'},'limits':['No source, policy, Task, plan, phase, schema or requirement mutation has been applied.','New delivery implementation may independently affect exact runtime/interface bindings; assess actual changes, not the scheduling change alone.','No solver has launched or authored a candidate; reserved assignments at434/435 remain unlaunched.']}
folder=BASE/'sequencing-proposal-r83';folder.mkdir(exist_ok=False)
for name,data in [('proposal.json',proposal),('proposed-plan-content.json',new)]:
 with (folder/name).open('x') as f:json.dump(data,f,indent=2,ensure_ascii=False);f.write('\n')
diff=''.join(difflib.unified_diff(json.dumps({'phases':old['phases'],'tasks':[{k:v for k,v in t.items() if k!='evidence'} for t in old['tasks']]},indent=2,ensure_ascii=False).splitlines(True),json.dumps({'phases':new['phases'],'tasks':[{k:v for k,v in t.items() if k!='evidence'} for t in new['tasks']]},indent=2,ensure_ascii=False).splitlines(True),fromfile='current-plan83-content',tofile='proposed-sequencing-content'))
(folder/'changes.diff').write_text(diff)
assert (ROOT/rel).read_bytes()==raw
print(json.dumps({'proposal':ref(str((folder/'proposal.json').relative_to(ROOT))),'diff':ref(str((folder/'changes.diff').relative_to(ROOT))),'changes':len(changes),'affected_tracking':[x['task'] for x in digests],'structural_lifecycle_findings':structural,'canonical_plan_unchanged':True}))
