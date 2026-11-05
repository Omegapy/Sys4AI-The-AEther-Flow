"""Conditional same-reviewer preparation; no canonical mutation or native wake."""
from team import *
import datetime
import tomllib

slot = sys.argv[1]
assert slot == 'RA'
letter = slot[-1]
aid = 'G5-CORPUS-' + slot
sid = 'CORPUS-INVENTORY'
s = state()
o = s['orchestration']
st = o['subtasks'][sid]
a = o['assignments'][aid]
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
task_before = ref(TASKDIR/'task.json')
assert st['round'] == 5 and st['baseline']['category'] == 'extra-complex'
assert len(st['baseline']['criteria']) == 3 and len(st['baseline']['slots']) == 6
assert a['state'] == 'completed'
assert a['native_id'] == '/root/migration_manager_g5/corpus_' + slot.lower()
assert a['function'] == 'reviewer' and a['slot'] == slot
bl = st['baseline']
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

# The installed gate opens the exact canonical artifacts. The preparer does not
# parse candidate bodies or add comparative scientific context to either review.
cids = owner.candidate_set(o, sid, s, ROOT, TASKDIR)
assert len(cids) == 2
selected = next(o['candidates'][cid] for cid in cids
                if o['assignments'][o['candidates'][cid]['assignment_id']]['slot'] == letter)
candidate = artifact_ref(selected['artifact_id'])
assert selected['candidate_id'] == 'G5-CANDIDATE-CORPUS-A-R5-C1'
assert selected['supersedes'] == 'G5-CANDIDATE-CORPUS-A-R5'
prior_review = o['reviews']['G5-REVIEW-CORPUS-A-R5']
assert prior_review['outcome'] == 'rejected' and prior_review['candidate_id'] == selected['supersedes']
assert prior_review['assignment_id'] == aid and prior_review['round'] == 5
assert prior_review['baseline'] == st['digest']
assert artifact_ref(prior_review['findings'])['sha256'] == 'd0c0fa9a5ea45543d50ba3e433068164884d4d547435d13e4c3ceb92916bcc10'
# Current canonical B remains unchanged; no B body or verdict is placed in context.
assert set(cids) == {'G5-CANDIDATE-CORPUS-A-R5-C1', 'G5-CANDIDATE-CORPUS-B-R5'}


def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)


def is_completed(value):
    return value == 'completed' or isinstance(value, dict) and set(value) == {'completed'}


roster_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-correction1-native-roster.json'))
roster = json.loads((ROOT / roster_ref['path']).read_bytes())
assert roster['receipt']['tool'] == 'collaboration.list_agents'
entries = roster['receipt']['result']['agents']
assert len({row['agent_name'] for row in entries}) == len(entries)
for actor in ('/root', '/root/migration_manager_g5'):
    current = [row for row in entries if row['agent_name'] == actor]
    assert len(current) == 1 and not is_completed(current[0]['agent_status']), actor
retained_refs = []
for identity in ('G5-CORPUS-A', 'G5-CORPUS-B', aid):
    assignment = o['assignments'][identity]
    assert assignment['state'] == 'completed' and assignment['observations']
    rows = [entry for entry in entries if entry['agent_name'] == assignment['native_id']]
    assert len(rows) <= 1
    if rows:
        assert is_completed(rows[0]['agent_status'])
    retained_ref = roster['retained_terminal_observations'][identity]
    assert ref(retained_ref['path']) == retained_ref
    retained = json.loads((ROOT / retained_ref['path']).read_bytes())['receipt']
    assert retained['tool'] == 'collaboration.list_agents'
    assert assignment['observations'][-1]['receipt'] == retained
    row = next(x for x in retained['result']['agents']
               if x['agent_name'] == assignment['native_id'])
    assert is_completed(row['agent_status'])
    retained_refs.append(retained_ref)
active = sum(not is_completed(x['agent_status']) for x in entries)
assert roster['total_slots'] == 4 and roster['available_slots'] == 4 - active > 0

config = pathlib.Path('/Users/alex.omegapy/.codex/config.toml')
raw = config.read_bytes()
cf = tomllib.loads(raw.decode())
agents = cf.get('agents', {})
assert agents.get('default_subagent_model') is None
assert agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values())
assert not (ROOT / '.codex/config.toml').exists()
settings_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-correction1-current-native-settings.json'))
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

