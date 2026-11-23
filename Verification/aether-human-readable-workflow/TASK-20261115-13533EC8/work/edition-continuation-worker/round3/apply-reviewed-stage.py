"""Apply the exact TASK-009 r171 decision with readback of each local file."""
from pathlib import Path
import hashlib
import json
import os
import stat
import sys
from uuid import uuid4

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'tools/physics'))
from edition_delivery import _keep, _lock
from native_delivery import _fsync_parent, durable
from source_records import _task_bytes, admitted_scope, local_path, require, task_record

APPROVAL = {
    'path': 'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/manager/g2-continuation-adoption-approval-r171.json',
    'sha256': '4cbbe36a57a233f14eb93768d67a90a1adcb8aa1fb0c83327771173e309c220d',
}
TARGETS = ('tools/physics/research_links.py', 'tools/physics/edition_review.py',
           'tests/physics/test_edition_continuation_review.py')
WORK = HERE / 'approved-source-adoption'


def capture(path):
    return _task_bytes(local_path(path, regular=True), 250_000)


def mode(path):
    return stat.S_IMODE(local_path(path, regular=True).stat().st_mode)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def exact(ref):
    path = local_path(ROOT / ref['path'], regular=True)
    raw = capture(path)
    require(digest(raw) == ref['sha256'], 'adoption_exact_reference:' + ref['path'])
    return raw


def state(path, row):
    if not path.exists() and not path.is_symlink():
        return 'preimage' if row['expected'] == 'absent' else 'unexpected_absence'
    current = (digest(capture(path)), mode(path))
    if current == (row['staged']['sha256'], row['target_mode']):
        return 'postimage'
    if row['expected'] == 'present' and current == (row['preimage']['sha256'], row['preimage_mode']):
        return 'preimage'
    return 'unexpected_version_or_mode'


def finish_link(temporary, target, row):
    """Reconcile a crash between linking a new file and removing its scratch link."""
    if row['expected'] != 'absent' or not temporary.exists() or not target.exists():
        return
    saved, live = temporary.lstat(), target.lstat()
    if not os.path.samestat(saved, live):
        return
    require(stat.S_ISREG(live.st_mode) and live.st_nlink == 2
            and stat.S_IMODE(live.st_mode) == row['target_mode']
            and digest(temporary.read_bytes()) == row['staged']['sha256'],
            'adoption_link_reconciliation')
    temporary.unlink()
    _fsync_parent(temporary)
    _fsync_parent(target)


