"""Create and run the exact numeric candidate with a sealed fixture root."""

import ast
from hashlib import sha256
import json
from pathlib import Path
import re
import stat
import subprocess
import sys


AREA = Path(__file__).resolve().parent
PROJECT = AREA.parents[4]
TASK = Path('Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json')
TASK_PROVIDER = '.agents/skills/agent-task/scripts/task_state.py'
COLLAB_PROVIDER = '.agents/skills/collaborate/scripts/collaboration_task.py'
EXPECTED = '23015b9ee9b1fb5e6d5a84249fabcb95ecd6a2fcdceb4d309393d7fa93e376de'
MANAGER = AREA.parent.relative_to(PROJECT)
ANCHOR = MANAGER/'g2-capacity-stage-inputs/task-r128.json'
SUPPORT = MANAGER.parent/'work/edition-layout-capacity-limit-stager/fixture_tools.py'
SUPPORT_SHA = '6030f6c117cea645eb2d916d1abb250d9866cf8c01ef10ac0b1a474f6abb39d0'
TEMPLATES = {
    'INDEX.md.template': 'b8e2c15a4b93115f021474e1eb7bd808c044deda81eedc7d5c58ba0d7050256b',
    'TASK.md.template': '6b5f0de0cd6e74de7e267dcc456309ae6e9107d8f82511293d2b024242141207',
    'Task-Response.md.template': '2d8cf8fefddee2fcef6d5f847e1c1dac787c3eca8469cc9382b5311f176cc822',
}


def digest(raw):
    return sha256(raw).hexdigest()


def source(raw, expected=None):
    assert not Path(raw).is_absolute() and '..' not in Path(raw).parts, raw
    path = PROJECT/raw
    assert path.is_relative_to(PROJECT) and not any(part.is_symlink() for part in (path, *path.parents))
    assert path.is_file() and path.stat().st_nlink == 1, path
    data = path.read_bytes()
    assert expected is None or digest(data) == expected, path
    return data, stat.S_IMODE(path.stat().st_mode)


def stage(root, dest, raw, mode=0o644):
    destination = root/dest
    assert destination.is_relative_to(root)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open('xb') as file:
        file.write(raw)
    destination.chmod(mode)
    return {'path': str(dest), 'sha256': digest(raw), 'mode': mode, 'bytes': len(raw)}


def quote(path):
    return json.dumps(str(path), ensure_ascii=False)