run = subprocess.run([PYTHON, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                      '--repo-root', '.', 'list', '--format', 'json'], capture_output=True, text=True)
assert run.returncode == 0, run.stderr
catalog = json.loads(run.stdout)
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
role_entry = next(x for x in catalog['valid_roles'] if x['name'] == a['role']['name'])
assert role_entry['valid']
role = copy.deepcopy(a['role'])
for path_key, hash_key, source_key in (
        ('agents_path', 'agents_sha256', 'agents_file'), ('role_path', 'role_sha256', 'role_file')):
    assert role[path_key] == role_entry[source_key]
    assert ref(role[path_key])['sha256'] == role[hash_key] == role_entry[hash_key]
role_read_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-role-read-observation.json'))
role_read = json.loads((ROOT / role_read_ref['path']).read_bytes())
assert role_read['assignment'] == aid and role_read['full_pair_read'] is True
assert role_read['agents'] == ref(role['agents_path'])
assert role_read['role'] == ref(role['role_path'])
assert role_read['actual_tool_chunks']

review_path = BASE / 'corpus-RA-reader-round5-correction1-conditional-instructions.md'
review_ref = ref(review_path)
assert review_ref['sha256'] == 'a43227115b0758fe0d1a41920c741da0d24941f9f76809058fe2f5a43d354d76'
packet_ref = next(x for x in bl['inputs'] if x['path'].endswith('inputs-G5-CORPUS-reader-round5.json'))
assert ref(packet_ref['path']) == packet_ref
packet = json.loads((ROOT / packet_ref['path']).read_bytes())
prior_id = 'G5-CORPUS-' + slot + '-R5-REVIEW'
prior = artifact_ref(prior_id)
# The future candidate binds its own actual current reader/terminal outcomes.
# No historical Task995 observation is relabeled as current R5 evidence here.
reader_context = []
reader_instruction = (
    '\n\nInspect the assigned exact current candidate and its actual saved validation '
    'outcomes and terminal provenance. Keep real current reviewer admission and '
    'semantic assessment distinct. Reuse genuine unchanged current observations only '
    'where the installed contract and current dependencies permit; do not repeat an '
    'unaffected long reader solely because review ownership advances. Changed inputs, '
    'stale evidence or a current defect still require the genuine affected check. '
    'All three criteria and the immutable current first assessment remain required.'
)
operational_context = []
prior_review_root = TASKDIR / 'artifacts/orchestration/work' / aid / 'round2'
history = [(prior_review_root / 'first-assessment.json',
            '4c37cbb79cb9a186e67f7eae14138a55ad9104f4cc76aab2e0fb01a3d0fa6a4f'
            if slot == 'RA' else '24b43c531e49b653f24d13f6085fec0a84b392ec262980ca09c30c0941141f13')]
if slot == 'RA':
    history.extend([
        (prior_review_root / 'audit-wrapper-correction.json', '80e47425fe68a6eb565441e9e6ca10de909b290ea4aa19bd601ff98239fe8c79'),
        (prior_review_root / 'audit-wrapper-correction.diff', '6d6aaac85634e9c2cb416b662225f341993109d836037c7b9f6fee1e40682d2f'),
    ])
else:
    incident_root = TASKDIR / 'artifacts/orchestration/work/G5-CORPUS-B/round2'
    history.extend([
        (incident_root / 'input-boundary-exception.json', 'cbc42dd062f780aea1b1e20e3ac0089d91ae1fef718cd284a08d16fa6fbbbddc'),
        (incident_root / 'input-boundary-exception-addendum.json', 'b8907ebab9dc1678aa77c18f540230cc6d5a47ec8ad52c678f0cdd1c58042b56'),
        (BASE / 'corpus-B-round2-input-boundary-disposition.json', '9dfb6191edda73580874ea716d5da4d2f1cef7e4b2916e923600ef01e58e39ae'),
        (prior_review_root / 'checkpoint-search-exposure.json', 'd282c790fc5c3e73fe568772fef922248451a61af331f1c529c0164983c64ac8'),
        (prior_review_root / 'checkpoint-search-exposure-addendum.json', '5e5c69a240d3d983a15794edd2553e0cccf780328da905eff76c6f11b02614fb'),
        (BASE / 'corpus-RB-round2-checkpoint-exposure-disposition.json', '15965b2cb80e9adfccb490510dd0b76cbe6f6cd63f3af859543185595f2c58ad'),
        (prior_review_root / 'inventory-check-failure.json', 'b0f5f97b93bdfb241cbbb905b255951e8c6d7286a911b1ef96b397fd76e754f0'),
        (prior_review_root / 'coverage-and-preservation.json', '8d0a15d45c1f456153db92ca06c641101d3b92763e287375a939bae28ea6a167'),
        (prior_review_root / 'terminal-observations.json', '6007ef8e6a36d854b12b2f9df3ce037578c76f1d14639f5721d02871becc64eb'),
    ])
