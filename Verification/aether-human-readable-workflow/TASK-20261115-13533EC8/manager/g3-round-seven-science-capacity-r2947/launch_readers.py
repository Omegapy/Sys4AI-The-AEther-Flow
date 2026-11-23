"""Freeze the referenced historical operands and exercise the selected readers."""

from collections import deque
import json
from pathlib import Path
import re
import subprocess
import sys

from launch_numeric import AREA, EXPECTED, MANAGER, PROJECT, TASK, digest, quote, source, stage


COLLAB = Path('.agents/skills/collaborate')
APP = Path('.agents/skills/ontology')
DIRECTOR = MANAGER.parent/'director'
PREVIOUS_SEED = AREA/'numeric-manager-01'
PREVIOUS_INVENTORY = '47ebbcf14c8b21772794e54cbc886c2ed8b02cfbad277b37bf89707285d83e28'
PHYSICS = ('edition_review', 'edition_records', 'edition_delivery', 'native_delivery', 'native_pdf',
           'native_pdf_range', 'records_v2', 'source_records', 'validate_research', 'validate_delivery',
           'run_confined', 'retained_evidence')
APP_MANIFEST = str(APP/'explorer/assets/manifest.json')
RETAINED_READERS = ('FAMILY-LAYOUT-STANDALONE-QUALIFIED', 'EDITION-CAPACITY-LAYOUT-LIMIT-STAGE')
TYPED_KINDS = {
    'accepted_edition', 'branch', 'coverage_checkpoint', 'edition_asset_policy', 'edition_candidate',
    'edition_closeout_inspection_outcome', 'edition_family_inspection_outcome',
    'edition_final_inspection_outcome', 'edition_inspection_outcome', 'edition_manifest',
    'internal_acceptance', 'leaf', 'ordered_table', 'part_candidate', 'physics_edition_asset_interval',
    'physics_edition_asset_set', 'publication_checkpoint', 'publication_head',
    'publication_request', 'published_edition',
}


def refs(value):
    if isinstance(value, dict):
        path = value.get('path')
        pin = value.get('sha256')
        if isinstance(path, str) and isinstance(pin, str) and re.fullmatch(r'[a-f0-9]{64}', pin):
            yield path, pin
        for item in value.values():
            yield from refs(item)
    elif isinstance(value, list):
        for item in value:
            yield from refs(item)


def verification_refs(orchestration, ids):
    seen = set()
    queue = deque(ids)
    while queue:
        sid = queue.popleft()
        if sid in seen:
            continue
        seen.add(sid)
        subtask = orchestration['subtasks'][sid]
        queue.extend(subtask['baseline']['dependencies'])
        baseline_digest = subtask['digest']
        yield str(TASK.parent/'artifacts/orchestration'/('baseline_'+baseline_digest+'.json')), baseline_digest
        yield from refs(subtask['baseline']['inputs'])
        for verified in subtask['verified'][-1:]:
            yield from refs(verified)
            result = orchestration['results'].get(verified['result_id'], {})
            yield from refs(result)
            for aid in set(verified['artifacts']+result.get('artifact_ids',[])):
                artifact = orchestration['artifacts'][aid]
                yield str(TASK.parent/artifact['path']), artifact['sha256']
    for collection, field in (('candidates', 'artifact_id'), ('reviews', 'findings'), ('syntheses', 'artifact_id')):
        for record in orchestration[collection].values():
            assignment = orchestration['assignments'][record['assignment_id']]
            if assignment['subtask_id'] in seen:
                artifact = orchestration['artifacts'][record[field]]
                yield str(TASK.parent/artifact['path']), artifact['sha256']
                yield from refs(record)
    for record in orchestration['acceptances'].values():
        synthesis = orchestration['syntheses'][record['synthesis_id']]
        if orchestration['assignments'][synthesis['assignment_id']]['subtask_id'] in seen:
            yield from refs(record)
    for assignment in orchestration['assignments'].values():
        if assignment['subtask_id'] not in seen and assignment['function'] != 'manager':
            continue
        yield from refs(assignment['context'])
        yield from refs(assignment['runtime']['evidence'])
        role = assignment['role']
        yield from refs(role['catalog'])
        yield role['agents_path'], role['agents_sha256']
        yield role['role_path'], role['role_sha256']


