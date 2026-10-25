"""Close staged bytes and obtain supported read-only repair preview; never apply."""
import pathlib,json,hashlib,sys,copy
B=pathlib.Path(__file__).resolve().parent;R=B.parents[4];M=B.parent
sys.path.insert(0,str(R/'.agents/skills/ontology/scripts'))
import ontology_guard_setup as setup
from ontology_core import canonical_bytes
from ontology_guards import digest

def ref(p):
 p=pathlib.Path(p);return {'path':p.relative_to(R).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(name,d):
 p=B/name
 with p.open('x') as f:json.dump(d,f,indent=2,sort_keys=True);f.write('\n')
 return ref(p)
state=R/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json';before=ref(state)
assert before['sha256']=='7c37bccae44c9506d5c44c456b160a86b11c78dc45719e794356b3ce54cde4f3'
assert ref(B/'preimage.py')=={'path':str((B/'preimage.py').relative_to(R)),'sha256':'265113ea79dab96f9150c26b965c130e8bb34eecbcbbe5ef3239e8966ac3bc11'}
assert ref(R/'.agents/skills/ontology/scripts/ontology_guards.py')['sha256']==ref(B/'preimage.py')['sha256']
checks=json.loads((B/'evidence/standards-fixture-results01.json').read_bytes());assert checks['status']=='passed' and checks['engine_sha256']==ref(B/'candidates/ontology_guards.py')['sha256']
verification=save('verification.json',{'schema_version':1,'status':'passed_staged_scope','candidate':ref(B/'candidates/ontology_guards.py'),'preimage':ref(B/'preimage.py'),'diff':ref(B/'candidate.diff'),
 'focused':{'tests':14,'passed':14,'seconds':11.634,'log':ref(B/'focused-tests02.log'),'test_sources':[ref(B/'test_snapshot_recovery.py'),ref(B/'test_registered_paths.py')],
 'scope':'Ten retained authority/limits/current-input/generation regressions on valid isolated provider fixtures, four new registered-path cases. Mocked standards observations in unit cases are not native authority.'},
 'actual_standards':{'result':ref(B/'evidence/standards-fixture-results01.json'),'driver':ref(B/'check_standards.py'),'log':ref(B/'standards01.log'),'scope':'Four actual selected standards backend observations on a smaller isolated Task with candidate installed; synthetic native receipts are fixture only, not current Task814 authority or full-current guard timing.'},
 'current_snapshot':{'result':ref(B/'current-comparison01.json'),'driver':ref(B/'compare_current.py'),'scope':'Exact1803-entry installed/staged equality, fresh separate reads, no dispatch; timing1.055279s versus0.746773s is a single observed snapshot pair, not future complete-decision guarantee.'},
 'failures_preserved':[ref(B/'test_registered_paths-attempt01.py'),ref(B/'focused-tests01.log'),ref(M/'resume-r814-execution-exec.json'),ref(M/'resume-r814-execution-attempt02-exec.json')],
 'failure_dispositions':['First test harness inherited a two-solver fixture into a one-solver generation transition and encoded modified JSON noncanonically; second harness selects original ten regressions on original one-solver fixture, and uses real owner canonical encoding for the four new tests. Product candidate unchanged.','Two current ordinary resume calls failed guard_timeout with mutated:false (5.1843s and5.0126s); intervening real read-only installed decision passed at4.9568s. No exact failed phase claimed.'],
 'diagnosis':[ref(M/'resume-r814-guard-phase-diagnosis01.json'),ref(M/'diagnose_resume_guard_r814.py'),ref(M/'resume-r814-authority-snapshot-profile01.json')],
 'limits':'No global or selected cap/timeout changes, no cross-snapshot cache, no authority/explicit-input/registered-artifact/work-membership exclusion removal. Full current installed Decision/ordinary resume remains pending coherent authorized installation.'})
config=json.loads((R/'ontology-advanced.yaml').read_bytes());old_boot=config['profiles']['guards']['bootstrap'];boot=json.loads((R/old_boot['path']).read_bytes())
operation='ONTGUARD-AETHER-SNAPSHOT-R814-G5';destination='control_records/ontology/guard-bootstrap/'+operation+'-bootstrap.json'
assert not (R/destination).exists()
boot.update(operation_id=operation,engine={'path':'.agents/skills/ontology/scripts/ontology_guards.py','sha256':ref(B/'candidates/ontology_guards.py')['sha256']},verification=verification)
boot_ref=save('candidates/bootstrap.json',boot);config['profiles']['guards']['bootstrap']={'path':destination,'sha256':boot_ref['sha256']};config_ref=save('candidates/ontology-advanced.yaml',config)
changes=[]
for dest,src in [('.agents/skills/ontology/scripts/ontology_guards.py',B/'candidates/ontology_guards.py'),(destination,B/'candidates/bootstrap.json'),('ontology-advanced.yaml',B/'candidates/ontology-advanced.yaml')]:
 p=R/dest;changes.append({'path':dest,'expected_sha256':ref(p)['sha256'] if p.exists() else None,'sha256':ref(src)['sha256'],'content':src.read_text()})
preview=setup.preview_repair(R,operation_id=operation,changes=changes);pr=save('supported-preview.json',preview)
manifest=save('manifest.json',{'schema_version':1,'operation_id':operation,'task_boundary':before,'plan_boundary':ref(R/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'),'checkpoint':ref(M/'PAUSED-HANDOFF-r814.json'),'verification':verification,'preview':pr,'preview_sha256':preview['preview_sha256'],'changes':[{**{k:c[k] for k in ('path','expected_sha256','sha256')},'candidate':ref(src)} for c,src in zip(changes,[B/'candidates/ontology_guards.py',B/'candidates/bootstrap.json',B/'candidates/ontology-advanced.yaml'])],
 'preserved_bindings':[ref(R/'.agents/skills/ontology/scripts/ontology_guard_setup.py'),ref(R/'.agents/skills/ontology/scripts/ontology_authority.py'),ref(R/'.agents/skills/agent-task/scripts/task_state.py'),ref(R/'.agents/skills/agent-task/scripts/orchestration_state.py'),old_boot,config['profiles']['guards']['adapters'],config['profiles']['guards']['contract'],boot['repair'],ref(R/'ontology.yaml'),ref(R/'control_records/project-setup.json'),ref(R/'control_records/collaboration-installation.json'),ref(M/'delegation.json'),ref(R/'Roles/task-manager/AGENTS.md'),ref(R/'Roles/task-manager/ROLE.md')],
 'authority':'Read-only normal preview only. No current ordinary manager/Director apply authorization: stopped retained manager authority blocks both routes. A new explicit one-time exception and exact independent technical review are required before live installation; historical Task504 exception is not reused.',
 'mutation_set':'Only3selected destinations, new bootstrap before engine/config coherent publication with config last; separate finite exceptional intent/receipt must preserve every original byte and exact accepted manifest. No Task/plan/source/proof/PDF/profile/collaboration write is part of the repair.'})
assert ref(state)==before
print(json.dumps({'manifest':manifest,'preview':pr,'verification':verification,'status':'supported_preview_only','mutated':False,'preview_sha256':preview['preview_sha256']}))
