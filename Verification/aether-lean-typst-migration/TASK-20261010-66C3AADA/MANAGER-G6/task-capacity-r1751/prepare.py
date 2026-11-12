"""Stage the selected migration Task capacity editions without installing them."""

from collections import Counter
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
import ast
import difflib
import hashlib
import json


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
MANAGER = STAGE.parent
TASK = 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
PLAN = 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
SKILL = '.agents/skills/agent-task'
HELPER = f'{SKILL}/scripts/task_state.py'
POLICY = f'{SKILL}/assets/task-capacity-TASK-20261010-66C3AADA.json'
OTHER_POLICY = f'{SKILL}/assets/task-capacity-exceptions.json'
TEST = f'{SKILL}/tests/test_migration_task_capacity_exception.py'
CONTRACT = f'{SKILL}/references/task-system-contract.md'
ADAPTER = '.agents/skills/collaborate/scripts/collaboration_task.py'
INSTALLER = '.agents/skills/collaborate/scripts/collaboration_install.py'
APP = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
OLD_TASK_SHA = 'b9ec13c32d7bb0137f571058ccf621b17ba0ed5908ce730154a083a947a18bff'
OLD_HELPER_SHA = 'd91d031c1a5717e35b2bd9255ab32144ff846dea0b6a46b56d4d5303e7457fd2'
OLD_POLICY_SHA = '0d5904a3716c05cf3bb94564402df750773fee4ebc4400ae8729d33c5730849b'
NEW_STATE = 14_000_000
NEW_INTENT = 15_000_000


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def ref(path):
    path = ROOT / path
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha(path.read_bytes())}


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def save(relative, raw):
    path = STAGE / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as output:
        output.write(raw)
    return ref(path)


def exact(reference):
    raw = (ROOT / reference['path']).read_bytes()
    assert sha(raw) == reference['sha256'], reference['path']
    return raw


def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def profiles(source):
    tree = ast.parse(source)
    return next(ast.literal_eval(node.value) for node in tree.body
                if isinstance(node, ast.Assign) and any(
                    isinstance(t, ast.Name) and t.id == 'OWNER_PROFILES' for t in node.targets))


def profiles_digest(values):
    return sha(json.dumps(values, sort_keys=True, separators=(',', ':')).encode())


