"""Finite final identity/criterion reconciliation; no native or science replay."""
from operate import *
import datetime
import re
import time

W = BASE.parent / 'work/G5-FOUNDATIONS-TARGETS/round2'
FINAL = W / 'final-handoff-v1'
started = time.monotonic()
references = {}
historical_adapters = []

def add(r):
    key = (r['path'], r['sha256'])
    references[key] = {k: r[k] for k in ('path', 'sha256')}

def walk(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str): add(v)
        for k,x in v.items():
            if k == 'old_adapter':
                assert x == {'path':'tools/physics/formal_check.py','sha256':'fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe'}
                historical_adapters.append(x)
            else: walk(x)
    elif isinstance(v, list):
        for x in v: walk(x)

def read(r):
    add(r)
    assert ref(r['path']) == {k:r[k] for k in ('path','sha256')}, r
    return json.loads((ROOT/r['path']).read_bytes())

def known(p, digest):
    r = {'path':str(p.relative_to(ROOT)), 'sha256':digest}
    return r, read(r)

def write(name, value):
    p = BASE/name
    with p.open('x') as f: json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

s = state(); task_ref = ref(TASKDIR/'task.json')
assert s['revision'] == 1589 and task_ref['sha256'] == 'ab9dfdbfb3c4a43b22f578e79578a76524bb4fbedffd297afe022cd90ba43360'
o = s['orchestration']; assert o['writer'] == '/root/migration_manager_g5' and o['stage'] == 'active' and o['generation'] == 5
a = o['assignments']['G5-FOUNDATIONS-TARGETS']; assert a['state'] == 'active' and a['round'] == 2
assert a['native_id'] == '/root/migration_manager_g5/foundations_targets'
result_ref,result = known(FINAL/'result.json','7f010863dce2aa0179a8f7c8bc98f4db9361aa3b19cdc099eb0d83bd7d0cf884')
terminal_ref,terminal = known(FINAL/'terminal.json','9680d082c9def8f284beabc200aa5768f3ed534eea20a2abcb1b114b96f636cb')
assert result['task'] == terminal['current_task'] == task_ref
assert terminal['result'] == result_ref and terminal['actual_final_writer']['exit_code'] == 0
assert terminal['actual_final_writer']['terminal_chunk'] == '4535a4'
assert terminal['checked_final_direct_reference_count'] == len(terminal['checked_final_direct_references']) == 21
assert not terminal['known_live_owned_helpers'] and not terminal['mismatches']
assert not result['known_live_other_owned_helpers'] and result['canonical_shared_or_installed_writes'] == 0
assert [x['criterion'] for x in result['criteria']] == o['subtasks']['FOUNDATIONS-TARGETS']['baseline']['criteria']
assert len(result['criteria']) == 3 and all(x['status']=='satisfied_at_finite_preparation_scope_with_individual_limits' for x in result['criteria'])
walk(result);walk(terminal);walk(a['context'])
preservation=read(result['preservation']);pre=read(preservation['initial_inventory'])
for field,key,count in [('input_shards','references',264),('prior_own_shards','files',319)]:
    rows=[x for shard in pre[field] for x in read(shard)[key]]
    assert len(rows)==count
    for row in rows: add(row); assert (ROOT/row['path']).stat().st_size==row['bytes']
assert not preservation['mismatches']
inventory=read(result['file_inventory']);files=[x for shard in inventory['shards'] for x in read(shard)['files']]
assert len(files)==inventory['files'] and sum(x['bytes'] for x in files)==inventory['bytes']
for row in files: add(row); assert (ROOT/row['path']).stat().st_size==row['bytes']
assembly=read(result['assembly'])
# The old adapter is an explicit historical live-path preimage, not current input.
walk({k:v for k,v in assembly.items() if k!='affected_changes'})
for row in assembly['affected_changes']:
    walk({k:v for k,v in row.items() if k!='old_adapter'})
assert [x['component'] for x in assembly['components']]==['logic','decomposition']
for c in assembly['components']:
    change=next(x for x in assembly['affected_changes'] if x['component']==c['component'])
    old=read(change['old_environment']);new=read(change['new_environment'])
    assert {k:v for k,v in old.items() if k!='adapter'}=={k:v for k,v in new.items() if k!='adapter'}
    assert new['adapter']=={'path':'tools/physics/formal_check.py','sha256':'ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17'}
for row in assembly['current_canonical_preimages']:
    if row['current_reference'] is None: assert not (ROOT/row['path']).exists()
    else: add(row['current_reference'])
