"""Exact bounded current dispositions, preserving old detailed decisions."""
from team import *
assert state()['revision']==1446
pages=json.loads((BASE/'native-paired-reader-install-r13-manager-final-digest.json').read_bytes());items=[x for p in pages for x in p['items']]
reasons={
'correction_1':'Identity-safe cleanup is unchanged; actual R13 children reaped. R12 outcomes retain their original observed scope.',
'correction_10':'Caller-specific exec/fork controls are byte-unchanged; retain R12 Lake outcomes without a new run claim.',
'correction_2':'Owner/profile/outcome checks remain intact; retained qualification is not independent scientific self-consumption.',
'correction_3':'Retain Lean socket EPERM and the narrower Typst DNS/offline-attempt attribution; no new network observation.',
'correction_4':'Complete type/shared semantics and variable proof-body closure remain enforced by installed cases and real staged pairs.',
'correction_5':'Installed helper/closure/safety/axiom cases preserve frozen absence and complete dependency checks.',
'correction_6':'Execution/context checks are exact unchanged source; qualification-selected output still cannot supply proof.',
'correction_7':'Import linkage and transitive write exclusion stay exact; operative inventory coverage is not relabeled provenance.',
'correction_8':'Sorted policy generation is unchanged; historical multi-seed observations retain their actual attribution.',
'correction_9':'Unknown-descendant blocking remains unchanged; actual R13 children reaped, without general ancestry claims.',
'native_name_current_round7':'Exporter Name codec and declaration validation are byte-unchanged; old Name checks retain their scope.',
'native_name_stage_round7':'Keep staged Name defect/correction history; unchanged adopted codec is not newly claimed as scientific proof.',
'native_object_view_round2':'Readonly authenticated object-view code/schema remain unchanged; current consumer rebinding stays mandatory.',
'native_output_round3':'Retain128/256MiB history and exact human2b selection; this reader change raises no limit or qualification purpose.',
'native_qualification_round8':'All23 profiles persist. R12 observations retain unchanged boundary applicability; no whole old handoff is current.',
'native_schema_reference_round4':'Schema/reference recognition is unchanged; exact operative/provenance traversal rules and bounds remain.',
'native_supervisor_round5':'Supervisor is unchanged; current install/test children were actually observed and reaped with no unknowns.',
'native_candidate_helper_question1':'Installed helper/closure negatives retain full local dependency audit; no absent helper is silently trusted.',
'native_cleanup_findings1':'Identity and cleanup fixes remain; actual R13 terminals supplement rather than replace retained R12 evidence.',
'native_context_ordering_finding1':'Directory/git-rule ordering remains byte-exact; no new cross-seed experiment or policy weakening.',
'native_frozen_target_finding1':'Selected statements stay independent of allowed theorem bodies; protected definition/type changes still reject.',
'native_lake_reentry_finding1':'Caller-bound Lake execution policy is unchanged; retained R12 child observations keep their actual scope.',
'native_network_evidence1':'Keep precise Lean EPERM versus Typst DNS attribution; R13 performs no new native network qualification.',
'native_qualification_finding1':'Exact owner/profile/outcome gates remain; no constructor status or writable own evidence substitutes for review.',
'native_reader_r9_adoption':'Old adapter hash is historical; ce97 successor retains per-call currency/isolation, verified by14 installed cases.',
'native_run_context_finding1':'Execution/profile/context checks are exact unchanged functions; old observation bytes retain original attribution.',
'native_runtime_r10_completed':'R10 history and current R12 runner/runtime/profile bytes persist; R13 changes only formal reader storage.',
'native_schema_reference_collision4':'Schema-property collision fix remains exact; new row storage does not weaken nested reference traversal.',
'native_trust_linkage_finding1':'Compile/export/replay linkage and trusted write exclusion are unchanged; new owner bindings are still required.',
'native_unseen_descendant_finding1':'Missed ancestry still blocks certification; no unowned process-group signaling or empty-sample proof is added.',
'native_write_gate_check_round4':'Production write-exclusion predicate remains wired into acceptance; no test-only alternate gate was added.',
'native_write_gate_provenance_correction4':'Retain attribution: helper preexisted; duplicated use was corrected. Current installed integration remains intact.',
'native_output_r11_completed':'Human2b and all other limits persist; R11 run history is preserved, not relabeled as R13 execution.',
'native_four_module_r12_completed':'R12 boundary/import observations retain exact source applicability; targets and scientific consumers need renewal.',
'paired_reader_scope_boundary01':'Four pre-parse failures persist; exact two-manuscript read correction enabled the actual complete-pair assessment.',
'paired_reader_complete_pair01':'Actual complete pairs passed under old limits; identical bytes installed. Full-public timing remains unobserved.',
'paired_reader_installed_r13':'Actual ce97 install and14 tests passed; stale environment rejects. Separate current target/review/public gates remain.'}
assert set(reasons)=={x['message']['message_id'].split('.',1)[1] for x in items}
original=BASE.parent/'work/G5-NATIVE/paired-reader-install-r13/result-leaf.json'
alias=BASE/'native-r13-evidence.json'
with alias.open('xb') as f:f.write(original.read_bytes())
assert alias.read_bytes()==original.read_bytes() and ref(alias)['sha256']==ref(original)['sha256']=='958e667f17e179704dbba22f73151528aad638266799d4442254f5f4c33d3072'
evidence=ref(alias);assessments=[]
for item in items:
    msg=item['message']
    for target in msg['targets'] or [None]:
        assessments.append({'message_id':msg['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'NATIVE-TRUST','evidence':[evidence],'reason':reasons[msg['message_id'].split('.',1)[1]]})
payload={'subtask':'NATIVE-TRUST','assessments':assessments}
size=len(json.dumps(payload,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())
expected={'subtask':'NATIVE-TRUST','eligible':True,'pending':[],'assessments':assessments,'communication_closure_is_resolution':False}
output_size=len(json.dumps(expected,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())
assert len(assessments)==45 and output_size<32768 and size<32000,(size,output_size)
p=BASE/'native-paired-reader-install-r13-assessment-payload.json'
with p.open('x') as f:json.dump(payload,f,indent=2);f.write('\n')
record={'status':'prepared_current_owner_dispositions_pending_actual_verification','task_revision':1446,'digest':ref(BASE/'native-paired-reader-install-r13-manager-final-digest.json'),'snapshot':json.loads((BASE/'native-paired-reader-install-r13-manager-snapshot-return.json').read_bytes()),'inspection':ref(BASE/'native-paired-reader-install-r13-final-manager-inspection.json'),'historical_detailed_dispositions':ref(BASE/'native-four-module-r12-assessment-payload02.json'),'current_assessments':ref(p),'messages':37,'exact_targets':45,'encoded_input_bytes':size,'expected_encoded_output_bytes':output_size,'exact_evidence_alias':{'original':ref(original),'manager_copy':evidence,'hash_and_byte_equality':True,'reason':'Short exact reference avoids repeated long-path overhead inside unchanged32KiB assessment output. The contained original result/installed/test/preservation references remain byte-identical; all45 targets and rationales unchanged.'},'prior_preflight':{'actual_chunk':'4f017e','exit_code':1,'encoded_input_bytes':32527,'internal_threshold':32000,'public_api_calls':0,'canonical_mutations':0},'meaning':'Every exact current message/target pair has an attributable material rationale. Prior detailed decisions remain exact history. R13 engineering verification supplies the actual current decision; downstream science/full-public timing remain pending. Preparation does not itself call assess or commit verification.','transport_scope':'Worker pending0. Manager current R13 reading/recipient receipt separately recorded. Historical sender uncertainty retained; bounded pending page returned20 requests with13 further remaining, not cleared history.'}
p=BASE/'native-paired-reader-install-r13-material-dispositions.json'
with p.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
print(json.dumps({'dispositions':ref(p),'assessment':record['current_assessments'],'input_bytes':size,'output_bytes':output_size,'targets':45}),flush=True)
