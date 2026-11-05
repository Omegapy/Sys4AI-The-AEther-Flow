"""Inspect returned finite engineering evidence without replaying any validator."""
from team import *
import difflib

Q=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE/paired-reader-assessment/readscope-continuation'
W=Q.parent
checks={}
def checked(r):
    assert set(r)>= {'path','sha256'}
    p=ROOT/r['path']; assert p.is_file() and not p.is_symlink()
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
    assert h.hexdigest()==r['sha256'],r
    checks[(r['path'],r['sha256'])]=p.stat().st_size
    return p
def load(p):
    r=ref(p);checked(r);return json.loads((ROOT/r['path']).read_bytes())
def scan(x):
    if isinstance(x,dict):
        if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):
            if (x['path'],x['sha256']) not in checks:checked(x)
        for v in x.values():scan(v)
    elif isinstance(x,list):
        for v in x:scan(v)

s=state();assert s['revision']==1441 and s['status']=='open'
o=s['orchestration'];a=o['assignments']['G5-NATIVE']
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and a['state']=='active' and a['round']==12
task_ref=ref(TASKDIR/'task.json')
result=load(Q/'result01.json');terminal=load(Q/'final-terminal01.json');preservation=load(Q/'final-preservation01.json')
proposal=load(Q/'install-proposal01.json');impact=load(Q/'selected-consumer-impact01.json')
delivery=load(Q/'delivery-consumer-impact01.json');checkpoint=load(Q/'final-checkpoint01.json')
for item in [result,terminal,preservation,proposal,impact,delivery,checkpoint]:scan(item)
assert result['status']=='finite_evidence_assessment_complete_installed_adoption_pending'
assert result['task_revision']==1441 and result['round']==12
assert result['complete_changed_logic_operations']==result['complete_changed_decomposition_operations']==1
assert result['four_prior_logic_launches_before_parse']==4
assert result['original_six_criteria_replaced_or_newly_completed'] is False
criteria=o['subtasks']['NATIVE-TRUST']['baseline']['criteria']
assert len(criteria)==len(result['criteria'])==6
assert [r['text'] for r in result['criteria']]==criteria
assert preservation['status']=='passed' and preservation['reference_count']==len(preservation['exact_references'])==127
assert preservation['installed_changes']==preservation['new_profiles']==preservation['native_jobs']==preservation['existing_evidence_overwrites']==0
assert preservation['installed_sources_unchanged'] and preservation['profile_set_unchanged']
assert preservation['task_before']==preservation['task_after']==task_ref
profiles={r['path'] for r in preservation['exact_references'] if r['path'].startswith('control_records/physics/native-profiles/')}
assert len(profiles)==preservation['profiles']==23
assert profiles=={str(p.relative_to(ROOT)) for p in (ROOT/'control_records/physics/native-profiles').glob('*.json')}
assert ref(ROOT/'tools/physics/formal_check.py')==ref(W/'stage01/formal_check.preimage.py')|{'path':'tools/physics/formal_check.py'}
assert ref(W/'stage01/formal_check.py')['sha256']=='ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17'
tests=load(W/'tests01-result.json');scan(tests)
assert terminal['actual_writer']['exit_code']==0 and terminal['actual_writer']['terminal_chunk']=='35afaa'
outer=load(Q/'finish-tool-results01.json')
assert outer['results'][-1]['exit_code']==0 and outer['results'][-1]['chunk_id']=='35afaa'
assert terminal['named_pid_observation']['returncode']==1 and not terminal['named_pid_observation']['stdout']
assert checkpoint['returned']==terminal['visible_messages']==31 and checkpoint['remaining']==0
assert checkpoint['pending_result']['remaining']==terminal['pending']['remaining']==0
assert not checkpoint['unread_peer'] and not terminal['unread_peer']
items=[]
for page in checkpoint['pages']:
    assert page['returncode']==0 and page['terminal_reaped'] and not page['stderr']
    doc=json.loads(page['stdout']);assert doc['offset']==len(items) and doc['total']==31
    items.extend(doc['items']);assert doc['returned']==len(doc['items'])
