"""Conditional existing-manager companion adoption after actual Director repair.

This helper cannot publish orchestration_state.py or submit a Task event.
"""
from pathlib import Path
from types import SimpleNamespace
from datetime import datetime, timedelta, timezone
import argparse
import hashlib
import json
import os
import stat
import sys
import time
import traceback

STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_core import atomic_write
from ontology_authority import read_task, validate_native_observation, within
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':sha(path)}
def bound(row):
 path=ROOT/row['path'];assert ref(path)=={k:row[k] for k in ('path','sha256')};return path
def save(name,value):
 path=STAGE/name
 with path.open('x') as stream:
  json.dump(value,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
 return ref(path)

parser=argparse.ArgumentParser()
parser.add_argument('--director-completion',required=True)
parser.add_argument('--director-completion-sha256',required=True)
parser.add_argument('--native-observation',required=True)
parser.add_argument('--native-observation-sha256',required=True)
args=parser.parse_args()
completion_ref={'path':args.director_completion,'sha256':args.director_completion_sha256}
completion=json.loads(bound(completion_ref).read_bytes())
assert completion['actual_terminal']['exit_code']==0 and completion['actual_terminal']['terminal_chunk']
assert completion['status']=='actual_director_single_target_repair_completed'
native_ref={'path':args.native_observation,'sha256':args.native_observation_sha256}
native=json.loads(bound(native_ref).read_bytes())
observed=datetime.fromisoformat(native['observed_at'].replace('Z','+00:00'))
native_grant={'schema_version':1,'actor_id':'/root/migration_manager_g5','actor_kind':'manager','observed_at':native['observed_at'],
              'expires_at':(observed+timedelta(seconds=300)).isoformat(),'native_receipt':native['receipt']}
proposal_path=STAGE/'proposal.json'
assert sha(proposal_path)=='b5149a44c7c86076680cfb97a44a4066a6e7d9504946e6d8bfa9bf49630096fe'
proposal=json.loads(proposal_path.read_bytes())
preview_path=STAGE/'supported-director-preview.json'
assert sha(preview_path)=='b29003b9f1a44de6372c518aa40b68a70c7789e66fc8590bf8e9ecf7e9d18170'
preview=json.loads(preview_path.read_bytes())
assert sha(STAGE/'provider-bundle-result.json')=='c2699c62df0b8e2c4b3a5c6b1c38fafd23638b34ae0222ccdab63139c5de9524'
review_path=STAGE/'manager-companion-review.json'
review=json.loads(review_path.read_bytes())
assert review['reviewer']=='/root/migration_manager_g5' and review['decision']=='accepted_conditional_existing_manager_companions_only'
assert ref(Path(__file__)) in review['references'] and ref(proposal_path) in review['references']
for row in review['references']:bound(row)
target=next(row for row in proposal['changes'] if row['path']=='.agents/skills/agent-task/scripts/orchestration_state.py')
receipt=json.loads(bound(completion['canonical_receipt']).read_bytes())
assert receipt['operation_id']==proposal['operation_id'] and receipt['operation']=='guard-repair'
assert receipt['status']=='complete' and receipt['actor_id']=='/root' and receipt['accepted_actor']=='/root'
assert receipt['preview_sha256']==preview['preview_sha256']
assert receipt['files']==[{'path':target['path'],'sha256':target['sha256'],'state':'committed'}]
assert receipt['semantic_validation']=='conformant' and receipt['authorization']=='current_setup_grant'
assert receipt['post_verification']=='reopened_exact_hashes'
assert ref(ROOT/target['path'])['sha256']==target['sha256']
companions=[row for row in proposal['changes'] if row is not target]
assert len(companions)==3
renewal_paths=[row['path'] for row in proposal['derived_outputs'] if row['path'].startswith('control_records/collaboration-installation') or row['path']=='control_records/.collaboration-installation.lock']
assert len(renewal_paths)==3
for row in companions:
 assert ref(ROOT/row['path'])['sha256']==row['expected_sha256']
 bound(row['candidate']);bound(row['preimage'])
for row in [proposal['task_boundary'],proposal['plan_boundary'],proposal['pre_renewal_installation'],proposal['installation_preimage_copy'],*proposal['preserved']]:bound(row)

def authorize():
 validate_native_observation(native_grant)
 bound(proposal['task_boundary']);bound(proposal['plan_boundary'])
 state,helper=read_task(ROOT,proposal['task_boundary']['path'],expected_sha256=proposal['task_boundary']['sha256'])
 o=state['orchestration'];a=o['assignments']['MANAGER-G5']
 assert state['revision']==1388 and state['status']=='open' and o['stage']=='active'
 assert o['writer']==a['native_id']=='/root/migration_manager_g5' and a['state']=='active'
 assert o['execution_id']=='EXEC-LEAN-TYPST-20261010' and o['generation']==5 and a['function']=='manager'
 assert a['role_reads'] and helper.orch.receipt(a['native_receipt'],launch=True)==a['native_id']
 helper.orch.role(a['role'],ROOT)
 assert all(any(within(row['path'],prefix) for prefix in a['fit']['writes']) for row in companions)
 assert all(any(within(path,prefix) for prefix in a['fit']['writes']) for path in renewal_paths)
 assert not any(within(target['path'],prefix) for prefix in a['fit']['writes'])
 assert o['assignments']['G5-FOUNDATIONS-RA']['state']=='active' and o['assignments']['G5-FOUNDATIONS-RB']['state']=='reserved'
 return {'task':proposal['task_boundary'],'actor':a['native_id'],'exact_companions':[row['path'] for row in companions],
         'exact_renewal_destinations':renewal_paths,
         'outside_manager_scope_target_already_completed_by_Director':completion['canonical_receipt'],'native_observation':native_ref}

started=time.monotonic();phase='preflight';completed=[]
save('current-companion-authority.json',authorize())
print(json.dumps({'stage':'manager_exact_companion_publication','pid':os.getpid()}),flush=True)
try:
 phase='provider_companions'
 for row in companions[:2]:
  authorize();path=ROOT/row['path'];assert sha(path)==row['expected_sha256'];mode=stat.S_IMODE(path.stat().st_mode)
  atomic_write(ROOT,row['path'],bound(row['candidate']).read_bytes(),row['expected_sha256']);os.chmod(path,mode)
  assert sha(path)==row['sha256'];completed.append({'phase':phase,'file':ref(path)})
 phase='supported_installation_renewal';authorize()
 sys.path.insert(0,str(ROOT/'.agents/skills/collaborate/scripts'))
 from collaboration_install import renew_installation,reviewed_inventory,PACKAGE
 previous=json.loads(bound(proposal['installation_preimage_copy']).read_bytes())
 assert reviewed_inventory(ROOT)==previous['package_inventory']
 expected=dict(previous['package_inventory'])
 for row in companions[:2]:expected[row['path']]=row['sha256']
 inventory={}
 for path in sorted((ROOT/PACKAGE).rglob('*')):
  assert not path.is_symlink()
  if path.is_file() and '__pycache__' not in path.parts:inventory[path.relative_to(ROOT).as_posix()]=sha(path)
 assert inventory==expected
 sources=[ref(proposal_path),ref(review_path),completion_ref,completion['canonical_receipt'],ref(STAGE/'provider-bundle-result.json')]
 request={'schema_version':1,'project_root':str(ROOT),'actor':'/root/migration_manager_g5',
          'authority':'Existing exact manager companion publication after separately completed Director predicate repair. No canonical Task write or authority expansion.',
          'previous_inventory':previous['package_inventory'],'package_inventory':inventory,
          'source_refs':{r['path']:r['sha256'] for r in sources},
          'preserved_inventory':{r['path']:r['sha256'] for r in [proposal['installation_preimage_copy'],*proposal['preserved']]}}
 save('collaboration-renewal-request.json',request)
 result=renew_installation(ROOT,request,expected_record_sha256=proposal['pre_renewal_installation']['sha256'])
 assert result['ready'] is True
 completed.append({'phase':phase,'result':save('collaboration-renewal-result.json',result)})
 phase='app_compatibility';authorize();row=companions[2]
 assert row['path']=='.agents/skills/ontology/assets/project-app/owner-compatibility.json'
 path=ROOT/row['path'];assert sha(path)==row['expected_sha256'];mode=stat.S_IMODE(path.stat().st_mode)
 atomic_write(ROOT,row['path'],bound(row['candidate']).read_bytes(),row['expected_sha256']);os.chmod(path,mode)
 assert sha(path)==row['sha256'];completed.append({'phase':phase,'file':ref(path)})
 phase='coherent_current_provider_checks'
 from collaboration_task import provider_profile,task_module
 assert provider_profile(ROOT)[0]=='current'
 owner=task_module(ROOT);folder=(ROOT/proposal['task_boundary']['path']).parent
 state,raw=owner.read_task_json(folder)
 assert owner.validate_state_shape(state,folder,raw)==[] and hashlib.sha256(raw.encode()).hexdigest()==proposal['task_boundary']['sha256']
 from project_app_work import compatibility
 app,bodies=compatibility(SimpleNamespace(package_root=ROOT/'.agents/skills/ontology',root=ROOT),'task')
 assert hashlib.sha256(bodies[target['path']]).hexdigest()==target['sha256']
 for row in proposal['changes']:assert ref(ROOT/row['path'])['sha256']==row['sha256']
 for row in [proposal['task_boundary'],proposal['plan_boundary'],*proposal['preserved']]:bound(row)
 history=ROOT/('control_records/collaboration-installation-history/'+proposal['pre_renewal_installation']['sha256']+'.json')
 assert history.read_bytes()==bound(proposal['installation_preimage_copy']).read_bytes()
 result={'status':'manager_companions_completed_after_actual_Director_repair','proposal':ref(proposal_path),'review':ref(review_path),
         'director_completion':completion_ref,'completed':completed,'postimages':[ref(ROOT/row['path']) for row in proposal['changes']],
         'installation':ref(ROOT/proposal['pre_renewal_installation']['path']),'history':ref(history),'seconds':time.monotonic()-started,
         'task_unchanged':proposal['task_boundary'],'plan_unchanged':proposal['plan_boundary'],
         'current_pure_provider_and_app_checks':'passed','remaining':'Actual missing RB receipt and all subsequent review/plan gates; no whole-guard timing or scientific success inferred.'}
 print(json.dumps({'status':result['status'],'result':save('companion-adoption-result.json',result)}),flush=True)
except BaseException as exc:
 failure={'phase':phase,'type':type(exc).__name__,'message':str(exc),'traceback':traceback.format_exc(),'completed':completed,
          'current_files':[ref(ROOT/row['path']) for row in proposal['changes']],
          'task':ref(ROOT/proposal['task_boundary']['path']),'plan':ref(ROOT/proposal['plan_boundary']['path']),
          'rule':'Preserve exact partial state; no automatic retry, rollback, new authority or exceptional recovery.'}
 print(json.dumps({'status':'failed','failure':save('companion-adoption-failure.json',failure)}),flush=True)
 raise
