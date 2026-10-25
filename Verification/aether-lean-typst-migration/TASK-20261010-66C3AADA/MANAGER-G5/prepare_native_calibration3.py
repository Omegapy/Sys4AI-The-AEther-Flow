"""Admit only the measured native/formal export-output calibration response."""
from team import *

sid,aid='NATIVE-TRUST','G5-NATIVE'
s=state();assert s['revision']==399
a=s['orchestration']['assignments'][aid]
assert a['state']=='completed' and s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state']=='completed'
v='Verification/aether-lean-typst-migration/'+TASK+'/'
tw=v+'work/G5-PROJECTOR-TARGETS/'
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
assert cat['fingerprint']=='1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
role=copy.deepcopy(a['role']);role['catalog']=ref(save('catalog-G5-NATIVE-round3.json',cat))
selected=[artifact_ref('G5-PROJECTOR-TARGETS-PARTIAL2'),artifact_ref('G5-NATIVE-R2-RESULT')]
selected += [ref(p) for p in [
 v+'MANAGER-G5/projector-targets-resource-inspection-round2.json',tw+'resource-observation-round2.json',
 tw+'native-template-export-round2/execution.json',tw+'native-template-export-round2/run.json',
 v+'MANAGER-G5/native-round2-inspection.json',v+'MANAGER-G5/native-round2-manager-assessment.json',
 v+'work/G5-NATIVE/guide-round2.md','tools/physics/run_confined.py','tools/physics/formal_check.py',
 'tools/physics/schema/formal-runtime-v1.json','tests/physics/test_native_formal_adapter.py',
 'control_records/physics/native-profiles/initial-v1-route07.json',v+'work/G5-NATIVE/boundary-qualification-v8.json',
 v+'work/G5-NATIVE/import-qualification-v8.json','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean',
 tw+'template02/AEtherFlow/GRBenchmark/RestSpace.lean',v+'MANAGER-G4/formal-implementation-notes.md']]
instructions=(
 'Resume SAME G5-NATIVE for the measured output-resource response. Both owners are actually completed/reconciled; target partial result recorded399. Preserve all six original007/008 criteria and prior verified namespace repair as history. '
 'Read complete new contract/input/current context and all selected19 refs, SOUL and current role pair; acknowledge actual hashes and WAIT for fresh manager read-gate release before edits or native commands. Historical prior contracts/results remain evidence, with new instructions controlling this bounded continuation. '
 'The real fixed statement export resolved both modules, then hit SIGXFSZ at exactly134217728bytes after10.604s,3300556800 sampled RSS bytes and one process. The complete size is unknown. This is measured pilot resource evidence, not a theorem defect, complete calibration or permission for unbounded escalation. '
 'Implement the smallest existing-owner correction that preserves default128MiB output, permits at most256MiB only by explicit immutable selected profile for this calibration attempt, and binds pure raw-export acceptance to that exact validated profile. Separate the existing128MiB object-copy view bound from raw-export capacity. Retain8MiB line and50000 declaration limits, all time/RSS/process/entry/diagnostic caps, native input/command policies, exact owner/runner checks, Task/default/encoding/direct-evidence caps and App budgets. No general limit flag, pin bypass or record relabeling. '
 'Use an immutable new initial_qualification profile with the explicit256MiB output budget and a truthful separate measured-calibration disposition. This is an interim attempt; do not claim final pilot_calibrated production acceptance. Final resource calibration remains original009 after complete actual scientific pilot observations. '
 'Any run_confined.py edit changes its exact hash, invalidating earlier runner-bound profiles/qualification/execution for current use. Preserve all predecessors and provide necessary fresh profile/boundary/import qualification and affected current producer/reader checks. Reuse prior evidence only where exact final bindings permit, never weaken runner equality or manufacture new-profile observations from old runs. No reprovisioning or repeated version-compatibility proof. '
 'Focused checks cover preserved default128MiB, explicit256MiB selected limit, rejection above that bounded ceiling, actual affected resource enforcement, current readonly same-namespace compile/export/replay and non-executing pure readers. Update only necessary test fixture bindings under the final current context; keep earlier reports/source preimages unchanged. '
 'One bounded calibration attempt may freshly compile the EXACT readonly shared and template02 sources into YOUR own probe scope under the new profile and qualification-owner route, then export the fixed statement carrier. This is solely current output measurement, not target adoption, a proof, model construction or scientific acceptance. Do not mix old compiled qualification/profile with the new context, impersonate the independent target owner or write its namespace. The same independent target owner must later execute its own currently qualified preparation. '
 'If this256MiB attempt fails at another real bound, preserve the exact attempt and stop for manager disposition; do not raise further caps or silently reduce structural/dependency coverage. Preserve shared source16e34c22234a67d023db015ff20b271036876e60e681a24226672a366a8c28f5 and template021e0724eea692ab69265fb7da08c7c06be62fd490d1baf5c2d4d3c14f0020f08a exactly. Exporter/serializer and theorem semantics should remain unchanged. '
 'New immutable result-round3.json and guide-round3.md must cover all six criteria, exact changed/check refs, measured calibration outcome, current-vs-historical bindings, preservation and one bounded material disposition. Keep every old result/profile/failure. Actual independent target freeze/manager approval, original009 complete solver/reviewer/senior/implementer team, proof/model review, two restored-between negatives and final production calibration remain outstanding. '
 'Use all four collaboration checkpoints and existing policy. No nested agents, Task/plan/role/guard/knowledge/Git changes, runtime fetching, broader optimizations or scientific source edits.'
)
packet=save('inputs-G5-NATIVE-round3.json',{'selected_inputs':selected,'instructions':instructions,
 'prior_contract':ref(str((BASE/'contract-G5-NATIVE-round2.json').relative_to(ROOT))),
 'scope':'Measured output calibration response within original007/008 implementation and009 pilot resource requirements; no scientific solving or production acceptance.'})
