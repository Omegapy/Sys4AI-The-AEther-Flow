"""Read the round 2 owner, exact preserved adapter sources, and native receipts."""
from hashlib import sha256
import json
from pathlib import Path
import stat
import subprocess
import sys
from unittest.mock import patch

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
WORK = HERE.parent
AREA = WORK.parents[1]
MANAGER = AREA / 'manager'
sys.path.insert(0, str(ROOT / 'tools/physics'))

import native_pdf
from source_records import RecordError, admitted_scope, retained_scope, task_provider, task_record


def identity(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_nlink, info.st_size,
            info.st_mtime_ns, info.st_ctime_ns)


def read_regular(path):
    path = ROOT / path
    before = path.lstat()
    assert stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and path.resolve() == path
    raw = path.read_bytes()
    assert identity(before) == identity(path.lstat()) and len(raw) == before.st_size, path
    return raw, stat.S_IMODE(before.st_mode)


def evidence(path):
    path = ROOT / path
    raw, _ = read_regular(path)
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha256(raw).hexdigest()}


def exact(ref):
    assert evidence(ref['path']) == ref, ref['path']
    return ROOT / ref['path']


def record(path_or_ref):
    path = exact(path_or_ref) if isinstance(path_or_ref, dict) else path_or_ref
    raw, _ = read_regular(path)
    return json.loads(raw)


def relative(path):
    return path.relative_to(ROOT).as_posix()


def inventory(folder):
    return [evidence(path) | {'mode': read_regular(path)[1]}
            for path in sorted(folder.rglob('*')) if path.is_file()]


def denied(binding, expected):
    try:
        admitted_scope(binding)
    except RecordError as exc:
        assert str(exc) == expected, str(exc)
        return expected
    raise AssertionError('A non-current binding unexpectedly received adapter scope')


