"""Bind the selected qualified font inventory to the two stopped solvers."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from collect_consistency_candidates import run_reference
from collect_dynamics_candidates import process_identities
from collect_geometry_reviews import put, references
from consistency_mapped_corrections import bind, release
from dynamics_solver_admission import aid, contract, native_font_inputs
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_geometry import PLAN, load
from prepare_relativistic import SID
from task_operations import ACTOR, MANAGER, ROOT, TASK, keep, read, ref, state


FIXED = 2044
INSPECTION = f'relativistic-delivery-read-stop-r{FIXED}.json'


def delivery_inputs(common, assignments):
    runtime = load(common['native']['delivery_profile'])
    assert runtime['native_profile'] == common['native']['proof_profile']
    inventory, *fonts = native_font_inputs(common)
    assert len(fonts) == 17
    delivery = [inventory, *fonts, common['native']['delivery_profile'],
                *[item for item in common['source_and_formal_evidence'] if '/publication/shared/' in item['path']]]
    for item in delivery:
        read(item)
    for assignment in assignments.values():
        fitted = assignment['fit']['reads']
        unfitted = [item for item in delivery if not any(item['path'] == p or item['path'].startswith(p + '/') for p in fitted)]
        assert unfitted == [inventory]
    return inventory, fonts


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import reference, retained_scope

    assert task['revision'] == FIXED
    head, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    assignments = {slot: o['assignments'][aid(slot, SID)] for slot in ('A', 'B')}
    details = {slot: load(contract(slot, SID)) for slot in assignments}
    common = load(details['A']['common_packet'])
    assert details['A']['common_packet'] == details['B']['common_packet']
    inventory, fonts = delivery_inputs(common, assignments)
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    native = native_processes()
    stopped = {}
    for slot, assignment in assignments.items():
        selected = details[slot]
        assert assignment['state'] == 'active' and assignment['native_id'] == selected['native_id']
        assert set(statuses[assignment['native_id']]) == {'completed'}
        work = ROOT / selected['work']
        prior_ref = ref(ROOT / selected['release_directory'] / f'relativistic-scientific-release-r{FIXED}.json')
        prior = load(prior_ref)
        handoff = ref(work / 'round1' / f'RELATIVISTIC-{slot}-R1-DELIVERY-READ-HOLD.json')
        sealed = load(handoff)
        assert sealed['status'] == 'delivery_read_hold_stopped' and sealed['release'] == prior_ref
        assert sealed['task'] == prior['task'] == head and sealed['plan'] == prior['plan'] == plan
        assert sealed['binding'] == prior['binding'] and sealed['missing_reference'] == inventory
        assert sealed['retained_admission']['sha256'] == head['sha256']
        assert retained_scope(sealed['binding'], sealed['retained_admission']) == work
        assert sealed['next_operation'].strip() and sealed['sealed_partial_references']
        terminal_ref = sealed['terminal']
        terminal = load(terminal_ref)
        assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == prior['binding']
        assert terminal['all_native_runs_reaped'] and not terminal['current_matching']
        process = set(process_identities(terminal))
        observed_runs = [run_reference(row) for row in terminal['native_runs']]
        assert observed_runs
        for item in observed_runs:
            row = load(item)
            assert row['terminal_reaped'] and row['descendants_terminal'] and not row['descendant_inventory_unknown']
            assert not row['remaining_processes'] and row['elapsed_seconds'] <= 300
            process.update(process_identities(row))
        assert process and not [(pid, start) for pid, start in process if pid in native and tuple(native[pid]['start']) == start]
        for item in references(sealed):
            reference(item)
        identity = load(prior['actual_verified_ready'])['observed']
        stopped[slot] = {'handoff': handoff, 'terminal': terminal_ref, 'prior_release': prior_ref,
                         'identity': identity, 'stop': last_stop(selected['native_id'], identity),
                         'run_count': len(observed_runs), 'checked_process_identities': len(process)}
        if slot == 'A':
            audit = ref(work / 'round1/scope-read-path-set-audit-r2044.json')
            scoped = load(audit)
            disclosed = load(scoped['initial_disclosure'])
            file_selection = subprocess.check_output(['rg', '--files', 'aether-flow-ontology/publication', '-g', '*.typ'], cwd=ROOT)
            paths = sorted(file_selection.decode().splitlines())
            assert paths == sorted(scoped['file_selection_paths']) and len(paths) == 10
            assert all(any(path == allowed or path.startswith(allowed + '/') for allowed in assignment['fit']['reads']) for path in paths)
            evidence = disclosed['tool_rows']
            source = Path('/Users/alex.omegapy/.codex/sessions/2026/11/12') / identity['source']
            matched = {}
            with source.open('rb') as stream:
                for raw in stream:
                    event = json.loads(raw)
                    item = event['payload']
                    if item.get('call_id') == evidence['call_id'] and item.get('type') in ('custom_tool_call', 'custom_tool_call_output'):
                        matched[item['type']] = hashlib.sha256(raw).hexdigest()
            assert matched == {'custom_tool_call': evidence['call_sha256'], 'custom_tool_call_output': evidence['output_sha256']}
            stopped[slot]['source_scope_audit'] = audit
    assert ref(TASK) == head and ref(PLAN) == plan
    return preserve(INSPECTION, {'task': head, 'plan': plan, 'actual_roster': roster, 'common': details['A']['common_packet'],
                    'selected_font_inventory': inventory, 'selected_font_files': fonts, 'stopped': stopped})


def prepare():
    task = state()
    assert FIXED <= task['revision'] <= FIXED + 2
    path = MANAGER / INSPECTION
    inspected = ref(path) if path.exists() else inspect(task)
    stopped = load(inspected)
    plan = ref(PLAN)
    assert stopped['plan'] == plan
    for slot, info in stopped['stopped'].items():
        assignment = aid(slot, SID)
        if task['orchestration']['assignments'][assignment]['state'] != 'completed':
            task = put(task, 'assignment.observe', {'assignment_id': assignment, 'receipt': stopped['actual_roster']['receipt'],
                       'changes': [info['handoff'], info['terminal'], inspected]},
                       f'Reconciled the stopped Relativistic Recovery solver {slot} at the qualified delivery read hold.',
                       f'Exact stopped-run evidence SHA-256 {info["terminal"]["sha256"]}.',
                       'Restore the sole missing exact font inventory read for both original solvers.')
    fixed, head = task['revision'], ref(TASK)
    assert fixed == FIXED + 2
    role_bytes = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                          '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    roles = json.loads(role_bytes)
    assert roles['index_status'] == 'current' and not roles['invalid_roles']
    catalog_name = f'relativistic-delivery-read-role-catalog-r{fixed}.json'
    catalog = ref(MANAGER / catalog_name) if (MANAGER / catalog_name).exists() else keep(catalog_name, role_bytes)
    assert read(catalog) == role_bytes
    inventory = stopped['selected_font_inventory']
    actions = {}
    for slot, info in stopped['stopped'].items():
        assignment = aid(slot, SID)
        previous = task['orchestration']['assignments'][assignment]
        details = load(contract(slot, SID))
        role = {**previous['role'], 'catalog': catalog}
        matching = next(row for row in roles['valid_roles'] if row['name'] == role['name'])
        assert (matching['agents_sha256'], matching['role_sha256']) == (role['agents_sha256'], role['role_sha256'])
        packet = preserve(f'releases/{SID}/{assignment}/relativistic-delivery-read-input-r{fixed}.json', {
            'kind': 'exact_Relativistic_Recovery_delivery_read_rebind', 'task_before_binding': head, 'plan': plan,
            'baseline': details['baseline'], 'common_packet': details['common_packet'], 'policy': details['policy'],
            'assignment': assignment, 'native_id': previous['native_id'], 'prior_release': info['prior_release'],
            'prior_partial': info['handoff'], 'prior_terminal': info['terminal'], 'selected_font_inventory': inventory,
            'selected_font_files': stopped['selected_font_files'], 'scope': details['work'],
            'handoff': details['work'] + f'/round1/RELATIVISTIC-{slot}-R1-HANDOFF.json',
            'operation': ('Reopen the same current lease and read the one exact selected font inventory. Preserve the existing proof bytes and '
                          'all actual run and refusal evidence. Continue exact current source and qualified native delivery in the same scientific '
                          'scope. Preserve prior proof admission bytes and fresh exact current delivery admission. No peer material or new proof retries.'),
        })
        context = [*previous['context'], inventory, packet]
        fit = {**previous['fit'], 'reads': list(dict.fromkeys([*previous['fit']['reads'], inventory['path'], packet['path'], catalog['path']]))}
        actions[slot] = {'assignment': assignment, 'native': previous['native_id'], 'packet': packet, 'context': context,
                         'role': role, 'fit': fit, 'stop_identity': info['identity']}
    assert ref(TASK) == head and ref(PLAN) == plan
    saved = preserve(f'relativistic-mapped-delivery-read-prepared-r{fixed}.json', {
        'task': head, 'plan': plan, 'inspection': inspected, 'at': datetime.now(timezone.utc).isoformat(), 'actions': actions})
    print(json.dumps({'prepared': saved, 'task': head, 'revision': fixed,
                      'actions': {slot: {'native': row['native'], 'packet': row['packet'],
                                         'context': [item['sha256'] for item in row['context']]} for slot, row in actions.items()}}), flush=True)


if __name__ == '__main__':
    mode, *arguments = sys.argv[1:]
    if mode == 'prepare':
        prepare()
    elif mode == 'bind':
        bind(int(arguments[0]), phase='delivery-read', scope=SID)
    else:
        assert mode == 'release'
        release(ref(arguments[0]), json.load(sys.stdin), phase='delivery-read', scope_id=SID)
