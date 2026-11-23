"""Reopen the candidate with the previously qualified confined reader fixture."""

import json
from pathlib import Path
import re
import shutil
import sys

from coordinate_g3 import HERE, owner
from stage import AREA, COLLAB_INSTALL, COLLAB_READER, FROZEN_SHA, regular
from stage_g3_remediation_capacity import digest, preserve


PRIOR = HERE / 'g3-round-eight-science-capacity-r3159'
SEED = PRIOR / 'readers-manager-01'
SEED_INDEX = PRIOR / 'readers-manager-01-inputs.json'
FIXTURE = AREA / 'readers-publication'
SEED_SHA = '7aa796298fc1febe138c045cd7c3494d548692824278b0fdef4a8bf7f5bb0353'
CANDIDATE_SHA = 'a42d210799cb58ce1c451d7b8ae9dc7efb3a42d74314989b0a821423bf42aebd'


def chosen():
    selection = owner.ref(AREA / 'candidate.json')
    assert selection['sha256'] == CANDIDATE_SHA
    return selection, owner.read(selection['path'])


def prepare():
    selection, candidate = chosen()
    snapshot = candidate['frozen_snapshot']
    assert snapshot['sha256'] == FROZEN_SHA
    gov = owner.ref(SEED_INDEX)
    prior = owner.read(SEED_INDEX)
    assert prior['candidate'] == SEED_SHA
    index = {}
    FIXTURE.mkdir(mode=0o700)

    def copy(relative, ref, mode):
        file = Path(relative)
        assert not file.is_absolute() and '..' not in file.parts and relative not in index
        path = Path(ref['path'])
        raw = regular(path)
        assert digest(raw) == ref['sha256'] and len(raw) == ref['bytes']
        target = FIXTURE / file
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
        target.chmod(mode)
        assert owner.ref(target)['sha256'] == ref['sha256']
        index[relative] = {'sha256': ref['sha256'], 'bytes': len(raw), 'mode': mode,
                           'source': str(path)}

    noncopy = {str(owner.TASK_PATH), 'reader-fixture.json', *candidate['postimages']}
    for relative, expected in prior['inputs'].items():
        if relative not in noncopy:
            copy(relative, {**expected, 'path': str(SEED / relative)}, expected['mode'])
    for relative, ref in candidate['postimages'].items():
        mode = candidate['provider_preimages'][relative].get('mode', 0o644)
        copy(relative, ref, mode)
    copy(str(owner.TASK_PATH), {**snapshot, 'bytes': Path(snapshot['path']).stat().st_size}, 0o600)
    canonical = owner.read(snapshot['path'])
    responses = {}
    for file in (owner.TASK_DIR / 'responses').glob('Task-Response-*.md'):
        identifier = re.fullmatch(r'Task-Response-(\d+)-.+\.md', file.name)
        assert identifier is not None
        number = int(identifier[1])
        if number <= canonical['response_count']:
            assert number not in responses, number
            responses[number] = file
    assert set(responses) == set(range(1, canonical['response_count'] + 1))
    for number, file in sorted(responses.items()):
        if str(file) not in index:
            raw = regular(file)
            copy(str(file), {**owner.ref(file), 'bytes': len(raw)}, 0o600)
    assert len([name for name in index if Path(name).parent == owner.TASK_DIR / 'responses']) == len(responses)
    config = owner.read(SEED / 'reader-fixture.json')
    assert config['candidate_sha256'] == SEED_SHA
    config.update(candidate_sha256=selection['sha256'], frozen_revision=candidate['frozen_revision'],
                  snapshot_sha256=snapshot['sha256'], new_profile_declaration_sha256=candidate['current_profile_digest'])
    for path in (COLLAB_INSTALL, COLLAB_READER):
        config['collaboration_package'][str(path)] = index[str(path)]['sha256']
    binding = preserve(FIXTURE / 'reader-fixture.json', (json.dumps(config, sort_keys=True) + '\n').encode())
    index['reader-fixture.json'] = {**binding, 'source': 'current detached fixture binding', 'mode': 0o644}
    return owner.write(AREA / 'readers-publication-inputs.json', {
        'candidate': selection, 'previous_fixture_inventory': gov, 'fixture': str(FIXTURE),
        'inputs': index, 'count': len(index), 'response_count': len(responses),
    })


def reopen(inventory_sha, directory):
    reference = owner.ref(AREA / 'readers-publication-inputs.json')
    assert reference['sha256'] == inventory_sha
    index = owner.read(reference['path'])
    selection, _ = chosen()
    assert index['candidate'] == selection and index['fixture'] == str(FIXTURE)
    for name, row in index['inputs'].items():
        raw = regular(FIXTURE / name)
        assert len(raw) == row['bytes'] and digest(raw) == row['sha256'], name
    reader_source = PRIOR / 'launch_readers.py'
    assert owner.ref(reader_source)['sha256'] == owner.read(AREA / 'reader-runner-binding.json')['runner']['sha256']
    sys.path.insert(0, str(PRIOR))
    import launch_readers

    target = Path(directory).resolve()
    assert target.is_dir() and (target == AREA.resolve() or target.is_relative_to(owner.AREA.resolve() / 'work'))
    launch_readers.AREA = target
    launch_readers.EXPECTED = CANDIDATE_SHA
    launch_readers.execute(FIXTURE, index['count'], target)


if __name__ == '__main__':
    action, *operands = sys.argv[1:]
    if action == 'prepare':
        seed = owner.ref(PRIOR / 'launch_readers.py')
        print(json.dumps(owner.write(AREA / 'reader-runner-binding.json', {'runner': seed})), flush=True)
        print(json.dumps(prepare()), flush=True)
    else:
        assert action == 'reopen'
        reopen(*operands)
