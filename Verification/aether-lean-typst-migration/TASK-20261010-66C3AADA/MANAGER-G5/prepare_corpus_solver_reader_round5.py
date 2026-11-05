"""Prepare one same-origin solver handoff; no canonical mutation or native wake."""
from team import *
import datetime
import tomllib

slot = sys.argv[1]
assert slot in ('A', 'B')
aid = 'G5-CORPUS-' + slot
sid = 'CORPUS-INVENTORY'
task_before = ref(TASKDIR/'task.json')
s = state()
o = s['orchestration']
st = o['subtasks'][sid]
a = o['assignments'][aid]
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert st['round'] == 5 and st['baseline']['category'] == 'extra-complex'
assert len(st['baseline']['criteria']) == 3 and len(st['baseline']['slots']) == 6
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/corpus_' + slot.lower()
bl = st['baseline']


def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)


# Preparation consumes a newly observed same-native/settings/role packet. It
# never treats a global default or absent roster row as actual inheritance/stop.
def is_completed(value):
    return value == 'completed' or isinstance(value, dict) and set(value) == {'completed'}

settings_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-current-native-settings.json'))
settings = json.loads((ROOT / settings_ref['path']).read_bytes())
assert settings['task_revision'] == s['revision']
assert settings['same_native'] == a['native_id'] and settings['overrides'] is False
assert settings['current_model'] == 'gpt-6-astra' and settings['current_effort'] == 'xhigh'
rows = settings['current_native_rows']
assert len(rows) == 3 and len({r['id'] for r in rows}) == 3
assert all(r['model'] == settings['current_model'] and r['reasoning_effort'] == settings['current_effort'] for r in rows)
root_row = next(r for r in rows if r['id'] == '01a12668-55c4-7ab3-a040-31cc870dd8b3')
manager_row = next(r for r in rows if r['id'] == '01a12735-fd3b-72c0-9878-0ae247bda68b')
worker_row = next(r for r in rows if r['id'] not in (root_row['id'], manager_row['id']))
manager_source = json.loads(manager_row['source'])['subagent']['thread_spawn']
worker_source = json.loads(worker_row['source'])['subagent']['thread_spawn']
assert manager_source['parent_thread_id'] == root_row['id'] and manager_source['agent_path'] == o['writer']
assert worker_source['parent_thread_id'] == manager_row['id'] and worker_source['agent_path'] == a['native_id']
assert settings['canonical_settings'] == o['settings']
roster_ref = settings['current_roster']
assert ref(roster_ref['path']) == roster_ref
roster = json.loads((ROOT / roster_ref['path']).read_bytes())
assert roster['receipt']['tool'] == 'collaboration.list_agents'
entries = roster['receipt']['result']['agents']
assert len({row['agent_name'] for row in entries}) == len(entries)
for actor in ('/root', '/root/migration_manager_g5'):
    current = [row for row in entries if row['agent_name'] == actor]
    assert len(current) == 1 and not is_completed(current[0]['agent_status']), actor
present = [r for r in entries if r['agent_name'] == a['native_id']]
assert len(present) <= 1
if present:
    assert is_completed(present[0]['agent_status'])
