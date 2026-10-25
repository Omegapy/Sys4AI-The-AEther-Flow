"""Conditional evidence preparation; creates no Task event or native dispatch."""
from team import *

s = state()
o = s['orchestration']
st = o['subtasks']['PROJECTOR']
assert st['round'] == 6
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
candidates = owner.candidate_set(o, 'PROJECTOR', s, ROOT, TASKDIR)
assert set(candidates) == {'G5-CANDIDATE-PROJECTOR-A-R6', 'G5-CANDIDATE-PROJECTOR-B-R6'}
reviews = owner.review_set(o, 'PROJECTOR', candidates, ROOT, TASKDIR)
assert set(reviews) == {'G5-REVIEW-PROJECTOR-A-R6', 'G5-REVIEW-PROJECTOR-B-R6'}

terminal_path = BASE / 'projector-r6-reviewer-terminal-roster.json'
terminal = json.loads(terminal_path.read_bytes())
assert terminal['tool'] == 'collaboration.list_agents'
observed = terminal['result']['agents']
for letter in 'AB':
    a = o['assignments']['G5-PROJECTOR-R' + letter]
    assert a['state'] == 'completed' and a['round'] == 6
    assert any(row['agent_name'] == a['native_id'] and
               (row['agent_status'] == 'completed' or
                isinstance(row['agent_status'], dict) and set(row['agent_status']) == {'completed'})
               for row in observed)

aid = 'G5-PROJECTOR-SEN'
a = o['assignments'][aid]
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/projector_senior'
assert a['observations']
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
cat_path = BASE / 'catalog-projector-senior-round6.json'
with cat_path.open('x') as stream:
    json.dump(cat, stream, indent=2)
    stream.write('\n')
role = copy.deepcopy(a['role'])
role['catalog'] = ref(str(cat_path.relative_to(ROOT)))
catalog_role = next(row for row in cat['valid_roles'] if row['name'] == role['name'])
for key in ['agents_sha256', 'role_sha256']:
    assert catalog_role[key] == role[key]
assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
assert ref(role['role_path'])['sha256'] == role['role_sha256']
policy = json.loads((ROOT / artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes())
assert policy['participants'][aid]['namespace'] == a['fit']['writes'][0] + '/collaboration'

extra = [artifact_ref('G5-PROJECTOR-' + letter + '-R6-CANDIDATE') for letter in 'AB']
extra += [artifact_ref('G5-PROJECTOR-R' + letter + '-R6-REVIEW') for letter in 'AB']
extra += [ref(str((BASE / name).relative_to(ROOT))) for name in [
    'projector-senior-instructions-round6.md',
    'projector-reviews-manager-inspection-round6.json',
    'projector-r6-first-assessment-barrier.json',
    'projector-r4-director-read-timing-disposition.json',
    'boards/PROJECTOR/collaboration/snapshots/projector_senior_r6_manager.json',
    'projector-r6-candidate-operational-inspection.json',
    'projector-r6-page-postview-and-footer-pixels.json',
]]
extra += [artifact_ref(key) for key in [
    'G5-PROJECTOR-SEN-R5-SYNTHESIS',
    'G5-PROJECTOR-IMPL-R5-RESULT',
    'G5-PROJECTOR-IMPL-R4-RESULT',
    'G5-PROJECTOR-RB-R4-INTEGRATED-REVIEW',
]]
retained = json.loads((ROOT / artifact_ref('G5-PROJECTOR-IMPL-R4-RESULT')['path']).read_bytes())
assert retained['result']['sha256'] == 'e9a484d70415131aa4ebf5870931777be8c3365a01feaff31113ee3af13a36c8'
extra.append(retained['result'])
for r in [*extra, *st['baseline']['inputs']]:
    assert ref(r['path']) == r

instructions = (BASE / 'projector-senior-instructions-round6.md').read_text()
contract = json.loads((BASE / ('contract-' + aid + '.json')).read_bytes())
contract.update(role=role, baseline=baseline_ref('PROJECTOR'), inputs=st['baseline']['inputs'],
                additional_context=extra, objective=st['baseline']['objective'],
                criteria=st['baseline']['criteria'], protected=st['baseline']['protected'],
                instructions=instructions,
                deliverable='Immutable synthesis-round6.json covering both current exact proposals and mapped reviews, all three original criteria and every material disposition, exact selected source and a concrete two-stage separate implementer / genuine final RB / same implementer acceptance sequence. Current research_draft with complete native source/label/font closure, actual all-page review and supported promotion. No scientific acceptance or unchanged formal native campaign inferred.')
contract_path = BASE / ('contract-' + aid + '-round6.json')
with contract_path.open('x') as stream:
    json.dump(contract, stream, indent=2)
    stream.write('\n')
fit = copy.deepcopy(a['fit'])
fit['deliverable'] = contract['deliverable']
fit['stop'] = 'Exact current senior synthesis and draft handoff complete or an exact preserved current defect; every owned process terminal and writes stopped.'
runtime = copy.deepcopy(a['runtime'])
runtime['available_slots'] = 2
observation_path = BASE / ('native-' + aid + '-round6.json')
with observation_path.open('x') as stream:
    json.dump({'actual_terminal_roster': ref(str(terminal_path.relative_to(ROOT))),
               'scope': 'The retained actual roster establishes both current reviewer completions. A fresh actual roster/capacity/settings observation and current paired-role reads are required at the later material input commit. This preparation is not a launch receipt or authority transfer.',
               'inheritance': 'Same original native senior and exact inherited model/effort; no overrides, replacement or new initial-solver claim.'}, stream, indent=2)
    stream.write('\n')
runtime['evidence'] = [ref(str(observation_path.relative_to(ROOT)))]
payload = {'assignment_id': aid, 'role': role, 'fit': fit, 'runtime': runtime,
           'context': [baseline_ref('PROJECTOR'), *st['baseline']['inputs'], *extra, ref(str(contract_path.relative_to(ROOT)))],
           'reason': 'Same distinct original senior synthesizes exact current R6 candidates and mapped passes after affected adapter/target binding refresh. Preserve all original science, roles, criteria, native provenance and later units; genuine integrated-source review and actual positive/causal-negative acceptance remain separately owned.'}
out = BASE / ('inputs-handoff-' + aid + '-round6-pending.json')
with out.open('x') as stream:
    json.dump(payload, stream, indent=2)
    stream.write('\n')
print(json.dumps({'contract': ref(str(contract_path.relative_to(ROOT))), 'pending': ref(str(out.relative_to(ROOT))), 'context_count': len(payload['context']), 'writes': fit['writes']}))
