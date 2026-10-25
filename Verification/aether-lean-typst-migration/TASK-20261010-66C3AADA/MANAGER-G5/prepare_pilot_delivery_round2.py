"""Prepare only after real original009 current verification and original012 activation."""
from team import *
from track_progress import call, PLAN

s=state();o=s['orchestration'];sid='PILOT-DELIVERY';aid='G5-PILOT-DELIVERY'
st=o['subtasks'][sid];a=o['assignments'][aid]
assert st['round']==1 and a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert st['baseline']['category']=='generic' and len(st['baseline']['criteria'])==6
assert o['subtasks']['PROJECTOR']['round']==5
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
upstream=[]
for dep in st['baseline']['dependencies']:
 v=owner.verified_current(o,dep,s,ROOT,TASKDIR)
 if dep=='PROJECTOR':assert v['result_id']=='G5-RESULT-PROJECTOR-R5'
 upstream.extend(artifact_ref(x) for x in o['results'][v['result_id']]['artifact_ids'])
 upstream.extend(v['inspection'])
plan=call(['show',PLAN])['data']['canonical']
units=[next(t for t in plan['tasks'] if t['task_id']==tid) for tid in ('TASK-012','TASK-013')]
assert units[0]['status']=='in_progress' and units[1]['status']=='planned'
assert [c for u in units for c in u['acceptance_criteria']]==st['baseline']['criteria']
pc=ref(save('pilot-plan-context-round2.json',{'plan_id':PLAN,'revision':plan['revision'],'units':units,'scope':'Current original012 then013; exact same six criteria and all remaining34unit scope. Snapshot, no new plan approval.'}))
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
cr=ref(save('catalog-G5-PILOT-DELIVERY-round2.json',cat));x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
role=dict(name=x['name'],agents_path=x['agents_file'],role_path=x['role_file'],agents_sha256=x['agents_sha256'],role_sha256=x['role_sha256'],catalog=cr)
assert all(role[k]==a['role'][k] for k in ('name','agents_sha256','role_sha256'))
research=ROOT/'Research/Problems/observer-rest-projector';assert research.is_dir() and not research.is_symlink()
pre=[]
for p in sorted(research.rglob('*')):
 assert not p.is_symlink(),p
 if p.is_file():pre.append(ref(str(p.relative_to(ROOT))))
pre_ref=ref(save('pilot-research-preimages-round2.json',{'root':str(research.relative_to(ROOT)),'files':pre,'count':len(pre),'scope':'Existing exact Research bytes to preserve before any necessary current-version edit; not an absent directory.'}))
v='Verification/aether-lean-typst-migration/'+TASK+'/'
old=artifact_ref('G5-PILOT-DELIVERY-PARTIAL012-R1')
sources=[*upstream,artifact_ref('G5-PROJECTOR-SEN-R5-SYNTHESIS'),artifact_ref('G5-PROJECTOR-RB-R4-INTEGRATED-REVIEW'),artifact_ref('G5-DELIVERY-CHECK-R3-RESULT'),old,pre_ref,pc]
sources += [ref(p) for p in [
 v+'work/G5-PROJECTOR-IMPL/native-positive-final-r4-check/formal-check.json',
 str((BASE/'projector-frozen-target-r7.json').relative_to(ROOT)),str((BASE/'projector-target-approval-r7.json').relative_to(ROOT)),
 v+'work/G5-PROJECTOR-TARGETS/question-round7.json',v+'work/G5-PROJECTOR-TARGETS/source-model-round7.json',v+'work/G5-PROJECTOR-TARGETS/admissibility-round7.json',
 'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean',
 'aether-flow-ontology/publication/shared/paper.typ','aether-flow-ontology/publication/shared/notation.typ','aether-flow-ontology/publication/shared/bibliography.yml','aether-flow-ontology/publication/shared/pins.json','aether-flow-ontology/publication/shared/README.md',
 'control_records/physics/native-delivery-profiles/delivery-r5.json',
 'tools/physics/build.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/records_v2.py','tools/physics/source_records.py','tools/physics/formal_check.py',
 'tools/physics/schema/research-manifest-v2.json','tools/physics/schema/artifact-manifest-v2.json','tools/physics/schema/native-delivery-v1.json',
 'docs/physics-research-records.md','docs/physics-builds-and-recovery.md',
 str((BASE/'pilot-delivery-round2-instructions-preparation.md').relative_to(ROOT))]]
sources=list({(r['path'],r['sha256']):r for r in sources}.values())
for r in sources:assert ref(r['path'])==r,r
instructions=(BASE/'pilot-delivery-round2-instructions-preparation.md').read_text().split('\n\n')
assert instructions[1].startswith('Preparation only.')
instructions[1]='Genuine current PROJECTOR round5 verification and original plan TASK-012 activation have occurred; this exact contract binds their owner evidence. Resume only the same G5-PILOT-DELIVERY after material input, fresh reads, admitted checkpoints and explicit release. Preserve the original generic category, same two write roots and all six exact criteria. This editorial/delivery continuation does not replace the independent original009 team or invent independent self-correspondence review.'
instructions='\n\n'.join(instructions)
b=copy.deepcopy(st['baseline'])
contract={'task_id':TASK,'execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':aid,'native_id':a['native_id'],'subtask':sid,'round':2,'role':role,'objective':b['objective'],'category':b['category'],'criteria':b['criteria'],'reads':b['reads'],'writes':b['writes'],'protected':b['protected'],'sources':sources,'instructions':instructions,'deliverable':b['deliverable'],'stop':b['stop'],'required_reads':['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md','.agents/skills/collaborate/SKILL.md','Policies/physics-research.md','Policies/physics-publication.md']}
cp=ref(save('contract-G5-PILOT-DELIVERY-round2.json',contract))
old_inputs=b['inputs']
memory=next(r for r in old_inputs if r['path'].endswith('pilot-memory-context.json'))
b['inputs']=[artifact_ref('G5-POLICY-PILOT-DELIVERY'),cp,memory,pc,artifact_ref('G5-SEQUENCING-ADOPTION')]
fit=copy.deepcopy(a['fit']);fit.update(reads=b['reads'],writes=b['writes'],deliverable=b['deliverable'],stop=b['stop'],rationale='Same original accountable physics-delivery owner continues current source-faithful semantic correspondence and qualified scientific pilot delivery after genuine source-owner repair and current original009 verification; no new science or independent self-review claim.')
prepared=ref(save('pilot-delivery-round2-prepared.json',{'baseline':b,'role':role,'fit':fit,'contract':cp,'native_id':a['native_id'],'research_preimages':pre_ref,'original_partial':old,'scope':'Preparation only, no Task mutation or wake. Normal same-owner revise/material message/input/read/checkpoint/release remains required.'}))
print(json.dumps({'prepared':prepared,'contract':cp,'sources':len(sources),'preimages':len(pre),'criteria':len(b['criteria']),'writes':b['writes']}),flush=True)
