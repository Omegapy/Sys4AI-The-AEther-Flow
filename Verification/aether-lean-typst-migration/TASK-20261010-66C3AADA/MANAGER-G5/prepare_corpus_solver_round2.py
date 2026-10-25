"""Prepare one same-origin solver handoff; no canonical mutation or native wake."""
from team import *
import datetime
import tomllib

slot = sys.argv[1]
assert slot in ('A', 'B')
aid = 'G5-CORPUS-' + slot
sid = 'CORPUS-INVENTORY'
s = state()
o = s['orchestration']
st = o['subtasks'][sid]
a = o['assignments'][aid]
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert st['round'] == 2 and st['baseline']['category'] == 'extra-complex'
assert len(st['baseline']['criteria']) == 3 and len(st['baseline']['slots']) == 6
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/corpus_' + slot.lower()
bl = st['baseline']


def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)


roster_ref = ref(BASE / ('corpus-' + slot + '-round2-native-roster.json'))
roster = json.loads((ROOT / roster_ref['path']).read_bytes())
assert roster['receipt']['tool'] == 'collaboration.list_agents'
entries = roster['receipt']['result']['agents']
present = [entry for entry in entries if entry['agent_name'] == a['native_id']]
if present:
    assert len(present) == 1 and isinstance(present[0]['agent_status'], dict)
    assert set(present[0]['agent_status']) == {'completed'}
retained_name = 'corpus-A-r1v2-terminal-observation.json' if slot == 'A' else 'corpus-solver-terminal-roster.json'
retained_ref = ref(BASE / retained_name)
retained = json.loads((ROOT / retained_ref['path']).read_bytes())
assert a['observations'][-1]['receipt'] == retained['receipt']
retained_entry = next(x for x in retained['receipt']['result']['agents'] if x['agent_name'] == a['native_id'])
assert isinstance(retained_entry['agent_status'], dict) and set(retained_entry['agent_status']) == {'completed'}
active = sum(not (isinstance(x['agent_status'], dict) and set(x['agent_status']) == {'completed'})
             for x in entries)
assert roster['total_slots'] == 4 and roster['available_slots'] == 4 - active > 0
config = pathlib.Path('/Users/alex.omegapy/.codex/config.toml')
raw = config.read_bytes()
cf = tomllib.loads(raw.decode())
agents = cf.get('agents', {})
assert agents.get('default_subagent_model') is None
assert agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values())
assert not (ROOT / '.codex/config.toml').exists()
assert cf.get('model') == 'gpt-6-astra' and cf.get('model_reasoning_effort') == 'high'
inheritance = keep('corpus-' + slot + '-round2-native-settings.json', {
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'current_native_roster': roster_ref, 'retained_actual_terminal': retained_ref,
    'same_native_id': a['native_id'], 'current_canonical_state': a['state'],
    'roster_omission_boundary': 'If absent, the current roster proves no stop. Exact retained actual terminal receipt separately equals this same native assignment latest canonical observation; no intervening wake is invented.',
    'config': {'path': str(config), 'sha256': hashlib.sha256(raw).hexdigest(),
               'model': cf['model'], 'reasoning_effort': cf['model_reasoning_effort'],
               'default_subagent_model': None, 'default_subagent_reasoning_effort': None,
               'custom_agent_config_files': {}, 'project_config_exists': False},
    'settings': o['settings'],
    'inheritance': 'Same original native ID through supported followup_task; no new spawn/fork/model/effort override. Original exact inherited settings retained.',
    'capacity': {'total': 4, 'observed_active': active, 'available': roster['available_slots']},
    'delegation': 'Existing generation 5 manager authority. No nested worker delegation.',
    'independence': 'Only identical current common packet and this solver own previous proposal are supplied. Old accepted shared inventory is common product provenance. Current peer drafts/reviews remain sealed; no new initial scientific independence claim.'
})
run = subprocess.run([PYTHON, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                      '--repo-root', '.', 'list', '--format', 'json'], capture_output=True, text=True)
assert run.returncode == 0, run.stderr
catalog = json.loads(run.stdout)
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
catalog_ref = keep('catalog-' + aid + '-round2-current.json', catalog)
selected = next(x for x in catalog['valid_roles'] if x['name'] == a['role']['name'])
assert selected['valid']
role = copy.deepcopy(a['role'])
role['catalog'] = catalog_ref
for path_key, hash_key, source_key in (
        ('agents_path', 'agents_sha256', 'agents_file'), ('role_path', 'role_sha256', 'role_file')):
    assert role[path_key] == selected[source_key]
    assert ref(role[path_key])['sha256'] == role[hash_key] == selected[hash_key]
