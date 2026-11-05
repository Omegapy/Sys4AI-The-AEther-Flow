"""Prepare the same senior's material continuation after current mapped passes."""
from team import *
import datetime
import tomllib

sid, aid, slot = 'CORPUS-INVENTORY', 'G5-CORPUS-SEN', 'SEN'
s = state()
task_before = ref(TASKDIR/'task.json')
o = s['orchestration']
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
a = o['assignments'][aid]
assert a['state'] == 'completed'
assert a['native_id'] == '/root/migration_manager_g5/corpus_senior'
assert a['function'] == 'senior' and a['slot'] == slot
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

st = owner.current_subtask(o, sid, s, ROOT, TASKDIR)
bl = st['baseline']
assert st['round'] == 5 and bl['category'] == 'extra-complex'
assert len(bl['criteria']) == 3
assert {x['slot'] for x in bl['slots']} == {'A', 'B', 'RA', 'RB', 'SEN', 'IMPL'}
cids = owner.candidate_set(o, sid, s, ROOT, TASKDIR)
rids = owner.review_set(o, sid, cids, ROOT, TASKDIR)
assert len(cids) == len(rids) == 2


def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)


def completed(value):
    return value == 'completed' or isinstance(value, dict) and set(value) == {'completed'}


roster_ref = ref(BASE / 'corpus-SEN-reader-round5-native-roster.json')
roster = json.loads((ROOT / roster_ref['path']).read_bytes())
assert roster['receipt']['tool'] == 'collaboration.list_agents'
entries = roster['receipt']['result']['agents']
retained_refs = []
for prior in ('A', 'B', 'RA', 'RB', 'SEN'):
    identity = 'G5-CORPUS-' + prior
    assignment = o['assignments'][identity]
    assert assignment['state'] == 'completed' and assignment['observations']
    rows = [x for x in entries if x['agent_name'] == assignment['native_id']]
    assert len(rows) <= 1
    if rows:
        assert completed(rows[0]['agent_status'])
    rr = roster['retained_terminal_observations'][identity]
    assert ref(rr['path']) == rr
    receipt = json.loads((ROOT / rr['path']).read_bytes())['receipt']
    assert receipt['tool'] == 'collaboration.list_agents'
    assert assignment['observations'][-1]['receipt'] == receipt
    assert completed(next(x['agent_status'] for x in receipt['result']['agents']
                          if x['agent_name'] == assignment['native_id']))
    retained_refs.append(rr)
assert len({x['agent_name'] for x in entries}) == len(entries)
for actor in ('/root', '/root/migration_manager_g5'):
    matches = [x for x in entries if x['agent_name'] == actor]
    assert len(matches) == 1 and not completed(matches[0]['agent_status']), actor
active = sum(not completed(x['agent_status']) for x in entries)
assert roster['total_slots'] == 4 and roster['available_slots'] == 4 - active > 0

config = pathlib.Path('/Users/alex.omegapy/.codex/config.toml')
raw = config.read_bytes()
cf = tomllib.loads(raw.decode())
agents = cf.get('agents', {})
settings_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-current-native-settings.json'))
settings = json.loads((ROOT / settings_ref['path']).read_bytes())
assert settings['task_revision'] == s['revision'] and settings['same_native'] == a['native_id']
assert settings['overrides'] is False and settings['canonical_settings'] == o['settings']
assert settings['safe_config_sha256'] == hashlib.sha256(raw).hexdigest()
assert settings['current_roster'] == roster_ref
assert settings['current_model'] == 'gpt-6-astra' and settings['current_effort'] == 'xhigh'
current_rows = settings['current_native_rows']
assert len(current_rows) == 3 and len({r['id'] for r in current_rows}) == 3
assert all(r['model'] == settings['current_model'] and r['reasoning_effort'] == settings['current_effort'] for r in current_rows)
root_row = next(r for r in current_rows if r['id'] == '01a12668-55c4-7ab3-a040-31cc870dd8b3')
manager_row = next(r for r in current_rows if r['id'] == '01a12735-fd3b-72c0-9878-0ae247bda68b')
worker_row = next(r for r in current_rows if r['id'] not in (root_row['id'], manager_row['id']))
manager_source = json.loads(manager_row['source'])['subagent']['thread_spawn']
worker_source = json.loads(worker_row['source'])['subagent']['thread_spawn']
assert manager_source['parent_thread_id'] == root_row['id'] and manager_source['agent_path'] == o['writer']
assert worker_source['parent_thread_id'] == manager_row['id'] and worker_source['agent_path'] == a['native_id']

