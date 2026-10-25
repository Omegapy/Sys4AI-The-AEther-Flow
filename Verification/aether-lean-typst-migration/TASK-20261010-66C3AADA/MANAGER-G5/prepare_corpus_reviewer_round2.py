"""Conditional same-reviewer preparation; no canonical mutation or native wake."""
from team import *
import datetime
import tomllib

slot = sys.argv[1]
assert slot in ('RA', 'RB')
letter = slot[-1]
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


def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)


def is_completed(value):
    return value == 'completed' or isinstance(value, dict) and set(value) == {'completed'}


roster_ref = ref(BASE / ('corpus-' + slot + '-round2-native-roster.json'))
roster = json.loads((ROOT / roster_ref['path']).read_bytes())
assert roster['receipt']['tool'] == 'collaboration.list_agents'
entries = roster['receipt']['result']['agents']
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
assert cf.get('model') == 'gpt-6-astra' and cf.get('model_reasoning_effort') == 'high'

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
role_read_ref = ref(BASE / ('corpus-' + slot + '-round2-role-read-observation.json'))
role_read = json.loads((ROOT / role_read_ref['path']).read_bytes())
assert role_read['assignment'] == aid and role_read['full_pair_read'] is True
assert role_read['agents'] == ref(role['agents_path'])
assert role_read['role'] == ref(role['role_path'])
assert role_read['actual_tool_chunks']

review_path = BASE / 'corpus-review-instructions-round2-preparation.md'
review_ref = ref(review_path)
assert review_ref['sha256'] == '3d0eafff082fb0d0e2df60ae1bf583ddb7f4e7d0b3a03cca7baf69368664623e'
packet_ref = next(x for x in bl['inputs'] if x['path'].endswith('inputs-G5-CORPUS-round2.json'))
packet = json.loads((ROOT / packet_ref['path']).read_bytes())
prior_id = 'G5-CORPUS-RA-R1V2-REVIEW' if slot == 'RA' else 'G5-CORPUS-RB-R1-REVIEW'
prior = artifact_ref(prior_id)
origin = TASKDIR / 'artifacts/orchestration/work' / ('G5-CORPUS-' + letter) / 'round2'
reader_sources = (
    [(origin / 'current-evidence-reader.json',
      '541ac64fa6331efc4344b8d1976135d260a0f6f0940c4bdb593ed4025daef0a4')]
    if slot == 'RA' else
    [(origin / 'current-record-reader.process.json',
      '9d5ce97335ff1e35929c32b208824e9b183ba7b30026e1d5f62e0d00f134274d'),
     (origin / 'current-record-reader.stdout',
      '9817b58f5d161386f68213decd6c79cf00e4e97ec781cb0b3367a9532730f4d7')]
)
reader_context = []
for path, digest in reader_sources:
    rr = ref(path)
    assert rr['sha256'] == digest
    reader_context.append(rr)
reader_instruction = (
    '\n\nThe assigned originating solver has now completed the real installed full Research '
    'record validation successfully under Task995; its exact own outcome is included. '
    'Inspect that outcome, actual terminal provenance and current dependency/source hashes, '
    'separately from your real current reviewer admission and semantic assessment. Reuse '
    'unchanged validation evidence where its installed contract and current applicability '
    'permit. Do not repeat an unaffected long public validation solely because ownership '
    'advances to review. Any genuinely changed input, required affected owner check, '
    'stale result or reviewer-identified defect still uses the normal real reader and '
    'evidence route. This retains all three criteria, every current first-assessment '
    'obligation and the complete assigned proposal review; no gate is replaced with '
    'unchecked identity or historical success.'
)
operational_context = []
operational_instruction = ''
if slot == 'RB':
    incident_root = TASKDIR / 'artifacts/orchestration/work/G5-CORPUS-B/round2'
    for path, digest in (
        (incident_root / 'input-boundary-exception.json',
         'cbc42dd062f780aea1b1e20e3ac0089d91ae1fef718cd284a08d16fa6fbbbddc'),
        (incident_root / 'input-boundary-exception-addendum.json',
         'b8907ebab9dc1678aa77c18f540230cc6d5a47ec8ad52c678f0cdd1c58042b56'),
        (BASE / 'corpus-B-round2-input-boundary-disposition.json',
         '9dfb6191edda73580874ea716d5da4d2f1cef7e4b2916e923600ef01e58e39ae'),
    ):
        rr = ref(path)
        assert rr['sha256'] == digest
        operational_context.append(rr)
    operational_instruction = (
        '\n\nAssigned-owner operational context: read the exact B input-boundary incident, '
        'addendum and manager disposition before assessment. Preserve actual exposure and '
        'unknown truncation limits; no pristine independent-context claim follows from intent, '
        'unchanged packet hashes or instructions to ignore content. Check the final proposal '
        'retains the declared pre-exposure scientific version and separately attributes later '
        'mechanical reader/delivery outcomes. The manager disposition permits completion of '
        'that fixed version only and is not a scientific review verdict. Assess any actual '
        'changed scientific choice or unsupported provenance as a current mandatory finding. '
        'Do not recover broad runtime memory output or access a peer current proposal.'
    )
