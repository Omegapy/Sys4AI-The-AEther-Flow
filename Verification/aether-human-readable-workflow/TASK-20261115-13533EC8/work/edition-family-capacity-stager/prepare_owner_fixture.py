"""Merge only the newly bound reserve and adapter fixtures into a fresh mirror."""

import json

from stage_package import WORK, SOURCE, PROJECT, INPUT_SHA, members, read, put, encode, require


STAGE_SHA = '41fe99917e2f0184c4390ab2ee9473c14c9c066664922abdc86ce17949336cae'
PACKET_SHA = 'd8f8cdfa599066f7865b161f2fc04c2e5ae2a750bc305ef514d94247909fb2ac'
ADDENDA = (
    ('reserve-addendum', '0c980e8a52bbd5e796665747a48b53df09fd123717435cb6ff20b6e3a2da5efe', 30),
    ('adapter-addendum', '4c2707f97f17026d3478bb83b19f5f0af135e67b4d670dcfd99fff7b4b5e9db8', 1),
)


def main():
    packet = json.loads(read(SOURCE, 'stager-fixture-addendum-packet.json', {'sha256': PACKET_SHA}))
    staged = json.loads(read(WORK, 'staged-adoption.json', {'sha256': STAGE_SHA}))
    require(staged['input_manifest']['sha256'] == INPUT_SHA
            and len(packet['context']) == 16 and len(staged['isolated_files']) == 156,
            'Unexpected fixture stamp or bound input count')
    old = WORK / 'isolated-r728'
    roots = [(old, staged['isolated_files'])]
    for name, checksum, count in ADDENDA:
        root = SOURCE / name
        locator = (root / 'manifest.json').relative_to(PROJECT).as_posix()
        require({'path': locator, 'sha256': checksum} in packet['context'], 'Unbound fixture addendum')
        data = json.loads(read(root, 'manifest.json', {'sha256': checksum}))
        require(root / 'fixture' == PROJECT / data['fixture'] and len(data['files']) == count,
                'Fixture addendum root or file count differs')
        roots.append((root / 'fixture', data['files']))

    combined = {}
    for root, inventory in roots:
        require(root == root.resolve() and members(root) == set(inventory), 'Unexpected fixture membership')
        for path, record in inventory.items():
            raw = read(root, path, record)
            if path in combined:
                require(combined[path] == (raw, record), f'Fixture addenda disagree: {path}')
            combined[path] = raw, record
    require(len(combined) == 185, 'Unexpected merged fixture file count')
    fresh = WORK / 'isolated-owner-r728'
    fresh.mkdir()
    for path, (raw, record) in combined.items():
        require(put(fresh, path, raw, record['mode']) == record, f'Fresh fixture leaf differs: {path}')
    require(members(fresh) == set(combined), 'Unexpected copied fixture membership')
    report = {'files': {path: record for path, (_, record) in combined.items()},
              'scope': fresh.relative_to(PROJECT).as_posix(), 'original_stage': STAGE_SHA, 'packet': PACKET_SHA,
              'addenda': [{'name': n, 'sha256': s, 'files': f} for n, s, f in ADDENDA]}
    put(WORK, 'owner-fixture-manifest.json', encode(report))
    print(json.dumps({'files': len(combined), 'isolated_root': report['scope']}))


if __name__ == '__main__':
    main()

