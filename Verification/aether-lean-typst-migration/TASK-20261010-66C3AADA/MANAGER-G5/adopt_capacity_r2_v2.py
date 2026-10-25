"""Finite reviewed ordinary owner phases. Never edits Task or physics sources."""
import hashlib
import json
import os
from pathlib import Path
import stat
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
PACKET = BASE / 'capacity-successor-final-r603'
MANIFEST_PATH = BASE / 'capacity-owner-readers-r603-v2/adoption-manifest.json'
MANIFEST_SHA = '390f4a758797ca4325c0d5207252cba3a5f406fd23b18d747c64a863662b4cf1'
TASK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
from ontology_core import atomic_write

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def ref(path):
    return dict(path=str(path.relative_to(ROOT)), sha256=sha(path.read_bytes()))

def save(path, value):
    raw = (json.dumps(value, indent=2, ensure_ascii=False)+'\n').encode()
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError('immutable-evidence-conflict:' + str(path))
    else:
        with path.open('xb') as stream:
            stream.write(raw); stream.flush(); os.fsync(stream.fileno())
    return ref(path)

def load_review(path):
    review = json.loads(path.read_bytes())
    if review.get('reviewer') != '/root' or review.get('decision') != 'accepted':
        raise ValueError('independent-exact-review-required')
    for item in [MANIFEST_PATH, Path(__file__)]:
        if ref(item) not in review['references']:
            raise ValueError('review-does-not-bind:' + str(item))
    for item in review['references']:
        if sha((ROOT / item['path']).read_bytes()) != item['sha256']:
            raise ValueError('reviewed-evidence-drift:' + item['path'])
    return review

def frozen(manifest):
    if sha(MANIFEST_PATH.read_bytes()) != MANIFEST_SHA:
        raise ValueError('manifest-drift')
    if sha(TASK.read_bytes()) != manifest['settled_installation_sha256']:
        raise ValueError('settled-task-drift')

def publish(manifest, target):
    row = next(r for r in manifest['changes'] if r['target'] == target)
    if not target.startswith('.agents/') or target.endswith('/scripts/task_state.py'):
        raise ValueError('unsupported-local-target')
    raw = (ROOT / row['candidate']).read_bytes()
    if sha(raw) != row['sha256']:
        raise ValueError('candidate-drift:' + target)
    path = ROOT / target
    current = sha(path.read_bytes())
    if current == row['sha256']:
        return ref(path)
    if current != row['expected_sha256']:
        raise ValueError('unknown-target-state:' + target)
    mode = stat.S_IMODE(path.stat().st_mode)
    atomic_write(ROOT, target, raw, current)
    os.chmod(path, mode)
    if sha(path.read_bytes()) != row['sha256']:
        raise ValueError('postimage-mismatch:' + target)
    return ref(path)

