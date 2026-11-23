"""Run the isolated provider checks with an explicit filesystem boundary."""

import json
from pathlib import Path
import subprocess
import sys


WORK = Path(__file__).resolve().parent
PYTHON = Path('/opt/homebrew/Cellar/python@3.12/3.12.13/Frameworks/Python.framework/Versions/3.12')
PYTHON_EXEC = PYTHON / 'Resources/Python.app/Contents/MacOS/Python'
PYTHON_ALIAS = Path('/opt/homebrew/opt/python@3.12/Frameworks/Python.framework/Versions/3.12')


def main():
    phase = sys.argv[1]
    runs = {'preflight': 'isolated-r728', 'owner': 'isolated-owner-r728'}
    if phase not in runs or len(sys.argv) != 2:
        raise ValueError('Select one known fixture phase')
    root = WORK / runs[phase]
    entry = WORK / 'owner_fixture.py'
    preflight = WORK / 'check_fixture.py'
    if root.resolve() != root or entry.resolve() != entry or not root.is_dir():
        raise ValueError('Fixture root or runner is unavailable')
    ancestors = {*root.parents, *PYTHON.parents, *PYTHON_ALIAS.parents, *entry.parents}
    q = lambda p: json.dumps(str(p), ensure_ascii=False)
    metadata = ' '.join('(literal ' + q(path) + ')' for path in sorted(ancestors))
    rule = f"""
(version 1)
(deny default)
(allow process-exec (literal {q(PYTHON_EXEC)}))
(allow sysctl-read)
(allow mach-lookup (global-name "com.apple.system.logger"))
(allow file-map-executable (subpath {q(PYTHON.parents[3])}) (subpath "/System/Library") (subpath "/usr/lib"))
(allow file-read*
    (subpath {q(root)})
    (subpath {q(PYTHON.parents[3])})
    (subpath {q(PYTHON_ALIAS)})
    (subpath "/System/Library")
    (subpath "/usr/lib")
    (literal "/")
    (literal {q(entry)})
    (literal {q(preflight)})
    (literal "/dev/null")
    (literal "/dev/urandom")
    (literal "/private/etc/localtime")
    (literal "/usr/share/zoneinfo/UTC"))
(allow file-read* {metadata})
(allow file-write* (subpath {q(root)}) (literal "/dev/null"))
"""
    command = ['/usr/bin/sandbox-exec', '-p', rule, str(PYTHON_EXEC), '-I', '-S', '-B',
               str(entry), phase, str(root)]
    subprocess.run(command, cwd=root, env={'LANG': 'en_US.UTF-8', 'TZ': 'UTC'}, check=True)


if __name__ == '__main__':
    main()

