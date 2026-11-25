"""Recheck the frozen local inputs. Run from any working directory."""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def checksum(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--frozen-plan', action='store_true',
                        help='Use the archived approved plan if its live tracker has advanced.')
    args = parser.parse_args()
    evidence = Path(__file__).resolve().parent
    root = next(parent for parent in evidence.parents if (parent/'Research/manuscript-family.json').is_file())
    baseline = json.loads((evidence/'baseline.json').read_text())
    expected = {}
    for chunk in baseline['protected_manifests']:
        path = root/chunk['path']
        if checksum(path) != chunk['sha256']:
            raise SystemExit('Changed manifest: '+str(path))
        expected.update({row['path']:row for row in json.loads(path.read_text())})
    current = set()
    for name in baseline['protected_roots']:
        path = root/name
        if path.is_dir():
            current.update(str(item.relative_to(root)) for item in path.rglob('*') if item.is_file() or item.is_symlink())
        elif path.exists():
            current.add(name)
    changed = []
    archived = []
    for name, row in expected.items():
        path = root/name
        if args.frozen_plan and name.startswith('Implementation_Plans/') and name.endswith('/plan.json'):
            if not path.is_file() or checksum(path) != row['sha256']:
                path = evidence.parent.parent/'bootstrap/approved-plan-r3/plan.json'
                archived.append(name)
        if path.is_symlink() or not path.is_file() or checksum(path) != row['sha256']:
            changed.append(name)
    added = sorted(current-set(expected))
    supplement = json.loads((evidence/'prior-evidence.json').read_text())['records']
    changed_prior = [r['path'] for r in supplement
                     if not (root/r['path']).is_file() or checksum(root/r['path']) != r['sha256']]
    attachment = Path(baseline['handoff']['path'])
    handoff = checksum(attachment) == baseline['handoff']['sha256'] if attachment.is_file() else None
    print(json.dumps(dict(frozen_files=len(expected), added_in_protected_roots=added, changed_or_missing=changed,
                          archived_plan_used=archived, prior_reference_count=len(supplement), changed_prior_references=changed_prior, original_external_handoff_matches=handoff), indent=2))
    return 1 if added or changed or changed_prior or handoff is False else 0


if __name__ == '__main__':
    sys.exit(main())
