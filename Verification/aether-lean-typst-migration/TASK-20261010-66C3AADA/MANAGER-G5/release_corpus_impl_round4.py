"""Inspect genuine completed admission and issue one finite accepted-map release."""
from team import *
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round4'
def load(p):return json.loads(p.read_bytes())
def two(r):return {k:r[k] for k in ('path','sha256')}
def keep(name,v):
    p=BASE/name
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();assert s['revision']==1370 and s['status']=='open'
o=s['orchestration'];assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
a=o['assignments']['G5-CORPUS-IMPL'];assert a['state']=='active' and a['round']==4 and a['native_id']=='/root/migration_manager_g5/corpus_impl'
cr=ref(BASE/'contract-G5-CORPUS-IMPL-round4.json');c=load(ROOT/cr['path'])
assert cr['sha256']=='20bae9c9833b112315d0e26274cd81647c24c957a0a9cf948e27cc6243e891ec'
sr=ref(W/'checkpoint-summary.json');assert sr['sha256']=='eb76ef0237162b469cf4c3821da592f5f40b3ecd75a8a2067ef7961f94b54d2c'
q=load(ROOT/sr['path']);obs=load(ROOT/q['bounded_raw_task_projection']['path'])
assert q['task_revision']==1370 and q['before_after_task_exact_equal']
assert two(q['live_task_after'])==ref(TASKDIR/'task.json')==two(obs['source_task'])
assert obs['fit_writes']==a['fit']['writes']==c['writes']
for k,v in obs['own_fields'].items():assert a[k]==v,k
assert obs['current_acceptance']==o['acceptances']['G5-ACCEPTANCE-CORPUS-R4']
assert not q['substantive_work_started'] and not q['staged_successor_written'] and not q['native_scientific_or_long_reader_started']
assert q['actual_tool_session']['session_id']==72106 and q['actual_tool_session']['exit_code']==0 and q['actual_tool_session']['terminal_chunk']=='a7de05'
assert q['process_observation']['returncode']==1 and not q['process_observation']['stdout'] and not q['process_observation']['stderr']
for r in q['records']:
    assert ref(ROOT/r['path'])==two(r)
    run=load(ROOT/r['path']);assert run['exit_code']==0 and not run['stderr'] and run['task_unchanged_after']
    argv=run['argv']
    for key,value in [('--assignment',a['assignment_id']),('--actor',a['native_id']),('--execution',o['execution_id']),('--generation','5')]:assert argv[argv.index(key)+1]==value
    out=json.loads(run['stdout']);assert out['remaining']==0
    if run['phase']=='pending':assert out['requests']==[]
    else:
        assert out['returned']==out['total']==1
        assert out['items'][0]['message']['message_id']=='G5-CORPUS-IMPL.impl_d02_status_r1'
        assert out['items'][0]['source']['sha256']=='49b03e1f2337ebfe1f1fb3bebad95bbd1bd4e84c44dc8e037079e4100041f2ac'
        assert out['items'][0]['handling']==[] and out['items'][0]['reported_reading'] is False
