"""Finite exact current IMPL read gate; no public science call or Task mutation."""
from team import *
import datetime

W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL'
O=W/'round5'; T=TASKDIR/'task.json'
def load(p): return json.loads((ROOT/p).read_bytes())
def two(v): return {k:v[k] for k in ('path','sha256')}
seen={}
def check(v):
    if isinstance(v,dict):
        if {'path','sha256'}<=set(v):
            r=two(v)
            assert ref(r['path'])==r,r
            if 'bytes' in v: assert (ROOT/r['path']).stat().st_size==v['bytes'],r
            seen[r['path']]=r
        for x in v.values(): check(x)
    elif isinstance(v,list):
        for x in v: check(x)
def keep(n,v):
    p=BASE/n
    with p.open('x') as f: json.dump(v,f,indent=2); f.write('\n')
    return ref(p)

s=state();tr=ref(T)
assert s['revision']==1581 and tr['sha256']=='382a3edccdda64e3cd91538612a7eeb81a9d791c7fcc256ae0920d64e7fe49b5'
a=s['orchestration']['assignments']['G5-CORPUS-IMPL']
assert a['state']=='active' and a['round']==5 and a['acceptance_id']=='G5-ACCEPTANCE-CORPUS-R5'
ack=load(O/'read-acknowledgement.json');term=load(O/'read-acknowledgement-terminal.json')
assert ref(O/'read-acknowledgement.json')['sha256']=='a5a92cdbeb4311e5cc4bde30ad5dc70903c977ab43b52c919fc3cc10b3f93d50'
assert ref(O/'read-acknowledgement-terminal.json')['sha256']=='206410bffd388ce8731e995c45488c52b6844759086cff11d2e767f48931e87d'
check(ack);check(term)
c=load(ack['contract']['path']); prepared=load(BASE/'corpus-IMPL-reader-round5-handoff-prepared.json')
prior=load(W/'round4/read-acknowledgement.json')
obs=ack['current_authority_observation']
assert obs['task_revision']==1581 and two(obs['task'])==tr
assert obs['own_fields']=={k:a[k] for k in obs['own_fields']}
assert obs['context_matches_prepared'] and a['context']==prepared['context']
assert ack['native_id']==a['native_id']=='/root/migration_manager_g5/corpus_impl'
assert c['role']==a['role'] and ack['criteria']==c['criteria'] and obs['writes']==c['writes']
assert ack['acceptance_id']==c['acceptance_id']==a['acceptance_id']
assert ack['synthesis_id']==c['synthesis_id']=='G5-SYNTHESIS-CORPUS-R5'
assert two(ack['accepted_synthesis'])==c['accepted_synthesis']==artifact_ref('G5-CORPUS-SEN-R5-SYNTHESIS')
settings=obs['settings_projection']
assert settings['actual_native_model']=='gpt-6-astra' and settings['actual_native_effort']=='xhigh' and settings['overrides'] is False
assert settings['canonical_settings']==a['settings']
assert len(ack['all_current_reference_checks'])==142 and not ack['current_hash_mismatches']
assert len(ack['fresh_full_reads'])==12 and len(ack['retained_full_reads_attributable_to_this_same_actor'])==17
historical={r['path']:r for r in prior['fresh_full_reads']+prior['retained_full_reads_attributable_to_this_same_actor']}
for row in ack['retained_full_reads_attributable_to_this_same_actor']:
    assert two(row)==two(historical[row['path']])
    if 'prior_exact_sha256' in row: assert row['prior_exact_sha256']==row['sha256']
