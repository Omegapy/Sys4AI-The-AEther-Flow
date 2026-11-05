"""Same-owner pilot successor through the existing canonical definition route."""
from team import *
import datetime, sqlite3, tomllib

s = state()
assert s['revision'] == 1322 and s['orchestration']['writer'] == '/root/migration_manager_g5'
prepared = json.loads((BASE / 'pilot-delivery-round5-prepared.json').read_bytes())
old = s['orchestration']['subtasks']['PILOT-DELIVERY']
a = s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert old['round'] == 4 and a['state'] == 'completed'
assert a['native_id'] == '/root/migration_manager_g5/pilot_delivery'
assert {k:v for k,v in old['baseline'].items() if k != 'inputs'} == {k:v for k,v in prepared['baseline'].items() if k != 'inputs'}
assert len(prepared['baseline']['criteria']) == 6 and len(prepared['fit']['writes']) == 2
retained = a['observations'][-1]
saved = [x for x in retained['receipt']['result']['agents'] if x['agent_name'] == a['native_id']]
assert len(saved) == 1 and isinstance(saved[0]['agent_status'], dict) and 'completed' in saved[0]['agent_status']
for r in retained['changes']:
    assert ref(r['path']) == r
roster_ref = ref(BASE / 'pilot-delivery-round5-current-native-roster.json')
roster = json.loads((ROOT / roster_ref['path']).read_bytes())
age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds()
assert 0 <= age <= 180
entries = roster['receipt']['result']['agents']
assert not any(x['agent_name'] == a['native_id'] for x in entries)
assert sum(x['agent_status'] == 'running' for x in entries) == 2
assert roster['available_slots'] == 2 and roster['total_slots'] == 4
con = sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro', uri=True)
con.row_factory = sqlite3.Row
rows = [dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?', (x,)).fetchone())
        for x in ['01a12668-55c4-7ab3-a040-31cc870dd8b3', '01a12735-fd3b-72c0-9878-0ae247bda68b',
                  '01a1430c-9c2b-7731-b0db-1fc44618f1c6']]
con.close()
assert all(x['model'] == 'gpt-6-astra' and x['reasoning_effort'] == 'xhigh' for x in rows)
native = json.loads(rows[-1]['source'])['subagent']['thread_spawn']
assert native['parent_thread_id'] == rows[1]['id'] and native['agent_path'] == a['native_id'] and native['depth'] == 2
raw = pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes()
cfg = tomllib.loads(raw.decode())
agents = cfg.get('agents', {})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values())
assert not (ROOT / '.codex/config.toml').exists()
catalog = json.loads((ROOT / prepared['role']['catalog']['path']).read_bytes())
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
chosen = next(x for x in catalog['valid_roles'] if x['name'] == 'physics-delivery-engineer')
for path_key, hash_key in [('agents_path', 'agents_sha256'), ('role_path', 'role_sha256')]:
    assert ref(prepared['role'][path_key])['sha256'] == prepared['role'][hash_key] == chosen[hash_key]
contract = json.loads((ROOT / prepared['contract']['path']).read_bytes())
for r in contract['sources']:
    assert ref(r['path']) == r


def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)


settings_ref = keep('pilot-delivery-round5-current-native-settings.json', {
    'task_revision': 1322, 'same_native': a['native_id'], 'current_native_rows': rows,
    'current_model': 'gpt-6-astra', 'current_effort': 'xhigh',
    'safe_config_sha256': hashlib.sha256(raw).hexdigest(), 'overrides': False,
    'current_roster': roster_ref, 'retained_actual_pilot_completion': retained,
    'capacity': 4, 'observed_active': 2, 'available_slots': 2,
    'role': prepared['role'], 'role_reads': 'Both complete files freshly read in be8a81; exact current catalog and hashes checked. Generic accountable source/correspondence/native delivery fit, no new scientific argument or independent self-review.',
    'canonical_settings': a['settings'],
    'inheritance': 'Actual current native equality and original parent/path retained. Historical high descriptions remain historical; actual current xhigh is observed, not inferred from global defaults. No model/effort mutation, replacement or override.',
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat()})
argv = [PYTHON, '-B', '.agents/skills/agent-task/scripts/task_state.py', '--project-root', str(ROOT),
        '--format', 'json', 'curator-awareness']
for scope in prepared['fit']['writes']:
    argv.extend(['--scope', scope])
outcome = subprocess.run(argv, capture_output=True, text=True)
awareness = keep('pilot-delivery-round5-current-awareness.json', {
    'argv': argv, 'returncode': outcome.returncode, 'stdout': outcome.stdout, 'stderr': outcome.stderr})
assert outcome.returncode == 0 and json.loads(outcome.stdout)['curator_awareness']['state'] == 'clear'
req = keep('pilot-delivery-round5-definition-request.json', {
    'label': 'pilot-delivery-round5-definition', 'kind': 'subtask.revise',
    'data': {'subtask_id': 'PILOT-DELIVERY', 'baseline': prepared['baseline'],
             'reason': 'Genuine current PROJECTOR R8 verification, Native R12/Target R10 and renewed delivery dependencies require affected original012/013 result/correspondence/native delivery successors. Preserve completed R4 and all earlier history, same generic owner/two roots/six criteria and full scope.'},
    'summary': 'Freeze the same pilot R5 affected current-evidence successor after actual original009 verification and original012 activation.',
    'evidence': [prepared['contract']['path'] + ' SHA256 ' + prepared['contract']['sha256'],
                 settings_ref['path'] + ' SHA256 ' + settings_ref['sha256'],
                 awareness['path'] + ' SHA256 ' + awareness['sha256'],
                 'Actual verification1322 and Plan438; all62 selected current sources and10 Research preimages bound.'],
    'current_summary': 'Original009 current R8 evidence verified; original012 current narrative/correspondence work then separately013 delivery remain. Original014 corpus links, sealed015 Foundations and all33 requirements/34 units/nine papers remain.',
    'next_step': 'Send exact material R5 packet to the same stopped pilot, commit assignment.inputs before followup, then fresh reads/current checkpoints/new original012 release.'})
assert state()['revision'] == 1322
completed = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'),
                            str(ROOT / req['path'])], cwd=ROOT)
raise SystemExit(completed.returncode)
