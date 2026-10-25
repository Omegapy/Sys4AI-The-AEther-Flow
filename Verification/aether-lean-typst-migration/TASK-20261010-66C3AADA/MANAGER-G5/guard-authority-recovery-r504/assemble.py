"""Assemble exact staged bytes and evidence; performs no live installation."""
from pathlib import Path
import copy,hashlib,json,re
STAGE=Path(__file__).resolve().parent;ROOT=STAGE.parents[4]
def ref(path):
 p=path if isinstance(path,Path) else ROOT/path
 return {'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(name,value):
 p=STAGE/name
 if p.exists():raise ValueError('immutable target exists: '+name)
 p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n');return ref(p)
proposal=STAGE.parent/'GUARD-AUTHORITY-SNAPSHOT-RECOVERY-PROPOSAL-r504.md'
if ref(proposal)['sha256']!='dd257dedb8a0f32087f1ee36ac0f06aff377a1a0c9b162e6c68ba631a454a43c':raise ValueError('proposal drift')
preconditions=[]
for path,sha,size in re.findall(r'^\| `([^`]+)` \| `([a-f0-9]{64})` \| ([0-9]+) \|$',proposal.read_text(),re.M):
 row=ref(path)
 if row['sha256']!=sha or (ROOT/path).stat().st_size!=int(size):raise ValueError('preimage drift: '+path)
 preconditions.append(row)
if len(preconditions)!=39:raise ValueError('preimage set')
engine=ref(STAGE/'candidates/ontology_guards.py');publisher=ref(STAGE/'native_recovery.py');validator=ref(STAGE/'validate_installation.py')
if engine['sha256']!='265113ea79dab96f9150c26b965c130e8bb34eecbcbbe5ef3239e8966ac3bc11':raise ValueError('engine checkpoint')
if publisher['sha256']!='dd01ca03fd1ff3813b3d83593f2d7a1516dbd1c3f7940e081a6f004a0ff0c892':raise ValueError('publisher checkpoint')
if validator['sha256']!='063ab9a7ea2e16bcb34271d13c1cf03f6e5f50bb907333c27e46d07e46293f42':raise ValueError('validator checkpoint')
for name,count in [('snapshot-tests-final01.log',10),('publisher-fixtures-attempt02.log',8)]:
 text=(STAGE/'evidence'/name).read_text()
 if f'Ran {count} tests' not in text or not text.rstrip().endswith('OK'):raise ValueError('failed current checks')
actual=json.loads((STAGE/'evidence/publisher-standards-results02.json').read_text())
if actual['status']!='passed' or any(actual[key]!=value['sha256'] for key,value in [('engine_sha256',engine),('publisher_sha256',publisher),('validator_sha256',validator)]):raise ValueError('actual source binding')
refs=[ref(STAGE/n) for n in ['candidates/ontology_guards.py','native_recovery.py','validate_installation.py','test_snapshot_recovery.py','test_native_recovery.py','run_existing_tests.py','check_standards.py','check_publisher_standards02.py','evidence/snapshot-tests-final01.log','evidence/existing-guard-tests-attempt01.log','evidence/publisher-fixtures-attempt02.log','evidence/standards-fixture-results01.json','evidence/publisher-standards-results02.json','evidence/standards-fixture-attempt01.log','evidence/publisher-standards-attempt02.log']]
refs.append(ref('.agents/skills/ontology/tests/test_guard_engine.py'))
verification=save('verification.json',{'schema_version':1,'kind':'guard_authority_snapshot_delta_verification','status':'passed','engine_sha256':engine['sha256'],'publisher_sha256':publisher['sha256'],'validator_sha256':validator['sha256'],'references':refs,'scope':'Current candidate source and finite native recovery mechanics, with actual selected standards backend in isolated fixtures. Not installed acceptance or real native authorization.','checks':{'snapshot_cases':{'passed':10,'mocked_backend_where_needed':True,'current_log':'evidence/snapshot-tests-final01.log'},'unchanged_installed_guard_tests':{'passed':10,'errors':1,'disposition':'One old test uses noncanonical generation-only task.json. Its initial rejection is correct. Kept failed log; equivalent valid helper-generated generation transition passes in current focused tests. Full old suite is not claimed passed.'},'publisher_fixtures':{'passed':8,'native_records':'synthetic fixture only','backend_and_fresh_process':'mocked in deterministic crash tests; separately genuine in actual integration below'},'actual_standards_engine':{'passed_observations':4,'backend':'actual-selected-standards','Task_evaluation_seconds':0.8365,'TRD_evaluation_seconds':0.7436,'unchanged_budget_seconds':5,'fixture_only':True},'actual_publisher_integration':{'status':'passed','current_result':'evidence/publisher-standards-results02.json','fresh_process':True,'receipt_replay_equal':True,'optimized_Python_stale_Task_rejected':True,'fixture_native_authority':True}},'retained_development_history':['snapshot-tests-attempt01.log: accidental unittest discovery included imported orchestration fixtures; deliberately interrupted at actual exit130, not acceptance coverage.','snapshot-tests-attempt02/03 logs: fixture-only invalid revision / expected result-status assertions; corrected via actual isolated generation transition.','Initial wrong-cwd test launcher exited127 before test execution; recorded in native tool transcript.','publisher-standards-results01.json belongs to earlier publisher checkpoint02 and is historical; result02 binds the final checkpoint03.','checkpoint01 engine findings and prior logs remain preserved; current engine is unchanged checkpoint02.'],'limitations':['No production Task504 guarded mutation or native recovery publication has occurred.','Smaller isolated Task timing does not establish current Task504 whole guard-decision timing.','No Lean, Typst, PDF, scientific candidate, reviewer or other plan qualification was rerun.','Final root technical review and fresh native/time authorization are intentionally absent.']})
config=json.loads((ROOT/'ontology-advanced.yaml').read_text());old=config['profiles']['guards'];oldboot=json.loads((ROOT/old['bootstrap']['path']).read_text())
op='ONTGUARD-AETHER-TASK-AUTHORITY-G5';bootpath='control_records/ontology/guard-bootstrap/'+op+'-bootstrap.json'
newboot={k:oldboot[k] for k in ['schema_version','status','contract','repair','adapters','setup']};newboot.update(operation_id=op,verification=verification,engine={'path':'.agents/skills/ontology/scripts/ontology_guards.py','sha256':engine['sha256']})
boot=save('candidates/bootstrap.json',newboot);new=copy.deepcopy(config);new['profiles']['guards']['bootstrap']={'path':bootpath,'sha256':boot['sha256']};companion=save('candidates/ontology-advanced.yaml',new)
changes=[{'path':'.agents/skills/ontology/scripts/ontology_guards.py','expected_sha256':ref('.agents/skills/ontology/scripts/ontology_guards.py')['sha256'],'content':engine},{'path':bootpath,'expected_sha256':None,'content':boot},{'path':'ontology-advanced.yaml','expected_sha256':ref('ontology-advanced.yaml')['sha256'],'content':companion}]
for suffix in ['bootstrap.json','native-recovery-intent.json','native-recovery-receipt.json']:
 if (ROOT/('control_records/ontology/guard-bootstrap/'+op+'-'+suffix)).exists():raise ValueError('new destination occupied')
m=save('manifest.json',{'schema_version':1,'kind':'exceptional_native_guard_recovery','operation_id':op,'project_root':str(ROOT),'project_id':'sys4ai-the-aether-flow','proposal':ref(proposal),'task':ref('Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'),'plan':ref('Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'),'preconditions':preconditions,'changes':changes,'verification':verification,'publisher':publisher,'validator':validator})
print(json.dumps({'manifest':m,'verification':verification,'changes':changes,'publisher':publisher,'validator':validator},indent=2))