def main():
    phase = sys.argv[1]
    review_path = Path(sys.argv[2]).absolute()
    review = load_review(review_path)
    manifest = json.loads(MANIFEST_PATH.read_bytes()); frozen(manifest)
    files = []; receipt = None
    if phase in ('bridge', 'final'):
        from ontology_guard_setup import authorize_setup, apply
        policy = next(r for r in manifest['changes'] if r['target'].endswith('/task-capacity-TASK-20261010-66C3AADA.json'))
        expected_policy = policy['expected_sha256'] if phase == 'bridge' else policy['sha256']
        if sha((ROOT / policy['target']).read_bytes()) != expected_policy:
            raise ValueError('policy-phase-mismatch')
        preview_path = PACKET / ('guard-'+phase+'-preview.json')
        if ref(preview_path) not in review['references']:
            raise ValueError('exact-phase-preview-review-required')
        preview = json.loads(preview_path.read_bytes())
        grant_path = Path(sys.argv[3]).absolute()
        grant = json.loads(grant_path.read_bytes())
        authorize_setup(ROOT, grant, preview)
        observed = apply(ROOT, preview, grant)
        receipt = save(PACKET / ('guard-'+phase+'-receipt.json'), observed)
        files = [ref(ROOT / row['path']) for row in preview['payload']['changes']]
    elif phase == 'policy':
        if sha((ROOT / '.agents/skills/agent-task/scripts/task_state.py').read_bytes()) != '4c74eaa50f73ba052c0870ff906e057aff635caad3ce9ff784e79660384758b8':
            raise ValueError('reviewed-bridge-not-installed')
        files = [publish(manifest, path) for path in (
            '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json',
            '.agents/skills/agent-task/references/task-system-contract.md',
            '.agents/skills/agent-task/tests/test_migration_task_capacity_exception.py')]
    elif phase == 'companions':
        if not (PACKET / 'guard-final-receipt.json').exists():
            raise ValueError('final-guard-receipt-required')
        helper = next(r for r in manifest['changes'] if r['target'].endswith('/scripts/task_state.py'))
        if sha((ROOT / helper['target']).read_bytes()) != helper['sha256']:
            raise ValueError('final-helper-required')
        installation = ROOT / 'control_records/collaboration-installation.json'
        old = installation.read_bytes()
        previous = PACKET / 'collaboration-installation-preimage.json'
        if not previous.exists():
            with previous.open('xb') as stream:
                stream.write(old); stream.flush(); os.fsync(stream.fileno())
        elif previous.read_bytes() != old:
            raise ValueError('renewal-needs-durable-receipt-inspection')
        files = [publish(manifest, path) for path in (
            '.agents/skills/collaborate/scripts/collaboration_task.py',
            '.agents/skills/collaborate/scripts/collaboration_install.py')]
        sys.path.insert(0, str(ROOT / '.agents/skills/collaborate/scripts'))
        from collaboration_install import renew_installation, reviewed_inventory, PACKAGE
        package_files = [p for p in (ROOT / PACKAGE).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
        if any(p.is_symlink() for p in (ROOT / PACKAGE).rglob('*')):
            raise ValueError('package-symlink')
        request = dict(schema_version=1, project_root=str(ROOT), actor='/root/migration_manager_g5',
            authority='Confirmed MANAGER-G5 Task-Director adopts exact independently reviewed capacity successor under full-plan authority.',
            previous_inventory=reviewed_inventory(ROOT),
            package_inventory={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in package_files},
            source_refs={r['path']:r['sha256'] for r in (ref(MANIFEST_PATH),ref(review_path),ref(PACKET/'guard-final-receipt.json'))},
            preserved_inventory={r['path']:r['sha256'] for r in (ref(previous),ref(ROOT/'.agents/skills/agent-task/assets/task-capacity-exceptions.json'),ref(ROOT/'SOUL.md'),ref(ROOT/'AGENTS.md'),ref(ROOT/'ROLE.md'))})
        save(PACKET / 'collaboration-renewal-request.json', request)
        observed = renew_installation(ROOT, request, expected_record_sha256=sha(old))
        if observed.get('ready') is not True:
            raise ValueError('renewal-not-ready')
        receipt = save(PACKET / 'collaboration-renewal-receipt.json', observed)
        files.append(ref(installation))
    elif phase == 'app-inputs':
        if not (PACKET / 'collaboration-renewal-receipt.json').exists():
            raise ValueError('renewal-receipt-required')
        files = [publish(manifest, path) for path in (
            '.agents/skills/ontology/assets/project-app/owner-compatibility.json',
            '.agents/skills/ontology/scripts/project_app_work.py',
            '.agents/skills/ontology/tests/test_project_app_readers.py')]
    else:
        raise ValueError('unsupported-phase')
    frozen(manifest)
    evidence = save(PACKET / ('phase-'+phase+'.json'), dict(schema_version=1, phase=phase,
        task_revision=manifest['settled_installation_revision'], task_sha256=manifest['settled_installation_sha256'],
        manifest=ref(MANIFEST_PATH), review=ref(review_path), files=files, receipt=receipt))
    print(json.dumps(dict(status='phase_complete', phase=phase, evidence=evidence)))

if __name__ == '__main__':
    main()