read_inspection=ref(BASE/'corpus-IMPL-round4-read-inspection.json')
assert read_inspection['sha256'] in a['role_reads']['evidence']
for k in ('agents_sha256','role_sha256'):assert a['role_reads'][k]==a['role'][k]
read_terminal=load(BASE/'corpus-IMPL-round4-reads-terminal.json');assert read_terminal['exit_code']==0 and read_terminal['revision']==1370
disposition=load(BASE/'corpus-IMPL-round4-release-board-disposition.json')
assessment=load(ROOT/disposition['assessment']['path']);av=json.loads(assessment['stdout'])
assert assessment['returncode']==0 and av['eligible'] and av['pending']==[] and len(av['assessments'])==7
assert all(r['decision_id']==a['acceptance_id']=='G5-ACCEPTANCE-CORPUS-R4' for r in av['assessments'])
snap=load(ROOT/disposition['snapshot']['path'])['payload'];assert snap['included']==1 and snap['omitted_visible']==0 and snap['assessments']==av['assessments']
pending=load(ROOT/disposition['pending']['path']);assert pending['returncode']==0 and json.loads(pending['stdout'])['requests']==[]
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
syn=owner.acceptance_current(o,a['acceptance_id'],s,ROOT,TASKDIR)
assert syn['synthesis_id']=='G5-SYNTHESIS-CORPUS-R4'
assert two(q['map'])==ref(ROOT/'Research/lean-migration-map.json') and q['map']['sha256']=='3215d67cf45841d808e9a53767ff2ea8d49c19c053463dee529ed0c2933f67cd'
refs={}
def walk(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
            r=two(v);assert r['path'] not in refs or refs[r['path']]==r
            refs[r['path']]=r
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
for v in [q,obs,disposition,read_terminal,cr,read_inspection,sr,ref(BASE/'corpus-IMPL-round4-manager-board-terminal.json')]:walk(v)
total=0
for r in refs.values():assert ref(ROOT/r['path'])==r;total+=(ROOT/r['path']).stat().st_size
assert state()['revision']==1370
inspection=keep('corpus-IMPL-round4-admission-inspection.json',{
    'status':'passed_for_finite_release','task_revision':1370,'task':ref(TASKDIR/'task.json'),'contract':cr,'acknowledgement':obs['current_read_acknowledgement'],'read_inspection':read_inspection,'read_commit_terminal':ref(BASE/'corpus-IMPL-round4-reads-terminal.json'),'checkpoint_summary':sr,
    'actual_owner_terminals':{'checkpoint_session':72106,'terminal_chunk':'a7de05','exit_code':0,'summary_serializer':{'pid':75560,'chunk_id':'e3c521','exit_code':0},'attribution':'Actual owner tool return messages and exact recorded subprocess outcomes; no manager session consumption.'},
    'actual_public_admission':'Three real installed current collaboration owner/input/role calls succeeded. Bounded raw Task projection remains provenance and is not a producer/native-return claim.',
    'historical_notice':{'message_id':'G5-CORPUS-IMPL.impl_d02_status_r1','version':1,'target_count':7,'current_acceptance_assessment':disposition['assessment'],'snapshot':disposition['snapshot'],'eligible':True,'pending':[],'meaning':'Actual current manager recipient observation/read and accepted-design disposition are distinct from worker handling=[]/reported_reading=false and historical sender uncertainty.'},
    'manager_board_terminal':ref(BASE/'corpus-IMPL-round4-manager-board-terminal.json'),'references':list(refs.values()),'reference_count':len(refs),'reference_bytes':total,'mismatches':[],
    'manager_reads':['1c998a complete checkpoint summary','6bce1a complete child argv/outcomes/returned content','08a016 complete selected raw Task projection','e225f6 exact preserved pre-call assertion failure','05583e/ff5c1c current historical message;0982f3 actual seven-target snapshot/outputs'],
    'limits':'Admission for finite accepted JSON installation only. No map/proof/native/PDF or scientific acceptance credit; all before-use data/pointer/owner/preservation checks remain required.'})
release=keep('corpus-release-IMPL-round4.json',{
    'task_revision':1370,'task_sha256':ref(TASKDIR/'task.json')['sha256'],'assignment_id':a['assignment_id'],'native_id':a['native_id'],'round':4,'acceptance_id':a['acceptance_id'],'synthesis_id':'G5-SYNTHESIS-CORPUS-R4','contract':cr,'admission_inspection':inspection,'checkpoint_summary':sr,'assessment':disposition['assessment'],'snapshot':disposition['snapshot'],
    'release':'NEW substantive finite map-implementation release under the exact accepted round4 contract. Complete deferred before-use current scientific/typed result, selected data, pointer, unique-owner, dependency/source/consumer and nine-document checks. Preserve complete3215d67c map preimage and all90 prior own files. Apply only the accepted27reference substitutions and explicit current/historical metadata with actual owner/release/acceptance attribution. Preserve nine ordered document identities/destinations, all unaffected fields and predecessor history. Verify all452mirrors,16typed consumers,106open duties and complete selected references after the actual map write. Complete before-revision/final checkpoints and return immutable three-criterion result plus actual writer/native stop; preserve any failed/partial boundary.',
    'limits':'Only granted Research/lean-migration-map.json and original own evidence root. No scientific redesign, proof/shared source/profile/framework/qualification/knowledge/Task/Plan/Git/external writes. Exact accepted design narrative/native evidence may be reused with attribution; no ownership-only repeat long Research/native validation. Current changes or substantive conflict return before altering accepted design. Decimal2000000000 native export and separate PDF128MiB/other protections unchanged; no export invoked by this finite installation.',
    'full_scope':'All33requirements/34units/ninepapers, original three criteria, all three exposure histories/unknowns and current failures/corrections preserved. Actual original014 manager verification precedes015; original Foundations representative previously blocked COMPLETE export and later mathematical/paper/publication/final gates remain.'})
print(json.dumps({'inspection':inspection,'release':release,'refs':len(refs),'bytes':total}),flush=True)