assert agents.get('default_subagent_model') is None
assert agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values())
assert not (ROOT / '.codex/config.toml').exists()
run = subprocess.run([PYTHON, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                      '--repo-root', '.', 'list', '--format', 'json'], capture_output=True, text=True)
assert run.returncode == 0, run.stderr
catalog = json.loads(run.stdout)
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
entry = next(x for x in catalog['valid_roles'] if x['name'] == a['role']['name'])
assert entry['valid']
role = copy.deepcopy(a['role'])
for pk, hk, ek in (('agents_path', 'agents_sha256', 'agents_file'),
                   ('role_path', 'role_sha256', 'role_file')):
    assert role[pk] == entry[ek] and ref(role[pk])['sha256'] == role[hk] == entry[hk]
pair_ref = ref(BASE / 'corpus-SEN-reader-round5-role-read-observation.json')
pair = json.loads((ROOT / pair_ref['path']).read_bytes())
assert pair['assignment'] == aid and pair['full_pair_read'] is True
assert pair['agents'] == ref(role['agents_path']) and pair['role'] == ref(role['role_path'])
assert pair['actual_tool_chunks']

instructions_path = BASE / 'corpus-senior-reader-round5-conditional-instructions.md'
instructions_ref = ref(instructions_path)
assert instructions_ref['sha256'] == '33f1f5495cde5923c922b55d0f3923f482d77af987bb134a030652190985cfab'
context_ref = ref(BASE / 'corpus-current-senior-context-reader-round5.json')
context = json.loads((ROOT / context_ref['path']).read_bytes())
assert set(context['candidate_ids']) == set(cids) and set(context['review_ids']) == set(rids)
assert context['baseline'] == st['digest'] and context['round'] == 5
for rr in context['evidence']:
    assert ref(rr['path']) == rr
prior = artifact_ref('G5-CORPUS-SEN-R4-SYNTHESIS')
current_refs = ([artifact_ref(o['candidates'][cid]['artifact_id']) for cid in cids]
                + [artifact_ref(o['reviews'][rid]['findings']) for rid in rids])
for rr in [baseline_ref(sid), *bl['inputs'], *current_refs, prior, instructions_ref, context_ref]:
    assert ref(rr['path']) == rr

