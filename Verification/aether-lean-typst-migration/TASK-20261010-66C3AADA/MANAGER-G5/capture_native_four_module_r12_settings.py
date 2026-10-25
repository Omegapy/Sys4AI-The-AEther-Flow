"""Read actual existing-native settings; global defaults do not relabel them."""
from pathlib import Path
from datetime import datetime, timezone
import sqlite3
import json
import hashlib
import tomllib

ROOT = Path.cwd()
BASE = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
ids = ['01a12668-55c4-7ab3-a040-31cc870dd8b3', '01a12735-fd3b-72c0-9878-0ae247bda68b',
       '01a12b8d-2fee-75f3-b4bb-c2e4e19266c6']
connection = sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro', uri=True)
connection.row_factory = sqlite3.Row
try:
    rows = [dict(connection.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?', (identity,)).fetchone()) for identity in ids]
finally:
    connection.close()
assert all(row['model'] == 'gpt-6-astra' and row['reasoning_effort'] == 'xhigh' for row in rows)
for row, parent, path in [(rows[1], ids[0], '/root/migration_manager_g5'),
                          (rows[2], ids[1], '/root/migration_manager_g5/native_trust')]:
    metadata = json.loads(row['source'])['subagent']['thread_spawn']
    assert metadata['parent_thread_id'] == parent and metadata['agent_path'] == path
raw = Path('/Users/alex.omegapy/.codex/config.toml').read_bytes()
config = tomllib.loads(raw.decode())
assert hashlib.sha256(raw).hexdigest() == 'f49c97a4b7a581453b11020e1319e7a9e9672d1c06a31bdfa76076c4d98e3557'
assert config.get('agents', {}) == {} and not (ROOT / '.codex/config.toml').exists()
catalog = json.loads((BASE / 'catalog-native-four-module-r12.json').read_bytes())
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
task = json.loads((ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json').read_bytes())
assignment = task['orchestration']['assignments']['G5-NATIVE']
assert task['revision'] == 1235 and assignment['state'] == 'completed' and assignment['round'] == 11
role = next(row for row in catalog['valid_roles'] if row['name'] == 'physics-delivery-engineer')
assert all(role[key] == assignment['role'][key] for key in ('agents_sha256', 'role_sha256'))
record = {
    'at': datetime.now(timezone.utc).isoformat(),
    'method': 'Read-only exact native registry rows, exact parent/path checks and nonsecret configuration fields only; no rollout bodies.',
    'rows': rows, 'effective_model': 'gpt-6-astra', 'effective_effort': 'xhigh',
    'native_equality': True, 'config_sha256': hashlib.sha256(raw).hexdigest(),
    'global_default': {'model': config.get('model'), 'effort': config.get('model_reasoning_effort')},
    'agent_overrides': {}, 'project_override': False, 'mutation': False,
    'configuration_disposition': 'Global default has changed to high; the actual existing root/G5/native owner remain xhigh. Preserve both facts, use the same existing agent with no override and verify its actual post-followup settings before substantive release.',
    'retained_failed_assertion': {'tool_chunk': '882f7a', 'exit_code': 1,
        'condition': 'Read-only assertion expected old config991a418b; no settings record/canonical event or native wake occurred.',
        'bounded_diagnosis': '8dfb5d exit0: all actual existing actors remain gpt-6-astra/xhigh; current configf49c97a4 defaulthigh, no agents/project overrides.'},
    'retained_actual_completion': assignment['observations'][-1],
    'current_native_only_roster': {'tool': 'collaboration.list_agents',
        'arguments': {'path_prefix': '/root/migration_manager_g5/native_trust'},
        'result': {'agents': [{'agent_name': '/root/migration_manager_g5/native_trust', 'agent_status': 'completed'}]},
        'attribution': 'Actual direct native tool in this turn; final R11 reports both writers exit0 and no open operation handles. Original complete final/terminal evidence remains separately retained.'},
    'capacity': 4, 'available_slots': 2,
    'capacity_basis': 'Root actual G5-prefix roster reports only G5 running and native/runtime completed; root coordinator running separately. No other owner awakened; Foundations stays stopped/sealed.',
}
path = BASE / 'native-four-module-r12-settings.json'
with path.open('x') as stream:
    json.dump(record, stream, indent=2); stream.write('\n')
print(json.dumps({'settings': {'path': path.relative_to(ROOT).as_posix(),
    'sha256': hashlib.sha256(path.read_bytes()).hexdigest()},
    'catalog_sha256': hashlib.sha256((BASE / 'catalog-native-four-module-r12.json').read_bytes()).hexdigest(),
    'valid_roles': len(catalog['valid_roles']), 'role_pair': {key: role[key] for key in ('agents_sha256', 'role_sha256')}}))
