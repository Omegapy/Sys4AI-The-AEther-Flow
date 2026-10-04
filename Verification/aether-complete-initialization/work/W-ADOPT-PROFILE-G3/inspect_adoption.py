"""Read-only profile adoption inspection; output stays in this worker's grant."""
from pathlib import Path
from datetime import datetime, timezone
import ast, copy, hashlib, json
ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
PREFIX = 'Verification/aether-complete-initialization/'
def digest(data): return hashlib.sha256(data).hexdigest()
def ref(path): return {'path': path, 'sha256': digest((ROOT / path).read_bytes())}
def read(path): return json.loads((ROOT / path).read_text())
def verify(expected):
    actual = ref(expected['path'])
    assert actual['sha256'] == expected['sha256'], expected['path']
    return actual
contract_ref = ref(PREFIX + 'manager/g3/profile-adoption-contract.json')
contract = read(contract_ref['path'])
inputs = [verify(contract[k]) for k in ('baseline', 'prior', 'policy')]
original_ref = {'path': PREFIX+'work/W-PROFILE-G2/result.json', 'sha256':'e282fdf308974453a942c53f264b745bcf52a37b85eefa8ba4343e8221040c49'}
prior_ref = {'path': PREFIX+'work/W-PROFILE-ADOPT-G2/result.json', 'sha256':'e0eab83f4f81af546f9fd2f88b350c0bbce3b1ba68c2f4495fe47f91400ae978'}
verify(original_ref); verify(prior_ref)
original, prior = read(original_ref['path']), read(prior_ref['path'])
prior_inspection_ref = verify(prior['inspection'])
prior_inspection = read(prior_inspection_ref['path'])
current_files = [verify(x) for x in prior['current_files']]
original_files = {x['path']: x for x in original['changed_files']}
for x in current_files[:3]:
    assert x['sha256'] == original_files[x['path']]['after_sha256']
    ast.parse((ROOT/x['path']).read_text())
lineage_refs = [verify(original['diff']), verify(prior['inspection_script']), verify(prior_inspection['later_diff'])]
for check in original['checks']:
    evidence = check.get('evidence', [])
    for item in ([evidence] if isinstance(evidence, dict) else evidence): verify(item)
# Retained tests are read, never rerun or represented as a new runtime result.
logs=[]
for row in prior_inspection['retained_tests']:
    verify(row['evidence'])
    body=(ROOT/row['evidence']['path']).read_text()
    assert f"Ran {row['tests']} tests" in body and body.rstrip().endswith('OK')
    logs.append({**row,'observed_now':'Original exact successful log reopened; no test rerun.'})
assert sum(x['tests'] for x in logs) == 11
production=[]
previous_post=None
for old in prior_inspection['production_configurations']:
    for k in ('result','receipt','intent'): verify(old[k])
    result, receipt, intent = [read(old[k]['path']) for k in ('result','receipt','intent')]
    assert all(result[k]==v for k,v in receipt.items())
    assert result['receipt_sha256'] == old['receipt']['sha256']
    authority=result['authority']
    assert authority==intent['authority'] and authority['actor_id']=='/root/aether_complete_manager_g2'
    assert authority['task']['generation']==2 and authority['task']['assignment_id']=='MGR-COMPLETE-INIT-G2'
    assert any(a['agent_name']==authority['actor_id'] and a['agent_status']=='running' for a in authority['native_receipt']['result']['agents'])
    before, after = intent['before_content'], intent['preview']['change']['content']
    assert digest(before.encode())==result['change']['expected_sha256'] and digest(after.encode())==result['change']['sha256']
    expected=copy.deepcopy(json.loads(before)); expected['profiles'][result['profile']]['enabled']=True
    assert expected==json.loads(after)
    if previous_post is not None: assert previous_post==result['change']['expected_sha256']
    previous_post=result['change']['sha256']
    production.append({**old,'inspection_now':'Exact result, authority, intent and receipt reopened. Stored grant is expired; not reused.'})
config_ref=ref('ontology-advanced.yaml'); cfg=read('ontology-advanced.yaml')
assert all(cfg['profiles'][p]['enabled'] for p in ('standards','inference','semantic','guards'))
assert not cfg['profiles']['workbench']['enabled']
cert_ref=ref('.venv-ontology-standards/certification.json'); cert=read(cert_ref['path'])
assert cert['status']=='validated' and len(cert['checks'])==10 and all(cert['checks'].values())
worker_fingerprint=[]
for name, expected in cert['fingerprint']['worker_files'].items():
    worker_fingerprint.append(verify({'path':'.agents/skills/ontology/scripts/'+name,'sha256':expected}))
