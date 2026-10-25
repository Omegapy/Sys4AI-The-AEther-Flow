"""Prepare exact current normal repair preview; this never applies its changes."""
from pathlib import Path
import copy
import hashlib
import json
import os
import sys
import time
import traceback

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
import ontology_guard_setup as setup

def ref(path):
    path = Path(path)
    return {'path': path.relative_to(ROOT).as_posix(),
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}

def save(name, value):
    path = STAGE / name
    with path.open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2); stream.write('\n')
    return ref(path)

TASK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
PLAN = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
task_ref, plan_ref = ref(TASK), ref(PLAN)
assert task_ref['sha256'] == '00328bcbef39f1d30f903ce0850153583f147e1b38ee856668f43c544f9e1634'
assert plan_ref['sha256'] == '68c914e02414299c6def37ce733a0ddd9522c5945511e69137c9b598394ccd5b'
state = json.loads(TASK.read_bytes())
manager = state['orchestration']['assignments']['MANAGER-G5']
assert state['revision'] == 1231 and state['orchestration']['writer'] == '/root/migration_manager_g5'
assert manager['state'] == 'active' and manager['function'] == 'manager'
assert manager['native_id'] == '/root/migration_manager_g5'
engine_path = '.agents/skills/ontology/scripts/ontology_guards.py'
assert (ROOT / engine_path).read_bytes() == (STAGE / 'ontology_guards.preimage.py').read_bytes()
assert ref(STAGE / 'ontology_guards.py')['sha256'] == '8788af189da2a0bad97f527ebc4b913b0dfcd1f45bf5f6be7df7273126bc7199'
checks = json.loads((STAGE / 'checks.json').read_bytes())
regressions = json.loads((STAGE / 'owner-regressions.json').read_bytes())
reverse = json.loads((STAGE / 'reverse-pair.json').read_bytes())
assert checks['status'] == regressions['status'] == reverse['status'] == 'passed'
assert len(checks['outcomes']) == 13 and regressions['run'] == 2
config = json.loads((ROOT / 'ontology-advanced.yaml').read_bytes())
selected = config['profiles']['guards']
old_bootstrap_ref = selected['bootstrap']
bootstrap = json.loads((ROOT / old_bootstrap_ref['path']).read_bytes())
assert ref(ROOT / old_bootstrap_ref['path']) == old_bootstrap_ref
operation = 'ONTGUARD-AETHER-SNAPSHOT-PARENT-R1231-G5'
destination = setup.CONTROL + operation + '-bootstrap.json'
assert not (ROOT / destination).exists()
verification = save('verification.json', {
    'schema_version': 1, 'status': 'passed_staged_scope',
    'candidate': ref(STAGE / 'ontology_guards.py'),
    'preimage': ref(STAGE / 'ontology_guards.preimage.py'),
    'diff': ref(STAGE / 'engine.diff'),
    'finite_checks': ref(STAGE / 'checks.json'),
    'finite_check_driver': ref(STAGE / 'check_candidate.py'),
    'owner_regressions': ref(STAGE / 'owner-regressions.json'),
    'owner_regression_log': ref(STAGE / 'owner-regressions.log'),
    'owner_regression_driver': ref(STAGE / 'check_owner_regressions.py'),
    'owner_fixture_source': ref(STAGE / 'retained_snapshot_fixture.py'),
    'second_and_final_timing_pair': ref(STAGE / 'reverse-pair.json'),
    'retained_predecessor_bootstrap': old_bootstrap_ref,
    'retained_predecessor_verification': bootstrap['verification'],
    'scope': 'Thirteen finite traversal/identity/cleanup/resource checks and two isolated owner regressions; two complete live snapshot comparisons preserve exact 2332 key/value entries at Task1231. Owner regressions use mocked standards observations and synthetic fixture native receipts only.',
    'observed_timing_seconds': {'first': checks['outcomes'][-1]['elapsed_seconds'], 'reverse': reverse['elapsed_seconds']},
    'limits_and_semantics': 'All four independent context/target traversals, explicit producer inputs, complete authority/history/membership coverage, 5s/128MiB/10000 limits, enabled guard, lock/recheck/owner gates and all original file checks remain unchanged. One per-snapshot last-parent descriptor only; no cross-snapshot cache.',
    'remaining': 'Actual normal preview/backend, current exact setup grant, normal installation and original uncommitted Task event remain separate gates. Timings do not establish future whole-guard acceptance.',
})
bootstrap.update(operation_id=operation,
                 engine={'path': engine_path, 'sha256': ref(STAGE / 'ontology_guards.py')['sha256']},
                 verification=verification)
