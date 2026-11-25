"""Run the existing admitted native and PDF qualification cases on new profiles."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import stat
import sys
from time import monotonic
from uuid import uuid4


sys.path.insert(0, str(Path.cwd() / 'tools/physics'))
import formal_check as formal
import native_delivery as delivery
import native_pdf as pdf
import run_confined as native
from source_records import ROOT, admitted_scope, load_json, reference


class CancelAfter:
    def __init__(self, seconds):
        self.seconds = seconds
        self.started = None

    def is_set(self):
        seen = monotonic()
        if self.started is None:
            self.started = seen
        return seen - self.started >= self.seconds


def marker(work, name, data):
    path = work / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return delivery.durable(path, data)


def keep(work, name, value):
    return marker(work, f'{name}.json', delivery.encoded(value))


def stage(work, name):
    path = work / name
    path.mkdir()
    return path


def observed(session, work, name, tool, args, *, inputs, expected, **options):
    row = session.run(tool, args, inputs=inputs, staging=stage(work, name), **options)
    receipt = keep(work, f'{name}-run', row)
    print(json.dumps({'case': name, 'record': receipt, 'elapsed': row['elapsed_seconds'], 'status': row['status']}), flush=True)
    assert row['status'] == expected and row['terminal_reaped'] and row['descendants_terminal'], receipt
    assert not row['remaining_processes'] and not row['errors'] and not row['descendant_inventory_unknown'], receipt
    return receipt


def boundary(work, binding, profile, session, inputs, retained_sentinel):
    _, owner = formal._producer(binding, 'native-only-boundary-owner-v1')
    checks = {}
    probe = reference(inputs['BoundaryProbe08.lean'])
    protected = marker(work, 'protected-write.txt', b'preserve this fixture\n')
    for tool in ('lean', 'lake'):
        config = stage(work, f'config-{tool}')
        configuration = [marker(config, 'lakefile.toml', b'name = "boundaryProbe"\nversion = "0.1.0"\n'),
                         keep(config, 'lake-manifest', {'version': '1.2.0', 'name': 'boundaryProbe', 'lakeDir': '.lake',
                                                       'packagesDir': '.lake/packages', 'packages': []})]
        leaf = work / f'{tool}_boundary'
        args = [str(retained_sentinel), str(reference(protected)), str(leaf/'alias')]
        files = [inputs['BoundaryProbe08.lean'], *configuration, protected]
        command = ['--run', str(probe), *args]
        if tool == 'lake':
            source = marker(work, 'LakeBoundary.lean', probe.read_bytes()+('\n#eval main '+json.dumps(args)+'\n').encode())
            command = ['env', 'lean', str(reference(source))]
            files.append(source)
        cwd = config if tool == 'lake' else None
        key = f'{tool}_boundary'
        checks[key] = observed(session, work, key, tool, command, inputs=files, expected='passed', cwd=cwd)
        command = ['--run', str(probe), 'sleep']
        if tool == 'lake':
            sleep = inputs['LakeSleep.lean']; files.append(sleep)
            command = ['env', 'lean', str(reference(sleep))]
        key = f'{tool}_cancel'
        checks[key] = observed(session, work, key, tool, command, inputs=files, expected='cancelled', cwd=cwd, cancel=CancelAfter(2))
    cases = [
        ('read', f'#read("/{retained_sentinel.relative_to(ROOT)}")', 'tool_failure'),
        ('offline_attempt', '#import "@preview/cetz:0.3.4": *', 'tool_failure'),
        ('cancel', '#for i in range(5000000) { [Item #i]; parbreak() }', 'cancelled'),
    ]
    for case, text, expected in cases:
        key = f'typst_{case}'
        source = marker(work, f'{key}.typ', text.encode())
        command = ['compile', '--root', str(ROOT), str(reference(source)), str(work/key/'output.pdf')]
        checks[key] = observed(session, work, key, 'typst', command, inputs=[source], expected=expected,
                               timeout=15, cancel=CancelAfter(.03) if case == 'cancel' else None)
    checks['typst_version'] = observed(session, work, 'typst_version', 'typst', ['--version'], inputs=[], expected='passed')
    reference(protected)
    q = keep(work, 'boundary-qualification', {'schema_version':1, 'kind':'native_boundary_qualification',
             'profile':profile, 'runner':native.native_ref(native.__file__), 'status':'passed', 'checks':checks,
             'limits':['Exact selected Darwin native scope, actual terminal/reap evidence and no default network access. RSS, processes and aggregate output are sampled.'],
             'owner':owner})
    assert native.validate_native_qualification(q, profile)['checks'] == checks
    return q


def imports(work, binding, profile, session, fixtures, boundary_ref):
    common = {'binding':binding, 'profile':profile, 'qualification':None, 'session':session}
    source = fixtures['NativeImportProbe.lean']; other = fixtures['NativeImportControl.lean']
    source_root = str(reference(source).parent.relative_to(ROOT))
    first = formal.compile_module(**common, source=source, module='NativeImportProbe', source_root=source_root,
                                  tag='native-only-import-probe-v1')
    control = formal.compile_module(**common, source=other, module='NativeImportControl', source_root=source_root,
                                    tag='native-only-import-control-v1', imports=[first])
    export = formal.export_module(**common, compiled=first, selected=['NativeImportProbe.reflexive'],
                                  tag='native-only-import-export-v1', qualification_only=True)
    replay = formal.replay_module(**common, compiled=first, tag='native-only-import-replay-v1')
    compilation = load_json(reference(first))
    runtime = native.native_profile(profile)
    q = keep(work,'import-qualification', {'schema_version':1, 'kind':'trusted_import_qualification', 'owner':compilation['owner'],
        'profile':profile, 'boundary':boundary_ref, 'exporter':native.native_ref(ROOT/formal.EXPORTER_PATH),
        'rechecker':runtime['tools']['leanchecker'], 'source':source, 'compilation':first, 'control_run':control,
        'export_run':export, 'replay_run':replay,
        'markers':['CANDIDATE_INITIALIZER_EXECUTED','CANDIDATE_EXTENSION_INITIALIZED','CANDIDATE_EXTENSION_IMPORTED'],
        'load_mode':'initializers-off-extensions-off-plugins-empty-trust-0',
        'limitations':['Engineering import qualification, separate from every scientific proof.']})
    assert formal._import_qualification(q, {'profile':profile,'qualification':boundary_ref,
                                            'toolchain':native.NATIVE_SELECTION})['owner'] == compilation['owner']
    return q


def qualify_pdf(work, binding, profile, fixture):
    session = pdf.PDFSession(profile, binding=binding)
    _, owner = formal._producer(binding, 'native-only-pdf-owner-v1')
    cases = {}
    secrets = [marker(work, 'pdf-protected-read.txt', b'qualification fixture\n'),
               marker(work, 'pdf-protected-write.txt', b'preserve\n')]
    for name, expected in (('boundary','passed'), ('timeout','timeout'), ('cancel','cancelled'), ('inspect','passed')):
        path = stage(work, f'pdf-{name}')
        request = {'operation':'sleep', 'pdf':'', 'protected_read':'', 'protected_write':''}
        inputs = []
        if name == 'boundary':
            request.update(operation='boundary', protected_read=str(reference(secrets[0])), protected_write=str(reference(secrets[1])))
        if name == 'inspect':
            request.update(operation='inspect', pdf=str(reference(fixture)))
            inputs = [fixture]
        row = session.run(request, inputs=inputs, staging=path, timeout=.3 if name == 'timeout' else 300,
                          cancel=CancelAfter(.3) if name == 'cancel' else None)
        cases[name] = keep(work, f'pdf-{name}-run', row)
        assert row['status'] == expected and row['terminal_reaped'] and row['descendants_terminal'], cases[name]
        assert not row['remaining_processes'] and not row['errors'] and not row['descendant_inventory_unknown'], cases[name]
        if name == 'inspect':
            inspected = pdf.inspect_result(path, row)
            assert inspected['page_count'] == 1 and inspected['pdf_sha256'] == fixture['sha256']
            visual = [delivery.ref(path / item['file']) for item in inspected['pages']]
    for item in secrets:
        reference(item)
    q = keep(work, 'pdf-qualification', {'schema_version':1, 'kind':'native_pdf_qualification', 'profile':profile,
                                        'owner':owner, 'checks':cases, 'status':'passed'})
    assert pdf.qualification(q,profile)['checks'] == cases
    return q, visual


def install_owned_sources(binding, package):
    from source_records import local_path, sha, task_record

    admitted_scope(binding)
    assigned = task_record(binding)['orchestration']['assignments'][binding['assignment']]
    paths = [row['path'] for row in package['sources']]
    assert all(path in assigned['fit']['writes'] for path in paths)
    for row in package['sources']:
        path = local_path(ROOT/row['path'], regular=True)
        previous = reference(row['preimage']).read_bytes()
        selected = reference(row['postimage']).read_bytes()
        actual = sha(path)
        assert actual in (row['preimage']['sha256'], row['postimage']['sha256'])
        mode = row['mode']
        assert stat.S_IMODE(path.stat().st_mode) == mode
        if actual == row['postimage']['sha256']:
            continue
        assert path.read_bytes() == previous
        parent = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        temporary = '.native-cutover-' + uuid4().hex
        try:
            fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=parent)
            with os.fdopen(fd, 'wb') as file:
                file.write(selected)
                file.flush()
                os.fchmod(file.fileno(), mode)
                os.fsync(file.fileno())
            admitted_scope(binding)
            observed, held = path.parent.stat(), os.fstat(parent)
            assert (observed.st_dev, observed.st_ino) == (held.st_dev, held.st_ino)
            assert local_path(path, regular=True) == path and sha(path) == actual
            assert stat.S_IMODE(path.stat().st_mode) == mode
            os.replace(temporary, path.name, src_dir_fd=parent, dst_dir_fd=parent)
            os.fsync(parent)
            assert sha(local_path(path,regular=True)) == row['postimage']['sha256'] and stat.S_IMODE(path.stat().st_mode) == mode
        finally:
            try:
                os.unlink(temporary,dir_fd=parent)
            except FileNotFoundError:
                pass
            os.close(parent)
    return [delivery.ref(ROOT/row['path']) for row in package['sources']]


def run(action, release_path, release_sha):
    release_ref = {'path':release_path,'sha256':release_sha}
    release = load_json(reference(release_ref))
    common = load_json(reference(load_json(reference(release['contract']))['common_packet']))
    package = load_json(reference(common['inputs']['candidate_manifest']))
    actual = release['additional']
    assert Path(sys.executable) == ROOT / actual['python']
    binding = actual['binding']
    scope = admitted_scope(binding)
    if action == 'install':
        files = install_owned_sources(binding, package)
        result = keep(scope, 'exact-source-install', {'release':release_ref, 'postimages':files, 'producer_pid':os.getpid()})
        print(json.dumps(result),flush=True)
        return result
    assert action == 'qualify'
    work = stage(scope,'qualification-v1')
    reference(release['task'])
    for row in package['sources']:
        assert delivery.ref(ROOT/row['path'])['sha256'] == row['postimage']['sha256']
    try:
        prior = load_json(reference(package['prior_native']))
        profile = native.create_native_profile(ROOT/package['native_profile_path'],binding,limits=prior['limits'])
        current = native.native_profile(profile)
        assert current['limits']['total_seconds'] == 300 and current['limits']['observed_rss_bytes'] == 8<<30
        assert all(current[k] == prior[k] for k in current if k != 'runner')
        session = native.NativeSession(profile,binding=binding)
        fixtures = {name:marker(work/'fixtures',name,reference(source).read_bytes())
                    for name,source in package['fixtures'].items()}
        boundary_ref = boundary(work,binding,profile,session,fixtures,reference(package['ungranted_sentinel']))
        import_ref = imports(work,binding,profile,session,fixtures,boundary_ref)
        pdf_profile = pdf.prepare_profile(ROOT/package['pdf_profile_path'],binding)
        assert pdf.profile(pdf_profile)['limits'] == pdf.LIMITS
        pdf_ref, visual = qualify_pdf(work,binding,pdf_profile,package['pdf_fixture'])
        final = delivery.prepare_runtime(ROOT/package['delivery_profile_path'],binding,profile,boundary_ref,pdf_profile,pdf_ref)
        assert delivery.runtime(final)['native_profile'] == profile
        transition = keep(work,'formal-transition', {'schema_version':1,'kind':'retained_native_formal_transition',
            'inventory':package['retained_formal_inventory'], 'implementation':formal._live_code(),
            'native_profile':profile, 'native_qualification':boundary_ref, 'import_qualification':import_ref})
        retired = []
        for tool in ('tex_engine','biber','bibtex'):
            try:
                session.run(tool, [], inputs=[], staging=work)
            except ValueError as exc:
                assert str(exc) == 'native_tool_not_selected'
                retired.append({'tool':tool,'refusal':str(exc),'process_launched':False})
            else:
                raise AssertionError('Retired tool selected by the native entry point')
        refusals = keep(work,'retired-tool-refusals', {'observations':retired, 'working_selected_profile':profile})
        result = keep(work,'verification', {'schema_version':1,'status':'qualified','release':release_ref,'native_profile':profile,
            'native_qualification':boundary_ref, 'import_qualification':import_ref, 'pdf_profile':pdf_profile,
            'pdf_qualification':pdf_ref, 'delivery_profile':final, 'engineering_pages':visual, 'native_inventory':session.inventory,
            'current_code':formal._live_code(), 'formal_transition':transition, 'retired_tool_refusals':refusals,
            'source_installation':delivery.ref(scope/'exact-source-install.json'), 'producer_pid':os.getpid(),
            'observed_at':datetime.now(timezone.utc).isoformat()})
        reference(release['task'])
        print(json.dumps({'result':result,'transition':transition}),flush=True)
        return result
    except (OSError, ValueError, TypeError, KeyError, AssertionError) as exc:
        keep(work,'qualification-failure', {'status':'failed','type':type(exc).__name__,'error':str(exc)[:2500],
                                           'release':release_ref,'producer_pid':os.getpid()})
        raise


if __name__ == '__main__':
    run(*sys.argv[1:])