own_round3 = TASKDIR / 'artifacts/orchestration/work' / aid / 'round3'
history.append((own_round3 / 'first-assessment.json',
                '28c60e6ef5347cce99ebc8d0f34bde76464e8445f6867ea738bc7bbe64d50531'
                if slot == 'RA' else '4557c80dfcc622b8d9aad7c51a39347176984c287e960d08c60e1deaf16f7c50'))
if slot == 'RA':
    history.extend([
        (own_round3 / 'historical-summary-exposure.json', 'f84188e9703e18917a5d21a760e935fd26cc29b6f5ff2e5fef3c6b7ad5a3ddad'),
        (own_round3 / 'historical-summary-exposure-tool-addendum.json', 'f50254988c67c6ea397010954cc6f6964ec0180a106a62fc0d1e3697f28f01f2'),
        (BASE / 'corpus-RA-round3-historical-summary-disposition.json', '6e5a64114212bec2d678333f75e0f654618d812002492e1596eeabb05f4ffd8f'),
    ])
own_round4 = TASKDIR / 'artifacts/orchestration/work' / aid / 'round4'
history.append((own_round4 / 'first-assessment.json',
                '285a653d1a5bf6f9e2b0ff31ade807ebd4583f3557777751a50bd4ead4776239' if slot == 'RA' else '17084bab12c057a7dcb6f5de149d94a4dab9e14f8964fce84d094c239f63b263'))
history.append((TASKDIR / 'artifacts/orchestration/work' / aid / 'round5/first-assessment.json',
                '32cb55c09c9fd1c0f9eb62258a4aa283a95f1de369ffbcc1c03764af5df1bf9f'))
for path, digest in history:
    rr = ref(path)
    assert rr['sha256'] == digest
    operational_context.append(rr)
operational_instruction = (
    '\n\nPreserve the supplied own round2/round3/round4 first assessments and actual audit failure/correction '
    'history as historical applicability context, not a current R5 verdict. All sixteen '
    'consumer routes retain their real mathematical/specification duties and owners.'
)
if slot == 'RB':
    operational_instruction += (
        ' The two separate round2 exposure incidents and manager dispositions remain '
        'attributable history: solver B memory search and reviewer RB own-history search. '
        'Retain actual observed content, omitted-content unknowns and their exact original '
        'fixed-version/continuation limits; this does not claim pristine context or impose '
        'the historical frozen-version restriction as an invented new R4 science ban. '
        'Assess current provenance accurately and preserve these limits in your current '
        'first assessment/final. Do not recover truncated output or open peer current proposals.'
    )
if slot == 'RA':
    operational_instruction += (' Preserve the distinct round3 RA historical-summary exposure/addendum/disposition and own immutable first assessment. Its observed historical scope and unknowns remain attributable; no pristine context or new current-peer exposure is inferred. Do not recover omitted output.')
operational_instruction += (' Select only needed own-assignment Task fields; do not print full embedded receipt history. Full manager roster/settings/terminal bodies are not worker required reads; the worker settings projection contains only needed metadata.')
for rr in [baseline_ref(sid), *bl['inputs'], candidate, prior, review_ref, role_read_ref,
           *reader_context, *operational_context]:
    assert ref(rr['path']) == rr, rr

