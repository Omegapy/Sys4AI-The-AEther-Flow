"""Capture bounded current native metadata; no canonical mutation or wake."""
from team import *
import datetime
import sqlite3
import tomllib

slot = sys.argv[1]
assert slot in ('A', 'B', 'RA', 'RB', 'SEN', 'IMPL')
aid = 'G5-CORPUS-' + slot
task_before = ref(TASKDIR / 'task.json')
s = state()
o = s['orchestration']
a = o['assignments'][aid]
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert o['subtasks']['CORPUS-INVENTORY']['round'] == 5
assert a['state'] == 'completed' and a['observations']
roster_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-correction1-native-roster.json'))
roster = json.loads((ROOT / roster_ref['path']).read_bytes())
assert roster['receipt']['tool'] == 'collaboration.list_agents'
entries = roster['receipt']['result']['agents']
completed = lambda value: value == 'completed' or isinstance(value, dict) and set(value) == {'completed'}
present = [r for r in entries if r['agent_name'] == a['native_id']]
assert len(present) <= 1
if present:
    assert completed(present[0]['agent_status'])
retained = a['observations'][-1]
assert retained['receipt']['tool'] == 'collaboration.list_agents'
assert completed(next(r['agent_status'] for r in retained['receipt']['result']['agents'] if r['agent_name'] == a['native_id']))
assert len({r['agent_name'] for r in entries}) == len(entries)
for actor in ('/root', '/root/migration_manager_g5'):
    actor_rows = [r for r in entries if r['agent_name'] == actor]
    assert len(actor_rows) == 1 and actor_rows[0]['agent_status'] == 'running', actor
active = sum(not completed(r['agent_status']) for r in entries)
assert 4 - active > 0
config = pathlib.Path('/Users/alex.omegapy/.codex/config.toml')
raw = config.read_bytes()
cfg = tomllib.loads(raw.decode())
agents = cfg.get('agents', {})
assert agents.get('default_subagent_model') is None
assert agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values())
assert not (ROOT / '.codex/config.toml').exists()
database = pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite')
conn = sqlite3.connect(database.as_uri() + '?mode=ro', uri=True)
root_id = '01a12668-55c4-7ab3-a040-31cc870dd8b3'
manager_id = '01a12735-fd3b-72c0-9878-0ae247bda68b'
rows = conn.execute("SELECT id, source, model, reasoning_effort FROM threads WHERE id IN (?,?) OR CASE WHEN json_valid(source) THEN json_extract(source, '$.subagent.thread_spawn.agent_path') END = ?", (root_id, manager_id, a['native_id'])).fetchall()
conn.close()
rows = [dict(zip(('id', 'source', 'model', 'reasoning_effort'), row)) for row in rows]
assert len(rows) == 3 and len({r['id'] for r in rows}) == 3
assert all(r['model'] == 'gpt-6-astra' and r['reasoning_effort'] == 'xhigh' for r in rows)
manager = next(r for r in rows if r['id'] == manager_id)
worker = next(r for r in rows if r['id'] not in (root_id, manager_id))
ms = json.loads(manager['source'])['subagent']['thread_spawn']
ws = json.loads(worker['source'])['subagent']['thread_spawn']
assert ms['parent_thread_id'] == root_id and ms['agent_path'] == o['writer']
assert ws['parent_thread_id'] == manager_id and ws['agent_path'] == a['native_id']
value = {
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'task_revision': s['revision'], 'same_native': a['native_id'],
    'current_native_rows': rows, 'current_model': 'gpt-6-astra', 'current_effort': 'xhigh',
    'safe_config_sha256': hashlib.sha256(raw).hexdigest(), 'overrides': False,
    'current_roster': roster_ref, 'retained_actual_completion': retained,
    'capacity': 4, 'observed_active': active, 'available_slots': 4 - active,
    'role': a['role'], 'canonical_settings': o['settings'],
    'inheritance': 'Actual current root/manager/same-worker registry equality and original parent/path, separate from global defaults and historical claims. No model/effort mutation, override, replacement or wake.',
    'scope': 'Read-only exact native metadata, current config override checks and genuine retained completion. No rollout content, current candidate content or new terminal inference from roster omission.'
}
assert ref(TASKDIR / 'task.json') == task_before
path = BASE / ('corpus-' + slot + '-reader-round5-correction1-current-native-settings.json')
with path.open('x') as stream:
    json.dump(value, stream, indent=2)
    stream.write('\n')
print(json.dumps({'settings': ref(path), 'task_revision': s['revision'], 'same_native': a['native_id'], 'model': value['current_model'], 'effort': value['current_effort'], 'available_slots': 4 - active}), flush=True)