assert a['observations'] and settings['retained_actual_completion'] == a['observations'][-1]
retained = settings['retained_actual_completion']['receipt']
assert retained['tool'] == 'collaboration.list_agents'
retained_entry = next(r for r in retained['result']['agents'] if r['agent_name'] == a['native_id'])
assert is_completed(retained_entry['agent_status'])
active = sum(not is_completed(r['agent_status']) for r in entries)
assert settings['capacity'] == 4 and settings['observed_active'] == active
assert settings['available_slots'] == 4 - active > 0
config = pathlib.Path('/Users/alex.omegapy/.codex/config.toml')
raw = config.read_bytes()
assert hashlib.sha256(raw).hexdigest() == settings['safe_config_sha256']
cf = tomllib.loads(raw.decode())
agents = cf.get('agents', {})
assert agents.get('default_subagent_model') is None
assert agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values())
assert not (ROOT / '.codex/config.toml').exists()
role_read_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-role-read-observation.json'))
role_read = json.loads((ROOT / role_read_ref['path']).read_bytes())
assert role_read['assignment'] == aid and role_read['full_pair_read'] is True
assert role_read['agents'] == ref(a['role']['agents_path'])
assert role_read['role'] == ref(a['role']['role_path'])
assert role_read['actual_tool_chunks']
manager_inheritance = keep('corpus-' + slot + '-reader-round5-manager-native-settings.json', {
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'current_native_settings': settings_ref, 'current_native_roster': roster_ref,
    'same_native_id': a['native_id'], 'current_canonical_state': a['state'],
    'retained_actual_completion': settings['retained_actual_completion'],
    'roster_omission_boundary': 'Absence establishes no terminal. The retained genuine completed receipt equals this same assignment latest canonical observation; a present nonterminal row fails.',
    'config': {'path': str(config), 'sha256': hashlib.sha256(raw).hexdigest(),
               'model': cf.get('model'), 'reasoning_effort': cf.get('model_reasoning_effort'),
               'default_subagent_model': None, 'default_subagent_reasoning_effort': None,
               'custom_agent_config_files': {}, 'project_config_exists': False},
    'actual_native_model': settings['current_model'], 'actual_native_effort': settings['current_effort'],
    'settings': o['settings'], 'role_read_observation': role_read_ref,
    'inheritance': 'Current actual root/manager/same-worker equality and original parent/path are observed separately from defaults and historical claims. Same-native followup only; no spawn or model/effort override.',
    'capacity': {'total': 4, 'observed_active': active, 'available': settings['available_slots']},
    'delegation': 'Existing generation5 manager authority. No nested worker delegation.',
    'independence': 'Identical common packet plus only this solver own prior proposal. Accepted shared inventory is common product provenance. Current peer drafts remain sealed; no new initial scientific independence claim.'
})
# Worker-facing settings contain only needed identity/settings/status metadata.
# Full genuine roster/retained receipts remain manager runtime evidence, not
# current independent solver inputs or a newly reconstructed native receipt.
inheritance = keep('corpus-' + slot + '-reader-round5-native-settings.json', {
    'same_native_id': a['native_id'],
    'actual_native_model': settings['current_model'],
    'actual_native_effort': settings['current_effort'],
    'overrides': False,
    'canonical_settings': o['settings'],
    'parent_chain': [
        {'thread_id': root_row['id'], 'role': 'root', 'model': root_row['model'], 'effort': root_row['reasoning_effort']},
        {'thread_id': manager_row['id'], 'parent_thread_id': root_row['id'], 'agent_path': o['writer'], 'model': manager_row['model'], 'effort': manager_row['reasoning_effort']},
        {'thread_id': worker_row['id'], 'parent_thread_id': manager_row['id'], 'agent_path': a['native_id'], 'model': worker_row['model'], 'effort': worker_row['reasoning_effort']}
    ],
    'same_owner_prior_status': 'completed',
    'retained_status_basis': 'Manager checked the actual same-native completed receipt against the exact latest canonical observation; roster omission alone is not a stop.',
    'manager_provenance_sha256': manager_inheritance['sha256'],
    'scope': 'Metadata projection only, not a tool receipt or scientific evidence. Full manager runtime/retained roster bodies are not worker required reads. No peer final text is included.',
    'config': {'sha256': hashlib.sha256(raw).hexdigest(), 'configured_model': cf.get('model'), 'configured_effort': cf.get('model_reasoning_effort'), 'subagent_overrides': False, 'project_config_exists': False},
    'settings_basis': 'Actual existing root/manager/same-worker settings equality governs; global defaults and historical claims are separately attributed.',
    'capacity': {'total': 4, 'observed_active': active, 'available': settings['available_slots']},
    'independence': 'Identical whole common packet plus only own prior proposal; accepted shared corpus is product history. Current peers remain sealed. No pristine-context or new independent initial-invention claim.'
})
run = subprocess.run([PYTHON, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                      '--repo-root', '.', 'list', '--format', 'json'], capture_output=True, text=True)
assert run.returncode == 0, run.stderr
catalog = json.loads(run.stdout)
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
catalog_ref = keep('catalog-' + aid + '-reader-round5-current.json', catalog)
selected = next(x for x in catalog['valid_roles'] if x['name'] == a['role']['name'])
assert selected['valid']
role = copy.deepcopy(a['role'])
role['catalog'] = catalog_ref
for path_key, hash_key, source_key in (
        ('agents_path', 'agents_sha256', 'agents_file'), ('role_path', 'role_sha256', 'role_file')):
    assert role[path_key] == selected[source_key]
    assert ref(role[path_key])['sha256'] == role[hash_key] == selected[hash_key]