assert preservation['canonical_preimages']==assembly['current_canonical_preimages']
closure_check=read(result['assembly_validation']);walk(closure_check)
assert closure_check['assembly']==result['assembly'] and closure_check['native_calls']==0
assert not closure_check['prospective_canonical_path_overlap']
assert closure_check['existing_depth_count_parsed_json_limits_retained']=={'depth':32,'references':10000,'parsed_json_bytes':8388608}
closure=[x for shard in closure_check['complete_closure_shards'] for x in read(shard)['references']]
assert len(closure)==closure_check['closure_count']==303;walk(closure)
support=read(result['canonical_logic_support']);walk(support)
support_rows=[x for shard in support['complete_candidate_closure_shards'] for x in read(shard)['references']]
assert len(support_rows)==support['closure_count']==196;walk(support_rows)
assert not support['current_public_acceptance_renewed'] and not support['currently_operative_for_ModelIdentity']
assert support['required_canonical_write_exclusion']=='aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean'
registry=read(result['registry']);walk(registry)
old=read(registry['original_R1_applicability']);by_id={x['component']:x for x in old['components']}
assert len(registry['components'])==11
for row in registry['components']:
    for key,prior in [('selected_specification','accepted_specification'),('selected_donors','selected_donors'),('individual_claims','individual_claims'),('required_accepted_predecessors','required_accepted_predecessors')]:
        assert row[key]==by_id[row['component']][prior],(row['component'],key)
    if 'assembly' in row: assert row['assembly']==next(x for x in assembly['components'] if x['component']==row['component'])
corp=read(result['current_corpus_duties']);walk(corp)
left=read(corp['old_packet']);right=read(corp['current_packet']);changes=[]
def compare(x,y,p=''):
    assert type(x)==type(y),p
    if isinstance(x,dict):
        assert x.keys()==y.keys(),p
        for k in x:compare(x[k],y[k],p+'/'+k)
    elif isinstance(x,list):
        assert len(x)==len(y),p
        for i,(u,v) in enumerate(zip(x,y)):compare(u,v,p+'/'+str(i))
    elif x!=y:changes.append({'pointer':p,'before':x,'after':y})
compare(left,right)
assert changes==corp['changes'] and len(changes)==48
assert all(re.fullmatch(r'/(claim_leaf_bindings/[^/]+/leaf|owned_obligation_resolution/[0-9]+/row/leaf)/(path|sha256)',x['pointer']) for x in changes)
assert (len(right['claims']),len(right['home_owner_claims']),len(right['owned_obligation_resolution']))==(63,41,21)
ops=read(result['operation_terminals']);walk(ops)
assert ops['counts']=={'new_native':5,'native_passed':5,'strict_reader_calls':6,'strict_passed':5,'strict_refused':1,'pure_eligible_assembly_checks':1}
assert not ops['known_live_other_helpers']
for row in ops['new_native_operations']:
    execution=read(row['execution']);observation=read(row['observation']);walk(execution);walk(observation)
    assert execution['observation']==row['observation'] and execution['phase']==row['phase']
    assert observation['status']=='passed' and observation['exit_code']==0 and not observation['errors']
    assert observation['terminal_reaped'] and observation['descendants_terminal'] and not observation['descendant_inventory_unknown'] and not observation['remaining_processes']
    for k in ['elapsed_seconds','peak_sampled_rss_bytes','peak_sampled_staging_bytes','peak_sampled_processes']:assert row[k]==observation[k]
    assert execution['output']==row['output'] and execution['sources']==row['source'] and execution['objects']==row['objects']
    if row['output']:assert (ROOT/row['output']['path']).stat().st_size==row['output_bytes']
for row in ops['outer_helpers']:
    d=read(row['record']);walk(d)
    assert d['writer_pid']==row['writer_pid']
    assert row['actual_exit_code']==(1 if 'signature-strict-v1-signature/failure.json' in row['record']['path'] else 0)
checkpoint=read(result['final_checkpoint']);walk(checkpoint)
assert checkpoint['exit_code']==0 and checkpoint['messages']==checkpoint['pending_transport']==0
assert checkpoint['current_task']==task_ref
for rr in checkpoint['checked_refs']:
    d=read(rr)
    if rr['path'].endswith('-execution.json'):
        assert d['exit_code']==0 and d['child_joined'];d=json.loads(d['stdout'])
    assert d.get('remaining',0)==0 and d.get('items',[])==[] and d.get('requests',[])==[]