def make_fixture(run):
    assert Path.cwd() == PROJECT and re.fullmatch(r'[a-z0-9][a-z0-9-]{0,40}', run)
    original = (AREA/'candidate.json').relative_to(PROJECT)
    candidate = json.loads(source(original, EXPECTED)[0])
    policy = candidate['postimages'][candidate['new_policy']]
    selection = json.loads(source(policy['path'], policy['sha256'])[0])['exceptions'][0]['successor']
    older = selection['evidence_predecessor']
    baseline = json.loads(source(older['path'], older['sha256'])[0])
    frozen = candidate['frozen_snapshot']
    state = json.loads(source(frozen['path'], frozen['sha256'])[0])
    manager = state['orchestration']['assignments'][state['orchestration']['manager_id']]
    scope = tuple(Path(name) for name in manager['fit']['reads'])
    input_inventory = PREVIOUS_SEED.with_name(PREVIOUS_SEED.name+'-inputs.json').relative_to(PROJECT)
    approved_seed = json.loads(source(input_inventory, PREVIOUS_INVENTORY)[0])
    seed = {row['path']:row for row in approved_seed['files']}
    root = AREA/('readers-'+run)
    root.mkdir(mode=0o700)
    frozen_inputs = {}

    def copy(source_path, pin=None, relative=None):
        relative = str(source_path) if relative is None else str(relative)
        if relative in frozen_inputs:
            assert pin is None or frozen_inputs[relative]['sha256'] == pin, relative
            return (root/relative).read_bytes()
        raw, mode = source(source_path, pin)
        row = stage(root, relative, raw, mode)
        frozen_inputs[relative] = {**row, 'source': str(source_path)}
        return raw

    for name, row in seed.items():
        if name in ('fixture-config.json', 'fixtures/fixture_tools.py', 'fixtures/probe_numeric.py', str(TASK)):
            continue
        copy((PREVIOUS_SEED/name).relative_to(PROJECT), row['sha256'], name)
    copy(frozen['path'], frozen['sha256'], TASK)
    for marker in ('AGENTS.md', 'SOUL.md', 'ROLE.md'):
        copy(marker)
    for name in ('INDEX.md.template', 'TASK.md.template', 'Task-Response.md.template'):
        copy('.agents/skills/agent-task/assets/'+name)
    for name in PHYSICS:
        copy('tools/physics/'+name+'.py')
    for script in ('project_app_work.py', 'project_app_sources.py'):
        copy(APP/'scripts'/script)
    current_role = manager['role']['catalog']
    catalog = json.loads(copy(current_role['path'], current_role['sha256']))
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    for role in catalog['valid_roles']:
        for key in ('agents', 'role'):
            copy(role[key+'_file'], role[key+'_sha256'])
    copy('Roles/INDEX.md')
    install_ref = candidate['previous_installation']
    installed = json.loads(source(install_ref['path'], install_ref['sha256'])[0])
    package = dict(installed['package_inventory'])
    for name, row in candidate['postimages'].items():
        if Path(name).is_relative_to(COLLAB):
            assert name in package and row['sha256'] == frozen_inputs[name]['sha256']
            package[name] = row['sha256']
    for name, pin in package.items():
        copy(name, pin)
    for name in ('task', 'agent-task'):
        copy('.agents/skills/'+name+'/SKILL.md')
    old_fixture = MANAGER/'g2-family-layout-capacity-inputs-r1228'
    prior_manifest = json.loads(source(old_fixture/'manifest.json')[0])
    original_provider_targets = tuple(sorted(set(prior_manifest['exact_live_paths'])))
    assert len(original_provider_targets) == 6 and APP_MANIFEST in original_provider_targets
    copy(APP_MANIFEST)
    for name, row in prior_manifest['files'].items():
        if name not in frozen_inputs and name not in original_provider_targets and name != str(TASK):
            copy(old_fixture/'fixture'/name, row['sha256'], name)
    prefix = Path(selection['provider_archive'])
    archives = (DIRECTOR/'capacity-analytical-cutover', DIRECTOR/'capacity-family-cutover',
                DIRECTOR/'capacity-final-cutover', DIRECTOR/'capacity-closeout-cutover', prefix)
    for archive in archives:
        for label in ('preimages', 'postimages'):
            for name in original_provider_targets:
                path = archive/label/name
                if (PROJECT/path).is_file():
                    copy(path)
    seed_references = list(verification_refs(baseline['orchestration'], selection['retained_subtasks']))
    seed_references += list(verification_refs(state['orchestration'], RETAINED_READERS))
    queue = deque((path,pin,0) for path,pin in seed_references)
    walked = set()
    omitted = set()
    while queue:
        path, pin, depth = queue.popleft()
        if (path, pin) in walked:
            continue
        walked.add((path,pin))
        assert len(walked) < 12_000 and len(frozen_inputs) < 8_000, (len(walked), len(frozen_inputs))
        item = Path(path)
        if item.is_absolute() or '..' in item.parts or not any(item.is_relative_to(grant) for grant in scope):
            omitted.add((path,pin,'outside_exact_retained_input_selection'))
            continue
        if path in original_provider_targets or path == str(TASK):
            continue
        if path in frozen_inputs:
            continue
        real = PROJECT/item
        if not real.is_file() or real.is_symlink() or real.stat().st_size > 15_000_000:
            omitted.add((path,pin,'missing_or_outside_bounded_regular_input'))
            continue
        raw, _ = source(path)
        if digest(raw) != pin:
            omitted.add((path,pin,'digest_differs_from_linked_historical_operand'))
            continue
        copy(path,pin)
        if depth <= 24 and path.endswith('.json') and len(raw) <= 250_000:
            try:
                nested = json.loads(raw)
            except (UnicodeError, ValueError):
                continue
            if isinstance(nested, dict) and nested.get('kind') in TYPED_KINDS:
                if nested['kind'] == 'physics_edition_asset_set' and nested.get('journal'):
                    head = Path(nested['journal']['path']).with_name('head.json')
                    assert head.is_relative_to(MANAGER.parent/'work')
                    head_raw, _ = source(head)
                    assert json.loads(head_raw) == {'schema_version':2, 'kind':'publication_head',
                                                     'request':nested['request'], 'latest':nested['journal']}
                    queue.append((str(head),digest(head_raw),depth+1))
                queue.extend((name,expected,depth+1) for name,expected in refs(nested))
    probe = (AREA/'probe_readers.py').relative_to(PROJECT)
    copy(probe, relative='fixtures/probe_readers.py')
    configuration = {
        'candidate_sha256': EXPECTED, 'known_live_task': str(PROJECT/TASK), 'task_path': str(TASK),
        'snapshot_sha256': frozen['sha256'], 'frozen_revision': candidate['frozen_revision'], 'task': candidate['task'], 'collaboration_package': package,
        'new_profile_declaration_sha256': candidate['new_profile_declaration_sha256'],
    }
    entry = stage(root, 'reader-fixture.json', (json.dumps(configuration, sort_keys=True)+'\n').encode())
    frozen_inputs[entry['path']] = {**entry, 'source': 'selected detached fixture binding'}
    report = {'inputs': frozen_inputs, 'unselected_refs': sorted(omitted), 'candidate': EXPECTED,
              'declared_provider_paths': original_provider_targets, 'prior_response_inventory': PREVIOUS_INVENTORY}
    stage(AREA, root.name+'-inputs.json', (json.dumps(report, sort_keys=True, indent=2)+'\n').encode())
    return root, len(frozen_inputs)


