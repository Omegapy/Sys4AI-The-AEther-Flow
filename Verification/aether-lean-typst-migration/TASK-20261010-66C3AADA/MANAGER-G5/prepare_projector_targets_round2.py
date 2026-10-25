"""Rebind the original target producer after verified interface correction."""
from team import *

sid,aid='PROJECTOR-TARGETS','G5-PROJECTOR-TARGETS'
s=state();a=s['orchestration']['assignments'][aid]
assert a['state']=='completed'
assert s['orchestration']['subtasks']['NATIVE-TRUST']['verified'][-1]['result_id']=='G5-RESULT-NATIVE-R2'
assessment=json.loads((BASE/'native-round2-manager-assessment.json').read_text())
assert assessment['eligible'] and not assessment['pending']
v='Verification/aether-lean-typst-migration/'+TASK+'/'
w=v+'work/'+aid+'/'
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
assert cat['fingerprint']=='1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
role=copy.deepcopy(a['role']);role['catalog']=ref(save('catalog-G5-PROJECTOR-TARGETS-round2.json',cat))
native_result=json.loads((ROOT/artifact_ref('G5-NATIVE-R2-RESULT')['path']).read_text())
old=json.loads((BASE/'inputs-G5-PROJECTOR-TARGETS.json').read_text())
selected=[artifact_ref('G5-NATIVE-R2-RESULT'),artifact_ref('G5-IF-PROPOSAL'),artifact_ref('G5-RECORDS-RESULT'),native_result['producer_documentation']]
selected += [ref(p) for p in [v+'MANAGER-G5/native-round2-inspection.json',v+'MANAGER-G5/native-round2-manager-assessment.json',v+'MANAGER-G5/projector-target-source-context.json',v+'MANAGER-G5/projector-owner-sequencing-notes.json',v+'work/RECORDS/producer-interfaces-v2.md','tools/physics/formal_check.py','tools/physics/schema/formal-runtime-v1.json','control_records/physics/native-profiles/initial-v1-route07.json',v+'work/G5-NATIVE/boundary-qualification-v8.json',v+'work/G5-NATIVE/import-qualification-v8.json',w+'result.json',v+'MANAGER-G5/projector-targets-partial-inspection.json',w+'template02/AEtherFlow/GRBenchmark/RestSpace.lean','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean']]
assert selected[-1]['sha256']=='16e34c22234a67d023db015ff20b271036876e60e681a24226672a366a8c28f5'
assert selected[-2]['sha256']=='1e0724eea692ab69265fb7da08c7c06be62fd490d1baf5c2d4d3c14f0020f08a'
instructions=(
 'Resume the SAME independent target-preparation owner from its preserved partial result, under the repaired current NATIVE-TRUST interface. All three original preparation criteria and original009 complete extra-complex team remain unchanged. '
 'Read complete round2 contract/input, revised baseline/current context, exact selected18 references, SOUL and both role files; retain complete writing-skill read order and original scope. Acknowledge actual exact hashes and WAIT for manager fresh read-gate release before work or writes. '
 'The new adapter/schema/result/guide/inspection/dispositions supersede only the corresponding historical round1 live bindings. The old input packet and contract remain history; do not treat their obsolete formal_check/schema hashes as current or overwrite any old leaf. '
 'Preserve EXACT shared RestProjectorModel.lean16e34c22234a67d023db015ff20b271036876e60e681a24226672a366a8c28f5 and template02 RestSpace.lean1e0724eea692ab69265fb7da08c7c06be62fd490d1baf5c2d4d3c14f0020f08a. No source edits, theorem/hypothesis changes, solving or admitted model construction are needed or allowed in this retry. '
 'Reopen earlier successful shared compile/export and template02 compile under the current pure reader. Reuse them only when exact current record bindings validate; preserve all failures. Retry the formerly failed real template export through the repaired public API with the same exact shared imports, unchanged profile/boundary/import qualifications and a NEW output tag in YOUR admitted namespace. Do not impersonate the qualifier or set qualification=None. '
 'The authenticated readonly object view now composes same-namespace compilation objects outside native writable staging. No direct root-order workaround, mutable recursive read grant, copied scientific source alteration, profile/runner/exporter edit or fetch/provision is authorized. '
 'Complete actual selected structural type leaves and sufficient frozen independent environment with current adapter/schema bindings. Reuse unchanged serializer/source/model/question/assumption leaves only where valid; create immutable new versions for affected environment/native inventory/other pins. Return an acyclic complete lower-level preparation and proposed policy/target payloads for genuine manager trust_review and target_approval. Do not fabricate manager_owner, approve a target, accept a proof, assert model existence or Gate A. '
 'Use the original source-faithful adopted-GR scope with real bilinearity, c>0, g(u,u)=-c^2 and both fixed conclusions. No symmetry, nondegeneracy, dimension, dynamics, source recovery or foliation additions. '
 'Preserve the failed export and old result/guide/checks; produce result-round2.json and versioned assembly/check leaves. Recheck affected gates only. Stop and preserve the exact observation if a genuine current resource or protected-interface failure occurs; no speculative limit changes. '
 'Use all four existing collaboration checkpoints and resolve the two prior material target messages against actual current evidence at final handoff. No nested agents, Task/plan/role/tool/profile/knowledge/Git writes. Stop at the full preparation handoff or a concrete protected gate. Original009 solvers/reviewers/senior/implementer, scientific/model review, real negative variants and measured calibrated profile remain subsequent mandatory work.'
)
packet=save('inputs-G5-PROJECTOR-TARGETS-round2.json',{'selected_inputs':selected,'instructions':instructions,'prior_contract':ref(str((BASE/'contract-G5-PROJECTOR-TARGETS.json').relative_to(ROOT))),'original_unit':'TASK-009','scope':old['scope']})
bl=copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
bl['inputs']=[x if x['path']!=str((BASE/'inputs-G5-PROJECTOR-TARGETS.json').relative_to(ROOT)) else ref(packet) for x in bl['inputs']]
event('subtask.revise',{'subtask_id':sid,'baseline':bl,'reason':'Same target owner resumes after current NATIVE-TRUST round2 verification393 fixes the independently observed same-namespace adapter defect. Preserve original three criteria/category/scientific sources and failed history; rebind exact corrected interface before actual qualified retry.'})
contract=json.loads((BASE/'contract-G5-PROJECTOR-TARGETS.json').read_text());contract.update(role=role,baseline=baseline_ref(sid),inputs=bl['inputs'],instructions=instructions,additional_context=selected)
cp=save('contract-G5-PROJECTOR-TARGETS-round2.json',contract)
runtime=copy.deepcopy(a['runtime']);runtime['evidence']=[ref(save('native-G5-PROJECTOR-TARGETS-round2.json',{'observation':'Actual native roster observes both native_trust and projector_targets completed; current root/manager active and two of four slots available. Same native identity resumes; no spawn/default/config override.','inheritance':'Original verified exact parent model and effort inheritance retained by same native instance.','fit':'Same narrow physics-mathematics-researcher role and grants; corrected interface use and mathematical target correspondence, no proof solving.'}))]
context=[baseline_ref(sid),*bl['inputs'],ref(cp)]
payload={'assignment_id':aid,'role':role,'fit':a['fit'],'runtime':runtime,'context':context,'reason':'Exact corrected interface handoff to same independently admitted target producer; no scientific statement change and no lost history.'}
save('inputs-handoff-G5-PROJECTOR-TARGETS-round2-pending.json',payload)
print(json.dumps({'revision':state()['revision'],'contract':ref(cp),'selected':len(selected),'context':context}))