def main():
    decision = json.loads(exact(APPROVAL))
    stage_ref = decision['stage']
    stage = json.loads(exact(stage_ref))
    require(decision['exact_targets'] == stage['files']
            and tuple(row['live_path'] for row in stage['files']) == TARGETS,
            'adoption_targets')
    for key in ('task', 'execution', 'generation', 'round'):
        require(stage[key] == decision[key], 'adoption_' + key)
    require(stage['baseline']['sha256'] == decision['baseline']
            and decision['implementation_worker'] == {'assignment': stage['assignment'], 'actor': stage['native_id']}
            and decision['manager'] == {'assignment': stage['manager_assignment'], 'actor': stage['manager_native_id']},
            'adoption_assignment')
    baseline_path = Path(stage['baseline']['path'])
    binding = {'task_path': (baseline_path.parents[2] / 'task.json').as_posix(),
               **decision['implementation_worker'], 'execution': stage['execution'], 'generation': stage['generation']}
    pinned = [stage['baseline'], stage_ref, APPROVAL, decision['board_snapshot'], decision['held_inspection'],
              decision['family_scope'], decision['frozen_adopted_dependency'], decision['preserved_stage'],
              *stage['protected_pins'], *decision['staged_checks']]

    def current_lease():
        task = task_record(binding)
        owner = task['orchestration']
        worker = owner['assignments'][binding['assignment']]
        require(task['task_id'] == stage['task'] and task['revision'] == decision['revision']
                and owner['manager_id'] == stage['manager_assignment'] and owner['writer'] == stage['manager_native_id']
                and worker['role_reads'] == stage['role_reads'] and worker['round'] == stage['round']
                and worker['baseline'] == decision['baseline'] and worker['context'][0] == stage['baseline']
                and all(path in worker['fit']['writes'] for path in TARGETS)
                and admitted_scope(binding) == HERE.parent, 'adoption_current_lease')
        exact(APPROVAL)
        exact(stage_ref)
        return task['revision']

    revision = current_lease()
    for ref in pinned:
        exact(ref)
    with _lock(WORK):
        current_lease()
        intent_path = WORK / 'intent.json'
        intent = {'state': 'prepared', 'approval': APPROVAL, 'stage': stage_ref, 'binding': binding,
                  'revision': revision}
        is_resume = intent_path.exists()
        if is_resume:
            require(json.loads(capture(intent_path)) == intent, 'adoption_existing_intent')
        for position, row in enumerate(stage['files'], 1):
            target = local_path(ROOT / row['live_path'])
            temporary = local_path(WORK / f'prepared-{position}')
            exact(row['staged'])
            require(mode(ROOT / row['staged']['path']) == row['target_mode'], 'adoption_staged_mode')
            if row['expected'] == 'present':
                exact(row['preimage'])
                require(mode(ROOT / row['preimage']['path']) == row['preimage_mode'], 'adoption_preimage_mode')
            else:
                require(row['expected'] == 'absent' and row['preimage'] is None and row['preimage_mode'] is None,
                        'adoption_absent_preimage')
            if is_resume:
                finish_link(temporary, target, row)
            observed = state(target, row)
            require(observed == 'preimage' or (is_resume and observed == 'postimage'),
                    'adoption_preimage_changed:' + row['live_path'])
        intent_ref = _keep(intent_path, intent)
        changes, leaves = [], []
        for position, row in enumerate(stage['files'], 1):
            current_lease()
            target = local_path(ROOT / row['live_path'])
            temporary = local_path(WORK / f'prepared-{position}')
            observed = state(target, row)
            require(observed in ('preimage', 'postimage'), 'adoption_target_changed:' + row['live_path'])
            if observed == 'preimage':
                content = exact(row['staged'])
                if not temporary.exists():
                    scratch = temporary.with_name(f'.prepare-{uuid4().hex}')
                    durable(scratch, content)
                    os.chmod(scratch, row['target_mode'])
                    with scratch.open('rb') as handle:
                        os.fsync(handle.fileno())
                    os.replace(scratch, temporary)
                    _fsync_parent(temporary)
                require(digest(capture(temporary)) == row['staged']['sha256']
                        and mode(temporary) == row['target_mode'] and state(target, row) == 'preimage',
                        'adoption_prepared_target_changed:' + row['live_path'])
                if row['expected'] == 'absent':
                    os.link(temporary, target)
                    finish_link(temporary, target, row)
                else:
                    os.replace(temporary, target)
                    _fsync_parent(temporary)
                    _fsync_parent(target)
            require(state(target, row) == 'postimage', 'adoption_postimage:' + row['live_path'])
            changed = {'path': row['live_path'], 'sha256': row['staged']['sha256']}
            leaves.append(_keep(WORK / f'step-{position}.json', {
                'state': 'postimage_observed', 'position': position, 'intent': intent_ref,
                'ref': changed, 'mode': row['target_mode']}))
            changes.append(changed)
        current_lease()
        for ref in pinned:
            exact(ref)
        receipt = _keep(HERE / 'adoption-readback.json', {
            'state': 'installed_read_back', 'intent': intent_ref, 'approval': APPROVAL,
            'stage': stage_ref, 'revision': revision, 'binding': binding,
            'changes': changes, 'steps': leaves})
    print(json.dumps(receipt, sort_keys=True))


if __name__ == '__main__':
    main()