packet_ref = next(x for x in bl['inputs'] if x['path'].endswith('inputs-G5-CORPUS-reader-round5.json'))
assert ref(packet_ref['path']) == packet_ref
packet = json.loads((ROOT / packet_ref['path']).read_bytes())
prior_id = 'G5-CORPUS-' + slot + '-R4-CANDIDATE'
prior = artifact_ref(prior_id)
prior_contract_path = str((BASE / ('contract-' + aid + '-round4.json')).relative_to(ROOT))
prior_contracts = [r for r in a['context'] if r['path'] == prior_contract_path]
assert len(prior_contracts) == 1
prior_contract_ref = prior_contracts[0]
assert ref(prior_contract_ref['path']) == prior_contract_ref
original_contract = json.loads((ROOT / prior_contract_ref['path']).read_bytes())
work = str((TASKDIR / 'artifacts/orchestration/work' / aid).relative_to(ROOT))
assert a['fit']['writes'] == [work]
contract = copy.deepcopy(original_contract)
contract.update(
    role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], round=5,
    additional_context=[inheritance, prior],
    objective=bl['objective'], criteria=bl['criteria'], protected=bl['protected'],
    instructions=packet['instructions'] + '\n\n' +
        'Your own prior canonical proposal is ' + prior['path'] + ' SHA256 ' + prior['sha256'] +
        '. Preserve it and every prior own file; write current successors under your own round5 directory. '
        'Return only candidate path/hash/status until the manager has the complete current canonical set. '
        'Do not read another current solver draft, review or senior material. Select only needed own-assignment Task fields; do not print its full embedded native observation/receipt history. Full manager roster/settings evidence is not part of worker required reads.',
    writes=[work],
    admission='First read root guidance, both role files, exact current contract/common inputs and own prior proposal. Before scientific authoring, follow the required complete communication, physics-writing specialization, adapter and exact packet order. Save an exact read acknowledgement with source provenance and current role digests in your own round5 evidence. Wait in the same native turn for committed assignment.reads and admitted collaboration checkpoints/new release. No substantive candidate, source write or native operation before that release.',
    scope='Same original whole-corpus solver and fixed own Task work root only. Complete three-criterion applicability and affected evidence successors; unchanged science/claims/obligations preserved. Old history does not provide a new independent first pass. No canonical Task/Plan/map, role, shared source, knowledge, Git or external publication writes. No nested agents or settings override.'
)
contract_ref = keep('contract-' + aid + '-reader-round5.json', contract)
context = [baseline_ref(sid), *bl['inputs'], inheritance, prior, contract_ref]
for rr in context:
    assert ref(rr['path']) == rr, rr
fit = copy.deepcopy(a['fit'])
fit['rationale'] = (
    'Same original solver with a current valid fully reread role pair. Preserve the complete nine-paper problem, '
    'all three criteria and individual obligations; independently reassess affected current runtime/target/formal/pilot links '
    'and their exact old-to-current deltas. Retain historical science and current proposal isolation. ' +
    ('The mathematics role fits formal/domain/dependency coverage.'
     if slot == 'A' else 'The combined role is needed for inseparable physical, formal and interpretive/source-fidelity boundaries.'))
prepared = keep('corpus-' + slot + '-reader-round5-handoff-prepared.json', {
    'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': {'tools': ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'],
                'depth': 3, 'available_slots': settings['available_slots'],
                'evidence': [manager_inheritance, inheritance, roster_ref, settings_ref, role_read_ref]},
    'context': context,
    'prior_contract': prior_contract_ref,
    'reason': 'Material exact current evidence refresh under original014 and unchanged full team/scope. Same original completed native and inherited settings; queue exact contract before input commit and wake only afterward.'
})
assert ref(TASKDIR/'task.json') == task_before
print(json.dumps({'contract': contract_ref, 'prepared': prepared, 'native': a['native_id'],
                  'baseline': st['digest'], 'round': st['round'],
                  'canonical_mutations': 0, 'native_wakes': 0}), flush=True)
