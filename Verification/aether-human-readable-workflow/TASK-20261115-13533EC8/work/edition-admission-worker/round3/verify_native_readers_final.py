"""Check exact retained readers and the current static pins without native execution."""
from contextlib import nullcontext
import hashlib
import json
from pathlib import Path
import sys
from types import ModuleType
from unittest.mock import patch

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
PHYSICS = ROOT / 'tools/physics'
STAGED = HERE / 'staged/tools/physics'
DIAGNOSIS = HERE.parents[2] / 'manager/g2-task007-native-reader-revalidation.json'
TARGETS = ('run_confined', 'native_pdf')
RETAINED_TEST = 'tests/physics/test_changed_research_adapter.py'
RETAINED_TEST_SHA = '821c4a909b287c75ec6ca323b38bebf019b973570c71f74c7887513552cfa368'
RETAINED_TEST_ARCHIVE = (
    'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/'
    'work/edition-records-worker/preimages/' + RETAINED_TEST
)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def ref(path):
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': digest(path.read_bytes())}


def check_ref(row):
    assert ref(ROOT / row['path']) == row
    return ROOT / row['path']


def data(path):
    return json.loads(path.read_bytes())


def static_file(label, value, mode):
    path = HERE / f'{mode}-{label}.json'
    raw = (json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode()
    if path.exists():
        assert path.read_bytes() == raw
    else:
        with path.open('xb') as handle:
            handle.write(raw)
    return ref(path)


def denied(action, diagnostic):
    try:
        action()
    except (OSError, ValueError) as exc:
        assert str(exc) == diagnostic, (diagnostic, str(exc))
    else:
        raise AssertionError(f'Reader admitted {diagnostic}')
    return diagnostic


def load_bound(name):
    path = PHYSICS / (name + '.py')
    assert name not in sys.modules
    module = ModuleType(name)
    module.__file__ = str(path)
    sys.modules[name] = module
    exec(compile(path.read_bytes(), str(path), 'exec', dont_inherit=True), module.__dict__)
    return module


def formal_read(formal, inventory, sources, mode, archive):
    first = inventory['calls'][0]
    receipt, statement = first['receipt'], first['exports'][0]
    expected_failure = {
        'staged': 'changed_reference:' + RETAINED_TEST,
        'owner-staged': 'changed_reference:' + RETAINED_TEST,
        'staged-combined': 'changed_reference:tools/physics/source_records.py',
    }.get(mode)
    if expected_failure is not None:
        return {'status': 'blocked', 'record': receipt,
                'code': denied(lambda: formal.validate_record(receipt), expected_failure)}

    record = formal.validate_record(receipt)
    print('Exact retained formal record reopened', file=sys.stderr, flush=True)
    declaration = formal.validate_statement(statement)
    print('Exact retained statement reopened', file=sys.stderr, flush=True)
    assert record['status'] == 'current' and record['record'] == receipt, record
    assert declaration['status'] == 'current' and declaration['statement'] == statement, declaration
    assert declaration['proof'] == 'unverified'
    old_source = dict(sources['source_records'], sha256=archive['sha256'])
    ordinary = denied(lambda: formal._formal_reference(old_source),
                      'changed_reference:tools/physics/source_records.py')
    archive_only = (archive['path'],)
    with formal._retained_read(receipt):
        assert formal._formal_reference(old_source, ('tools/physics',)) == check_ref(archive)
        current_source = sources['source_records']
        normal_reference = formal.reference

        def changed_live_source(ref, reads=None):
            if ref == current_source:
                raise formal.RecordError('changed_reference:' + current_source['path'])
            return normal_reference(ref, reads)

        with patch.object(formal, 'reference', side_effect=changed_live_source):
            current_changed = denied(lambda: formal._formal_reference(old_source),
                                     'changed_reference:tools/physics/source_records.py')
        denied_scope = denied(lambda: formal._formal_reference(old_source, archive_only),
                              'reference_read_scope')
        invalid_digest = denied(lambda: formal._formal_reference(dict(old_source, sha256='0' * 64)),
                                'changed_reference:tools/physics/source_records.py')
        protected = formal._trusted_references([old_source], ('tools/physics',))
        assert old_source in protected and archive in protected
        overlapping = denied(
            lambda: formal._exclude_trusted_writes({'fit': {'writes': [archive['path']]}}, protected),
            'formal_trusted_write_overlap')
    return {'status': 'read', 'record': record, 'statement': declaration,
            'rejections': {'ordinary_archive': ordinary, 'logical_scope': denied_scope,
                           'changed_archive_identity': invalid_digest, 'changed_live_owner': current_changed,
                           'archive_write_overlap': overlapping}}


def run(mode):
    diagnosis = data(DIAGNOSIS)
    sys.path.insert(0, str(PHYSICS))
    stage = HERE / 'owner-staged/tools/physics' if mode in ('owner-staged', 'owner-formal') else STAGED
    selected = {PHYSICS / (name + '.py'): stage / (name + '.py') for name in TARGETS}
    if mode in ('staged-combined', 'staged-formal', 'owner-formal'):
        selected[PHYSICS / 'retained_evidence.py'] = HERE / 'test-operand-staged/tools/physics/retained_evidence.py'
    if mode == 'staged-formal':
        selected[PHYSICS / 'formal_check.py'] = HERE / 'formal-operand-staged/tools/physics/formal_check.py'
    if mode == 'owner-formal':
        selected[PHYSICS / 'formal_check.py'] = HERE / 'formal-owner-staged/tools/physics/formal_check.py'
    original_open = Path.open

    def exact_overlay(path, *args, **kwargs):
        reference_mode = args[0] if args else kwargs.get('mode', 'r')
        if path.is_absolute() and path in selected:
            assert reference_mode in ('r', 'rb'), (path, reference_mode)
            return original_open(selected[path], *args, **kwargs)
        return original_open(path, *args, **kwargs)

    view = patch.object(Path, 'open', exact_overlay) if mode != 'live' else nullcontext()
    with view, patch('subprocess.Popen', side_effect=AssertionError('Reader started a subprocess')):
        if mode in ('staged-combined', 'staged-formal', 'owner-formal'):
            load_bound('retained_evidence')
        runner, pdf = map(load_bound, TARGETS)
        if mode in ('staged-formal', 'owner-formal'):
            load_bound('formal_check')
        import formal_check
        import native_delivery
        import retained_evidence
        import validate_delivery

        live_sources = {name: ref(PHYSICS / (name + '.py')) for name in (*TARGETS, 'source_records')}
        assert runner._SOURCE_RECORDS_SHA256 == live_sources['source_records']['sha256']
        assert runner._RUNNER_SOURCE_SHA256 == live_sources['run_confined']['sha256']
        assert runner.native_ref(runner.__file__) == pdf.RUNNER == live_sources['run_confined']
        original_source = diagnosis['sources']['archived_source']
        assert retained_evidence.retained_source(runner._RETAINED_SOURCE_RECORDS) == check_ref(original_source)
        original_test = {'path': RETAINED_TEST_ARCHIVE, 'sha256': RETAINED_TEST_SHA}
        check_ref(original_test)
        for operand in (retained_evidence, formal_check):
            live_sources[operand.__name__] = ref(Path(operand.__file__))

        prior = diagnosis['retained_family']
        manifest, record = map(check_ref, (prior['manifest'], prior['record']))
        explicit = validate_delivery.freshness(manifest, prior['binding'], checkpoint='final_delivery',
                                              record_path=record)
        from_pointer = validate_delivery.freshness(manifest, prior['binding'], checkpoint='final_delivery')
        assert explicit == from_pointer, (explicit, from_pointer)
        assert (explicit['status'], explicit['documents'], explicit['reviewed_pages']) == ('historical', 9, 118), explicit
        assert explicit['record'] == prior['record'] and explicit['current_qualification'] is False
        assert explicit['write_lease'] is False

        projector_manifest = ROOT / 'Research/Problems/observer-rest-projector/migration-v2/research-manifest.json'
        projector = data(projector_manifest)['documents'][0]['delivery']
        native_manifest, native_record = map(check_ref, (projector['manifest'], projector['record']))
        projector_state = validate_delivery.freshness(native_manifest, data(native_record)['owner'],
                                                     checkpoint='final_delivery', record_path=native_record)
        assert projector_state['status'] == 'stale_or_blocked', projector_state
        assert projector_state['code'] == 'delivery_implementation_changed', projector_state

        inventory_ref = diagnosis['sources']['retained_formal_inventory']
        inventory = data(check_ref(inventory_ref))
        proof_profile_ref = inventory['profiles'][0]
        archived_profile = data(check_ref(proof_profile_ref))
        retained_runner = inventory['operative_runner']
        assert runner._validate_profile(proof_profile_ref, retained_runner) == archived_profile
        changed_pair = static_file('mismatched-historical-pair',
                                   dict(archived_profile, source_records=live_sources['source_records']), mode)
        mixed = denied(lambda: runner._validate_profile(changed_pair, retained_runner), 'native_owner_changed')
        wrong = denied(lambda: runner._validate_profile(proof_profile_ref, retained_evidence.PRE_CLEANUP_RUNNER),
                       'native_owner_changed')

        runtime_ref = ROOT / 'control_records/physics/native-delivery-profiles/delivery-cleanup-60s-v1.json'
        prior_runtime = data(runtime_ref)
        native_ref = prior_runtime['native_profile']
        prior_native = data(check_ref(native_ref))
        retired = denied(lambda: runner.native_profile(native_ref), 'native_owner_changed')
        retired_qualification = denied(
            lambda: runner.validate_native_qualification(prior_runtime['native_qualification'], native_ref),
            'native_boundary_unqualified')
        retired_pdf = denied(lambda: pdf.profile(prior_runtime['pdf_profile'], inventory=False),
                             'pdf_profile_source_changed')
        retired_production = denied(
            lambda: native_delivery.runtime(ref(runtime_ref)), 'native_owner_changed')
        prior_pdf = data(check_ref(prior_runtime['pdf_profile']))
        new_native = static_file('native-profile-static-only',
                                 dict(prior_native, runner=live_sources['run_confined'],
                                      source_records=live_sources['source_records']), mode)
        assert runner.native_profile(new_native)['runner'] == live_sources['run_confined']
        new_pdf = static_file('pdf-profile-static-only',
                              dict(prior_pdf, runner=pdf.RUNNER, adapter=live_sources['native_pdf']), mode)
        assert pdf.profile(new_pdf, inventory=False)['adapter'] == live_sources['native_pdf']
        range_profile = dict(prior_pdf, schema_version=2, runner=pdf.RUNNER)
        range_ref = 'range_adapter' if mode in ('owner-staged', 'owner-formal', 'live') else 'adapter'
        missing_pdf_owner = None
        if range_ref == 'range_adapter':
            assert pdf.ADAPTER == live_sources['native_pdf']
            range_profile['adapter'] = pdf.ADAPTER
            wrong_core = static_file('wrong-pdf-owner',
                                     dict(range_profile, adapter=live_sources['source_records']), mode)
            missing_pdf_owner = denied(lambda: pdf.profile(wrong_core), 'pdf_range_profile_binding')
        wrong_range = static_file('wrong-range-profile',
                                  dict(range_profile, **{range_ref: live_sources['source_records']}), mode)
        only_fixed_range = denied(lambda: pdf.profile(wrong_range), 'pdf_range_adapter_binding')
        if not (ROOT / pdf.RANGE_ADAPTER).exists():
            future = static_file('unavailable-range-profile',
                                 dict(range_profile, **{range_ref: {'path': pdf.RANGE_ADAPTER,
                                                                   'sha256': '0' * 64}}), mode)
            missing_range = denied(lambda: pdf.profile(future), 'pdf_range_unavailable')
        else:
            raise AssertionError('Range implementation is outside this corrective work')
        formal = formal_read(formal_check, inventory, live_sources, mode, original_source)
        return {'mode': mode, 'sources': live_sources, 'retained_family': explicit,
                'retained_projector': projector_state, 'retained_formal': formal,
                'formal_inventory': inventory_ref, 'archived_formal_profile': proof_profile_ref,
                'archived_source': original_source, 'archived_test': original_test,
                'static_native_profile': new_native, 'static_pdf_profile': new_pdf,
                'rejections': {'mixed_archived_source': mixed, 'wrong_archived_runner': wrong,
                               'cleanup_native_profile': retired, 'cleanup_pdf_profile': retired_pdf,
                               'cleanup_qualification': retired_qualification,
                               'cleanup_production_runtime': retired_production,
                               'wrong_range_origin': only_fixed_range, 'missing_range_owner': missing_range,
                               'wrong_pdf_owner': missing_pdf_owner},
                'native_processes': 0, 'current_runtime_qualification': False}


if __name__ == '__main__':
    assert len(sys.argv) == 2 and sys.argv[1] in ('staged', 'staged-combined', 'staged-formal',
                                               'owner-staged', 'owner-formal', 'live')
    print(json.dumps(run(sys.argv[1]), indent=2, ensure_ascii=False))
