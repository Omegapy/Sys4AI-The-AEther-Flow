"""Complete-module isolated owner reads; no native work or publication."""
import hashlib
import importlib
import json
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace
from unittest.mock import patch

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
OUT = BASE / 'capacity-owner-readers-r603-v2'
W = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CAPACITY/round2'
sys.path.insert(0, str(W))
import test_consumers as fixture_source

manifest = json.loads((OUT / 'adoption-manifest.json').read_bytes())
tree = OUT / 'test-tree2'
tree.mkdir(exist_ok=False)
for skill in ('ontology', 'memory'):
    shutil.copytree(ROOT / '.agents/skills' / skill / 'scripts', tree / skill,
                    ignore=shutil.ignore_patterns('__pycache__'))
for row in manifest['changes']:
    if row['target'] in ('.agents/skills/ontology/scripts/ontology_authority.py',
                         '.agents/skills/memory/scripts/memory_evidence.py',
                         '.agents/skills/memory/scripts/memory_publish.py'):
        p = ROOT / row['candidate']
        if hashlib.sha256(p.read_bytes()).hexdigest() != row['sha256']:
            raise ValueError('candidate-drift')
        target = tree / ('memory' if '/memory/' in row['target'] else 'ontology') / p.name
        target.write_bytes(p.read_bytes())
sys.path[:0] = [str(tree/'ontology'), str(tree/'memory')]
for name in list(sys.modules):
    if name.startswith(('ontology_', 'memory_')):
        del sys.modules[name]
import ontology_authority as ontology
import memory_evidence as memory
import memory_publish as publication
from ontology_core import OntologyError, read_bytes
from memory_paths import MemoryError, safe_read_bytes

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

observations = []

def reject(label, function, error_type, code):
    try:
        function()
    except error_type as exc:
        if exc.code != code:
            raise
        observations.append(dict(case=label, passed=True, rejection=exc.code))
        return
    raise AssertionError('missing rejection:' + label)

(OUT / 'scratch').mkdir(exist_ok=True)
with patch.object(fixture_source, 'W', OUT):
    f = fixture_source.Consumers(methodName='runTest')
    f.setUp()
    try:
        f.app_fixture()  # Complete actual owner response/projection validation.
        f.state = fixture_source.pad(f.owner, f.state, 6000000)
        raw = f.save()
        task_path = fixture_source.TASK
        canonical = f.root / task_path
        if len(raw) != 6000000:
            raise AssertionError('wrong selected fixture size')
        manager = f.state['orchestration']['assignments']['MANAGER-G5']
        catalog = manager['role']['catalog']
        fixture_source.write(f.root, catalog['path'], (ROOT/catalog['path']).read_bytes())
        binding = dict(path=task_path, sha256=sha(raw), task_id=f.state['task_id'],
            execution_id=f.state['orchestration']['execution_id'], generation=5, assignment_id='MANAGER-G5')
        for name, module in [('ontology', ontology), ('memory', memory)]:
            state, helper = module.read_task(f.root, task_path, expected_sha256=sha(raw))
            if state != f.state or helper.state_capacity(state, canonical.parent) != 6000000:
                raise AssertionError('wrong exact owner result')
            observations.append(dict(case=name+'-exact6M-read', passed=True, canonical_sha256=sha(raw)))
            error = OntologyError if name == 'ontology' else MemoryError
            reject(name+'-wrong-digest', lambda:module.read_task(f.root, task_path, expected_sha256='0'*64), error, 'task_changed')
            for malformed in (b'[]', b'null'):
                canonical.write_bytes(malformed)
                reject(name+'-nonobject-'+malformed.decode(), lambda:module.read_task(f.root, task_path), error, 'invalid_task' if name == 'ontology' else 'invalid_shape')
            canonical.write_bytes(raw)
            original = module.task_bytes
            hooked = []
            def initial_capture(*args, **kwargs):
                captured, provider = original(*args, **kwargs)
                if not hooked:
                    hooked.append(True)
                    validate = provider.validate_task_folder
                    def changed_after_real_validation(*vargs, **vkwargs):
                        result = validate(*vargs, **vkwargs)
                        changed = raw.replace(b'"current_summary":"', b'"current_summary":"X', 1)
                        if changed == raw:
                            raise AssertionError('drift injection absent')
                        # Keep within selected cap and preserve the same revision.
                        key = b'"current_summary":"X'
                        at = changed.index(key) + len(key)
                        changed = changed[:at] + changed[at+1:]
                        canonical.write_bytes(changed)
                        return result
                    provider.validate_task_folder = changed_after_real_validation
                return captured, provider
            with patch.object(module, 'task_bytes', side_effect=initial_capture):
                reject(name+'-same-revision-drift-after-real-validation', lambda:module.read_task(f.root, task_path), error, 'task_changed')
            canonical.write_bytes(raw)
        expected_actor = '/root/migration_manager_g5'
        found = ontology.active_managers(f.root)
        if len(found) != 1 or found[0][2]['native_id'] != expected_actor:
            raise AssertionError('ontology enumeration mismatch')
        found = publication._task_bindings(f.root)
        if len(found) != 1 or found[0][2]['native_id'] != expected_actor:
            raise AssertionError('memory enumeration mismatch')
        observations.append(dict(case='both-actual-manager-enumerations-at6M', passed=True))
        ontology.validate_manager_binding(SimpleNamespace(root=f.root), expected_actor, binding,
                                           [manager['fit']['writes'][0]])
        observations.append(dict(case='ontology-current-manager-binding-at6M', passed=True,
                                 limit='Isolated copied authority only; no native publisher grant or publication.'))
        reject('ontology-null-binding-digest', lambda:ontology.validate_manager_binding(
            SimpleNamespace(root=f.root), expected_actor, {**binding, 'sha256':None}, []), OntologyError, 'invalid_digest')
        reject('ontology-ordinary2M-bound-unchanged', lambda:read_bytes(canonical), OntologyError, 'input_too_large')
        try:
            safe_read_bytes(f.root, task_path, max_bytes=2000000)
        except MemoryError as exc:
            observations.append(dict(case='memory-ordinary-explicit2M-bound-unchanged', passed=True, rejection=exc.code))
        else:
            raise AssertionError('ordinary memory bound changed')
        if canonical.read_bytes() != raw:
            raise AssertionError('fixture not restored')
    finally:
        f.doCleanups()
result = dict(status='passed', observations=observations,
    source_manifest=dict(path=str((OUT/'adoption-manifest.json').relative_to(ROOT)), sha256=sha((OUT/'adoption-manifest.json').read_bytes())),
    script=dict(path=str(Path(__file__).relative_to(ROOT)), sha256=sha(Path(__file__).read_bytes())),
    limits=['Complete staged owner modules and valid isolated6M Task with actual pinned provider.',
            'Only drift injection wraps real validation; no owner/capacity/provider checks mocked.',
            'No live source, canonical Task, native process, publication or qualification changes.'])
with (OUT / 'owner-reader-tests-run2.json').open('x') as stream:
    stream.write(json.dumps(result, indent=2)+'\n')
print(json.dumps(dict(status='passed', cases=len(observations), result_sha256=sha((OUT/'owner-reader-tests-run2.json').read_bytes()))))