manager_inheritance = keep('corpus-' + slot + '-reader-round5-correction1-manager-native-settings.json', {
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'current_native_roster': roster_ref, 'retained_actual_terminals': retained_refs,
    'same_native_id': a['native_id'], 'current_canonical_state': a['state'],
    'roster_omission_boundary': 'Fresh absence proves no stop. Each exact retained actual terminal separately equals the unchanged assignment latest canonical observation. A present nonterminal owner fails this gate.',
    'current_native_settings': settings_ref,
    'actual_native_model': settings['current_model'], 'actual_native_effort': settings['current_effort'],
    'config': {'path': str(config), 'sha256': hashlib.sha256(raw).hexdigest(),
               'model': cf.get('model'), 'reasoning_effort': cf.get('model_reasoning_effort'),
               'default_subagent_model': None, 'default_subagent_reasoning_effort': None,
               'custom_agent_config_files': {}, 'project_config_exists': False},
    'settings': o['settings'], 'role_read_observation': role_read_ref,
    'inheritance': 'Same original native reviewer via followup_task after exact material input commit. No new spawn, model or effort override.',
    'capacity': {'total': 4, 'observed_active': active, 'available': roster['available_slots']},
    'independence': 'Only identical common inputs, this reviewer assigned current candidate and its own prior review are supplied. Preserve an immutable current first assessment before any other current verdict. Historical exposure is retained; no new initial invention or erased exposure is asserted.'
})
# Worker-facing settings contain only needed identity/settings/status metadata.
# Full genuine roster/retained receipts remain manager runtime evidence, not
# current independent solver inputs or a newly reconstructed native receipt.
inheritance = keep('corpus-' + slot + '-reader-round5-correction1-native-settings.json', {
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
    'capacity': {'total': 4, 'observed_active': active, 'available': roster['available_slots']},
    'independence': 'Identical common packet, only assigned current candidate, own prior review/first assessments and attributable originating historical incidents. Preserve current first assessment before other current verdicts. No pristine-context or new initial-invention claim.'
})
role['catalog'] = keep('catalog-' + aid + '-reader-round5-correction1-current.json', catalog)
prior_contract_path = str((BASE / ('contract-' + aid + '-reader-round5.json')).relative_to(ROOT))
prior_contracts = [r for r in a['context'] if r['path'] == prior_contract_path]
assert len(prior_contracts) == 1 and ref(prior_contract_path) == prior_contracts[0]
original = json.loads((ROOT / prior_contract_path).read_bytes())
work = str((TASKDIR / 'artifacts/orchestration/work' / aid).relative_to(ROOT))
assert a['fit']['writes'] == [work]
contract = copy.deepcopy(original)
contract.update(
    role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], round=5,
    additional_context=[candidate, prior, review_ref, inheritance, *reader_context, *operational_context],
    assigned_candidate_id=selected['candidate_id'],
    objective=bl['objective'], criteria=bl['criteria'], protected=bl['protected'],
    instructions=review_path.read_text() + '\n\nCommon contract duties remain:\n' + packet['instructions'] + reader_instruction + operational_instruction,
    writes=[work],
    admission='Required source/role/input reads only first. Save exact acknowledgement with full versus retained reading provenance and role digests; wait in this same native turn for committed reads, fresh start/interface checkpoints and new substantive release. Then preserve exact assigned current first assessment before other current verdicts. No native or substantive review work before release.',
    scope='Same original mapped reviewer and fixed own Task work root. Preserve all prior review/first-assessment evidence. No solver edits, peer current proposal access, canonical Task/Plan/map/shared/role/knowledge/Git/external writes, nested agents or settings override.'
)
contract_ref = keep('contract-' + aid + '-reader-round5-correction1.json', contract)
context = [baseline_ref(sid), *bl['inputs'], candidate, prior, review_ref, inheritance,
           *reader_context, *operational_context, contract_ref]
fit = copy.deepcopy(a['fit'])
fit['rationale'] = (
    'Same original mapped reviewer with current valid fully read pair, complete nine-paper criteria '
    'and exact assigned current candidate only. Retained coverage stays attributable; changed semantic, '
    'typed and relation bindings receive genuine current assessment. Preserve current first-assessment isolation. '
    + ('The mathematics role fits A formal/domain/dependency coverage.' if slot == 'RA'
       else 'The combined role fits B inseparable physical/formal/interpretive source-fidelity coverage.'))
prepared = keep('corpus-' + slot + '-reader-round5-correction1-handoff-prepared.json', {
    'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': {'tools': ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'],
                'depth': 3, 'available_slots': roster['available_slots'],
                'evidence': [manager_inheritance, inheritance, roster_ref, role_read_ref, settings_ref, *retained_refs]},
    'context': context,
    'reason': 'Same original RA re-reviews the actual registered A correction1 successor of its rejected R5 candidate; real complete current candidate set and stopped solvers. Exact material message must precede assignment.inputs; same-native followup and fresh required reads/checkpoints follow committed inputs.'
})
assert state() == s and ref(TASKDIR/'task.json') == task_before
print(json.dumps({'contract': contract_ref, 'prepared': prepared, 'native': a['native_id'],
                  'baseline': st['digest'], 'assigned_candidate': selected['candidate_id'],
                  'canonical_mutations': 0, 'native_wakes': 0}), flush=True)
