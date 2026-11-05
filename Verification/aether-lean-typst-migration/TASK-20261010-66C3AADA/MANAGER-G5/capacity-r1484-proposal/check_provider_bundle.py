"""Exercise actual candidate provider/package/app interfaces in one owned mirror."""
from pathlib import Path
from types import SimpleNamespace
import hashlib
import json
import shutil
import sys
import tempfile

STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
manifest_path=STAGE/'publication-bundle.json'
assert ref(manifest_path)['sha256']=='bc233cdc2260821f5e65a0d295e46ec7929f021622eab30317b0abab07fcba59'
manifest=json.loads(manifest_path.read_bytes())
changes={row['path']:row for row in manifest['companions']+manifest['editions']['final']['changes']}
inputs=[]
with tempfile.TemporaryDirectory(dir=STAGE/'scratch',prefix='provider-') as temporary:
    mirror=Path(temporary);copied=set()
    def copy(path):
        if path in copied:return
        copied.add(path);source=ROOT/(changes[path]['candidate']['path'] if path in changes else path)
        if path in changes:assert ref(source)==changes[path]['candidate']
        inputs.append(ref(source));destination=mirror/path;destination.parent.mkdir(parents=True,exist_ok=True)
        destination.write_bytes(source.read_bytes())
    package='.agents/skills/collaborate'
    for path in sorted((ROOT/package).rglob('*')):
        assert not path.is_symlink()
        if path.is_file() and '__pycache__' not in path.parts:copy(path.relative_to(ROOT).as_posix())
    sys.path.insert(0,str(mirror/package/'scripts'))
    import collaboration_install as installation
    profiles=installation.owner_profiles((mirror/package/'scripts/collaboration_task.py').read_bytes())
    for path in profiles['current']['files']:copy(path)
    for path in ('.agents/skills/task/SKILL.md','.agents/skills/agent-task/SKILL.md','project.json',manifest['task_boundary']['path']):copy(path)
    inventory={path:hashlib.sha256((mirror/path).read_bytes()).hexdigest() for path in copied if path.startswith(package+'/')}
    assessment=installation.assess_project(mirror,expected_inventory=inventory)
    assert assessment['ready'] and assessment['owner_profile']=='current',assessment
    import collaboration_task as provider
    assert provider.provider_profile(mirror)[0]=='current'
    owner=provider.task_module(mirror);folder=(mirror/manifest['task_boundary']['path']).parent
    state,raw=owner.read_task_json(folder)
    assert state['revision']==1484 and hashlib.sha256(raw.encode()).hexdigest()==manifest['task_boundary']['sha256']
    assert owner.validate_state_shape(state,folder,raw)==[]
    assert owner.state_capacity(state,folder)==8000000
    app_path='.agents/skills/ontology/assets/project-app/owner-compatibility.json';copy(app_path)
    app=json.loads((mirror/app_path).read_bytes())
    for path in app['owners']['task']['files']:copy(path)
    sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
    from project_app_work import compatibility
    from project_app_sources import AppError
    reader=SimpleNamespace(package_root=mirror/'.agents/skills/ontology',root=mirror)
    row,bodies=compatibility(reader,'task');task_path=mirror/row['entry']
    expected=(ROOT/changes[row['entry']]['candidate']['path']).read_bytes()
    assert bodies[row['entry']]==expected
    task_path.write_bytes((ROOT/changes[row['entry']]['preimage']['path']).read_bytes())
    try:provider.provider_profile(mirror);raise AssertionError('stale_provider_accepted')
    except provider.CollaborationError as exc:assert str(exc)=='COLLAB_OWNER_UNSUPPORTED'
    try:compatibility(reader,'task');raise AssertionError('stale_app_accepted')
    except AppError as exc:assert exc.code=='owner_incompatible'
    task_path.write_bytes(expected)
    assert provider.provider_profile(mirror)[0]=='current' and compatibility(reader,'task')[1][row['entry']]==expected
for binding in inputs+[manifest['task_boundary'],manifest['plan_boundary'],*manifest['preserved']]:assert ref(ROOT/binding['path'])==binding
result={'status':'passed_staged_provider_package_and_app','manifest':ref(manifest_path),'source':ref(Path(__file__)),
 'inputs':inputs,'checks':['actual_package_assessment','current_provider_selection','exact_current_task_read_and_shape',
 'selected8M_capacity','app_owner_compatibility','stale_bridge_provider_refused','stale_bridge_app_refused','exact_restoration'],
 'installed_and_canonical_mutations':0,'fixture_removed':True,
 'limitations':'Isolated candidate interfaces only; no current lease, production guard dispatch or scientific acceptance.'}
out=STAGE/'provider-bundle-result.json'
with out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'result':ref(out),'status':result['status'],'checks':result['checks']}),flush=True)
