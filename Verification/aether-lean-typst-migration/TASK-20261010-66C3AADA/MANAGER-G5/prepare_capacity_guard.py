"""Prepare exact existing-owner repair data; no live adoption."""
from operate import *
import copy
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_guard_setup import preview_repair
from ontology_core import canonical_bytes
operation='ONTGUARD-AETHER-LEAN-TYPST-CAPACITY-G5'
packet=BASE/'capacity-final';manifest=json.loads((packet/'manifest.json').read_bytes())
assert hashlib.sha256((TASKDIR/'task.json').read_bytes()).hexdigest()==manifest['admitted_sha256']
helper=next(r for r in manifest['changes'] if r['target']=='.agents/skills/agent-task/scripts/task_state.py')
config=json.loads((ROOT/'ontology-advanced.yaml').read_bytes());selected=config['profiles']['guards'];adapters=json.loads((ROOT/selected['adapters']['path']).read_bytes());bootstrap=json.loads((ROOT/selected['bootstrap']['path']).read_bytes())
count=0
for rows in adapters['families'].values():
 for row in rows:
  if row['path']==helper['target']:
   assert row['sha256']==helper['expected_sha256'];row['sha256']=helper['sha256'];count+=1
assert count==1
adapter_path='control_records/ontology/guard-bootstrap/'+operation+'-adapters.json'
bootstrap_path='control_records/ontology/guard-bootstrap/'+operation+'-bootstrap.json'
ab=canonical_bytes(adapters);ar={'path':adapter_path,'sha256':hashlib.sha256(ab).hexdigest()}
bootstrap['operation_id']=operation;bootstrap['adapters']=ar
bb=canonical_bytes(bootstrap);br={'path':bootstrap_path,'sha256':hashlib.sha256(bb).hexdigest()}
config['profiles']['guards']['adapters']=ar;config['profiles']['guards']['bootstrap']=br
sources=[(helper['target'],(packet/helper['candidate']).read_bytes()),(adapter_path,ab),(bootstrap_path,bb),('ontology-advanced.yaml',canonical_bytes(config))]
changes=[]
for path,raw in sources:
 old=(ROOT/path).read_bytes() if (ROOT/path).exists() else None
 changes.append({'path':path,'expected_sha256':hashlib.sha256(old).hexdigest() if old is not None else None,'sha256':hashlib.sha256(raw).hexdigest(),'content':raw.decode()})
preview=preview_repair(ROOT,operation_id=operation,changes=changes)
save('capacity-guard-preview.json',preview)
save('capacity-guard-manifest.json',{'operation_id':operation,'preview_sha256':preview['preview_sha256'],'changes':[{k:r[k] for k in ('path','expected_sha256','sha256')} for r in changes],'scope':'Exact selected helper and new guard bindings; original guard contract, repair allowlist, standards backend, verification history and unrelated configuration retained.','publication':'Not applied.'})
print(json.dumps({'preview':ref(str((BASE/'capacity-guard-preview.json').relative_to(ROOT))),'manifest':ref(str((BASE/'capacity-guard-manifest.json').relative_to(ROOT))),'preview_sha256':preview['preview_sha256']}))