def execute(root, count, recheck=None):
    root = root.resolve(strict=True)
    output_root = AREA if recheck is None else recheck.resolve(strict=True)
    assert output_root in (AREA, PROJECT/MANAGER.parent/'work/edition-round-seven-science-capacity-g3')
    runtime_directory = Path(sys.base_prefix).resolve()
    runtime = runtime_directory/'Resources/Python.app/Contents/MacOS/Python'
    aliases = (Path(sys.base_prefix), runtime, Path(sys.executable).resolve())
    allowed_runtimes = ' '.join('(literal '+quote(path)+')' for path in aliases[1:])
    tmp = root/'readback-tmp' if recheck is None else output_root/(root.name+'-recheck-tmp')
    ancestors = ' '.join('(literal '+quote(path)+')' for path in sorted({*root.parents, *tmp.parents, *runtime_directory.parents}))
    tmp.mkdir()
    rule = f'''(version 1)
(deny default)
(allow process-exec {allowed_runtimes})
(allow process-fork)
(allow signal (target children))
(allow sysctl-read)
(allow mach-lookup (global-name "com.apple.system.logger"))
(allow file-map-executable (subpath {quote(runtime_directory.parents[3])}) (subpath "/System/Library") (subpath "/usr/lib"))
(allow file-read* (subpath {quote(root)}) (subpath {quote(tmp)}) (subpath {quote(runtime_directory.parents[3])})
 (subpath {quote(aliases[0])}) (subpath "/System/Library") (subpath "/usr/lib") (literal "/dev/null")
 (literal "/dev/urandom") (literal "/private/etc/localtime") (literal "/usr/share/zoneinfo/UTC") {ancestors})
(allow file-write* (subpath {quote(tmp)}) (literal "/dev/null"))
'''
    stage(output_root, root.name+'.sb', rule.encode())
    stdout = output_root/(root.name+'-run.jsonl')
    stderr = output_root/(root.name+'-stderr.txt')
    print(json.dumps({'fixture':str(root), 'input_files': count, 'output':str(stdout)}), flush=True)
    command = ['/usr/bin/sandbox-exec', '-p', rule, str(runtime), '-I', '-S', '-B', 'fixtures/probe_readers.py']
    with stdout.open('xb') as output, stderr.open('xb') as error:
        process = subprocess.run(command, cwd=root, env={'LANG':'en_US.UTF-8', 'TZ':'UTC', 'TMPDIR':str(tmp)},
                                 stdout=output, stderr=error)
    if process.returncode:
        print(stderr.read_text(), file=sys.stderr)
        raise SystemExit(process.returncode)
    result = json.loads(stdout.read_text().splitlines()[-1])
    assert result['result'] == 'passed' and result['candidate'] == EXPECTED
    print(json.dumps(result, sort_keys=True), flush=True)


def independent_reopen(root, inventory, output):
    root = root.resolve(strict=True)
    assert root.parent == AREA and root.name.startswith('readers-manager-')
    assert inventory.resolve(strict=True) == root.with_name(root.name+'-inputs.json')
    saved = json.loads(inventory.read_bytes())
    assert saved['candidate'] == EXPECTED
    for name, row in saved['inputs'].items():
        path = root/name
        assert path.is_relative_to(root) and '..' not in Path(name).parts
        assert not any(parent.is_symlink() for parent in (path, *path.parents))
        raw = path.read_bytes()
        assert len(raw) == row['bytes'] and digest(raw) == row['sha256'], name
    execute(root,len(saved['inputs']),output)


if __name__ == '__main__':
    if sys.argv[1] == 'reopen':
        independent_reopen(*map(Path,sys.argv[2:]))
    else:
        execute(*make_fixture(sys.argv[1]))
