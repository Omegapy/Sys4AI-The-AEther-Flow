"""Read-only version and receipt inspection; writes only this worker's evidence."""
from pathlib import Path
import copy, hashlib, json, re
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
PREFIX='Verification/aether-complete-initialization/'
def sha(data): return hashlib.sha256(data).hexdigest()
def ref(path):
    p=ROOT/path
    return {'path':path,'sha256':sha(p.read_bytes())}
def read(path): return json.loads((ROOT/path).read_text())
def save(name,data):
    (OUT/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
inputs=read(PREFIX+'manager/g2/profile-adoption-current-inputs.json')
original=read(inputs['previous_result']['path'])
assert ref(inputs['previous_result']['path'])==inputs['previous_result']
assert all(ref(p['path'])==p for p in inputs['current_files'])
original_files={p['path']:p for p in original['changed_files']}
unchanged=[]
for current in inputs['current_files'][:3]:
    assert current['sha256']==original_files[current['path']]['after_sha256']
    unchanged.append(current)
# Reverse only the reviewed later documentation hunks in memory. This proves
# the unchanged authorization paragraphs without rewriting a product file.
diffpath=PREFIX+'work/W-INTERCHANGE-G2/changes.diff'
lines=(ROOT/diffpath).read_text().splitlines(keepends=True)
docs=[]
for current in inputs['current_files'][3:]:
    path=current['path']; start=lines.index('+++ '+path+'\n')+1
    end=next((i for i in range(start,len(lines)) if lines[i].startswith('--- ')),len(lines))
    part=lines[start:end]; live=(ROOT/path).read_text().splitlines(keepends=True); old=[];cursor=0;i=0
    while i<len(part):
        match=re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',part[i]); assert match,part[i]
        new_start=int(match[3])-1; old.extend(live[cursor:new_start]); cursor=new_start;i+=1
        while i<len(part) and not part[i].startswith('@@ '):
            line=part[i];assert line[:1] in (' ','+','-')
            if line[0] in (' ','+'):
                assert live[cursor]==line[1:],(path,cursor);cursor+=1
            if line[0] in (' ','-'):old.append(line[1:])
            i+=1
    old.extend(live[cursor:]); previous=''.join(old).encode(); assert sha(previous)==original_files[path]['after_sha256']
    docs.append({'current':current,'previous_sha256':sha(previous),'exact_reverse_diff_matches_original':True,'authorization_contract':'Unchanged; only bounded record selection/export and unapproved import documentation added.'})
logs=[]
for check in original['checks']:
    if check.get('name') not in ['focused authority and recovery tests','focused actual guarded profile dispatch']:continue
    evidence=check['evidence'];assert ref(evidence['path'])==evidence
    body=(ROOT/evidence['path']).read_text(); assert f"Ran {check['tests']} tests" in body and body.rstrip().endswith('OK')
    logs.append({'evidence':evidence,'tests':check['tests'],'skipped':check['skipped'],'producer':original['producer'],'observed_now':'Retained exact successful test log read; no test rerun in this adoption.'})
production=[]; previous_post=None
for expected in inputs['production_enablement']:
    assert ref(expected['path'])==expected
    result=read(expected['path']);receipt=read(result['receipt_path']);receipt_ref=ref(result['receipt_path'])
    assert receipt_ref['sha256']==result['receipt_sha256']
    assert all(result[k]==v for k,v in receipt.items())
    authority=result['authority'];assert authority['actor_kind']=='manager' and authority['actor_id']=='/root/aether_complete_manager_g2'
    assert authority['task']['generation']==2 and authority['task']['assignment_id']=='MGR-COMPLETE-INIT-G2'
    assert any(a['agent_name']==authority['actor_id'] and a['agent_status']=='running' for a in authority['native_receipt']['result']['agents'])
    intent_path=result['receipt_path'].replace('.json','-intent.json');intent=read(intent_path)
    before=intent['before_content'];after=intent['preview']['change']['content']
    assert sha(before.encode())==result['change']['expected_sha256'] and sha(after.encode())==result['change']['sha256']
    c=copy.deepcopy(json.loads(before));c['profiles'][result['profile']]['enabled']=True;assert c==json.loads(after)
    if previous_post is not None:assert previous_post==result['change']['expected_sha256']
    previous_post=result['change']['sha256']
    production.append({'result':expected,'receipt':receipt_ref,'intent':ref(intent_path),'profile':result['profile'],'status':result['status'],'enabled':result['enabled'],'provisioned':result['provisioned'],'actor':authority['actor_id'],'task_binding':authority['task'],'observed_at':authority['observed_at'],'expires_at':authority['expires_at'],'pre_post_chain_and_only_selected_flag':True,'receipt_and_result_agree':True,'native_attribution':'Stored actual manager roster observation; not a new native observation or current reusable grant.'})
recert_path=PREFIX+'manager/g2/standards-recertified-after-interchange.json';recert=read(recert_path)
assert recert['status']=='validated' and all(recert['checks'].values())
worker_current=all(sha((ROOT/'.agents/skills/ontology/scripts'/p).read_bytes())==digest for p,digest in recert['fingerprint']['worker_files'].items())
assert worker_current
matrix_path=PREFIX+'manager/g2/guard-family-evidence-final.json';matrix=read(matrix_path)
assert matrix['status']=='passed' and len(matrix['observations'])==48 and all(p['passed'] for p in matrix['observations'])
current_config=read('ontology-advanced.yaml')
summary={'schema_version':1,'observed_at':datetime.now(timezone.utc).isoformat(),'original_result':inputs['previous_result'],'original_producer':original['producer'],'current_adopting_producer':'/root/aether_complete_manager_g2/profile_adoption','current_files':inputs['current_files'],'unchanged_implementation_and_tests':unchanged,'documentation':docs,'later_diff':ref(diffpath),'retained_tests':logs,'production_configurations':production,'current_profile_selection':{k:v['enabled'] for k,v in current_config['profiles'].items()},'configuration_at_observation':ref('ontology-advanced.yaml'),'later_worker_certification':{'evidence':ref(recert_path),'all_ten_checks_pass':True,'worker_fingerprints_match_current_files':worker_current},'later_guard_matrix':{'evidence':ref(matrix_path),'passed':48,'native_identity':matrix['native_identity'],'limit':'The setup family exercises run_initialization, not a new production configure_profile call.'},'applicability':'The original authority implementation and test sources are exact and the later docs add only bounded interchange guidance. Retained tests remain evidence for the unchanged repair at their recorded versions; real manager profile configuration receipts supplement synthetic native fixtures. Later backend changes have separate fresh certification and guard-family evidence; this inspection does not relabel original test runs as freshly executed.','limits':['No new root profile configuration or grant issuance was performed. Stored grants are historical and expired.','No new profile-specific guarded test run was performed after the separate backend interchange edit; that edit changes export behavior, and no concrete authority regression was found.','The original worker is historical, observed completed and subsequently unavailable; only this inspection is attributable to the current successor.','Read-only source inspection and retained evidence do not establish whole-project readiness or Task completion.']}
save('adoption-inspection.json',summary)
print(json.dumps({'status':'passed','files':len(inputs['current_files']),'unchanged_code_and_tests':len(unchanged),'docs_verified':len(docs),'retained_tests':sum(x['tests'] for x in logs),'production_receipts':len(production),'inspection':ref((OUT/'adoption-inspection.json').relative_to(ROOT).as_posix())},indent=2))
