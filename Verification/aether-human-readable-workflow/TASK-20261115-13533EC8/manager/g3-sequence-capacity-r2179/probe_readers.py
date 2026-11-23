"""Reopen all selected retained work and test actual independent App reads."""

from hashlib import sha256
import json
from pathlib import Path
import sys
import time
from types import SimpleNamespace


def main():
    root = Path.cwd()
    config = json.loads((root/'reader-fixture.json').read_bytes())
    known = Path(config['known_live_task'])
    try:
        known.read_bytes()
    except PermissionError:
        pass
    else:
        raise AssertionError('The isolated reader could open the known live Task.')
    physics = root/'tools/physics'
    collaborate = root/'.agents/skills/collaborate/scripts'
    app = root/'.agents/skills/ontology/scripts'
    sys.path[:0] = [str(physics), str(collaborate), str(app)]
    from collaboration_install import assess_project, owner_profiles
    from collaboration_task import task_module
    from edition_review import _Ledger
    from project_app_sources import AppError
    from project_app_work import owner_read

    data = (collaborate/'collaboration_task.py').read_bytes()
    pins = owner_profiles(data)
    pin_digest = sha256(json.dumps(pins, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    assert pin_digest == config['new_profile_declaration_sha256']
    assessed = assess_project(root, expected_inventory=config['collaboration_package'])
    assert assessed['ready'] and assessed['owner_profile'] == 'current', assessed['diagnostics']
    owner = task_module(root)
    task_path = root/config['task_path']
    task, raw = owner.read_task_json(task_path.parent)
    assert task['revision'] == config['frozen_revision'] and sha256(raw.encode()).hexdigest() == config['snapshot_sha256']
    assert not owner.validate_state_shape(task, task_path.parent, raw)
    state = task['orchestration']
    prior, selected, _ = owner.retained_task_verifications(task, task_path.parent)
    historical = prior['orchestration']
    assert prior['revision'] == 1386 and len(selected) == 88
    assert all(state['results'][key] == row for key, row in historical['results'].items())
    assert state['events'][:len(historical['events'])] == historical['events']

    def reopen(current):
        checks = []
        for sid in sorted(selected):
            try:
                verified = owner.orch.verified_current(state, sid, current, root, task_path.parent)
                assert verified == historical['subtasks'][sid]['verified'][-1]
            except Exception as exc:
                frame = exc.__traceback__
                paths = set()
                while frame is not None:
                    inner = frame.tb_frame.f_locals
                    for key in ('target', 'p', 'path'):
                        value = inner.get(key)
                        if isinstance(value, Path) and value.is_relative_to(root):
                            paths.add(str(value.relative_to(root)))
                    if frame.tb_frame.f_code.co_name == '_open_family_file':
                        operand = Path(inner['raw'])
                        if not operand.is_absolute() and '..' not in operand.parts:
                            paths.add(str(operand))
                    frame = frame.tb_next
                raise RuntimeError('Exact retained stage '+sid+' failed: '+str(exc)+'; '+str(sorted(paths))) from exc
            checks.append({'subtask': sid, 'result_id': verified['result_id'],
                           'verification_sha256': owner.orch.hash_json(verified)})
        return checks

    start = time.monotonic()
    row = owner.orch.versioned(reopen)(task)
    print(json.dumps({'phase': 'retained_verifications', 'checks': row,
                      'result_count': len(historical['results']), 'seconds': round(time.monotonic()-start, 3)}), flush=True)
    binding = {'task_path': config['task_path'], 'assignment': state['manager_id'], 'actor': state['writer'],
               'execution': state['execution_id'], 'generation': state['generation']}
    ledger = _Ledger(binding)
    for sid in ('FAMILY-LAYOUT-STANDALONE-QUALIFIED', 'EDITION-CAPACITY-LAYOUT-LIMIT-STAGE'):
        observed = ledger.state('verified_current', sid, ledger.task, root, ledger.folder)
        assert observed == state['subtasks'][sid]['verified'][-1]
        print(json.dumps({'phase': 'normal_physics_ledger', 'subtask': sid, 'verified_result': observed['result_id'],
                          'verification_sha256': owner.orch.hash_json(observed)}), flush=True)
    reader = SimpleNamespace(root=root, package_root=root/'.agents/skills/ontology',
                             project_id=json.loads((root/'project.json').read_text())['project_id'])
    current = owner_read(reader, 'task', 'continue', config['task'])
    continuation = current['continuation']
    assert continuation['revision'] == config['frozen_revision'] and continuation['status'] == 'open'
    assert continuation['sha256'] == config['snapshot_sha256'] and continuation['canonical_bytes'] == len(raw.encode())
    assert current.get('mutated') is not True
    smaller = len(json.dumps(current, ensure_ascii=False, indent=2).encode())+1
    print(json.dumps({'phase':'app_continue', 'bytes':smaller, 'canonical_bytes':continuation['canonical_bytes'],
                      'revision':continuation['revision'], 'status':continuation['status']}), flush=True)
    try:
        owner_read(reader, 'task', 'show', config['task'])
    except AppError as exc:
        assert exc.code == 'owner_output_limit', exc
    else:
        raise AssertionError('App raw Show crossed its exact fixed cap.')
    print(json.dumps({'result': 'passed', 'candidate': config['candidate_sha256'], 'revision': task['revision'],
                      'current_result_count': len(state['results']), 'archived_result_count': len(historical['results']),
                      'exact_reopened_retained_subtasks': len(row), 'physics_ordinary_current_and_retained': True,
                      'collaboration_profile': assessed['owner_profile'], 'app_continue_status': continuation['status'],
                      'app_continue_revision': continuation['revision'], 'app_continue_bytes':smaller,
                      'app_output_limit': 2_000_000,
                      'app_raw_show_refusal': 'owner_output_limit'}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
