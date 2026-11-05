"""Prepare one same-origin solver handoff; no canonical mutation or native wake."""
from team import *
import datetime
import tomllib

slot = sys.argv[1]
assert slot == 'A'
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

settings_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-correction1-current-native-settings.json'))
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
manager_inheritance = keep('corpus-' + slot + '-reader-round5-correction1-manager-native-settings.json', {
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
    'capacity': {'total': 4, 'observed_active': active, 'available': settings['available_slots']},
    'independence': 'Identical whole common packet plus only own prior proposal; accepted shared corpus is product history. Current peers remain sealed. No pristine-context or new independent initial-invention claim.'
})
run = subprocess.run([PYTHON, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                      '--repo-root', '.', 'list', '--format', 'json'], capture_output=True, text=True)
assert run.returncode == 0, run.stderr
catalog = json.loads(run.stdout)
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
catalog_ref = keep('catalog-' + aid + '-reader-round5-correction1-current.json', catalog)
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
prior = artifact_ref('G5-CORPUS-A-R5-CANDIDATE')
assert prior['sha256'] == '1ff410920caeac469ecda9e01078d0d66a54e72619280b6cba158b26b4419f56'
prior_contract_path = str((BASE / 'contract-G5-CORPUS-A-reader-round5.json').relative_to(ROOT))
prior_contracts = [r for r in a['context'] if r['path'] == prior_contract_path]
assert len(prior_contracts) == 1
prior_contract_ref = prior_contracts[0]
assert ref(prior_contract_ref['path']) == prior_contract_ref
original_contract = json.loads((ROOT / prior_contract_ref['path']).read_bytes())
review = o['reviews']['G5-REVIEW-CORPUS-A-R5']
assert review['candidate_id'] == 'G5-CANDIDATE-CORPUS-A-R5' and review['outcome'] == 'rejected'
assert review['baseline'] == st['digest'] and review['round'] == 5
assert o['assignments']['G5-CORPUS-RA']['state'] == o['assignments']['G5-CORPUS-RB']['state'] == 'completed'
review_ref = artifact_ref(review['findings'])
assert review_ref['sha256'] == 'd0c0fa9a5ea45543d50ba3e433068164884d4d547435d13e4c3ceb92916bcc10'
review_value = json.loads((ROOT / review_ref['path']).read_bytes())
assert review_value['verdict'] == 'revision_required'
assert [r['id'] for r in review_value['mandatory_findings']] == ['RA-R5-01']
assert [r['verdict'] for r in review_value['criteria']] == ['revision_required','pass','pass']
inspection_ref = ref(BASE / 'corpus-manager-review-RA-reader-round5.json')
inspection = json.loads((ROOT / inspection_ref['path']).read_bytes())
assert inspection['outcome'] == 'rejected' and inspection['source']['sha256'] == review_ref['sha256']
assert inspection['final_writer_terminal_confirmed'] and inspection['owned_processes_stopped']
correction_ref = ref(BASE / 'corpus-A-reader-round5-correction1-conditional-instructions.md')
assert correction_ref['sha256'] == '83fdb7282d273e8391941d0a99848d23788b61f10a2a9d922fc1e7e05301d8d9'
correction = (ROOT / correction_ref['path']).read_text()
work = str((TASKDIR / 'artifacts/orchestration/work' / aid).relative_to(ROOT))
assert a['fit']['writes'] == [work]
contract = copy.deepcopy(original_contract)
contract.update(role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], round=5,
    additional_context=[inheritance,prior,review_ref,correction_ref,prior_contract_ref],
    objective=bl['objective'], criteria=bl['criteria'], protected=bl['protected'],
    instructions=packet['instructions'] + '\n\n' + correction + '\n\n' +
        'The actual registered own review is ' + review_ref['path'] + ' SHA256 ' + review_ref['sha256'] +
        '. It rejects only RA-R5-01; criteria2/3 passed at their documented scope. Your immutable predecessor candidate is ' +
        prior['path'] + ' SHA256 ' + prior['sha256'] + '. Preserve every original byte and author separately versioned correction1 successors under your existing own root. No peer candidate or verdict is supplied. The common science and all original criteria remain unchanged. Return a complete corrected candidate for explicit supersession and the same RA review. Never modify the existing candidate or data file in place. Full manager runtime receipts are not worker required reads.',
    writes=[work],
    admission='Read exact current correction contract, own registered rejected review, correction text and all changed input bodies; retain previously completed unchanged guidance/common/source reads only with exact provenance. Preserve ordered communication, physics-writing and adapter obligations. Save an immutable read acknowledgement under round5/correction1, report exact actual writer terminal, and wait in this same native turn for committed assignment.reads, current public admission/checkpoints and NEW substantive release. No correction/source/native work before that release.',
    scope='Same original Corpus A with fixed own work root and original three criteria. Narrow RA-R5-01 current metadata correction and coherent affected reference/source/draft successors. No changed scientific scope, shared/canonical map or Task/Plan/knowledge/Git/distribution write, no private Foundations payload or peer draft, no nested agents/settings override.'
)
for key in ('reads','writes','protected','criteria','objective','perspective','function','slot'):
    assert contract[key] == original_contract[key], key
contract_ref = keep('contract-G5-CORPUS-A-reader-round5-correction1.json', contract)
context = [baseline_ref(sid),*bl['inputs'],inheritance,prior,review_ref,correction_ref,prior_contract_ref,contract_ref]
for rr in context:
    assert ref(rr['path']) == rr, rr
fit = copy.deepcopy(a['fit'])
fit['rationale'] = 'Same original mathematics solver and exact valid role pair; correct its own mapped mandatory administrative finding without altering scientific meaning, source qualification, full workloads or original criteria. Existing whole-problem accountability and exact own namespace remain. Current catalog and retained full pair reading are checked; no new role or scope.'
prepared = keep('corpus-A-reader-round5-correction1-handoff-prepared.json', {
    'assignment_id':aid,'role':role,'fit':fit,
    'runtime':{'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,
               'available_slots':settings['available_slots'],
               'evidence':[manager_inheritance,inheritance,roster_ref,settings_ref,role_read_ref]},
    'context':context,'prior_contract':prior_contract_ref,'rejected_review':review_ref,'manager_inspection':inspection_ref,
    'reason':'Same original completed solver receives its actual current mapped rejection RA-R5-01 and bounded exact correction contract. Baseline/round/science/criteria/team/grants unchanged. Queue material packet before input commit; same-native ACK-only wake afterward.'})
assert ref(TASKDIR/'task.json') == task_before
print(json.dumps({'contract':contract_ref,'prepared':prepared,'native':a['native_id'],'baseline':st['digest'],
                  'round':st['round'],'canonical_mutations':0,'native_wakes':0}),flush=True)