bootstrap_ref = save('bootstrap.json', bootstrap)
config['profiles']['guards']['bootstrap'] = {'path': destination, 'sha256': bootstrap_ref['sha256']}
config_ref = save('ontology-advanced.yaml', config)
sources = [(engine_path, STAGE / 'ontology_guards.py'),
           (destination, STAGE / 'bootstrap.json'),
           ('ontology-advanced.yaml', STAGE / 'ontology-advanced.yaml')]
changes = [{'path': dest, 'expected_sha256': ref(ROOT / dest)['sha256'] if (ROOT / dest).exists() else None,
            'sha256': ref(source)['sha256'], 'content': source.read_text()} for dest, source in sources]
for row in changes:
    assert any(row['path'] == prefix or row['path'].startswith(prefix.rstrip('/') + '/')
               for prefix in manager['fit']['writes'])
request = save('preview-request.json', {'operation_id': operation, 'changes': changes})
started = time.monotonic()
try:
    preview = setup.preview_repair(ROOT, operation_id=operation, changes=changes)
    preview_ref = save('supported-preview.json', preview)
except BaseException as exc:
    save('preview-failure.json', {'type': type(exc).__name__, 'message': str(exc),
         'traceback': traceback.format_exc(), 'elapsed_seconds': time.monotonic() - started,
         'request': request, 'task_before': task_ref, 'task_after': ref(TASK),
         'plan_before': plan_ref, 'plan_after': ref(PLAN), 'canonical_mutations': 0})
    raise
assert ref(TASK) == task_ref and ref(PLAN) == plan_ref
assert (ROOT / engine_path).read_bytes() == (STAGE / 'ontology_guards.preimage.py').read_bytes()
manifest = save('manifest.json', {
    'schema_version': 1, 'operation_id': operation, 'status': 'normal_preview_ready_not_applied',
    'task_boundary': task_ref, 'plan_boundary': plan_ref, 'verification': verification,
    'preview': preview_ref, 'preview_sha256': preview['preview_sha256'],
    'preview_seconds': time.monotonic() - started, 'pid': os.getpid(),
    'changes': [{**{key: row[key] for key in ('path', 'expected_sha256', 'sha256')},
                 'candidate': ref(source)} for row, (_, source) in zip(changes, sources)],
    'preserved_bindings': [old_bootstrap_ref, selected['contract'], selected['adapters'], bootstrap['repair'],
        ref(ROOT / '.agents/skills/ontology/scripts/ontology_guard_setup.py'),
        ref(ROOT / '.agents/skills/ontology/scripts/ontology_authority.py'),
        ref(ROOT / '.agents/skills/ontology/scripts/ontology_core.py'),
        ref(ROOT / 'ontology.yaml'), ref(STAGE.parent / 'delegation.json'),
        ref(ROOT / 'Roles/task-manager/AGENTS.md'), ref(ROOT / 'Roles/task-manager/ROLE.md')],
    'authority': 'Same active sole MANAGER-G5; all three paths are covered by current fit writes. Normal guard setup still requires a fresh actual native observation and exact reviewed grant; no prior exceptional recovery authority is reused.',
    'mutation_scope': 'Three selected files plus normal owner intent/receipt under control_records/ontology/guard-bootstrap. No Task/Plan, native runtime/profile, proof/source, scientific review or worker assignment mutation is part of this repair.',
})
print(json.dumps({'status': 'normal_preview_ready_not_applied', 'manifest': manifest,
                  'preview': preview_ref, 'preview_sha256': preview['preview_sha256'],
                  'preview_seconds': time.monotonic() - started, 'canonical_mutations': 0}))
