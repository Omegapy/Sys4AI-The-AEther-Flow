"""One exact reviewed G5 owner adoption; preserves the admitted Task bytes."""
from operate import *
import ast,datetime,os,stat
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_core import atomic_write
PACKET=BASE/'capacity-final'
MANIFEST=json.loads((PACKET/'manifest.json').read_bytes())
JOURNAL=BASE/'capacity-adoption-journal.json'

def frozen():
 assert hashlib.sha256((TASKDIR/'task.json').read_bytes()).hexdigest()==MANIFEST['admitted_sha256'],'admitted-task-drift'
 assert state()['orchestration']['writer']=='/root/migration_manager_g5'

def record(phase,files,receipt=None):
 data=json.loads(JOURNAL.read_bytes()) if JOURNAL.exists() else {'schema_version':1,'actor':'/root/migration_manager_g5','task_id':TASK,'generation':5,'admitted_revision':268,'admitted_sha256':MANIFEST['admitted_sha256'],'reviewed_manifest':ref(str((PACKET/'manifest.json').relative_to(ROOT))),'phases':[]}
 assert phase not in [r['phase'] for r in data['phases']]
 data['phases'].append({'phase':phase,'files':files,'receipt':receipt});save(JOURNAL.name,data)

def publish(target):
 row=next(r for r in MANIFEST['changes'] if r['target']==target)
 assert target!='.agents/skills/agent-task/scripts/task_state.py','guard-only'
 raw=(PACKET/row['candidate']).read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256']
 path=ROOT/target;old_mode=stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o644
 atomic_write(ROOT,target,raw,row['expected_sha256'])
 os.chmod(path,old_mode)
 return ref(target)

if __name__=='__main__':
 phase=sys.argv[1];frozen()
 if phase=='local-first':
  expected=['.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json','.agents/skills/agent-task/references/task-system-contract.md','.agents/skills/agent-task/tests/test_migration_task_capacity_exception.py']
  assert not JOURNAL.exists()
  record(phase,[publish(p) for p in expected])
 elif phase=='guard':
  from ontology_guard_setup import authorize_setup,apply
  preview=json.loads((BASE/'capacity-guard-preview.json').read_bytes());grant=json.loads((BASE/'capacity-guard-grant.json').read_bytes())
  authorize_setup(ROOT,grant,preview);receipt=apply(ROOT,preview,grant);path=save('capacity-guard-receipt.json',receipt)
  record(phase,[ref(r['path']) for r in preview['payload']['changes']],ref(path))
 elif phase=='companions':
  previous=ROOT/'control_records/collaboration-installation.json';expected_record=hashlib.sha256(previous.read_bytes()).hexdigest();old=json.loads(previous.read_bytes())
  files=[publish('.agents/skills/collaborate/scripts/collaboration_task.py'),publish('.agents/skills/collaborate/scripts/collaboration_install.py')]
  sys.path.insert(0,str(ROOT/'.agents/skills/collaborate/scripts'))
  from collaboration_install import renew_installation,reviewed_inventory,PACKAGE
  inventory={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/PACKAGE).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
  assert not any(p.is_symlink() for p in (ROOT/PACKAGE).rglob('*'))
  request={'schema_version':1,'project_root':str(ROOT),'actor':'/root/migration_manager_g5','authority':'Confirmed MANAGER-G5 as expressly delegated Task-Director exclusively adopts reviewed capacity companions and renews this exact installation; original approved plan REQ029 and current delegation.','previous_inventory':reviewed_inventory(ROOT),'package_inventory':inventory,'source_refs':{r['path']:r['sha256'] for r in [ref(str((PACKET/'manifest.json').relative_to(ROOT))),ref(str((BASE/'capacity-manager-review.json').relative_to(ROOT))),ref(str((BASE/'capacity-guard-receipt.json').relative_to(ROOT)))]},'preserved_inventory':{r['path']:r['sha256'] for r in [ref(str((BASE/'maintenance-preimages/control_records/collaboration-installation.json').relative_to(ROOT))),ref('.agents/skills/agent-task/assets/task-capacity-exceptions.json'),ref('SOUL.md'),ref('AGENTS.md'),ref('ROLE.md')]}}
  save('capacity-collaboration-renewal-request.json',request)
  receipt=renew_installation(ROOT,request,expected_record_sha256=expected_record);assert receipt['ready'] is True
  r=save('capacity-collaboration-renewal-receipt.json',receipt);record(phase,files+[ref('control_records/collaboration-installation.json')],ref(r))
  app=publish('.agents/skills/ontology/assets/project-app/owner-compatibility.json');record('app-input',[app])
 else:raise ValueError('unknown-selected-phase')
 frozen();print(json.dumps({'phase':phase,'status':'complete','journal':ref(str(JOURNAL.relative_to(ROOT))),'admitted_task_unchanged':True}))