manager_inheritance = keep('corpus-SEN-reader-round5-manager-native-settings.json', {
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'same_native_id': a['native_id'], 'current_canonical_state': a['state'],
    'current_native_roster': roster_ref, 'retained_actual_terminals': retained_refs,
    'roster_omission_boundary': 'Absence is not terminal evidence. Each same canonical assignment latest actual completed receipt is independently retained and exact; present nonterminal owners fail.',
    'current_native_settings': settings_ref,
    'actual_native_model': settings['current_model'], 'actual_native_effort': settings['current_effort'],
    'config': {'path': str(config), 'sha256': hashlib.sha256(raw).hexdigest(),
               'model': cf.get('model'), 'reasoning_effort': cf.get('model_reasoning_effort'),
               'default_subagent_model': None, 'default_subagent_reasoning_effort': None,
               'custom_agent_config_files': {}, 'project_config_exists': False},
    'settings': o['settings'], 'role_read_observation': pair_ref,
    'inheritance': 'Same original native senior through material input-before-followup. No spawn, model or effort override. All current candidates and material findings are intentionally supplied; no independent-solver claim.',
    'capacity': {'total': 4, 'observed_active': active, 'available': roster['available_slots']}
})
inheritance = keep('corpus-SEN-reader-round5-native-settings.json', {
    'same_native_id': a['native_id'], 'actual_native_model': settings['current_model'],
    'actual_native_effort': settings['current_effort'], 'overrides': False,
    'canonical_settings': o['settings'], 'same_owner_prior_status': 'completed',
    'parent_chain': [
        {'thread_id': root_row['id'], 'role': 'root', 'model': root_row['model'], 'effort': root_row['reasoning_effort']},
        {'thread_id': manager_row['id'], 'parent_thread_id': root_row['id'], 'agent_path': o['writer'], 'model': manager_row['model'], 'effort': manager_row['reasoning_effort']},
        {'thread_id': worker_row['id'], 'parent_thread_id': manager_row['id'], 'agent_path': a['native_id'], 'model': worker_row['model'], 'effort': worker_row['reasoning_effort']}
    ],
    'manager_provenance_sha256': manager_inheritance['sha256'],
    'config': {'sha256': hashlib.sha256(raw).hexdigest(), 'configured_model': cf.get('model'), 'configured_effort': cf.get('model_reasoning_effort'), 'subagent_overrides': False, 'project_config_exists': False},
    'capacity': {'total': 4, 'observed_active': active, 'available': roster['available_slots']},
    'scope': 'Metadata projection, not a native tool receipt. Full manager roster and retained receipt bodies are not worker required reads. All actual current candidates and mapped finals are intentionally supplied separately after their first-assessment and terminal gates.',
    'settings_basis': 'Actual unchanged native parent chain/model/effort equality; defaults and older claims remain separately attributed.'
})
role['catalog'] = keep('catalog-G5-CORPUS-SEN-reader-round5-current.json', catalog)
extra = [*current_refs, prior, instructions_ref, context_ref, inheritance]
packet_ref = next(x for x in bl['inputs'] if x['path'].endswith('inputs-G5-CORPUS-reader-round5.json'))
assert ref(packet_ref['path']) == packet_ref
packet = json.loads((ROOT / packet_ref['path']).read_bytes())
prior_contract_path = str((BASE/'contract-G5-CORPUS-SEN-round4.json').relative_to(ROOT))
prior_contracts = [r for r in a['context'] if r['path'] == prior_contract_path]
assert len(prior_contracts) == 1 and ref(prior_contract_path) == prior_contracts[0]
contract = json.loads((ROOT/prior_contract_path).read_bytes())
work = str((TASKDIR / 'artifacts/orchestration/work' / aid).relative_to(ROOT))
assert a['fit']['writes'] == [work]
contract.update(
    role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], round=5,
    additional_context=extra, candidate_ids=cids, review_ids=rids,
    objective=bl['objective'], criteria=bl['criteria'], protected=bl['protected'], writes=[work],
    instructions=instructions_path.read_text() + '\n\nCommon duties:\n' + packet['instructions'],
    admission='Required reads only after exact material message and committed assignment.inputs. Save accurate current acknowledgement with provenance and role digests; remain in the same native turn for committed reads, fresh start/interface checkpoints and NEW substantive release.',
    scope='Same original senior and fixed own work root only. Preserve all prior files and current shared sources. No canonical Task/Plan/map/role/knowledge/shared source/Git/external writes, nested delegation or settings override. The same separate implementer remains required after manager acceptance.'
)
cp = keep('contract-G5-CORPUS-SEN-reader-round5.json', contract)
fit = copy.deepcopy(a['fit'])
fit['rationale'] = (
    'Same original senior, with current valid fully read combined role and the genuine exact current '
    'candidate/mapped-pass set. Coherent whole-corpus semantic, physical, mathematical and interpretive '
    'applicability is inseparable; preserve complete coverage and every material disposition. '
    'Historical synthesis is provenance, not current acceptance.')
prepared = keep('corpus-SEN-reader-round5-handoff-prepared.json', {
    'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': {'tools': ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'],
                'depth': 3, 'available_slots': roster['available_slots'],
                'evidence': [manager_inheritance, inheritance, roster_ref, pair_ref, settings_ref, *retained_refs]},
    'context': [baseline_ref(sid), *bl['inputs'], *extra, cp],
    'reason': 'Current exact candidates and genuine mapped passes are eligible. Preserve the same senior and all historical material; exact send_message then assignment.inputs must precede same-native followup, reads and checkpoints.'
})
assert state() == s and ref(TASKDIR/'task.json') == task_before
print(json.dumps({'contract': cp, 'prepared': prepared, 'candidate_ids': cids,
                  'review_ids': rids, 'baseline': st['digest'], 'round': 5,
                  'canonical_mutations': 0, 'native_wakes': 0}), flush=True)
