"""Static assessment and explicit checked collaboration installation renewal."""
from __future__ import annotations
import ast
import hashlib
import json
from pathlib import Path

TASK_MARKER = '<!-- sys4ai:collaboration-default-v1 -->'
OWNER_MARKER = '<!-- sys4ai:collaboration-owner-gates-v1 -->'
PACKAGE = '.agents/skills/collaborate'
# Fixed reviewed provider declaration, independent of selected-project code.
PROFILES_SHA256 = 'fbada1bc184a4cb6cdf2e656158cf094c0d05acd40f5ad6fb9b983159b9a05ed'
REQUIRED_FILES = (
    'SKILL.md', 'README.md',
    'references/collaboration-contract.md', 'references/commands.md',
    'references/task-integration.md', 'references/native-delivery.md',
    'references/knowledge-and-maintenance.md', 'references/project-overview.md',
    'scripts/collaborate.py', 'scripts/collaboration_store.py',
    'scripts/collaboration_task.py', 'scripts/collaboration_read.py',
    'scripts/collaboration_views.py', 'scripts/collaboration_delivery.py',
    'scripts/collaboration_decisions.py', 'scripts/collaboration_proposals.py',
    'scripts/collaboration_overview.py', 'scripts/collaboration_install.py',
    'tests/test_collaboration_acceptance.py', 'tests/test_gate_corrections.py',
)


def _read(root, raw):
    path = root / raw
    if path.is_symlink() or not path.is_file() or path.stat().st_nlink != 1:
        raise ValueError('missing-or-unsafe:' + raw)
    parent = path.parent
    while parent != root:
        if parent.is_symlink():
            raise ValueError('unsafe-parent:' + raw)
        parent = parent.parent
    return path.read_bytes()


def _derived_twin(path):
    """A human-readable HTML twin beside package Markdown; tools/human_html.py derives it and no agent reads it."""
    return path.suffix == '.html' and path.with_suffix('.md').is_file()


def owner_profiles(raw):
    """Read only the declarative reviewed provider pins, never import the target."""
    tree = ast.parse(raw.decode('utf-8'))
    values = [node for node in tree.body if isinstance(node, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == 'OWNER_PROFILES' for t in node.targets)]
    if len(values) != 1:
        raise ValueError('owner-profiles-unavailable')
    result = ast.literal_eval(values[0].value)
    if not isinstance(result, dict) or not result:
        raise ValueError('owner-profiles-invalid')
    for profile in result.values():
        if not isinstance(profile, dict) or set(profile) != {'files', 'versions'}:
            raise ValueError('owner-profile-invalid')
        if not isinstance(profile['files'], dict) or not profile['files'] or not isinstance(profile['versions'], list):
            raise ValueError('owner-profile-invalid')
        for path, value in profile['files'].items():
            p = Path(path)
            if p.is_absolute() or '..' in p.parts or not path.startswith('.agents/skills/') or len(value) != 64:
                raise ValueError('owner-profile-unsafe')
    if hashlib.sha256(json.dumps(result, sort_keys=True, separators=(',', ':')).encode()).hexdigest() != PROFILES_SHA256:
        raise ValueError('owner-profiles-not-reviewed')
    return result


def reviewed_inventory(root):
    """Read recorded reviewed bytes; these cooperative receipts grant no authority."""
    for path in ('control_records/collaboration-installation.json', 'control_records/project-setup.json'):
        try:
            record = json.loads(_read(root, path))
            if record.get('project_root') != str(root):
                continue
            if path.endswith('collaboration-installation.json'):
                if record.get('schema_version') == 1 and record.get('status') == 'completed':
                    return record['package_inventory']
            else:
                for op in reversed(record.get('module_adoptions', [])):
                    if op.get('module_id') == 'collaborate' and op.get('status') == 'completed':
                        return {p: h for p, h in op['packages'][PACKAGE]['after'].items() if h != 'directory'}
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return None