for rr in [baseline_ref(sid), *bl['inputs'], candidate, prior, review_ref, role_read_ref,
           *reader_context, *operational_context]:
    assert ref(rr['path']) == rr, rr

inheritance = keep('corpus-' + slot + '-round2-native-settings.json', {
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'current_native_roster': roster_ref, 'retained_actual_terminals': retained_refs,
    'same_native_id': a['native_id'], 'current_canonical_state': a['state'],
    'roster_omission_boundary': 'Fresh absence proves no stop. Each exact retained actual terminal separately equals the unchanged assignment latest canonical observation. A present nonterminal owner fails this gate.',
    'config': {'path': str(config), 'sha256': hashlib.sha256(raw).hexdigest(),
               'model': cf['model'], 'reasoning_effort': cf['model_reasoning_effort'],
               'default_subagent_model': None, 'default_subagent_reasoning_effort': None,
               'custom_agent_config_files': {}, 'project_config_exists': False},
    'settings': o['settings'], 'role_read_observation': role_read_ref,
    'inheritance': 'Same original native reviewer via followup_task after exact material input commit. No new spawn, model or effort override.',
    'capacity': {'total': 4, 'observed_active': active, 'available': roster['available_slots']},
    'independence': 'Only identical common inputs, this reviewer assigned current candidate and its own prior review are supplied. Preserve an immutable current first assessment before any other current verdict. Historical exposure is retained; no new initial invention or erased exposure is asserted.'
})
role['catalog'] = keep('catalog-' + aid + '-round2-current.json', catalog)
original = json.loads((BASE / ('contract-' + aid + '.json')).read_bytes())
work = str((TASKDIR / 'artifacts/orchestration/work' / aid).relative_to(ROOT))
assert a['fit']['writes'] == [work]
contract = copy.deepcopy(original)
contract.update(
    role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], round=2,
    additional_context=[candidate, prior, review_ref, inheritance, *reader_context, *operational_context],
    assigned_candidate_id=selected['candidate_id'],
    objective=bl['objective'], criteria=bl['criteria'], protected=bl['protected'],
    instructions=review_path.read_text() + '\n\nCommon contract duties remain:\n' + packet['instructions'] + reader_instruction + operational_instruction,
    writes=[work],
    admission='Required source/role/input reads only first. Save exact acknowledgement with full versus retained reading provenance and role digests; wait in this same native turn for committed reads, fresh start/interface checkpoints and new substantive release. Then preserve exact assigned current first assessment before other current verdicts. No native or substantive review work before release.',
    scope='Same original mapped reviewer and fixed own Task work root. Preserve all prior review/first-assessment evidence. No solver edits, peer current proposal access, canonical Task/Plan/map/shared/role/knowledge/Git/external writes, nested agents or settings override.'
)
contract_ref = keep('contract-' + aid + '-round2.json', contract)
context = [baseline_ref(sid), *bl['inputs'], candidate, prior, review_ref, inheritance,
           *reader_context, *operational_context, contract_ref]
fit = copy.deepcopy(a['fit'])
fit['rationale'] = (
    'Same original mapped reviewer with current valid fully read pair, complete nine-paper criteria '
    'and exact assigned current candidate only. Retained coverage stays attributable; changed semantic, '
    'typed and relation bindings receive genuine current assessment. Preserve current first-assessment isolation. '
    + ('The mathematics role fits A formal/domain/dependency coverage.' if slot == 'RA'
       else 'The combined role fits B inseparable physical/formal/interpretive source-fidelity coverage.'))
prepared = keep('corpus-' + slot + '-round2-handoff-prepared.json', {
    'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': {'tools': ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'],
                'depth': 3, 'available_slots': roster['available_slots'],
                'evidence': [inheritance, roster_ref, role_read_ref, *retained_refs]},
    'context': context,
    'reason': 'Same original mapped reviewer, real complete current candidate set and stopped solvers. Exact material message must precede assignment.inputs; same-native followup and fresh required reads/checkpoints follow committed inputs.'
})
assert state()['revision'] == s['revision']
print(json.dumps({'contract': contract_ref, 'prepared': prepared, 'native': a['native_id'],
                  'baseline': st['digest'], 'assigned_candidate': selected['candidate_id'],
                  'canonical_mutations': 0, 'native_wakes': 0}), flush=True)
