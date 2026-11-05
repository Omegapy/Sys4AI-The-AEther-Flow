"""Exact reviewed normal two-pin bridge, selected asset, final pin and companions.

No canonical Task mutation, automatic retry or rollback. Any partial publication
is saved with its actual file identities for the normal exact recovery route.
"""
from pathlib import Path
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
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
from ontology_core import atomic_write, load_project, operation_lock
from ontology_authority import read_task, validate_native_observation, within
from ontology_guard_setup import preview_repair, authorize_setup, apply as apply_repair

def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
def bound(binding):
    path=ROOT/binding['path'];assert ref(path)=={k:binding[k] for k in ('path','sha256')},binding['path']
    return path
def save(name,value):
    path=STAGE/name
    with path.open('x') as f:json.dump(value,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
    return ref(path)
parser=argparse.ArgumentParser()
parser.add_argument('--native-observation',required=True)
parser.add_argument('--native-observation-sha256',required=True)
args=parser.parse_args()
native_ref={'path':args.native_observation,'sha256':args.native_observation_sha256}
native=json.loads(bound(native_ref).read_bytes())
assert native['receipt']=={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'}]}}
observed=datetime.fromisoformat(native['observed_at'].replace('Z','+00:00'))
manifest_path=STAGE/'publication-bundle.json'
assert ref(manifest_path)['sha256']=='bc233cdc2260821f5e65a0d295e46ec7929f021622eab30317b0abab07fcba59'
manifest=json.loads(manifest_path.read_bytes())
review_path=STAGE/'manager-exact-review.json';review=json.loads(review_path.read_bytes())
assert review['reviewer']=='/root/migration_manager_g5' and review['decision']=='accepted_exact_local_capacity_maintenance'
assert ref(manifest_path) in review['references'] and ref(Path(__file__)) in review['references']
for binding in review['references']:bound(binding)
for binding in [manifest['task_boundary'],manifest['plan_boundary'],manifest['pre_renewal_installation'],
                manifest['installation_preimage_copy'],*manifest['preserved']]:bound(binding)
all_rows=[*manifest['editions']['bridge']['changes'],*manifest['editions']['final']['changes'],*manifest['companions']]
for row in all_rows:
    bound(row['candidate'])
    if row['preimage']:bound(row['preimage'])
for row in manifest['editions']['bridge']['changes']+manifest['companions']:
    path=ROOT/row['path'];assert (ref(path)['sha256'] if path.exists() else None)==row['expected_sha256'],row['path']
for row in manifest['editions']['final']['changes']:
    if row['expected_sha256'] is None:assert not (ROOT/row['path']).exists()
for row in manifest['derived_outputs']:
    path=ROOT/row['path'];assert (ref(path) if path.exists() else None)==row['observed_preimage'],row['path']
for label in ('A','B'):
    entry=review['stopped_read_only_owners'][label]
    assert entry['native']['tool']=='collaboration.list_agents'
    assert entry['native']['result']['agents']==[{'agent_name':'/root/migration_manager_g5/projector_'+label.lower(),'agent_status':'completed'}]
    bound(entry['acknowledgement']);bound(entry['terminal'])

def changes(edition):
    return [{**{k:r[k] for k in ('path','expected_sha256','sha256')},'content':bound(r['candidate']).read_text()}
            for r in manifest['editions'][edition]['changes']]
def grant_for(preview):
    return {'schema_version':1,'operation':'guard-repair','preview_sha256':preview['preview_sha256'],
      'actor_id':'/root/migration_manager_g5','actor_kind':'manager','observed_at':native['observed_at'],
      'expires_at':(observed+timedelta(seconds=300)).isoformat(),'native_receipt':native['receipt'],
      'scope':[r['path'] for r in preview['payload']['changes']],
      'reviewed_records':[{k:r[k] for k in ('path','expected_sha256','sha256')} for r in preview['payload']['changes']],
      'task':{**manifest['task_boundary'],'task_id':'TASK-20261010-66C3AADA','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':'MANAGER-G5'},
      'project_id':load_project(ROOT,validate=False).project_id,'config_sha256':ref(ROOT/'ontology.yaml')['sha256']}
preview=json.loads(bound(review['bridge_preview']).read_bytes())
assert preview['payload']['changes']==changes('bridge')
bridge_grant=grant_for(preview)

def current_authority():
    validate_native_observation(bridge_grant)
    bound(manifest['task_boundary']);bound(manifest['plan_boundary'])
    state,helper=read_task(ROOT,manifest['task_boundary']['path'],expected_sha256=manifest['task_boundary']['sha256'])
    orch=state['orchestration'];assignment=orch['assignments']['MANAGER-G5']
    assert state['revision']==1484 and state['status']=='open'
    assert orch['stage']=='active' and orch['writer']=='/root/migration_manager_g5'
    assert orch['execution_id']=='EXEC-LEAN-TYPST-20261010' and orch['generation']==5
    assert assignment['native_id']=='/root/migration_manager_g5' and assignment['state']=='active'
    assert assignment['function']=='manager' and assignment['role_reads']
    assert helper.orch.receipt(assignment['native_receipt'],launch=True)=='/root/migration_manager_g5'
    helper.orch.role(assignment['role'],ROOT)
    destinations=sorted({r['path'] for r in all_rows}|{r['path'] for r in manifest['derived_outputs']})
    assert all(any(within(path,prefix) for prefix in assignment['fit']['writes']) for path in destinations)
    for label in ('A','B'):
        peer=orch['assignments']['G5-PROJECTOR-'+label]
        assert peer['native_id']=='/root/migration_manager_g5/projector_'+label.lower()
        assert not any(within(path,prefix) or within(prefix,path) for path in destinations for prefix in peer['fit']['writes'])
    return {'task':manifest['task_boundary'],'revision':1484,'actor':assignment['native_id'],'scope':destinations,
      'native_observation':native_ref,'authority':'Existing exact confirmed manager integration/maintenance scope; real normal setup authorizers remain mandatory. No role, guard or recovery exception.'}

def publish_companion(row):
    current_authority()
    target=ROOT/row['path'];assert ref(target)['sha256']==row['expected_sha256']
    mode=stat.S_IMODE(target.stat().st_mode)
    atomic_write(ROOT,row['path'],bound(row['candidate']).read_bytes(),row['expected_sha256'])
    os.chmod(target,mode);assert ref(target)['sha256']==row['sha256']
    return ref(target)

start=time.monotonic();phase='preflight';completed=[]
try:
    save('current-companion-authority.json',current_authority())
    authorize_setup(ROOT,bridge_grant,preview)
    save('bridge-current-setup-grant.json',bridge_grant)
    phase='normal_bridge_apply';print(json.dumps({'phase':phase,'pid':os.getpid()}),flush=True)
    result=apply_repair(ROOT,preview,bridge_grant);assert result['status']=='complete'
    completed.append({'phase':phase,'result':save('bridge-apply-result.json',result)})
    print(json.dumps(completed[-1]),flush=True)
    phase='selected_policy_publication'
    with operation_lock(ROOT,'control_records/ontology/publication.lock'):
        for row in manifest['companions']:
            if row['phase']=='policy_between_repairs':completed.append({'phase':phase,'file':publish_companion(row)})
    # This exact future change list was reviewed before the first write. The
    # real final preview is created only after its actual bridge preimages exist.
    phase='actual_final_preview';current_authority()
    for row in manifest['editions']['final']['changes']:
        path=ROOT/row['path'];assert (ref(path)['sha256'] if path.exists() else None)==row['expected_sha256']
    final_preview=preview_repair(ROOT,operation_id=manifest['editions']['final']['operation_id'],changes=changes('final'))
    assert final_preview['payload']['changes']==changes('final')
    final_preview_ref=save('final-supported-preview.json',final_preview)
    completed.append({'phase':phase,'result':final_preview_ref})
    final_grant=grant_for(final_preview);authorize_setup(ROOT,final_grant,final_preview)
    save('final-current-setup-grant.json',final_grant)
    phase='normal_final_apply';print(json.dumps({'phase':phase,'pid':os.getpid()}),flush=True)
    result=apply_repair(ROOT,final_preview,final_grant);assert result['status']=='complete'
    completed.append({'phase':phase,'result':save('final-apply-result.json',result)})
    print(json.dumps(completed[-1]),flush=True)
    phase='remaining_companion_publication'
    with operation_lock(ROOT,'control_records/ontology/publication.lock'):
        for row in manifest['companions']:
            if row['phase']=='post_final_companions':completed.append({'phase':phase,'file':publish_companion(row)})
    phase='supported_collaboration_renewal';current_authority()
    sys.path.insert(0,str(ROOT/'.agents/skills/collaborate/scripts'))
    from collaboration_install import renew_installation,reviewed_inventory,PACKAGE
    previous=json.loads(bound(manifest['installation_preimage_copy']).read_bytes())
    assert reviewed_inventory(ROOT)==previous['package_inventory']
    inventory={}
    for path in sorted((ROOT/PACKAGE).rglob('*')):
        assert not path.is_symlink()
        if path.is_file() and '__pycache__' not in path.parts:inventory[path.relative_to(ROOT).as_posix()]=ref(path)['sha256']
    expected=dict(previous['package_inventory'])
    for row in manifest['companions']:
        if row['path'].startswith(PACKAGE+'/'):expected[row['path']]=row['sha256']
    assert inventory==expected
    retained=[manifest['installation_preimage_copy'],*manifest['preserved']]
    request={'schema_version':1,'project_root':str(ROOT),'actor':'/root/migration_manager_g5',
      'authority':'Confirmed manager exact reviewed selected migration capacity maintenance; strict owner identity/history and all guard/default/physics limits preserved.',
      'previous_inventory':previous['package_inventory'],'package_inventory':inventory,
      'source_refs':{r['path']:r['sha256'] for r in (ref(manifest_path),ref(review_path),final_preview_ref,review['provider_test'])},
      'preserved_inventory':{r['path']:r['sha256'] for r in retained}}
    save('collaboration-renewal-request.json',request)
    renewal=renew_installation(ROOT,request,expected_record_sha256=manifest['pre_renewal_installation']['sha256'])
    assert renewal['ready'] is True
    completed.append({'phase':phase,'result':save('collaboration-renewal-result.json',renewal)})
    phase='coherent_current_readers';current_authority()
    from collaboration_task import provider_profile,task_module
    assert provider_profile(ROOT)[0]=='current'
    owner=task_module(ROOT);folder=(ROOT/manifest['task_boundary']['path']).parent
    state,raw=owner.read_task_json(folder)
    assert owner.validate_state_shape(state,folder,raw)==[]
    assert hashlib.sha256(raw.encode()).hexdigest()==manifest['task_boundary']['sha256']
    assert owner.state_capacity(state,folder)==8000000
    from project_app_work import compatibility
    app,bodies=compatibility(SimpleNamespace(package_root=ROOT/'.agents/skills/ontology',root=ROOT),'task')
    final_helper=manifest['editions']['final']['changes'][0]
    assert app['entry']==final_helper['path'] and hashlib.sha256(bodies[app['entry']]).hexdigest()==final_helper['sha256']
    final_paths={r['path']:r for r in all_rows}
    for row in final_paths.values():assert ref(ROOT/row['path'])['sha256']==row['sha256']
    for binding in [manifest['task_boundary'],manifest['plan_boundary'],*manifest['preserved']]:bound(binding)
    history=ROOT/('control_records/collaboration-installation-history/'+manifest['pre_renewal_installation']['sha256']+'.json')
    assert history.read_bytes()==bound(manifest['installation_preimage_copy']).read_bytes()
    result={'status':'completed_exact_selected_capacity_adoption','manifest':ref(manifest_path),'review':ref(review_path),
      'native_observation':native_ref,'completed':completed,'pid':os.getpid(),'seconds':time.monotonic()-start,
      'postimages':[ref(ROOT/path) for path in sorted(final_paths)],'installation':ref(ROOT/manifest['pre_renewal_installation']['path']),
      'installation_history':ref(history),'task_preserved':manifest['task_boundary'],'plan_preserved':manifest['plan_boundary'],
      'selected_limits':{'state_bytes':8000000,'intent_bytes':9000000},'strict_final_single_pin':True,
      'coherent_provider_and_app':'passed','canonical_mutations':0,
      'remaining':'Missing canonical owner reconciliation still requires an actual ordinary guarded event. No full-future-cap timing, current scientific acceptance or full-plan completion inferred.'}
    print(json.dumps({'status':result['status'],'result':save('adoption-result.json',result)}),flush=True)
except BaseException as exc:
    paths=sorted({r['path'] for r in all_rows})
    failure={'status':'failed_partial_state_preserved','phase':phase,'type':type(exc).__name__,'message':str(exc),
      'traceback':traceback.format_exc(),'completed':completed,'seconds':time.monotonic()-start,
      'current_files':[{'path':p,'sha256':ref(ROOT/p)['sha256'] if (ROOT/p).exists() else None} for p in paths],
      'task':ref(ROOT/manifest['task_boundary']['path']),'plan':ref(ROOT/manifest['plan_boundary']['path']),
      'rule':'No automatic retry/rollback, canonical rewrite, role expansion or consumed recovery reuse.'}
    print(json.dumps({'failure':save('adoption-failure.json',failure)}),flush=True)
    raise
