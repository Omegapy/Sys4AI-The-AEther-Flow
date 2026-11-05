"""Run only the installed public read-only preview for the actual next edition."""
from pathlib import Path
import argparse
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
def bound(binding):
    path=ROOT/binding['path'];assert ref(path)==binding,binding['path']
    return path
parser=argparse.ArgumentParser();parser.add_argument('edition',choices=('bridge','final'));args=parser.parse_args()
manifest_path=STAGE/'publication-bundle.json'
assert ref(manifest_path)['sha256']=='bc233cdc2260821f5e65a0d295e46ec7929f021622eab30317b0abab07fcba59'
manifest=json.loads(manifest_path.read_bytes());edition=manifest['editions'][args.edition]
assert ref(STAGE/'provider-bundle-result.json')['sha256']=='5d0d477faffba534708007120d59876b1e0297ec42978f5f99c0c19b29658726'
for binding in [manifest['task_boundary'],manifest['plan_boundary'],*manifest['preserved']]:bound(binding)
if args.edition=='final':
    receipt=ROOT/('control_records/ontology/guard-bootstrap/'+manifest['editions']['bridge']['operation_id']+'-receipt.json')
    actual=json.loads(receipt.read_bytes());assert actual['status']=='complete' and actual['actor_id']=='/root/migration_manager_g5'
    policy=next(r for r in manifest['companions'] if r['phase']=='policy_between_repairs')
    assert ref(ROOT/policy['path'])['sha256']==policy['sha256']
changes=[]
for row in edition['changes']:
    path=ROOT/row['path'];assert (ref(path)['sha256'] if path.exists() else None)==row['expected_sha256'],row['path']
    changes.append({**{k:row[k] for k in ('path','expected_sha256','sha256')},'content':bound(row['candidate']).read_text()})
start=time.monotonic();print(json.dumps({'phase':'actual_read_only_'+args.edition+'_preview','pid':os.getpid(),'changes':len(changes)}),flush=True)
preview=preview_repair(ROOT,operation_id=edition['operation_id'],changes=changes)
out=STAGE/(args.edition+'-supported-preview.json')
with out.open('x') as f:json.dump(preview,f,indent=2);f.write('\n')
for binding in [manifest['task_boundary'],manifest['plan_boundary'],*manifest['preserved']]:bound(binding)
for row in edition['changes']:
    path=ROOT/row['path'];assert (ref(path)['sha256'] if path.exists() else None)==row['expected_sha256']
result={'status':'actual_public_preview_complete_not_applied','edition':args.edition,'manifest':ref(manifest_path),
 'preview':ref(out),'preview_sha256':preview['preview_sha256'],'source':ref(Path(__file__)),
 'seconds':time.monotonic()-start,'pid':os.getpid(),'actual_backend':'conformant','installed_preimages_preserved':True,
 'scope':'Real current normal preview and its constrained backend; no apply, Task dispatch, capacity install or scientific validation.'}
result_path=STAGE/(args.edition+'-preview-result.json')
with result_path.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'result':ref(result_path),'preview':ref(out),'seconds':result['seconds']}),flush=True)
