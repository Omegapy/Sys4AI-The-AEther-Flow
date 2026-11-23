"""Exercise the staged owner pins in an isolated project and App owner mirror."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace

from test_staged_admission import (
    BASE_TASK, COLLAB, Fixture, ROOT, STAGED, T, WORK, WORK_REL, copy_owner, encode, sha,
)

APP = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
SOURCE = 'tools/physics/source_records.py'
RETAINED = 'tools/physics/retained_evidence.py'
ORCH = '.agents/skills/agent-task/scripts/orchestration_state.py'
BUILD_ARCHIVE = ('Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/'
                 'work/G5-NATIVE-DELIVERY/round3/preimages/build.py')


def local_copy(root, relative):
    destination = root / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    current = STAGED / relative
    shutil.copy2(current if current.exists() else ROOT / relative, destination)


def inventory(root):
    return {row.relative_to(root).as_posix(): sha(row.read_bytes())
            for row in (root / COLLAB).rglob('*') if row.is_file() and '__pycache__' not in row.parts}


def existing_board(fixture):
    from collaboration_read import Board
    from collaboration_task import Context

    asset_baseline = fixture.o['subtasks'][fixture.a['subtask_id']]
    path = T + '/artifacts/orchestration/EDITION-ADMISSION-board-g2.json'
    policy = json.loads((ROOT / path).read_bytes())
    policy['project'] = str(fixture.root)
    board_ref = fixture.json(path, policy)
    artifact = fixture.o['artifacts']['EDITION-ADMISSION-board-g2']
    artifact.update(sha256=board_ref['sha256'], size=len(encode(policy)))
    asset_baseline['baseline']['inputs'].append(board_ref)
    asset_baseline['digest'] = fixture.orch.hash_json(asset_baseline['baseline'])
    fixture.a['baseline'] = asset_baseline['digest']
    baseline_ref = fixture.json(T + f"/artifacts/orchestration/baseline_{asset_baseline['digest']}.json",
                               asset_baseline['baseline'], raw=(encode(asset_baseline['baseline'])[:-1]))
    fixture.a['context'] = [baseline_ref, fixture.policy, fixture.o['source_refs'][0], board_ref]
    fixture.save_task()
    before = (fixture.root / fixture.binding['task_path']).read_bytes()
    board = Board(Context(root=fixture.root, **fixture.binding, policy=board_ref))
    observed = board.query(unread=True)
    assert observed['total'] == observed['remaining'] == 0
    assert (fixture.root / fixture.binding['task_path']).read_bytes() == before
    return observed


def app_mirror(root, task_id):
    manifest = json.loads((STAGED / APP).read_bytes())
    shutil.copytree(ROOT / T / 'responses', root / T / 'responses')
    for owner in ('task', 'memory', 'roles'):
        for relative in manifest['owners'][owner]['files']:
            local_copy(root, relative)
    local_copy(root, APP)
    sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
    from project_app_work import AppError, compatibility, owner_read

    reader = SimpleNamespace(root=root, package_root=root / '.agents/skills/ontology',
                             project_id='sys4ai-the-aether-flow')
    _, task = compatibility(reader, 'task')
    _, memory = compatibility(reader, 'memory')
    assert task[ORCH] == memory[ORCH] == (STAGED / ORCH).read_bytes()
    observed = {}
    for command in ('status', 'list', 'show', 'continue'):
        value = task_id if command in ('show', 'continue') else None
        try:
            response = owner_read(reader, 'task', command, value)
        except AppError as e:
            argv = [sys.executable, '-B', str(root / manifest['owners']['task']['entry']),
                    '--project-root', str(root), command]
            if value:
                argv.append(value)
            baseline = subprocess.run(argv, text=True, capture_output=True, check=False)
            raise AssertionError((command, baseline.returncode, baseline.stdout[:3000],
                                  baseline.stderr[:1000])) from e
        assert response.get('mutated') is not True
        observed[command] = {'read_only': True, 'keys': sorted(response)}
    return {'owner_reads': observed, 'memory_bound_files': len(memory), 'orchestration_sha256': sha(task[ORCH])}


def main():
    with tempfile.TemporaryDirectory(dir=WORK, prefix='compatibility-fixture-') as folder:
        root = Path(folder)
        provider = copy_owner(root)
        project = Fixture(root, provider)
        observed = {'profile': provider._collaboration_profile}
        for relative in (SOURCE, RETAINED, f'{WORK_REL}/preimages/{SOURCE}', BUILD_ARCHIVE):
            local_copy(root, relative)
        sys.path.insert(0, str(root / 'tools/physics'))
        import source_records
        import retained_evidence
        binding = project.binding
        errors = provider.validate_state_shape(project.task, project.folder,
                                               (project.folder / 'task.json').read_text())
        assert not errors, errors
        assert source_records.admitted_scope(binding) == root / project.scope
        project.a['state'] = 'completed'
        project.save_task()
        assert source_records.retained_scope(binding, project.admission) == root / project.scope
        try:
            source_records.admitted_scope(binding)
        except source_records.RecordError as e:
            assert str(e) == 'scope_lease'
        else:
            raise AssertionError('Completed proof established an unintended live production lease')
        old_source = {'path': SOURCE, 'sha256': 'd89722e132af19cd60dd78d1c8aa8bb83d5f664635a2d5cdeffedebd3704c538'}
        old_build = {'path': 'tools/physics/build.py', 'sha256': 'cdd93865dd4935e593f16463de05d7cf5802b6623a04232e300877f5f4933adf'}
        assert retained_evidence.retained_source(old_source) == root / WORK_REL / 'preimages' / SOURCE
        assert retained_evidence.retained_source(old_build) == root / BUILD_ARCHIVE
        observed['source_scope'] = {'active': 'admitted', 'retained': 'attributed', 'completed_live': 'scope_lease',
                                    'retained_operands': [old_source, old_build]}
        project.a['state'] = 'active'
        project.save_task()
        observed['board'] = existing_board(project)
        from collaboration_install import assess_project, renew_installation
        from collaboration_store import CollaborationError
        from collaboration_task import task_module
        actual = inventory(root)
        previous = actual.copy()
        for name in ('collaboration_task.py', 'collaboration_install.py'):
            path = COLLAB + '/scripts/' + name
            previous[path] = sha((WORK / 'preimages' / path).read_bytes())
        receipt_path = 'control_records/collaboration-installation.json'
        original = project.json(receipt_path, {'schema_version': 1, 'project_root': str(root),
            'status': 'completed', 'package_inventory': previous})
        assert assess_project(root, expected_inventory=actual)['ready']
        assert not assess_project(root)['ready']
        result = renew_installation(root, {'schema_version': 1, 'project_root': str(root),
            'actor': 'isolated-fixture-director', 'authority': 'Isolated conformance fixture only',
            'previous_inventory': previous, 'package_inventory': actual,
            'source_refs': {project.o['source_refs'][0]['path']: project.o['source_refs'][0]['sha256']},
            'preserved_inventory': {BUILD_ARCHIVE: old_build['sha256']}}, expected_record_sha256=original['sha256'])
        assert result['ready'] and result['owner_profile'] == 'current'
        renewal = json.loads((root / receipt_path).read_bytes())
        assert renewal['supersedes_sha256'] == original['sha256']
        observed['renewal'] = {'fixture_ready': True, 'previous_inventory_entries': len(previous),
                               'reopened_historical_receipt': original['sha256']}
        task_before = (root / T / 'task.json').read_bytes()
        observed['project_app'] = app_mirror(root, BASE_TASK['task_id'])
        assert (root / T / 'task.json').read_bytes() == task_before
        installed = root / ORCH
        staged = installed.read_bytes()
        installed.write_bytes((WORK / 'preimages' / ORCH).read_bytes())
        try:
            task_module(root)
        except CollaborationError as e:
            assert str(e) == 'COLLAB_OWNER_UNSUPPORTED'
        else:
            raise AssertionError('Mixed provider became executable')
        finally:
            installed.write_bytes(staged)
        observed['mixed_provider'] = 'COLLAB_OWNER_UNSUPPORTED'
        print(json.dumps(observed, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
