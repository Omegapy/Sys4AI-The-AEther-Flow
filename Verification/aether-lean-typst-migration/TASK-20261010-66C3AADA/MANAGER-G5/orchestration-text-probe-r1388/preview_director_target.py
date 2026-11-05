"""Read-only normal repair preview for one proposed Director target; no grant."""
from pathlib import Path
import hashlib
import json
import os
import sys
import time

STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_guard_setup import preview_repair
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
path=STAGE/'proposal.json'
assert ref(path)['sha256']=='b5149a44c7c86076680cfb97a44a4066a6e7d9504946e6d8bfa9bf49630096fe'
proposal=json.loads(path.read_bytes())
assert ref(STAGE/'provider-bundle-result.json')['sha256']=='c2699c62df0b8e2c4b3a5c6b1c38fafd23638b34ae0222ccdab63139c5de9524'
for binding in [proposal['task_boundary'],proposal['plan_boundary'],proposal['pre_renewal_installation'],*proposal['preserved']]:
 assert ref(ROOT/binding['path'])==binding
for row in proposal['changes']:
 assert ref(ROOT/row['path'])['sha256']==row['expected_sha256']
 assert ref(ROOT/row['candidate']['path'])==row['candidate']
selected=next(row for row in proposal['changes'] if row['path']=='.agents/skills/agent-task/scripts/orchestration_state.py')
changes=[{**{key:selected[key] for key in ('path','expected_sha256','sha256')},'content':(ROOT/selected['candidate']['path']).read_text()}]
started=time.monotonic()
print(json.dumps({'stage':'read_only_normal_single_target_preview','pid':os.getpid()}),flush=True)
preview=preview_repair(ROOT,operation_id=proposal['operation_id'],changes=changes)
out=STAGE/'supported-director-preview.json'
with out.open('x') as stream:json.dump(preview,stream,indent=2);stream.write('\n')
for row in proposal['changes']:assert ref(ROOT/row['path'])['sha256']==row['expected_sha256']
for binding in [proposal['task_boundary'],proposal['plan_boundary'],proposal['pre_renewal_installation'],*proposal['preserved']]:assert ref(ROOT/binding['path'])==binding
result={'status':'read_only_preview_complete_no_grant_or_installation','preview':ref(out),'preview_sha256':preview['preview_sha256'],
        'proposal':ref(path),'source':ref(Path(__file__)),'seconds':time.monotonic()-started,'pid':os.getpid(),
        'exact_target_count':len(preview['payload']['changes']),'installed_and_canonical_preimages_preserved':True,
        'authority':'Preview supplies no Director permission or native grant. Existing current authorizer and coordinator-boundary resolution remain separate.'}
out=STAGE/'director-preview-result.json'
with out.open('x') as stream:json.dump(result,stream,indent=2);stream.write('\n')
print(json.dumps({'status':result['status'],'result':ref(out),'preview':result['preview'],'seconds':result['seconds']}),flush=True)