def main(run, qualifier_root=None, reviewed_seed_sha=None):
    assert re.fullmatch(r'[a-z0-9][a-z0-9-]{0,40}', run)
    assert Path.cwd() == PROJECT
    candidate_file = AREA/'candidate.json'
    candidate_raw, _ = source(candidate_file.relative_to(PROJECT), EXPECTED)
    candidate = json.loads(candidate_raw)
    policy_row = candidate['postimages'][candidate['new_policy']]
    policy = json.loads(source(policy_row['path'], policy_row['sha256'])[0])['exceptions'][0]
    assert candidate['prior_policy_preserved'] != candidate['new_policy']
    assert policy['task_path'] == str(TASK)
    output_root = AREA if qualifier_root is None else Path(qualifier_root).resolve(strict=True)
    assert output_root in (AREA, PROJECT/MANAGER.parent/'work/edition-round-seven-science-capacity-g3')
    root = output_root/('numeric-'+run)
    root.mkdir(mode=0o700)
    rows = []

    def copy(raw, expected=None, dest=None):
        data, mode = source(raw, expected)
        rows.append(stage(root, raw if dest is None else dest, data, mode))
        return data

    for live_path, row in candidate['postimages'].items():
        copy(row['path'], row['sha256'], live_path)
    tree = ast.parse((root/COLLAB_PROVIDER).read_bytes())
    declarations, = [node.value for node in tree.body if isinstance(node, ast.Assign)
                     and any(isinstance(t, ast.Name) and t.id == 'OWNER_PROFILES' for t in node.targets)]
    profiles = ast.literal_eval(declarations)
    for path, pin in profiles['current']['files'].items():
        if path not in candidate['postimages']:
            copy(path, pin)
        else:
            assert digest((root/path).read_bytes()) == pin
    for leaf, expected in TEMPLATES.items():
        copy('.agents/skills/agent-task/assets/'+leaf, expected)
    exact = candidate['frozen_snapshot']
    state = json.loads(copy(exact['path'], exact['sha256'], TASK))
    assert (state['revision'], state['orchestration']['writer']) == (candidate['frozen_revision'], candidate['manager'])
    copy('project.json')
    copy(ANCHOR, policy['admitted_sha256'])
    for name in ('predecessor', 'evidence_predecessor'):
        row = policy['successor'][name]
        copy(row['path'], row['sha256'])
    (root/policy['successor']['provider_archive']).mkdir(parents=True)
    count = state['response_count']
    if qualifier_root is None:
        responses = PROJECT/TASK.parent/'responses'
        responses_by_sequence = {}
        for path in responses.glob('Task-Response-*.md'):
            match = re.fullmatch(r'Task-Response-(\d+)-.+\.md', path.name)
            if match and (index := int(match[1])) <= count:
                assert index not in responses_by_sequence
                responses_by_sequence[index] = path.relative_to(PROJECT)
        assert set(responses_by_sequence) == set(range(1,count+1))
        assert responses_by_sequence[count] == TASK.parent/state['last_response']['path']
        for path in sorted(responses_by_sequence.values()):
            copy(path)
    else:
        evidence_seed = AREA/'numeric-manager-01-inputs.json'
        seed_root = AREA/'numeric-manager-01'
        assert re.fullmatch(r'[a-f0-9]{64}', reviewed_seed_sha or '')
        raw, _ = source(evidence_seed.relative_to(PROJECT), reviewed_seed_sha)
        admitted = json.loads(raw)
        responses = [row for row in admitted['files'] if Path(row['path']).parent == TASK.parent/'responses']
        assert admitted['candidate'] == EXPECTED and len(responses) == count
        for row in responses:
            copy((seed_root/row['path']).relative_to(PROJECT), row['sha256'], row['path'])
    copy(SUPPORT, SUPPORT_SHA, 'fixtures/fixture_tools.py')
    current_probe = (AREA/'probe_numeric.py').relative_to(PROJECT)
    copy(current_probe, dest='fixtures/probe_numeric.py')
    config = {'candidate_sha256': EXPECTED, 'task_path': str(TASK), 'known_live_task': str(PROJECT/TASK),
              'candidate': {**candidate, 'manager_assignment': state['orchestration']['manager_id'],
                            'manager_work': str(MANAGER), 'exact_anchor': str(ANCHOR)}}
    rows.append(stage(root, 'fixture-config.json', (json.dumps(config, sort_keys=True)+'\n').encode()))
    inventory = json.dumps({'candidate': EXPECTED, 'files': rows}, sort_keys=True, indent=2)+'\n'
    stage(output_root, root.name+'-inputs.json', inventory.encode())
    framework = Path(sys.base_prefix).resolve()
    runtime = framework/'Resources/Python.app/Contents/MacOS/Python'
    assert runtime.is_file()
    ancestors = ' '.join('(literal '+quote(path)+')' for path in sorted({*root.parents, *framework.parents}))
    rule = f'''(version 1)
(deny default)
(allow process-exec (literal {quote(runtime)}))
(allow sysctl-read)
(allow mach-lookup (global-name "com.apple.system.logger"))
(allow file-map-executable (subpath {quote(framework.parents[3])}) (subpath "/System/Library") (subpath "/usr/lib"))
(allow file-read* (subpath {quote(root)}) (subpath {quote(framework.parents[3])})
 (subpath {quote(Path(sys.base_prefix))}) (subpath "/System/Library") (subpath "/usr/lib")
 (literal "/dev/null") (literal "/dev/urandom") (literal "/private/etc/localtime")
 (literal "/usr/share/zoneinfo/UTC") {ancestors})
(allow file-write* (subpath {quote(root)}) (literal "/dev/null"))
'''
    stage(output_root, root.name+'.sb', rule.encode())
    command = ['/usr/bin/sandbox-exec', '-p', rule, str(runtime), '-I', '-S', '-B', 'fixtures/probe_numeric.py']
    outcome = output_root/(root.name+'-run.jsonl')
    with outcome.open('xb') as out, (output_root/(root.name+'-stderr.txt')).open('xb') as err:
        print(json.dumps({'fixture': str(root), 'frozen_input_count': len(rows),
                          'output': str(outcome), 'input_sha256': digest(inventory.encode())}), flush=True)
        result = subprocess.run(command, cwd=root, env={'LANG': 'en_US.UTF-8','TZ': 'UTC'}, stdout=out, stderr=err)
    if result.returncode:
        print((output_root/(root.name+'-stderr.txt')).read_text(), file=sys.stderr)
        raise SystemExit(result.returncode)
    selected = json.loads(outcome.read_text().splitlines()[-1])
    assert selected['result'] == 'passed' and selected['candidate'] == EXPECTED
    print(json.dumps(selected, sort_keys=True))


if __name__ == '__main__':
    main(*sys.argv[1:])