assert len(items)==len({(r['message']['message_id'],r['message']['version']) for r in items})==31
for item in items:
    stored=json.loads(checked(item['source']).read_bytes())
    assert stored['payload']==item['message']
prior=load(Q/'before-operation-checkpoint01.json') if (Q/'before-operation-checkpoint01.json').exists() else None
if prior is None:
    candidates=[p for p in Q.glob('*checkpoint*.json') if ref(p)['sha256']=='ead57ee34d12a1426559b95dcb52747c7c62a908daa40597c7ebc61be7249f89']
    assert len(candidates)==1;prior=load(candidates[0])
old=[]
for page in prior['pages']:
    doc=json.loads(page['stdout']);old.extend(doc['items'])
assert len(old)==30
byid={(r['message']['message_id'],r['message']['version']):r for r in items}
for item in old:
    got=byid[(item['message']['message_id'],item['message']['version'])]
    assert item['source']==got['source'] and item['message']==got['message']
new=checkpoint['new_messages'];assert len(new)==1 and new[0]['message']['message_id']=='G5-NATIVE.paired_reader_complete_pair01'
assert byid[(new[0]['message']['message_id'],1)]['source']==new[0]['source']
owner_counts={k:len(v) for k,v in proposal['affected_owner_map'].items()}
assert owner_counts=={'G5-FOUNDATIONS-IMPL':29,'G5-FOUNDATIONS-RB':2,'G5-FOUNDATIONS-TARGETS':3,'MANAGER-G5':10}
assert sum(owner_counts.values())==len(impact['affected_selected_metadata'])==44
assert len(impact['operative_direct_parents'])==3
assert {(r['reference']['path'],r['reference']['sha256']) for rows in proposal['affected_owner_map'].values() for r in rows}=={(r['reference']['path'],r['reference']['sha256']) for r in impact['affected_selected_metadata']}
snapshot=BASE/'native-paired-reader-final01-task-r1441.json'
with snapshot.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
assert ref(snapshot)['sha256']==task_ref['sha256'] and ref(TASKDIR/'task.json')==task_ref
out={'status':'passed_as_stopped_finite_engineering_assessment','task_revision':1441,'task_snapshot':ref(snapshot),'result':ref(Q/'result01.json'),'terminal':ref(Q/'final-terminal01.json'),'proposal':ref(Q/'install-proposal01.json'),'checkpoint':ref(Q/'final-checkpoint01.json'),'preservation':ref(Q/'final-preservation01.json'),'source_inspection':ref(BASE/'native-paired-reader-stage01-source-inspection.json'),'test_inspection':ref(BASE/'native-paired-reader-stage01-test-inspection.json'),'affected_owner_counts':owner_counts,'current_operative_parents':3,'exact_reference_count':len(checks),'exact_reference_bytes':sum(checks.values()),'exact_references':[{'path':p,'sha256':h,'bytes':n} for (p,h),n in sorted(checks.items())],'criteria_texts_match':True,'new_six_criterion_verification':False,'installed_changes':0,'full_public_acceptance_runtime_observed':False,'checkpoint_reconciliation':{'current':31,'retained_exact_payload_and_source':30,'new_notice':new[0]['source'],'pending':0},'review_scope':'Exact returned source/test/measurement/result and finite selected graph reviewed. Full row/Expr/native validations retain their actual original observations; this inspection executes none. Broader current canonical Research/projector/publication consumers remain to be classified before installed transition/currentness claims.','next':'Record actual native completion and stopped assessment artifact, then prepare exact same-owner installed material scope and current consumer dispositions.'}
dest=BASE/'native-paired-reader-final01-manager-inspection.json'
with dest.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(dest),'references':len(checks),'bytes':sum(checks.values()),'task_revision':state()['revision']}),flush=True)
