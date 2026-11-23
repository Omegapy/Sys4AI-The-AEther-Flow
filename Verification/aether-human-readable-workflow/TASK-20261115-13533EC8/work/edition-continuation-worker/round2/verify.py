"""Run scoped TASK-009 checks on the staged or later installed exact source."""
import argparse
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('staged', 'live'))
    parser.add_argument('check', choices=('focused', 'compatibility'))
    args = parser.parse_args()
    root = Path.cwd()
    base = Path(__file__).resolve().parent
    scope = base / 'test-work' / args.mode / args.check
    scope.mkdir(parents=True, exist_ok=True)
    os.environ['PHYSICS_TEST_WORK'] = str(scope)
    code = base / 'staged/tools/physics' if args.mode == 'staged' else root / 'tools/physics'
    tests = base / 'staged/tests/physics' if args.mode == 'staged' else root / 'tests/physics'
    sys.path[:0] = list(map(str, (code, tests, root / 'tools/physics', root / 'tests/physics')))
    import native_delivery
    import research_links

    assert native_delivery.ROOT == root
    assert Path(research_links.__file__).resolve() == code / 'research_links.py'
    names = (['test_edition_continuation_review'] if args.check == 'focused' else
             ['test_changed_research_adapter', 'test_changed_delivery_adapter',
              'test_source_retrieval_compatibility'])
    suite = unittest.defaultTestLoader.loadTestsFromNames(names)
    native_temporary_directory = tempfile.TemporaryDirectory

    def confined_temporary(*arguments, **keywords):
        keywords['dir'] = scope
        return native_temporary_directory(*arguments, **keywords)

    with patch.object(tempfile, 'TemporaryDirectory', confined_temporary):
        result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    raise SystemExit(main())