bl=copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline']);bl['inputs'].append(ref(packet))
bl['stop']='All six original implementation criteria are current under the bounded measured output response, with complete fixed-template calibration observation or an exact preserved failure. No scientific proof/model solving, target adoption or final production acceptance.'
bl['deliverable']='Current bounded native/formal export-output controls, immutable interim profile and affected qualification, one fixed-template calibration observation, exact current checks/preservation and result-round3.json. Original009 scientific and final calibration gates remain explicit.'
event('subtask.revise',{'subtask_id':sid,'baseline':bl,'reason':'Independent real-template export now resolves namespaces but exceeds128MiB with SIGXFSZ. Both owners are completed/reconciled. Narrow measured256MiB explicit output attempt preserves defaults and unrelated bounds; original six criteria/category/history retained.'})
contract=json.loads((BASE/'contract-G5-NATIVE-round2.json').read_text());contract.update(role=role,baseline=baseline_ref(sid),inputs=bl['inputs'],instructions=instructions,additional_context=selected,stop=bl['stop'],deliverable=bl['deliverable'])
cp=save('contract-G5-NATIVE-round3.json',contract)
runtime=copy.deepcopy(a['runtime']);runtime['evidence']=[ref(save('native-G5-NATIVE-round3.json',{'observation':'Actual native list observed native_trust and projector_targets completed before calibration handoff. Root/current manager active; two of four slots available.','inheritance':'Same native identity, original verified exact parent model/effort, no spawn/config overrides.','fit':'Same narrow confined-execution/provenance engineering role; explicit measurable output-budget response and current context checks, no scientific authoring.'}))]
fit=copy.deepcopy(a['fit']);fit['deliverable']=bl['deliverable'];fit['stop']=bl['stop']
context=[baseline_ref(sid),*bl['inputs'],ref(cp)]
save('inputs-handoff-G5-NATIVE-round3-pending.json',{'assignment_id':aid,'role':role,'fit':fit,'runtime':runtime,'context':context,'reason':'Measured128MiB real-target output failure; exact same-owner bounded calibration response after actual completion, preserving all original criteria and required later scientific team.'})
print(json.dumps({'revision':state()['revision'],'contract':ref(cp),'selected':len(selected),'context':context}))