def main():
    packet_path = MANAGER / 'part-delivery-adapter-worker-capacity-input-r2.json'
    packet_ref = evidence(packet_path)
    assert packet_ref['sha256'] == '638c283971a158b11cfb275c63023000edb2954667edcbcaaa6d9544d20d6415'
    packet = record(packet_ref)
    for source in packet['context']:
        exact(source)
    baseline, capacity = map(record, (packet['context'][0], packet['context'][5]))
    absolute_task = next((ROOT / 'Tasks').glob('*13533EC8/task.json'))
    current = evidence(absolute_task)
    binding = {'task_path': relative(absolute_task), 'assignment': packet['assignment'],
               'actor': packet['actor'], 'execution': capacity['execution'], 'generation': packet['generation']}
    task = task_record(binding)
    orch = task['orchestration']
    assigned = orch['assignments'][binding['assignment']]
    assert task['task_id'] == packet['task'] == capacity['task'] and task['revision'] >= 142
    assert orch['stage'] == assigned['state'] == 'active' and orch['writer'] == '/root/human_readable_manager_g2'
    assert assigned['native_id'] == binding['actor'] and assigned['role_reads']
    assert assigned['round'] == packet['round'] == 2
    assert assigned['baseline'] == packet['context'][0]['sha256']
    assert assigned['context'] == packet['context'] and baseline['inputs'] == packet['context'][1:]
    assert assigned['input_receipt']['artifact_sha256s'] == [r['sha256'] for r in packet['context']]
    reads = {key: evidence(assigned['role'][key + '_path'])
             for key in ('agents', 'role')}
    assert all(ref['sha256'] == assigned['role_reads'][key + '_sha256'] for key, ref in reads.items())
    assert admitted_scope(binding) == WORK
    rejections = {'changed_actor': denied({**binding, 'actor': binding['actor'] + '-other'}, 'scope_lease'),
                  'stale_generation': denied({**binding, 'generation': 1}, 'scope_lease')}

    old = inventory(WORK / 'round1')
    result_ref = evidence(WORK / 'round1/result.json')
    assert result_ref['sha256'] == '834b22a355d5f74295fe0b8bb10a8e9a726d6ba8420bbb2835bd388898995888'
    original = record(result_ref)
    assert original['round'] == 1 and original['generation'] == binding['generation']
    assert [row['criterion'] for row in original['criteria']] == baseline['criteria']
    for ref in original['changes'] + original['checks']:
        exact(ref)
    stage = record(WORK / 'round1/staged-adoption.json')
    adoption = record(WORK / 'round1/adoption-readback.json')
    assert [row['ref'] for row in adoption['targets']] == original['changes']
    for staged, installed in zip(stage['files'], adoption['targets'], strict=True):
        actual = exact(installed['ref'])
        assert staged['live_path'] == relative(actual)
        assert staged['staged']['sha256'] == installed['ref']['sha256']
        assert read_regular(actual)[1] == staged['target_mode'] == installed['mode'] == 0o644
        exact(staged['staged'])
        if staged['preimage']:
            exact(staged['preimage'])
    tests = WORK / 'round1/installed-tests.log'
    assert b'Ran 44 tests' in tests.read_bytes() and tests.read_bytes().rstrip().endswith(b'OK')

    new_sources = {row['path']: row for row in capacity['installed_sources']}
    for ref in capacity['installed_sources'] + capacity['previous_scope_admission'] + capacity['protected_policies']:
        exact(ref)
    changed_round1_pins = []
    for pin in stage['protected_pins']:
        live = evidence(pin['path'])
        if live != pin:
            assert live == new_sources[pin['path']] and live['path'] == (
                '.agents/skills/agent-task/scripts/orchestration_state.py')
            changed_round1_pins.append({'prior': pin, 'capacity_adoption': live})
    assert len(changed_round1_pins) == 1
    current_health = record(HERE / 'current-collaboration-health.json')
    assert current_health['ready'] and current_health['owner_profile'] == 'current'
    assert current_health == record(capacity['current_collaboration_health'])
    director = record(capacity['director_readback'])
    assert director['task_revision'] == 138 and director['task'] == capacity['observed_canonical_preimage']
    assert director['status'] == 'director_cutover_applied_and_reopened' and not director['task_mutated']
    assert director['selected_limits'][task['task_id']] == {'state_bytes': 1_600_000, 'intent_bytes': 1_800_000}
    assert director['ordinary_state_limit'] == director['ordinary_intent_limit'] == 1_000_000
    provider = task_provider()
    assert provider.state_capacity(task, absolute_task.parent) == 1_600_000
    assert provider.MAX_JSON_BYTES == provider.TASK_ENCODING_CUTOVER_BYTES == 1_000_000

    app = record(capacity['runtime_package'])
    app_path = exact(capacity['runtime_package'])
    assert len(app['assets']) == director['runtime_publication']['assets'] == 5
    for asset in app['assets']:
        raw, _ = read_regular(app_path.parent / asset['path'])
        assert len(raw) == asset['bytes'] and sha256(raw).hexdigest() == asset['sha256']
    prior_app_ref = {key: director['app_owner_readback'][key] for key in ('path', 'sha256')}
    prior_app = record(prior_app_ref)
    assert prior_app['unchanged'] and prior_app['task_revision'] == 138 and not director['server_started']
    assert all(row['owner_status'] == 'ok' and not row['mutated']
               for name, row in prior_app['results'].items() if name.startswith('task/'))

    historical = record(WORK / 'round1/installed-historical.json')
    assert historical['retained_family']['status'] == 'historical'
    assert (historical['retained_family']['documents'], historical['retained_family']['reviewed_pages']) == (9, 118)
    assert historical['retained_projector']['code'] == 'delivery_implementation_changed'
    assert historical['retained_formal']['status'] == historical['retained_statement']['status'] == 'current'
    assert historical['retained_statement']['proof'] == 'unverified'
    exact(historical['retained_formal']['record'])
    for key in ('target', 'source', 'export'):
        exact(historical['retained_statement']['statement'][key])

    assert capacity['new_native_processes'] == 0
    qualification_report_ref = evidence(MANAGER / 'g2-task008-qualification-owner-read.json')
    actual_qualification = record(qualification_report_ref)
    assert capacity['actual_prior_runtime_reopen'] == actual_qualification['runtime']
    runtime = record(actual_qualification['runtime'])
    assert runtime == actual_qualification['components']
    for kind, profile_field, q_field in (
        ('native', 'native_profile', 'native_qualification'), ('PDF', 'pdf_profile', 'pdf_qualification')
    ):
        exact(runtime[profile_field])
        preserved = record(runtime[q_field])
        owner = preserved['owner']
        assert owner['binding'] == actual_qualification['qualification_writer']
        assert preserved['status'] == 'passed' and preserved['profile'] == runtime[profile_field]
        scope = retained_scope(owner['binding'], owner['admission'])
        assert exact(runtime[q_field]).is_relative_to(scope)
        assert len(preserved['checks']) == (8 if kind == 'native' else 4)
        assert preserved['checks'] == {name: row['receipt'] for name, row in actual_qualification['observations'][kind].items()}
        for ref in preserved['checks'].values():
            run = record(ref)
            assert run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown']
    selected_range = actual_qualification['selected_range']
    assert (selected_range['first_page'], selected_range['returned'], selected_range['page_count']) == (2, 1, 3)
    for ref in [selected_range['pdf'], *[row[key]['source'] for row in selected_range['pages'] for key in ('text','render')]]:
        exact(ref)
    pdf_profile = record(runtime['pdf_profile'])
    adapter = native_pdf._range_adapter(pdf_profile['range_adapter'])
    assert pdf_profile['range_adapter'] in original['changes'] and adapter.RENDER == pdf_profile['render']
    assert pdf_profile['render'] == {'dpi': 120, 'max_pages': 2048, 'max_page_pixels': 40000000, 'max_range_pages': 32}
    assert pdf_profile['limits'] == native_pdf.LIMITS

    build_report_ref = evidence(MANAGER / 'g2-task008-actual-build-owner-read.json')
    built = record(build_report_ref)
    assert built['separate_qualification'] == actual_qualification['runtime'] and built['full_native_reopen']
    assert built['exact_cli_candidate'] == capacity['actual_prior_built_candidate_reopen']
    assert built['asset_policy_receipt'] == capacity['actual_prior_scoped_asset_reopen']
    marker = capacity['actual_prior_scoped_asset_reopen']
    asset_set = record(marker)
    edition_ref = built['exact_cli_candidate']['record']
    assert built['exact_cli_candidate']['status'] == 'current' and asset_set['owner_record'] == edition_ref
    edition = record(edition_ref)
    assert edition['work_id'] and edition['manifest'] == asset_set['request']
    for ref in (edition['part_results'], edition['manifest'], built['observed_cancelled_run'], built['cancelled_attempt']):
        exact(ref)
    cancelled = record(built['observed_cancelled_run'])
    assert cancelled['status'] == 'cancelled' and cancelled['terminal_reaped'] and cancelled['descendants_terminal']
    for ref in built['observed_cli_steps'].values():
        exact(ref)
    assert built['same_selected_position_2_reused']
    part_receipts = built['checked_parts']
    assert [row['part_id'] for row in part_receipts] == ['part-0001', 'part-0002']
    assert [row['page_count'] for row in part_receipts] == [3, 3]
    for row in part_receipts:
        for item in row.values():
            if isinstance(item, dict):
                exact(item)

    producer = orch['assignments'][built['builder']['assignment']]
    producer_record = orch['results']['qualified-parts-worker-g2-result']
    assert producer['state'] == 'completed' and producer_record['changes'] == [marker]
    assert producer['native_id'] == built['builder']['actor'] and producer['baseline'] == asset_set['baseline']
    provider.orch.observed_changes([marker], task, orch, producer, ROOT, absolute_task.parent)
    provider.orch.result_changes(producer_record, task, orch, producer, ROOT, absolute_task.parent, True, retained=True)
    provider.orch.observed_changes(original['changes'], task, orch, assigned, ROOT, absolute_task.parent)
    assert evidence(absolute_task) == current
    assert inventory(WORK / 'round1') == old
    return {'task': task['task_id'], 'task_revision': task['revision'], 'canonical_task': current,
            'binding': binding, 'input_packet': packet_ref, 'ordered_context': packet['context'], 'role_reads': reads,
            'admitted_work_scope': relative(WORK), 'rejections': rejections, 'round1_inventory': old,
            'prior_adapter_result': result_ref, 'exact_adapter_sources': original['changes'],
            'earlier_installed_tests': evidence(tests), 'earlier_historical_reads': evidence(WORK / 'round1/installed-historical.json'),
            'upstream_capacity': packet['context'][5], 'superseded_round1_pins': changed_round1_pins,
            'state_capacity': provider.state_capacity(task, absolute_task.parent), 'app_runtime_package': capacity['runtime_package'],
            'app_asset_count': len(app['assets']), 'director_r138_app_readback': prior_app_ref,
            'qualification_owner_observation': qualification_report_ref, 'combined_qualification': capacity['actual_prior_runtime_reopen'],
            'checked_qualification_runs': 12, 'actual_selected_pdf_range': {'first': 2, 'returned': 1, 'total': 3},
            'controlled_build_owner_observation': build_report_ref, 'controlled_candidate': edition_ref,
            'controlled_part_pages': [row['page_count'] for row in part_receipts],
            'actual_cancel_run': built['observed_cancelled_run'], 'task_asset_receipt': marker,
            'current_asset_observation_and_retained_result_gates': 'passed', 'new_native_processes': 0}


with patch.object(subprocess, 'Popen', side_effect=AssertionError('A pure reopen attempted to start a process.')):
    print(json.dumps(main(), indent=2, sort_keys=True))