assert ack['ordered_writing_basis']['required_specialization_pin']==prior['ordered_writing_basis']['required_specialization_pin']
assert ack['prior_actual_read_acknowledgements'][:-1]==prior['prior_actual_read_acknowledgements']
assert two(ack['prior_actual_read_acknowledgements'][-1])==ref(W/'round4/read-acknowledgement.json')
paths={r['path'] for r in ack['fresh_full_reads']+ack['retained_full_reads_attributable_to_this_same_actor']}
assert set(c['required_reads'])<=paths
coverage=ack['current_worker_context_coverage']
assert len(coverage)==len(a['context'])==17
assert {tuple(two(r).items()) for r in coverage}=={tuple(two(r).items()) for r in a['context']}
indexrow=next(r for r in coverage if r['coverage']=='field_composed_complete_index')
detail=indexrow['detail']; check(detail['retained_source'])
current=load(indexrow['path']); old=load(detail['retained_source']['path'])
fresh=detail['fresh_changed_fields']; same=detail['exact_retained_fields']
assert len(fresh)==29 and len(same)==26 and not set(fresh)&set(same)
assert set(fresh)|set(same)==set(current)
assert all(current[k]==old[k] for k in same)
canonical=artifact_ref('G5-CORPUS-IMPL-R4-RESULT')
assert (ROOT/canonical['path']).read_bytes()==(W/'round4/implementation-handoff.json').read_bytes()
inventory=load(ack['own_prior_file_inventory']['path']);check(inventory)
assert inventory['count']==len(inventory['files'])==ack['own_prior_file_count']==118
assert all('/G5-CORPUS-IMPL/round5/' not in r['path'] for r in inventory['files'])
common=next(load(r['path']) for r in c['inputs'] if r['path'].endswith('/inputs-G5-CORPUS-reader-round5.json'))
assert len(common['selected_inputs'])==ack['common_selected_input_count']==106
assert ack['admission_state']['required_reads_complete_with_stated_coverage']
assert all(ack['admission_state'][k] is False for k in ['current_read_commit_received','current_public_checkpoints_performed','substantive_release_received','map_written','prior_own_files_written'])
assert ack['admission_state']['owned_background_processes_started']==[]
assert term['writer']['exit_code']==0 and term['writer']['tool_chunk']=='d324e5' and term['writer']['session_id'] is None
assert term['writer']['pid']==12228 and term['serializer_pid']==12253
assert all(term['writer']['stdout_summary'][k] for k in ['map_unchanged','task_unchanged','all_prior_own_files_unchanged'])
processes=[]
for pid in [12228,12253]:
    p=subprocess.run(['ps','-p',str(pid),'-o','pid=,ppid=,stat=,args='],capture_output=True,text=True)
    assert p.returncode==1 and not p.stdout.strip()
    processes.append({'argv':p.args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
for p in [O/'read-acknowledgement.json',O/'read-acknowledgement-terminal.json',W/'round4/read-acknowledgement.json',BASE/'corpus-IMPL-reader-round5-handoff-prepared.json']:
    seen[str(p.relative_to(ROOT))]=ref(p)
assert ref(T)==tr
inspection=keep('corpus-IMPL-reader-round5-read-inspection.json',{
 'status':'passed_required_read_gate_only','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'task':tr,'task_revision':1581,'assignment':'G5-CORPUS-IMPL','acknowledgement':ref(O/'read-acknowledgement.json'),
 'writer_terminal':ref(O/'read-acknowledgement-terminal.json'),'contract':two(ack['contract']),
 'required_paths':len(c['required_reads']),'context_refs':len(a['context']),'fresh_full':12,'retained_full':17,
 'current_identity_rows':142,'prior_own_files':118,'checked_references':list(seen.values()),
 'reference_count':len(seen),'bytes_checked':sum((ROOT/p).stat().st_size for p in seen),'mismatches':[],
 'provenance':'All 17 retained full-read identities match same actor round4 ACK. Five exact prior ACKs retained. Current index covers all 55 fields: 29 fresh and 26 equal to exact prior personally read index. Canonical prior implementation equals owned handoff. Hash coverage is not semantic reading.',
 'manager_reads':['104201 complete current operative ACK/limits/authority/incidents/failure/admission and terminal','2a098e all fresh/retained/own context coverage rows','227aab current exact ACK/terminal identities and full index coverage','2650a7 current authority/ordered reading/admission/failure and all retained row comparisons'],
 'actual_process_observations':processes,'actual_read_failure':ack['actual_read_failure'],
 'before_use_duties':ack['before_use_duties'],'reading_limits':ack['reading_limits'],
 'scope':'Reading gate only. Same owner must obtain current public admission and four checkpoints as applicable; start/interface/pending precede NEW substantive release. Exact accepted map substitutions, full document/leaf/lineage/mirror/consumer applicability and before/after preservation remain due. No map write, public scientific replay or native claim.'})
ev='Same IMPL R5 ACK '+ref(O/'read-acknowledgement.json')['sha256']+'; manager read inspection '+inspection['path']+' SHA256 '+inspection['sha256']+'. All 11 required and 17 context references covered; 12 fresh and 17 exact retained reads, 142 current refs and 118 prior own files preserved. Actual ACK writer d324e5 exit0; writer and serializer PIDs absent. Before-use limits retained; no substantive approval.'
spec=keep('corpus-IMPL-reader-round5-reads-spec.json',{
 'label':'corpus-IMPL-reader-r5-reads','kind':'assignment.reads',
 'data':{'assignment_id':'G5-CORPUS-IMPL','role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],'evidence':ev}},
 'summary':'Record same Corpus implementer R5 exact required-read acknowledgement.',
 'evidence':[ref(O/'read-acknowledgement.json')['path']+' SHA256 '+ref(O/'read-acknowledgement.json')['sha256'],inspection['path']+' SHA256 '+inspection['sha256']],
 'current_summary':'Corpus R5 synthesis is accepted from corrected A-R5-C1 and B-R5 with current mapped passes. Same separate implementer reads are complete; current admission and finite map implementation remain. All 33 requirements, 34 units and nine papers remain, original015 active.',
 'next_step':'Same owner current public admission/start/shared-interface/pending, manager inspection and NEW substantive release; then exact accepted finite map implementation and actual final handoff.'})
assert ref(T)==tr
print(json.dumps({'inspection':inspection,'spec':spec,'references':len(seen),'bytes':sum((ROOT/p).stat().st_size for p in seen)}),flush=True)