def event_band(events, label, low, high):
    selection = [event for event in events if low <= event['revision'] <= high]
    lengths = [len(json.dumps(event, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode())
               for event in selection]
    return {'scope': label, 'revisions': [low, high], 'compact_event_bytes': sum(lengths),
            'event_counts': dict(Counter(event['kind'] for event in selection))}


def stage_changes():
    live = ref(TASK)
    plan = ref(PLAN)
    assert live['sha256'] == OLD_TASK_SHA and plan['sha256'] == '93e68bb6cdb72fd997bf85b2ef54f24470602c0761e50c6931c55ba68b757541'
    task = json.loads(exact(live))
    assert task['revision'] == 1751 and task['orchestration']['generation'] == 6
    lease = task['orchestration']['assignments']['G6-FOUNDATIONS-INTEGRATION-TARGETS']
    assert lease['state'] == 'active' and lease['round'] == 2
    retained = ref(MANAGER.parent / 'work/G6-FOUNDATIONS-INTEGRATION-TARGETS/admission-ModelIdentity-r1751'
                   / f'formal-admission-{OLD_TASK_SHA}.json')
    assert retained['sha256'] == live['sha256']
    forecast = ref(MANAGER / 'native-proof-memory-r1697/foundations-task-capacity-forecast-r1751.json')
    papers = ref(MANAGER / 'later-paper-input-readiness-r1697.json')
    forecast_data = json.loads(exact(forecast))
    readiness = json.loads(exact(papers))
    counts = [{key: entry[key] for key in ('original_unit', 'claim_count', 'home_owner_count', 'open_owner_duties')}
              for entry in readiness['paper_packets'][1:]]
    assert [entry['home_owner_count'] for entry in counts] == [43, 22, 17, 3, 0, 1, 2, 3]
    groups = [
        {'units': ['TASK-016', 'TASK-017', 'TASK-018'], 'per_unit_bytes': [650_000, 900_000]},
        {'units': [f'TASK-{number:03}' for number in range(19, 24)], 'per_unit_bytes': [180_000, 320_000]},
        {'units': [f'TASK-{number:03}' for number in range(24, 35)], 'per_unit_bytes': [55_000, 130_000]},
    ]
    projections = [forecast_data['projected_foundations_completion_bytes'][i]
                   + sum(len(group['units']) * group['per_unit_bytes'][i] for group in groups)
                   for i in range(2)]
    assert projections == [11_476_439, 13_876_439] and NEW_STATE == ((projections[1] + 999_999) // 1_000_000) * 1_000_000
    assert NEW_INTENT - NEW_STATE == 1_000_000
    events = task['orchestration']['events']
    sizing = save('sizing.json', encoded({
        'at': datetime.now(timezone.utc).isoformat(), 'actual_current': live, 'retained_current': retained,
        'original_plan': plan, 'foundations_forecast': forecast, 'frozen_later_papers': papers,
        'later_claim_counts': counts, 'bands': groups, 'projected_complete_bytes': projections,
        'actual_comparables': [
            event_band(events, 'Foundations current science intake and review', 1608, 1679),
            event_band(events, 'Foundations first layer and integrated source', 1680, 1699),
            event_band(events, 'Two independent native and delivery qualification units', 1700, 1717),
            event_band(events, 'Scoped current proof and target work', 1718, 1751),
            event_band(events, 'Earlier bounded pilot and related readmission results', 1530, 1560),
        ],
        'state_max_bytes': NEW_STATE, 'intent_max_bytes': NEW_INTENT,
        'method': 'Group the eight exact frozen paper packets by home-proof work and use measured canonical event and materialized-row costs. Keep reference payloads in their existing immutable evidence files. Round the upper projection to the next million and preserve the existing one-million intent margin.',
        'scope': 'A finite prospective ceiling for this exact Task and generation lineage. Event sizes remain estimates until committed.',
    }))
    old_helper = (ROOT / HELPER).read_text()
    old_policy = (ROOT / POLICY).read_bytes()
    assert sha(old_helper.encode()) == OLD_HELPER_SHA and sha(old_policy) == OLD_POLICY_SHA
    old_value = json.loads(old_policy)
    next_value = deepcopy(old_value)
    selected = next_value['exceptions'][0]
    assert (selected['state_max_bytes'], selected['intent_max_bytes']) == (8_000_000, 9_000_000)
    selected.update(state_max_bytes=NEW_STATE, intent_max_bytes=NEW_INTENT)
    assert {k: v for k, v in selected.items() if k not in ('state_max_bytes', 'intent_max_bytes')} == {
        k: v for k, v in old_value['exceptions'][0].items() if k not in ('state_max_bytes', 'intent_max_bytes')}
    policy_bytes = encoded(next_value)
    policy_sha = sha(policy_bytes)
    final_helper = replace_once(old_helper, OLD_POLICY_SHA, policy_sha)
    final_helper_sha = sha(final_helper.encode())
    bridge_helper = replace_once(old_helper, f'MIGRATION_CAPACITY_POLICY_SHA256 = "{OLD_POLICY_SHA}"',
                                f'MIGRATION_CAPACITY_POLICY_SHA256 = "{OLD_POLICY_SHA}"\n'
                                f'MIGRATION_CAPACITY_SUCCESSOR_SHA256 = "{policy_sha}"')
    bridge_helper = replace_once(bridge_helper, '    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() != expected:\n',
                                '    accepted = {expected}\n'
                                '    if task_id == "TASK-20261010-66C3AADA":\n'
                                '        accepted.add(MIGRATION_CAPACITY_SUCCESSOR_SHA256)\n'
                                '    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() not in accepted:\n')

    changes = []

    def change(path, raw, edition='final'):
        before = (ROOT / path).read_bytes()
        preimage_path = STAGE / 'preimages' / path
        if not preimage_path.exists():
            save('preimages/' + path, before)
        candidate = save(edition + '/' + path, raw)
        if path.endswith('.py'):
            ast.parse(raw)
        diff = ''.join(difflib.unified_diff(before.decode().splitlines(True), raw.decode().splitlines(True),
                                           fromfile='installed/' + path, tofile=edition + '/' + path))
        changes.append({'target': path, 'edition': edition, 'preimage': ref(preimage_path), 'candidate': candidate,
                        'diff': save(f'diffs/{len(changes):02}.diff', diff.encode())})

    change(POLICY, policy_bytes)
    change(HELPER, bridge_helper.encode(), 'bridge')
    change(HELPER, final_helper.encode())
    old_adapter = (ROOT / ADAPTER).read_text()
    new_adapter = replace_once(replace_once(old_adapter, OLD_HELPER_SHA, final_helper_sha), OLD_POLICY_SHA, policy_sha)
    change(ADAPTER, new_adapter.encode())
    old_installer = (ROOT / INSTALLER).read_text()
    new_installer = replace_once(old_installer, profiles_digest(profiles(old_adapter)), profiles_digest(profiles(new_adapter)))
    change(INSTALLER, new_installer.encode())
    app = (ROOT / APP).read_text()
    change(APP, replace_once(replace_once(app, OLD_HELPER_SHA, final_helper_sha), OLD_POLICY_SHA, policy_sha).encode())
    text = (ROOT / CONTRACT).read_text()
    anchor = 'Schema version 1 contains these fields in this order:\n'
    addition = '''### Selected migration capacity extension after the revision 1751 estimate

The exact reviewed successor for `TASK-20261010-66C3AADA` permits
14,000,000 canonical state bytes and 15,000,000 intent bytes. The original
admitted revision and exact generation 6 replacement event, predecessor,
complete event prefix, history, project, execution, writer and manager remain
bound. The canonical encoding threshold and ordinary Task, response, request
and guard limits retain their existing values. This selection preserves all
recorded events and admissions.

'''
    change(CONTRACT, replace_once(text, anchor, addition + anchor).encode())
    source = (ROOT / TEST).read_text()
    assert source.count('8000000') == 2 and source.count('9000000') == 2
    change(TEST, source.replace('8000000', str(NEW_STATE)).replace('9000000', str(NEW_INTENT)).encode())

    support = [OTHER_POLICY, f'{SKILL}/scripts/orchestration_state.py', f'{SKILL}/scripts/native_observations.py',
               f'{SKILL}/tests/test_task_capacity_exception.py']
    for edition in ('bridge', 'final'):
        for path in support:
            save(edition + '/' + path, (ROOT / path).read_bytes())
    save('bridge/' + POLICY, old_policy)
    preserved = ['ontology-advanced.yaml', 'control_records/collaboration-installation.json',
                 'reference-assets/ONTOLOGY-depo/actions/repair-v1.json',
                 '.agents/skills/ontology/scripts/ontology_guards.py', '.agents/skills/ontology/scripts/ontology_guard_setup.py',
                 'tools/physics/formal_check.py', 'tools/physics/source_records.py', 'tools/physics/records_v2.py',
                 'tools/physics/run_confined.py', 'tools/physics/native_pdf.py', 'tools/physics/native_delivery.py',
                 *support]
    result = save('candidate-manifest.json', encoded({
        'status': 'staged_selected_capacity_editions_pending_verification', 'sizing': sizing, 'task': live,
        'retained_task': retained, 'plan': plan, 'preparer': ref(Path(__file__)), 'changes': changes,
        'old_policy': OLD_POLICY_SHA, 'successor_policy': policy_sha, 'final_helper': final_helper_sha,
        'new_limits': [NEW_STATE, NEW_INTENT], 'installed_preimages': [ref(path) for path in preserved],
        'order': ['Preview and apply exact guard bridge', 'Publish exact selected policy using its owner',
                  'Preview and apply exact final guard helper', 'Apply exact app and collaboration pins and renew installation',
                  'Reopen current owner, companion and enabled guard before the next Task event'],
    }))
    assert ref(TASK) == live and ref(PLAN) == plan
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    stage_changes()
