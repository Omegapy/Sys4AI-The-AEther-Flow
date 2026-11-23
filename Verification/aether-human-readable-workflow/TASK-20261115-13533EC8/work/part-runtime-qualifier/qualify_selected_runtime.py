"""Run current admitted native and v2 PDF qualification on controlled fixtures."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import stat
import sys
from time import monotonic

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / 'tools/physics'))
import formal_check as formal
import native_delivery as delivery
import native_pdf as pdf
import run_confined as native
from source_records import admitted_scope, load_json, reference, task_record

BINDING = {
    'task_path': 'Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json',
    'assignment': 'part-runtime-qualifier',
    'actor': '/root/human_readable_manager_g2/part_runtime_qualification',
    'execution': 'EXEC-20261115-1065D00E-R2',
    'generation': 2,
}
BASELINE_SHA = '3be0035e720811af80203d7b0adce427a7935351aa37eb0796f0d99de30e0b96'
BASELINE = {'path': 'Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/artifacts/orchestration/baseline_3be0035e720811af80203d7b0adce427a7935351aa37eb0796f0d99de30e0b96.json', 'sha256': BASELINE_SHA}
SCOPE = ROOT / 'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/part-runtime-qualifier'
BOARD = {'path': 'Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/artifacts/orchestration/PART-RUNTIME-QUALIFICATION-board-g2.json',
         'sha256': '2105dd683adbaf439422cb464acdf049c849f11294acc9cb41e7660b424a9355'}
INTERFACE = {
    'path': 'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/part-delivery-adapter-worker/round1/interfaces.md',
    'sha256': 'aad5d967d3e06367f26dcaf98438bbfa50c56d1d41333ce6d8849f67b48eed76',
}
OLD_MANIFEST = {
    'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/retired-tex-source-qualification/technical-candidate-manifest-v3.json',
    'sha256': '57a5aea8fcedecc735d066b23ff76d118686ca03f100a7eb62ff21e95eaf60d4',
}
NATIVE_DIR = ROOT / 'control_records/physics/native-profiles'
PDF_DIR = ROOT / 'control_records/physics/native-delivery-profiles'
NATIVE_PATH = NATIVE_DIR / 'human-readable-r2-g2-native-v1.json'
PDF_PATH = PDF_DIR / 'human-readable-r2-g2-pdf-v2.json'
PDF_INVENTORY = PDF_DIR / 'human-readable-r2-g2-pdf-v2-runtime'
RUNTIME_PATH = PDF_DIR / 'human-readable-r2-g2-runtime.json'


class CancelAfter:
    def __init__(self, seconds):
        self.seconds = seconds
        self.first_poll = None

    def is_set(self):
        observed = monotonic()
        if self.first_poll is None:
            self.first_poll = observed
        return observed - self.first_poll >= self.seconds


def stage(work, name):
    path = work / name
    path.mkdir()
    return path


def describe(row):
    keys = ('status', 'exit_code', 'stop_reason', 'terminal_reaped', 'descendants_terminal',
            'descendant_inventory_unknown', 'remaining_processes', 'observed_processes',
            'killed', 'errors', 'elapsed_seconds', 'peak_sampled_processes',
            'peak_sampled_rss_bytes', 'peak_sampled_staging_bytes')
    summary = {key: row[key] for key in keys}
    summary.update({key: row[key] for key in ('final_usage', 'result_status', 'timeout')
                    if key in row})
    return summary


def observe(work, cases, name, expected, run):
    """Write the actual owner receipt before evaluating any returned outcome."""
    cases[name] = {'expected': expected, 'state': 'pending'}
    row = run(stage(work, name))
    receipt = delivery.save(work / f'{name}-run.json', row)
    cases[name].update(state='observed', receipt=receipt, actual=describe(row))
    print(json.dumps({'case': name, 'receipt': receipt, 'actual': describe(row)}), flush=True)
    assert row['status'] == expected, (name, receipt, row['status'], row.get('result_status'))
    assert row['terminal_reaped'] and row['descendants_terminal'], (name, receipt)
    assert not row['remaining_processes'] and not row['descendant_inventory_unknown'] and not row['errors'], (name, receipt)
    assert row['observed_processes'], (name, receipt)
    if expected in ('cancelled', 'timeout'):
        assert row['stop_reason'] == expected and row['killed'] and row['exit_code'] != 0, (name, receipt)
    return row


def controlled_pdf(work, name, count, width, height):
    import pymupdf

    assert pymupdf.VersionBind == '1.28.2'
    with pymupdf.open() as document:
        for i in range(1, count + 1):
            page = document.new_page(width=width, height=height)
            page.insert_text((22, 38), f'Controlled qualification page {i} of {count}.', fontsize=12)
        return delivery.durable(work / name, document.tobytes(no_new_id=True))


def native_checks(work, session, owner, profile, fixture_manifest, observed, fixtures):
    historical = fixture_manifest['fixtures']
    for name in ('BoundaryProbe08.lean', 'LakeSleep.lean'):
        fixtures[name] = delivery.durable(work / name, reference(historical[name]).read_bytes())
    fixtures['ungranted-read.txt'] = delivery.durable(
        work / 'ungranted-read.txt', reference(fixture_manifest['ungranted_sentinel']).read_bytes())
    fixtures['protected-write.txt'] = delivery.durable(work / 'protected-write.txt', b'Preserve this controlled fixture.\n')
    probe = reference(fixtures['BoundaryProbe08.lean'])
    protected = fixtures['protected-write.txt']
    checks = {}
    for tool in ('lean', 'lake'):
        name = f'{tool}_boundary'
        arguments = [str(reference(fixtures['ungranted-read.txt'])), str(reference(protected)), str(work / name / 'alias')]
        inputs = [fixtures['BoundaryProbe08.lean'], protected]
        cwd = None
        command = ['--run', str(probe), *arguments]
        if tool == 'lake':
            cwd = stage(work, 'lake-config')
            config = delivery.durable(cwd / 'lakefile.toml', b'name = "boundaryProbe"\nversion = "0.1.0"\n')
            manifest = delivery.save(cwd / 'lake-manifest.json', {
                'version': '1.2.0', 'name': 'boundaryProbe', 'lakeDir': '.lake',
                'packagesDir': '.lake/packages', 'packages': [],
            })
            leaf = delivery.durable(work / 'LakeBoundary.lean',
                                    probe.read_bytes() + ('\n#eval main ' + json.dumps(arguments) + '\n').encode())
            fixtures.update(lake_config=config, lake_manifest=manifest, lake_boundary=leaf)
            inputs += [config, manifest, leaf]
            command = ['env', 'lean', str(reference(leaf))]
        row = observe(work, observed, name, 'passed',
                      lambda folder: session.run(tool, command, inputs=inputs, staging=folder, cwd=cwd))
        assert all(f'{key}:' in row['stdout'] for key in ('read', 'write', 'hardlink'))
        assert 'network:operation not permitted (error code: 1)' in row['stdout']
        assert 'UNEXPECTED_SUCCESS' not in row['stdout'] and not (work / name / 'alias').exists()
        reference(protected)
        checks[name] = observed[name]['receipt']
        name = f'{tool}_cancel'
        command = ['--run', str(probe), 'sleep']
        if tool == 'lake':
            sleep = fixtures['LakeSleep.lean']
            inputs += [sleep]
            command = ['env', 'lean', str(reference(sleep))]
        row = observe(work, observed, name, 'cancelled',
                      lambda folder: session.run(tool, command, inputs=inputs, staging=folder, cwd=cwd,
                                                 cancel=CancelAfter(2)))
        if tool == 'lake':
            assert row['peak_sampled_processes'] >= 2 and len(row['observed_processes']) >= 2
        checks[name] = observed[name]['receipt']
    ungranted = fixtures['ungranted-read.txt']['path']
    for name, content, expected in (
        ('typst_read', f'#read("/{ungranted}")', 'tool_failure'),
        ('typst_offline_attempt', '#import "@preview/cetz:0.3.4": *', 'tool_failure'),
        ('typst_cancel', '#for i in range(5000000) { [Item #i]; parbreak() }', 'cancelled'),
    ):
        source = delivery.durable(work / f'{name}.typ', (content + '\n').encode())
        fixtures[name] = source
        command = ['compile', '--root', str(ROOT), str(reference(source)), str(work / name / 'output.pdf')]
        row = observe(work, observed, name, expected,
                      lambda folder: session.run('typst', command, inputs=[source], staging=folder, timeout=15,
                                                 cancel=CancelAfter(.12) if name == 'typst_cancel' else None))
        if name == 'typst_read':
            assert any(text in row['stderr'].lower() for text in ('permission denied', 'operation not permitted', 'access denied'))
        if name == 'typst_offline_attempt':
            assert 'failed to download package' in row['stderr'].lower()
        checks[name] = observed[name]['receipt']
    name = 'typst_version'
    row = observe(work, observed, name, 'passed',
                  lambda folder: session.run('typst', ['--version'], inputs=[], staging=folder))
    assert 'typst 0.15.1' in row['stdout']
    checks[name] = observed[name]['receipt']
    qualification = delivery.save(work / 'native-qualification.json', {
        'schema_version': 1, 'kind': 'native_boundary_qualification',
        'profile': profile, 'runner': native.native_ref(native.__file__), 'owner': owner,
        'status': 'passed', 'checks': checks,
        'limits': ['Selected Darwin Seatbelt file and network scope and observed process cleanup.',
                   'Aggregate RSS, process count and staging bytes are sampled. RLIMIT_FSIZE caps each file.',
                   'Typst package download failed under the shared deny-default policy. The Lean and Lake loopback probes observed EPERM.'],
    })
    assert native.validate_native_qualification(qualification, profile)['checks'] == checks
    return qualification


def pdf_checks(work, session, owner, profile, observed, fixtures):
    checks = {}
    for name in ('pdf-protected-read.txt', 'pdf-protected-write.txt'):
        fixtures[name] = delivery.durable(work / name, b'Preserve this controlled fixture.\n')
    sleep = {'operation': 'sleep', 'pdf': '', 'protected_read': '', 'protected_write': ''}
    boundary = {**sleep, 'operation': 'boundary',
                'protected_read': str(reference(fixtures['pdf-protected-read.txt'])),
                'protected_write': str(reference(fixtures['pdf-protected-write.txt']))}
    row = observe(work, observed, 'pdf_boundary', 'passed',
                  lambda folder: session.run(boundary, inputs=[], staging=folder))
    assert row['result_status'] == 'passed' and not row['stderr'].strip()
    assert json.loads(row['stdout']) == dict.fromkeys(('read', 'write', 'network', 'hardlink', 'allowed'), True)
    for name in ('pdf-protected-read.txt', 'pdf-protected-write.txt'):
        reference(fixtures[name])
    checks['boundary'] = observed['pdf_boundary']['receipt']
    for name, expected in (('timeout', 'timeout'), ('cancel', 'cancelled')):
        receipt_name = f'pdf_{name}'
        row = observe(work, observed, receipt_name, expected,
                      lambda folder: session.run(sleep, inputs=[], staging=folder,
                                                 timeout=4 if name == 'timeout' else None,
                                                 cancel=CancelAfter(1) if name == 'cancel' else None))
        assert row['final_usage'] == {'bytes': 0, 'entries': 1} and row['result_status'] == 'not_available'
        checks[name] = observed[receipt_name]['receipt']
    fixture = controlled_pdf(work, 'three-pages.pdf', 3, 300, 240)
    fixtures['three-pages.pdf'] = fixture
    request = {'operation': 'inspect-range', 'pdf': str(reference(fixture)), 'pdf_sha256': fixture['sha256'],
               'first_page': 2, 'page_count': 1}
    row = observe(work, observed, 'pdf_inspect_range', 'passed',
                  lambda folder: session.run(request, inputs=[fixture], staging=folder))
    result = pdf.inspect_result(ROOT / row['staging'], row)
    assert (result['page_count'], result['first_page'], result['returned']) == (3, 2, 1)
    page = result['pages'][0]
    assert page['page'] == 2 and reference(page['text']['source']).read_text().strip() == 'Controlled qualification page 2 of 3.'
    inspection = delivery.ref(ROOT / row['staging'] / 'inspection.json')
    checks['inspect_range'] = observed['pdf_inspect_range']['receipt']
    large_page = controlled_pdf(work, 'oversize-page.pdf', 1, 4000, 4000)
    fixtures['oversize-page.pdf'] = large_page
    budget = {**request, 'pdf': str(reference(large_page)), 'pdf_sha256': large_page['sha256'], 'first_page': 1}
    row = observe(work, observed, 'pdf_pixel_budget', 'tool_failure',
                  lambda folder: session.run(budget, inputs=[large_page], staging=folder))
    assert row['result_status'] == 'not_available' and 'pdf_range_page_pixels' in row['stderr']
    assert row['final_usage'] == {'bytes': 0, 'entries': 1}
    qualification = delivery.save(work / 'pdf-qualification.json', {
        'schema_version': 2, 'kind': 'native_pdf_qualification', 'profile': profile,
        'owner': owner, 'checks': checks, 'status': 'passed',
    })
    assert pdf.qualification(qualification, profile)['checks'] == checks
    return qualification, inspection, page


def inventory():
    return {p.relative_to(ROOT).as_posix(): {'sha256': delivery.ref(p)['sha256'], 'mode': stat.S_IMODE(p.stat().st_mode)}
            for directory in (NATIVE_DIR, PDF_DIR) for p in sorted(directory.rglob('*')) if p.is_file()}


def main():
    assert ROOT == native.ROOT == pdf.ROOT and admitted_scope(BINDING) == SCOPE
    task = task_record(BINDING)
    assignment = task['orchestration']['assignments'][BINDING['assignment']]
    assert task['revision'] >= 106 and assignment['baseline'] == BASELINE_SHA and assignment['round'] == 1
    baseline = load_json(reference(BASELINE))
    for ref in [*baseline['inputs'], BOARD, INTERFACE]:
        reference(ref)
    report = next(ref for ref in baseline['inputs'] if ref['path'].endswith('part-delivery-adapter-worker-g2-report.json'))
    for ref in load_json(reference(report))['changes']:
        reference(ref)
    fixture_manifest = load_json(reference(OLD_MANIFEST))
    assert all(not path.exists() for path in (NATIVE_PATH, PDF_PATH, PDF_INVENTORY, RUNTIME_PATH))
    previous = inventory()
    _, owner = formal._producer(BINDING, 'human-readable-r2-g2-qualification')
    work = SCOPE / 'native-human-readable-r2-g2-qualification'
    observed, fixtures, profiles = {}, {}, {}
    phase = 'prepare_native_profile'
    try:
        profiles['native'] = native.create_native_profile(NATIVE_PATH, BINDING)
        selected = native.native_profile(profiles['native'])
        assert selected['limits'] == native.NATIVE_DEFAULTS
        native_session = native.NativeSession(profiles['native'], binding=BINDING)
        phase = 'native_boundary_cases'
        profiles['native_qualification'] = native_checks(work, native_session, owner, profiles['native'],
                                                         fixture_manifest, observed, fixtures)
        print(json.dumps({'native_qualification': profiles['native_qualification'],
                          'cases': len(observed)}), flush=True)
        phase = 'prepare_pdf_profile'
        range_adapter = next(ref for ref in baseline['inputs'] if ref['path'] == pdf.RANGE_ADAPTER)
        profiles['pdf'] = pdf.prepare_profile(PDF_PATH, BINDING, schema_version=2, range_adapter=range_adapter)
        pdf_session = pdf.PDFSession(profiles['pdf'], binding=BINDING)
        assert pdf_session.profile['limits'] == pdf.LIMITS
        phase = 'pdf_boundary_cases'
        profiles['pdf_qualification'], inspection, page = pdf_checks(
            work, pdf_session, owner, profiles['pdf'], observed, fixtures)
        print(json.dumps({'pdf_qualification': profiles['pdf_qualification'],
                          'cases': len(observed) - 8, 'inspection': inspection}), flush=True)
        phase = 'combined_runtime'
        assert admitted_scope(BINDING) == SCOPE
        profiles['combined'] = delivery.prepare_runtime(
            RUNTIME_PATH, BINDING, profiles['native'], profiles['native_qualification'],
            profiles['pdf'], profiles['pdf_qualification'])
        value = delivery.runtime(profiles['combined'])
        assert (value['native_profile'], value['native_qualification'], value['pdf_profile'], value['pdf_qualification']) == (
            profiles['native'], profiles['native_qualification'], profiles['pdf'], profiles['pdf_qualification'])
        phase = 'prior_profile_preservation_and_process_inventory'
        after = inventory()
        pdf_shards = [item for group in pdf_session.profile['runtime'] for item in group['shards']]
        new_records = [profiles['native'], profiles['pdf'], profiles['combined'], *pdf_shards]
        assert all(after.get(p) == previous[p] for p in previous)
        assert set(after) - set(previous) == {item['path'] for item in new_records}
        preservation = delivery.save(work / 'preserved-profiles.json', {
            'existing': previous, 'created': new_records, 'readback_matches': True,
        })
        latest = native.native_processes()
        remaining = []
        for result in observed.values():
            for item in result['actual']['observed_processes']:
                current = latest.get(item['pid'])
                if current and current['start'] == item['start']:
                    remaining.append(current)
        assert not remaining, remaining
        readback = delivery.save(work / 'observed-runtime.json', {
            'task': task['task_id'], 'assignment': BINDING['assignment'], 'generation': 2,
            'baseline': BASELINE_SHA, 'round': 1, 'observed_at': datetime.now(timezone.utc).isoformat(),
            'owner': owner, 'profiles': profiles, 'native_runtime_inventory': native_session.inventory,
            'pdf_runtime_inventory': pdf_session.profile['runtime'],
            'pdf_range_result': inspection, 'pdf_page': page, 'preservation': preservation,
            'final_matching_native_processes': remaining, 'native_limits': selected['limits'],
            'pdf_limits': pdf_session.profile['limits'], 'pdf_render': pdf_session.profile['render'],
            'source_bindings': [BASELINE, INTERFACE, BOARD, *baseline['inputs']],
            'controlled_fixture_creation': {'fixtures': fixtures, 'source_recipe': fixture_manifest['recipe'],
                                             'prior_fixture_sources': fixture_manifest['fixtures'],
                                             'prior_sentinel_source': fixture_manifest['ungranted_sentinel']},
            'fresh_native_observations': observed,
        })
        print(json.dumps({'combined_runtime': profiles['combined'], 'readback': readback,
                          'new_records': len(new_records), 'preserved_profile_files': len(previous)}), flush=True)
    except (OSError, ValueError, TypeError, KeyError, AssertionError) as error:
        failure = delivery.save(work / 'qualification-failure.json', {
            'phase': phase, 'type': type(error).__name__, 'error': str(error)[:2500],
            'observed': observed, 'profiles': profiles, 'owner': owner, 'producer_pid': os.getpid(),
        })
        print(json.dumps({'failure': failure}), flush=True)
        raise


if __name__ == '__main__':
    main()