for key in ['reading','learning','closing_process_state']:walk(read(result[key]))
pids=sorted(set(ops['pid_observation']['pids']+[17644,17695,17747,17833,17959]))
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,etime=,command='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout.strip() and not ps.stderr
checked=[]
for (path,digest),rr in sorted(references.items()):
    p=ROOT/path;assert p.is_file() and not p.is_symlink(),path
    before=p.stat();h=hashlib.sha256();length=0
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1048576),b''):h.update(block);length+=len(block)
    after=p.stat();assert (before.st_dev,before.st_ino,before.st_size,before.st_mtime_ns)==(after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns)
    assert h.hexdigest()==digest,path
    checked.append(dict(rr,bytes=length))
assert ref(TASKDIR/'task.json')==task_ref
native=write('foundations-target-reader-round2-native-completion-observation.json',{
    'native_receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':'completed'}]}},
    'provenance':'Actual G5 narrow list_agents after the native final; normalized completed status projection.',
    'result':result_ref,'terminal':terminal_ref,'final_writer':terminal['actual_final_writer'],
    'receipt_writer':{'chunk':'538da5','exit_code':0,'pid':17959},'pid_observation':{'argv':ps.args,'exit_code':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},
    'known_live_owned_handles':[]})
addendum=write('foundations-target-reader-round2-registry-applicability-addendum.json',{
    'kind':'attributable_manager_registry_packaging_disposition','registry':result['registry'],
    'source':ref(W/'seal_registry_applicability_v1.py'),'affected_component':'model-identity',
    'finding':'The sealer tested modelidentity instead of model-identity, selecting generic predecessor prose. The actual required predecessor remains Logic; exact independent support is already bound at registry top level.',
    'precedence':'For model-identity applicability, this disposition supersedes only generic status/obligation prose; original selected specification, claims, donor identities and Logic predecessor remain unchanged.',
    'current_status':'Independent exact canonical Logic compile, COMPLETE export, replay and strict full comparison are prepared. Current originating R13 public acceptance and actual manager material/write-exclusion transition remain pending before ModelIdentity operative use.',
    'support':result['canonical_logic_support'],'no_signature_or_decomposition_predecessor_added':True,
    'no_source_theorem_or_limit_change':True,'no_worker_or_native_replay':True,'author':'MANAGER-G5'})
checkref=write('foundations-target-reader-round2-final-reference-check.json',{'references':checked,'count':len(checked),'bytes':sum(x['bytes'] for x in checked),'mismatches':[]})
inspection=write('foundations-target-reader-round2-final-manager-inspection.json',{
    'status':'passed_exact_target_preparation_pending_manager_adoption','task_revision':1589,'task':task_ref,
    'assignment_id':'G5-FOUNDATIONS-TARGETS','assignment_baseline':a['baseline'],'assignment_context':a['context'],
    'result':result_ref,'terminal':terminal_ref,'assembly':result['assembly'],'closure_check':result['assembly_validation'],
    'eligible_components':['logic','decomposition'],'canonical_logic_support':result['canonical_logic_support'],
    'registry_addendum':addendum,'current_inputs_preserved':True,'environment_and_closure_checks_passed':True,
    'all_owned_handles_closed':True,'native_completed':True,'final_writer_exit_code':0,'native_observation':native,
    'criteria':result['criteria'],'counts':result['counts'],'reference_check':checkref,
    'source_reviews':['791557 full assembly validator, canonical Logic strict reader and assembler','412c26 full registry sealer','a1749b full final writer','cce73e full witness reader','2f3c52 exact eleven copied specifications/claims/donors and two embedded assemblies','5d47b5 current applicability fields and recovered proper-time/observer specifications','01c40d full guide, needed-read coverage, learning and terminal/preservation wrappers','9dbd95 full final terminal'],
    'retained_source_review':ref(BASE/'foundations-target-reader-round2-preliminary-source-review.json'),
    'display_limit_disposition':'Initial combined registry and operation displays truncated; needed current fields recovered in bounded projections and copied historical fields checked exactly against retained records. No complete raw Expr reread is claimed.',
    'historical_live_adapter_preimages':historical_adapters,
    'caller_failure':ref(BASE/'foundations-target-reader-round2-final-inspection-caller-failure.json'),
    'learning_disposition':'Current producer/reader and independent-support evidence supplements the preserved R1 proposal; retain exact local evidence, no duplicate shared lesson or global memory write.',
    'not_claimed':['No current manager target approval yet','No current integrated theorem, scientific or nonvacuity acceptance','No completion of original015 or later scope','No native or strict-reader replay'],
    'seconds':time.monotonic()-started,'source':ref(pathlib.Path(__file__)),'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat()})
print(json.dumps({'inspection':inspection,'native_observation':native,'addendum':addendum,'references':len(checked),'bytes':sum(x['bytes'] for x in checked),'seconds':time.monotonic()-started}),flush=True)
