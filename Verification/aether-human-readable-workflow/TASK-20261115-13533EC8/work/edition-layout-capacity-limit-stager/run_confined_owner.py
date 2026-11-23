"""Launch the copied owner with a Darwin profile that excludes live project files."""

import json
import re
from pathlib import Path
import subprocess
import sys

from stage_package import WORK, PROJECT, members, put, read, require


PYTHON = Path('/opt/homebrew/Cellar/python@3.12/3.12.13/Frameworks/Python.framework/Versions/3.12')
PYTHON_EXEC = PYTHON / 'Resources/Python.app/Contents/MacOS/Python'
PYTHON_ALIAS = Path('/opt/homebrew/opt/python@3.12/Frameworks/Python.framework/Versions/3.12')


def main():
    run, = sys.argv[1:]
    require(re.fullmatch(r'run[0-9]{2}', run), 'Select a numbered fresh mirror attempt.')
    stage_path = WORK / 'staged-adoption.json'
    stage = json.loads(stage_path.read_bytes())
    sealed = PROJECT / stage['isolated_root']
    private = PROJECT / stage['app']['private_root']
    root = WORK / f'isolated-owner-{run}'
    entry = WORK / 'owner_fixture.py'
    support = WORK / 'fixture_tools.py'
    require(all(path.resolve() == path and path.parent == WORK for path in (sealed, private, root, entry, support)),
            'The isolated read or write path has moved.')
    require(members(sealed) == set(stage['isolated_files'])
            and members(private) == set(stage['app']['private_files']), 'The private or Task mirror membership changed.')
    for path, row in stage['app']['private_files'].items():
        read(private, path, row)
    files = {path: read(sealed, path, row) for path, row in stage['isolated_files'].items()}
    root.mkdir()
    for path, raw in files.items():
        put(root, path, raw, stage['isolated_files'][path]['mode'])
    require(members(root) == set(files), 'The actual owner mirror has unexpected content.')

    ancestors = {*root.parents, *PYTHON.parents, *PYTHON_ALIAS.parents, *entry.parents, *private.parents}
    quote = lambda path: json.dumps(str(path), ensure_ascii=False)
    metadata = ' '.join('(literal ' + quote(path) + ')' for path in sorted(ancestors))
    rule = f"""
(version 1)
(deny default)
(allow process-exec (literal {quote(PYTHON_EXEC)}))
(allow sysctl-read)
(allow mach-lookup (global-name "com.apple.system.logger"))
(allow file-map-executable (subpath {quote(PYTHON.parents[3])}) (subpath "/System/Library") (subpath "/usr/lib"))
(allow file-read*
    (subpath {quote(root)})
    (subpath {quote(private)})
    (subpath {quote(PYTHON.parents[3])})
    (subpath {quote(PYTHON_ALIAS)})
    (subpath "/System/Library")
    (subpath "/usr/lib")
    (literal "/")
    (literal {quote(entry)})
    (literal {quote(support)})
    (literal {quote(stage_path)})
    (literal "/dev/null")
    (literal "/dev/urandom")
    (literal "/private/etc/localtime")
    (literal "/usr/share/zoneinfo/UTC"))
(allow file-read* {metadata})
(allow file-write* (subpath {quote(root)}) (literal "/dev/null"))
"""
    command = ['/usr/bin/sandbox-exec', '-p', rule, str(PYTHON_EXEC), '-I', '-S', '-B',
               str(entry), str(root), str(private), str(stage_path)]
    put(WORK, f'owner-{run}.sb', rule.encode())
    with (WORK / f'owner-{run}.json').open('xb') as out, (WORK / f'owner-{run}.stderr.txt').open('xb') as err:
        process = subprocess.run(command, cwd=root, env={'LANG': 'en_US.UTF-8', 'TZ': 'UTC'},
                                 stdout=out, stderr=err, check=False)
    if process.returncode:
        print((WORK / f'owner-{run}.stderr.txt').read_text(), file=sys.stderr)
        raise SystemExit(process.returncode)
    report = json.loads((WORK / f'owner-{run}.json').read_bytes())
    require(report['status'] == 'isolated_owner_checks_passed', 'Owner run returned an unexpected status.')
    print(json.dumps({'status': report['status'], 'boundary': report['boundary'],
                      'isolated_invocation_root': report['isolated_invocation_root'],
                      'lineages': list(report['continuity']['originals']),
                      'retained_admission_count': len(report['retained_admissions']),
                      'negative_count': len(report['negative_controls']),
                      'recovery': report['recovery']['combined']}, sort_keys=True))


if __name__ == '__main__':
    main()
