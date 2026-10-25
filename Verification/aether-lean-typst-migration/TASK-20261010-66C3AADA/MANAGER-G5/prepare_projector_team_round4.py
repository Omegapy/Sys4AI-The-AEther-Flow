"""Prepare and bind the originating pilot team to current verified dependencies."""
from team import *
s = state(); o = s['orchestration']
assert s['revision'] == 689 and o['stage'] == 'active'
assert o['subtasks']['PROJECTOR-TARGETS']['verified'][-1]['result_id'] == 'G5-RESULT-PROJECTOR-TARGETS-R7'
assert o['subtasks']['NATIVE-DELIVERY']['verified'][-1]['result_id'] == 'G5-RESULT-NATIVE-DELIVERY-R5'
for name in ['projector-targets-round7-manager-assessment.json', 'native-delivery-r5-manager-assessment.json']:
    assert json.loads((BASE / name).read_text())['eligible']
for aid in ['G5-PROJECTOR-A', 'G5-PROJECTOR-B']:
    assert o['assignments'][aid]['state'] == 'completed'
old = o['subtasks']['PROJECTOR']; assert old['round'] == 3 and not old['verified']
adoption = json.loads((BASE / 'projector-target-adoption-round7.json').read_text())
unit = copy.deepcopy(json.loads((BASE / 'projector-source-context.json').read_text())['original_unit'])
plan = json.loads((ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_text())
live = next(t for t in plan['tasks'] if t['task_id'] == 'TASK-009')
assert plan['revision'] == 212 and live['status'] == 'in_progress'
assert unit['acceptance_criteria'] == live['acceptance_criteria'] == old['baseline']['criteria']
unit.update(dependencies=live['dependencies'], phase_id=live['phase_id'], pause_reason=None, status='in_progress')
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
selected = [artifact_ref(i) for i in ['G5-NATIVE-R8-RESULT', 'G5-IF-PROPOSAL', 'G5-RECORDS-CAPACITY-RESULT', 'G5-RUNTIME-R4-RESULT', 'G5-PUBLICATION-INPUTS-R2-RESULT', 'G5-NATIVE-DELIVERY-R5-RESULT', 'G5-SEQUENCING-ADOPTION']]
selected += [adoption[k] for k in ['trust_review', 'axiom_policy', 'frozen_target', 'target_approval', 'environment', 'native_inventory', 'trusted_template_export', 'shared_compile', 'question', 'source_model', 'admissibility', 'witness_source', 'witness_compile', 'witness_replay']]
selected += [ref(v + 'MANAGER-G5/' + n) for n in ['projector-source-context.json', 'projector-team-instructions-round4.md']]
selected += [ref(v + 'work/' + n) for n in ['G5-NATIVE/producer-guide.md', 'G5-NATIVE/guide-round7.md', 'G5-NATIVE/round8/guide.md', 'G5-NATIVE/round8/boundary-qualification.json', 'G5-NATIVE/round8/import-qualification.json', 'RECORDS/producer-interfaces-v2.md', 'G5-NATIVE-DELIVERY/guide-round2.md', 'G5-NATIVE-DELIVERY/round5/guide.md', 'G5-NATIVE-DELIVERY/round5/qualification.json']]
selected += [ref(n) for n in ['tools/physics/formal_check.py', 'tools/physics/run_confined.py', 'tools/physics/source_records.py', 'tools/physics/records_v2.py', 'tools/physics/schema/formal-runtime-v1.json', 'tools/physics/build.py', 'tools/physics/native_delivery.py', 'tools/physics/native_pdf.py', 'tools/physics/schema/native-delivery-v1.json', 'tools/physics/schema/artifact-manifest-v2.json', 'control_records/physics/native-profiles/pilot-calibrated-v1-r8.json', 'control_records/physics/native-delivery-profiles/delivery-r5.json', 'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean']]
selected += json.loads((ROOT / (v + 'work/G5-PUBLICATION-INPUTS/result.json')).read_text())['changes']
assert len({r['path'] for r in selected}) == len(selected)
for r in selected: assert ref(r['path']) == r
packet = save('inputs-G5-PROJECTOR-round4.json', {'original_unit': unit, 'selected_inputs': selected,
    'target_approval': adoption['target_approval'], 'frozen_target': adoption['frozen_target'],
    'instructions': (BASE / 'projector-team-instructions-round4.md').read_text(),
    'scope': 'Complete original009 unchanged three criteria and six-role team. Current R7 independent target/model graph, genuine R8 qualified execution and verified delivery-r5. Current scientific reviews, integrated positive, restored-between negatives and measured final sufficiency remain required. Original012/013 remain later units.',
    'history': 'The original independently produced source/proposal and review history is immutable. This is same-originator current-version revalidation, not a new independent initial pass. Each solver receives only its own prior candidate as additional context; current candidates remain separate. The independent target-owned witness is a common frozen input. Historical provenance is not an instruction to open sibling candidates.'})
bl = copy.deepcopy(old['baseline'])
bl['inputs'] = [ref(packet) if x['path'].endswith('inputs-G5-PROJECTOR-round3.json') else x for x in bl['inputs']]
assert len(bl['slots']) == 6 and bl['category'] == 'extra-complex'
assert bl['dependencies'] == old['baseline']['dependencies'] and bl['criteria'] == old['baseline']['criteria']
cat = json.loads((BASE / 'catalog-projector-round4.json').read_text())
for aid in ['G5-PROJECTOR-A', 'G5-PROJECTOR-B']:
    a=o['assignments'][aid]; rr=next(x for x in cat['valid_roles'] if x['name']==a['role']['name'])
    assert rr['agents_sha256']==a['role']['agents_sha256'] and rr['role_sha256']==a['role']['role_sha256']
    assert ref(rr['agents_file'])['sha256']==rr['agents_sha256'] and ref(rr['role_file'])['sha256']==rr['role_sha256']
prepared=save('projector-team-round4-definition-prepared.json',{'prior_task':ref(str((TASKDIR/'task.json').relative_to(ROOT))),'packet':ref(packet),'baseline':bl,'current_plan_revision':plan['revision'],'source_count':len(selected)})
event('subtask.revise', {'subtask_id': 'PROJECTOR', 'baseline': bl, 'reason': 'Genuine Records/Native R8, independent R7 target/model and delivery-r5 dependencies are current. Rebind the original complete six-role team to identical current inputs, preserving exact proof sources, all original criteria and historical independence.'})
for aid in ['G5-PROJECTOR-A', 'G5-PROJECTOR-B']:
    a = o['assignments'][aid]; contract = json.loads((BASE / ('contract-' + aid + '-round3.json')).read_text())
    role=copy.deepcopy(a['role']);role['catalog']=ref(str((BASE/'catalog-projector-round4.json').relative_to(ROOT)))
    prior=artifact_ref(aid+'-R3-CANDIDATE')
    suffix='\nFunction boundary: Revalidate your own original complete full-problem proposal under the current exact inputs. Preserve your existing Lean source bytes, mathematical reasoning and prior evidence. Supply genuinely current qualified compilation, full export, exact trusted lookup, complete dependency/axiom audit and fresh replay, and your actual editable Typst/current reviewed research_draft PDF. Retain full original scientific/model/Gate A/calibration design, with later mapped review, senior and separate implementation duties explicit. Never fabricate another owner\'s acceptance or qualification. Package candidate-round4.json with exact current baseline/round, references, checks, criterion coverage and remaining gates. Return only path/hash/status/stopped-write confirmation until the current candidate/reviewer barriers. No sibling body or verdict access, source cleanup or nested agents. Read every direct context and selected_inputs; send exact read acknowledgement with accurate read provenance and wait live for assignment.reads, admitted collaboration and explicit work release.\n'
    contract.update(role=role,baseline=baseline_ref('PROJECTOR'),inputs=bl['inputs'],additional_context=[prior],deliverable='Complete current candidate-round4.json for the same originating proposal with preserved exact source, current formal evidence and actual reviewed native draft PDF; unchanged full criteria and remaining owner gates.',instructions=(BASE/'projector-team-instructions-round4.md').read_text()+suffix)
    cp=save('contract-'+aid+'-round4.json',contract)
    fit=copy.deepcopy(a['fit']);fit['stop']='Complete current same-originator proposal, actual affected qualified evidence and reviewed native draft PDF, or exact preserved owner/interface/resource failure.'
    runtime=copy.deepcopy(a['runtime']);runtime['available_slots']=2
    runtime['evidence']=[ref(save('native-'+aid+'-round4.json',{'observation':'Actual collaboration.list_agents at preparation shows root/manager running, delivery_consumer and projector_targets completed. Original A/B are omitted from current roster; omission is not a new stopped observation. Their actual prior completion and canonical terminal observations are retained, and current assignments are completed. No child is live. Same known native handles will be restored via supported material-input followup, never duplicated.','inheritance':'Same native identity and exact original inherited model/effort; no override or configuration change.','isolation':'Same-originator current-version revalidation; historical independent first passes retained. Current candidates stay separate; each contract adds only its own prior candidate. No claim of a new initial independent launch.'}))]
    payload={'assignment_id':aid,'role':role,'fit':fit,'runtime':runtime,'context':[baseline_ref('PROJECTOR'),*bl['inputs'],prior,ref(cp)],'reason':'Same originating solver with identical current R4 common packet, preserved proof bytes and original complete scope after genuine upstream verification.'}
    save('inputs-handoff-'+aid+'-round4-pending.json',payload)
    print(json.dumps({'assignment':aid,'contract':ref(cp),'packet':ref(packet),'baseline':baseline_ref('PROJECTOR'),'own_prior':prior}),flush=True)
