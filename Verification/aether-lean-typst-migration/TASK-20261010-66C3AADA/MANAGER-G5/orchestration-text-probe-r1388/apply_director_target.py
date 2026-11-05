"""Root-executed normal one-file repair; no G5/canonical Task or companion writes.

The actual Director supplies freshly observed native evidence and the exact
reviewed wrapper hash. This wrapper emits evidence to stdout, never BASE files.
"""
from pathlib import Path
from datetime import datetime, timedelta, timezone
import argparse
import hashlib
import json
import os
import sys
import time
import traceback

STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_core import load_project
from ontology_guard_setup import apply
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':sha(path)}
def bound(binding):
 path=ROOT/binding['path'];assert ref(path)==binding;return path
parser=argparse.ArgumentParser()
parser.add_argument('--reviewed-wrapper-sha256',required=True)
parser.add_argument('--native-observation-json',required=True)
args=parser.parse_args()
assert sha(Path(__file__))==args.reviewed_wrapper_sha256
native=json.loads(args.native_observation_json)
assert set(native)=={'observed_at','receipt'}
assert native['receipt']=={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root','agent_status':'running'}]}}
observed=datetime.fromisoformat(native['observed_at'].replace('Z','+00:00'))
assert observed <= datetime.now(timezone.utc) < observed+timedelta(seconds=300)
proposal_path=STAGE/'proposal.json'
assert sha(proposal_path)=='b5149a44c7c86076680cfb97a44a4066a6e7d9504946e6d8bfa9bf49630096fe'
proposal=json.loads(proposal_path.read_bytes())
preview_path=STAGE/'supported-director-preview.json'
assert sha(preview_path)=='b29003b9f1a44de6372c518aa40b68a70c7789e66fc8590bf8e9ecf7e9d18170'
preview=json.loads(preview_path.read_bytes())
assert sha(STAGE/'provider-bundle-result.json')=='c2699c62df0b8e2c4b3a5c6b1c38fafd23638b34ae0222ccdab63139c5de9524'
for binding in [proposal['task_boundary'],proposal['plan_boundary'],proposal['pre_renewal_installation'],*proposal['preserved']]:bound(binding)
for row in proposal['changes']:
 assert sha(ROOT/row['path'])==row['expected_sha256'];bound(row['candidate']);bound(row['preimage'])
row=next(row for row in proposal['changes'] if row['path']=='.agents/skills/agent-task/scripts/orchestration_state.py')
assert preview['payload']['operation_id']==proposal['operation_id'] and preview['payload']['operation']=='guard-repair'
assert preview['payload']['changes']==[{**{key:row[key] for key in ('path','expected_sha256','sha256')},'content':bound(row['candidate']).read_text()}]
grant={'schema_version':1,'operation':'guard-repair','preview_sha256':preview['preview_sha256'],
       'actor_id':'/root','actor_kind':'director','observed_at':native['observed_at'],
       'expires_at':(observed+timedelta(seconds=300)).isoformat(),'native_receipt':native['receipt'],
       'scope':[row['path']],'reviewed_records':[{key:row[key] for key in ('path','expected_sha256','sha256')}],
       'task':None,'project_id':load_project(ROOT,validate=False).project_id,'config_sha256':sha(ROOT/'ontology.yaml')}
started=time.monotonic()
print(json.dumps({'stage':'actual_Director_normal_single_target_apply','pid':os.getpid(),'wrapper':ref(Path(__file__)),
                  'proposal':ref(proposal_path),'preview':ref(preview_path),'actual_grant':grant}),flush=True)
try:
 receipt=apply(ROOT,preview,grant)
 assert receipt['status']=='complete' and receipt['actor_id']==receipt['accepted_actor']=='/root'
 assert receipt['files']==[{'path':row['path'],'sha256':row['sha256'],'state':'committed'}]
 for change in proposal['changes']:
  assert sha(ROOT/change['path'])==(change['sha256'] if change['path']==row['path'] else change['expected_sha256'])
 for binding in [proposal['task_boundary'],proposal['plan_boundary'],proposal['pre_renewal_installation'],*proposal['preserved']]:bound(binding)
 receipt_path=ROOT/('control_records/ontology/guard-bootstrap/'+proposal['operation_id']+'-receipt.json')
 assert json.loads(receipt_path.read_bytes())==receipt
 print(json.dumps({'status':'actual_director_single_target_repair_completed','receipt':receipt,'canonical_receipt':ref(receipt_path),
                   'postimage':ref(ROOT/row['path']),'task_unchanged':proposal['task_boundary'],'plan_unchanged':proposal['plan_boundary'],
                   'seconds':time.monotonic()-started,'companions':'All three remain exact preimages; manager owns their next conditional publication.',
                   'scope':'One normal Director repair and its owned intent/receipt/lock effects; no canonical Task, manager fit, guard engine/rules/limits, companion or scientific writes.'}),flush=True)
except BaseException as exc:
 print(json.dumps({'status':'failed_Director_apply','type':type(exc).__name__,'message':str(exc),'traceback':traceback.format_exc(),
                   'seconds':time.monotonic()-started,'target_current':ref(ROOT/row['path']),
                   'task_current':ref(ROOT/proposal['task_boundary']['path']),'plan_current':ref(ROOT/proposal['plan_boundary']['path']),
                   'rule':'Preserve actual normal intent/partial state. No automatic replay, rollback or consumed exceptional recovery.'}),flush=True)
 raise