historical_cert=verify({'path':'control_records/ontology/profile-setup/certifications/8d998785bb1c555c4e0ee71f25668df0153a3cf33abe32b1cdeb8f88ffd7f4e0.json','sha256':'8d998785bb1c555c4e0ee71f25668df0153a3cf33abe32b1cdeb8f88ffd7f4e0'})
repair_ref=ref(PREFIX+'manager/g3/guard-repair-result.json'); repair=read(repair_ref['path'])
reopened_ref=ref(PREFIX+'manager/g3/guard-repair-reopened.json'); reopened=read(reopened_ref['path'])
assert reopened['receipt']==repair_ref and reopened['status']=='passed'
assert repair['status']=='complete' and repair['semantic_validation']=='conformant'
assert repair['actor_id']=='/root/aether_complete_manager_g3'
for item in repair['files']: verify(item)
adapters_ref=verify(cfg['profiles']['guards']['adapters']); bootstrap_ref=verify(cfg['profiles']['guards']['bootstrap'])
adapters=read(adapters_ref['path'])
# Preserve exact data for the manager; only assess the profile adapter here.
def matches(value):
    if isinstance(value,dict):
        if value.get('path')==current_files[0]['path'] and value.get('sha256')==current_files[0]['sha256']: return True
        return any(matches(x) for x in value.values())
    if isinstance(value,list): return any(matches(x) for x in value)
    return False
assert matches(adapters), 'Current guard manifest must bind exact profile helper'
source_context=[ref(x) for x in ['.agents/skills/ontology/scripts/ontology_authority.py','.agents/skills/agent-task/scripts/task_state.py','.agents/skills/agent-task/scripts/orchestration_state.py','.agents/skills/ontology/scripts/ontology_guards.py','.agents/skills/ontology/tests/support.py','.agents/skills/ontology/tests/guard_support.py']]
limitations=[
 'No tests, root profile configuration, guard dispatch, provisioning or grant issuance were performed by this worker.',
 'Original native observations inside the 11 tests are synthetic fixtures. Production profile receipts belong to the actual generation2 manager and are historical expired authority, not current reusable grants.',
 'Current Task helper was separately changed and adopted by generation3 guard repair. Original tests were not rerun against that helper or later backend context; unchanged profile code and focused source inspection support reuse only at the original execution provenance.',
 'Current certificate checks and worker hashes were inspected, not recertified. Installed package contents, full guard health and project operational readiness remain manager-owned.',
 'No scientific, whole-project completion or Git-publication claim is made.'
]
criteria=read(contract['baseline']['path'])['criteria']
reasons=[
 'Supported for the unchanged profile implementation by original focused checks and the three actual generation2 root configure receipts. Exact current manager/native/Task/root/scope checks remain in configure_profile and ontology_authority; no generation3 configure invocation is claimed.',
 'Original negative logs and unchanged tests cover wrong actor, Task digest/identity/execution/generation/assignment, absent native observation, expiry, wrong project, missing scope and Director overlap. Current source still performs those exact owner checks.',
 'Original eight authority/recovery and three guarded passes retained. Current code still authorizes before and within the lock, checks current guard adapter and dependencies, and retains exact intent/replay/partial-receipt recovery. Generation3 adapter manifest binds unchanged profile helper.',
 'Original five-file repair and subsequent two-document interchange edits retain their original authorship and hashes. All five current files equal the prior adoption; this worker writes only its own evidence directory.'
]
out={'schema_version':1,'observed_at':datetime.now(timezone.utc).isoformat(),'status':'passed','producer':'/root/aether_complete_manager_g3/adopt_profile','contract':contract_ref,'exact_inputs':inputs,'original_result':original_ref,'original_producer':original['producer'],'prior_adoption':prior_ref,'prior_adoption_producer':prior['producer'],'prior_inspection':prior_inspection_ref,'lineage_evidence':lineage_refs,'current_files':current_files,'source_context':source_context,'source_comparison':{'all_five_match_prior_adoption':True,'helper_and_tests_match_original':True,'three_python_files_parse':True,'documentation_authority':'Exact prior-adoption bytes retained; native manager grant boundary remains schema1/orchestration1, with Director overlap and protected-native version2 rejection.'},'retained_tests':logs,'production_configurations':production,'current_profile_selection':{k:v['enabled'] for k,v in cfg['profiles'].items()},'configuration_at_observation':config_ref,'current_certificate_inspection':{'reference':cert_ref,'recorded_checks':cert['checks'],'worker_files_match':worker_fingerprint,'original_test_certificate_retained':historical_cert,'scope':'Read-only bytes and worker hashes; no package rehash or new certification run.'},'current_guard_repair_inspection':{'receipt':repair_ref,'reopened':reopened_ref,'adapters':adapters_ref,'bootstrap':bootstrap_ref,'exact_profile_adapter_bound':True,'source_effect':'Separate task_state.py and memory_capture.py adoption; no profile helper/test/reference edit.'},'criteria':[{'criterion':c,'disposition':'adopted_with_retained_runtime_limits','evidence':reasons[i]} for i,c in enumerate(criteria)],'limitations':limitations,'unresolved_items':[]}
(OUT/'adoption-inspection.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'status':'passed','current_files':len(current_files),'retained_tests':11,'actual_production_receipts':3,'criteria':len(criteria),'inspection':ref((OUT/'adoption-inspection.json').relative_to(ROOT).as_posix())},indent=2))