packet_ref = next(x for x in bl['inputs'] if x['path'].endswith('inputs-G5-CORPUS-round2.json'))
packet = json.loads((ROOT / packet_ref['path']).read_bytes())
prior_id = 'G5-CORPUS-A-R1V2-CANDIDATE' if slot == 'A' else 'G5-CORPUS-B-R1-CANDIDATE'
prior = artifact_ref(prior_id)
original_contract = json.loads((BASE / ('contract-' + aid + '.json')).read_bytes())
work = str((TASKDIR / 'artifacts/orchestration/work' / aid).relative_to(ROOT))
assert a['fit']['writes'] == [work]
contract = copy.deepcopy(original_contract)
contract.update(
    role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], round=2,
    additional_context=[inheritance, prior],
    objective=bl['objective'], criteria=bl['criteria'], protected=bl['protected'],
    instructions=packet['instructions'] + '\n\n' +
        'Your own prior canonical proposal is ' + prior['path'] + ' SHA256 ' + prior['sha256'] +
        '. Preserve it and every prior own file; write current successors under your own round2 directory. '
        'Return only candidate path/hash/status until the manager has the complete current canonical set. '
        'Do not read another current solver draft, review or senior material.',
    writes=[work],
    admission='First read root guidance, both role files, exact current contract/common inputs and own prior proposal. Before scientific authoring, follow the required complete communication, physics-writing specialization, adapter and exact packet order. Save an exact read acknowledgement with source provenance and current role digests in your own round2 evidence. Wait in the same native turn for committed assignment.reads and admitted collaboration checkpoints/new release. No substantive candidate, source write or native operation before that release.',
    scope='Same original whole-corpus solver and fixed own Task work root only. Complete three-criterion applicability and affected evidence successors; unchanged science/claims/obligations preserved. Old history does not provide a new independent first pass. No canonical Task/Plan/map, role, shared source, knowledge, Git or external publication writes. No nested agents or settings override.'
)
contract_ref = keep('contract-' + aid + '-round2.json', contract)
context = [baseline_ref(sid), *bl['inputs'], inheritance, prior, contract_ref]
for rr in context:
    assert ref(rr['path']) == rr, rr
fit = copy.deepcopy(a['fit'])
fit['rationale'] = (
    'Same original solver with a current valid fully reread role pair. Preserve the complete nine-paper problem, '
    'all three criteria and individual obligations; independently reassess affected current reader/target/formal/pilot links '
    'and their exact old-to-current deltas. Retain historical science and current proposal isolation. ' +
    ('The mathematics role fits formal/domain/dependency coverage.'
     if slot == 'A' else 'The combined role is needed for inseparable physical, formal and interpretive/source-fidelity boundaries.'))
prepared = keep('corpus-' + slot + '-round2-handoff-prepared.json', {
    'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': {'tools': ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'],
                'depth': 3, 'available_slots': roster['available_slots'],
                'evidence': [inheritance, roster_ref, retained_ref]},
    'context': context,
    'reason': 'Material exact current evidence refresh under original014 and unchanged full team/scope. Same original completed native and inherited settings; queue exact contract before input commit and wake only afterward.'
})
assert state()['revision'] == s['revision']
print(json.dumps({'contract': contract_ref, 'prepared': prepared, 'native': a['native_id'],
                  'baseline': st['digest'], 'round': st['round'],
                  'canonical_mutations': 0, 'native_wakes': 0}), flush=True)