def renew_installation(root, request, *, expected_record_sha256=None):
    """Publish an exact reviewed local renewal, preserving installation history.

    This explicit Director operation is separate from pure health assessment.
    The caller supplies reviewed pre/post manifests and evidence references;
    cooperative authority text does not authenticate or grant permission.
    Replacing a local record requires its exact digest and retains its bytes in
    the installation history. Assessment itself remains read-only.
    """
    import os
    root = Path(root).resolve()
    required = {'schema_version', 'project_root', 'actor', 'authority',
                'previous_inventory', 'package_inventory', 'source_refs',
                'preserved_inventory'}
    if (not isinstance(request, dict) or set(request) != required
            or request['schema_version'] != 1
            or request['project_root'] != str(root)
            or any(not isinstance(request[k], str) or not request[k].strip()
                   for k in ('actor', 'authority'))):
        raise ValueError('renewal-request-invalid')
    if reviewed_inventory(root) != request['previous_inventory']:
        raise ValueError('renewal-preimage-changed')
    for field in ('source_refs', 'preserved_inventory'):
        refs = request[field]
        if not isinstance(refs, dict) or not refs:
            raise ValueError('renewal-evidence-required')
        for raw, expected in refs.items():
            if (not isinstance(raw, str) or not raw or Path(raw).is_absolute()
                    or '..' in Path(raw).parts or raw != Path(raw).as_posix()
                    or not isinstance(expected, str) or len(expected) != 64):
                raise ValueError('renewal-reference-invalid')
            if hashlib.sha256(_read(root, raw)).hexdigest() != expected:
                raise ValueError('renewal-evidence-changed:' + raw)
    assessment = assess_project(root, expected_inventory=request['package_inventory'])
    if not assessment['ready']:
        raise ValueError('renewal-not-compatible:' + json.dumps(assessment['diagnostics']))
    record = dict(request, status='completed', owner_profile=assessment['owner_profile'])
    destination = root / 'control_records/collaboration-installation.json'
    if destination.parent.is_symlink() or not destination.parent.is_dir():
        raise ValueError('renewal-destination-unsafe')
    import fcntl
    import tempfile
    lock = destination.parent / '.collaboration-installation.lock'
    with os.fdopen(os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o644), 'w') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if reviewed_inventory(root) != request['previous_inventory']:
            raise ValueError('renewal-preimage-changed')
        if destination.exists() or destination.is_symlink():
            previous = _read(root, 'control_records/collaboration-installation.json')
            previous_sha256 = hashlib.sha256(previous).hexdigest()
            if expected_record_sha256 != previous_sha256:
                raise ValueError('renewal-record-preimage-required')
            history = destination.parent / 'collaboration-installation-history'
            if history.is_symlink():
                raise ValueError('renewal-history-unsafe')
            history.mkdir(exist_ok=True)
            historical = history / (previous_sha256 + '.json')
            if historical.exists():
                if _read(root, historical.relative_to(root).as_posix()) != previous:
                    raise ValueError('renewal-history-changed')
            else:
                with historical.open('xb') as handle:
                    handle.write(previous)
                    handle.flush()
                    os.fsync(handle.fileno())
            record['supersedes_sha256'] = previous_sha256
        elif expected_record_sha256 is not None:
            raise ValueError('renewal-record-missing')
        fd, temporary = tempfile.mkstemp(prefix='.collaboration-renewal-', dir=destination.parent)
        try:
            with os.fdopen(fd, 'w') as handle:
                json.dump(record, handle, sort_keys=True, indent=2)
                handle.write('\n')
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, destination)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
    return assess_project(root)


def assess_project(root, *, expected_inventory=None):
    root = Path(root).resolve()
    diagnostics = []
    missing = []
    installed = (root / PACKAGE / 'SKILL.md').is_file()
    profile_name = None
    actual = {}
    for raw in REQUIRED_FILES:
        try:
            _read(root, PACKAGE + '/' + raw)
        except (OSError, ValueError) as exc:
            missing.append(PACKAGE + '/' + raw)
    if missing:
        diagnostics.append({'code': 'COLLAB_PACKAGE_INCOMPLETE', 'paths': missing})
    package = root / PACKAGE
    if package.is_dir() and not package.is_symlink():
        for path in package.rglob('*'):
            if '__pycache__' in path.parts:
                continue
            if path.is_symlink():
                diagnostics.append({'code': 'COLLAB_UNSAFE_PACKAGE', 'path': str(path.relative_to(root))})
            elif path.is_file() and not _derived_twin(path):
                actual[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    if expected_inventory is None:
        expected_inventory = reviewed_inventory(root)
    if expected_inventory is None:
        diagnostics.append({'code': 'COLLAB_REVIEWED_INVENTORY_REQUIRED'})
    if expected_inventory is not None:
        if (not isinstance(expected_inventory, dict) or not expected_inventory
                or any(not isinstance(p, str) or not p.startswith(PACKAGE + '/')
                       or '..' in Path(p).parts or not isinstance(h, str) or len(h) != 64
                       for p, h in expected_inventory.items())):
            raise ValueError('Expected inventory must use complete project-relative collaborate paths')
        mismatch = sorted(p for p in actual.keys() | expected_inventory.keys() if actual.get(p) != expected_inventory.get(p))
        if mismatch:
            diagnostics.append({'code': 'COLLAB_PACKAGE_VERSION', 'paths': mismatch})
    if not diagnostics:
        try:
            profiles = owner_profiles(_read(root, PACKAGE + '/scripts/collaboration_task.py'))
            for name, profile in profiles.items():
                try:
                    if all(hashlib.sha256(_read(root, raw)).hexdigest() == expected for raw, expected in profile['files'].items()):
                        profile_name = name
                        break
                except (OSError, ValueError):
                    continue
            if profile_name is None:
                diagnostics.append({'code': 'COLLAB_OWNER_UNSUPPORTED'})
        except (OSError, ValueError, SyntaxError, TypeError) as exc:
            diagnostics.append({'code': 'COLLAB_OWNER_UNSUPPORTED', 'detail': str(exc)})
    for path, marker in (('.agents/skills/task/SKILL.md', TASK_MARKER),
                         ('.agents/skills/agent-task/SKILL.md', OWNER_MARKER)):
        try:
            present = marker in _read(root, path).decode('utf-8')
        except (OSError, ValueError, UnicodeError):
            present = False
        if not present:
            diagnostics.append({'code': 'COLLAB_DEFAULT_HABIT_MISSING', 'path': path})
    ready = installed and not diagnostics
    return {'schema_version': 1, 'project_root': str(root), 'installed': installed,
            'enabled': ready, 'ready': ready, 'status': 'enabled' if ready else 'unavailable',
            'owner_profile': profile_name, 'missing_files': missing, 'diagnostics': diagnostics,
            'runtime': 'not-exercised',
            'limits': ['Static package, provider and default-habit assessment only.',
                       'Task execution still needs current manager policy, native assignment and exact grants.',
                       'No background service, automatic idle wakeup or v2 broker proof from a v1 owner.']}
