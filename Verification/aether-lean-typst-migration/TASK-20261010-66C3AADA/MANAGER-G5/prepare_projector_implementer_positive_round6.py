"""Conditional preparation after actual senior acceptance; no event or dispatch."""
from team import *

s = state()
o = s['orchestration']
st = o['subtasks']['PROJECTOR']
assert st['round'] == 6
acceptance_id = 'G5-ACCEPTANCE-PROJECTOR-R6'
acceptance = o['acceptances'][acceptance_id]
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
sy = owner.synthesis_current(o, acceptance['synthesis_id'], s, ROOT, TASKDIR)
assert sy['assignment_id'] == 'G5-PROJECTOR-SEN' and sy['round'] == 6
assert set(sy['candidate_ids']) == {'G5-CANDIDATE-PROJECTOR-A-R6', 'G5-CANDIDATE-PROJECTOR-B-R6'}
assert set(sy['review_ids']) == {'G5-REVIEW-PROJECTOR-A-R6', 'G5-REVIEW-PROJECTOR-B-R6'}
assert o['assignments']['G5-PROJECTOR-SEN']['state'] == 'completed'
roster_path = BASE / 'projector-senior-round6-terminal-roster.json'
terminal = json.loads(roster_path.read_bytes())
assert terminal['tool'] == 'collaboration.list_agents'
assert any(row['agent_name'] == o['assignments']['G5-PROJECTOR-SEN']['native_id'] and
           (row['agent_status'] == 'completed' or isinstance(row['agent_status'], dict) and set(row['agent_status']) == {'completed'})
           for row in terminal['result']['agents'])

aid = 'G5-PROJECTOR-IMPL'
a = o['assignments'][aid]
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/projector_impl'
assert a['function'] == 'implementer' and a['slot'] == 'IMPLEMENTER'
cat = json.loads(subprocess.check_output([PYTHON, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
cat_path = BASE / 'catalog-projector-implementer-positive-round6.json'
with cat_path.open('x') as stream:
    json.dump(cat, stream, indent=2)
    stream.write('\n')
role = copy.deepcopy(a['role'])
role['catalog'] = ref(str(cat_path.relative_to(ROOT)))
selected = next(row for row in cat['valid_roles'] if row['name'] == role['name'])
for key in ['agents_sha256', 'role_sha256']:
    assert selected[key] == role[key]
assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
assert ref(role['role_path'])['sha256'] == role['role_sha256']
work = 'Verification/aether-lean-typst-migration/' + TASK + '/work/' + aid
assert a['fit']['writes'] == [work] and work in st['baseline']['writes']
policy = json.loads((ROOT / artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes())
assert policy['participants'][aid]['namespace'] == work + '/collaboration'

prior_terminal = artifact_ref('G5-PROJECTOR-IMPL-R4-RESULT')
prior = json.loads((ROOT / prior_terminal['path']).read_bytes())['result']
assert prior['sha256'] == 'e9a484d70415131aa4ebf5870931777be8c3365a01feaff31113ee3af13a36c8'
result = json.loads((ROOT / prior['path']).read_bytes())
assert ref(result['installed_source']['path']) == result['installed_source']
assert result['installed_source']['sha256'] == 'f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
synthesis_ref = artifact_ref(sy['artifact_id'])
synthesis = json.loads((ROOT / synthesis_ref['path']).read_bytes())
assert synthesis['selection']['canonical_source'] == result['installed_source']
assert synthesis['selection']['source']['sha256'] == result['installed_source']['sha256']

prep = BASE / 'projector-implementer-positive-round6-preparation.md'
paragraphs = prep.read_text().split('\n\n')
assert paragraphs[1].startswith('This is preparation only.')
paragraphs[1] = ('The manager has genuinely accepted ' + acceptance_id + ' from ' + sy['synthesis_id'] + '. The exact accepted synthesis and manager inspection are supplied in this contract. Continue only the same distinct G5-PROJECTOR-IMPL through fresh material input, required reads, admitted checkpoints and explicit release. Preserve all six original roles and three criteria. This first stage stops at the exact integrated positive typed handoff before final formal publication; no current scientific/nonvacuity approval may be manufactured.')
instructions = '\n\n'.join(paragraphs)
ip = BASE / 'projector-implementer-positive-round6-instructions.md'
with ip.open('x') as stream:
    stream.write(instructions)
extra = [synthesis_ref, ref(str((BASE / 'projector-senior-manager-inspection-round6.json').relative_to(ROOT))),
         artifact_ref('G5-PROJECTOR-IMPL-R5-RESULT'), prior_terminal, prior, result['positive_stage'],
         artifact_ref('G5-PROJECTOR-RB-R4-INTEGRATED-REVIEW'), result['positive_formal'],
         result['independent_scientific_review'], result['independent_nonvacuity_review'],
         result['resources'], *result['negatives'], result['final_temporary'],
         ref(str(ip.relative_to(ROOT))), ref(str(prep.relative_to(ROOT)))]
for r in [*st['baseline']['inputs'], *extra]:
    assert ref(r['path']) == r, r
cp = json.loads((BASE / 'contract-G5-PROJECTOR-IMPL-round5.json').read_bytes())
cp.update(role=role, baseline=baseline_ref('PROJECTOR'), inputs=st['baseline']['inputs'], additional_context=extra,
          objective=st['baseline']['objective'], criteria=st['baseline']['criteria'], writes=[work],
          protected=list(dict.fromkeys([*st['baseline']['protected'], result['installed_source']['path'], 'Research/Problems/observer-rest-projector'])),
          instructions=instructions,
          perspective='Same distinct original implementer prepares only genuinely necessary current integrated positive typed leaves from exact retained native evidence, then stops for the existing final RB reviewer. No new proof source, native campaign or owner impersonation.',
          deliverable='Immutable current positive typed handoff, real current admission and exact accepted synthesis, retained source/execution/type/model/resource scope, preserved prior evidence, all three criteria separately disposed with final owner gates explicitly pending, and actual terminal evidence.',
          stop='Stop after complete current positive lower-evidence/typed handoff, before final formal publication, or on a concrete current-reader gate. Every owned process terminal and writes stopped for genuine final RB review.')
cp_path = BASE / 'contract-G5-PROJECTOR-IMPL-positive-round6.json'
with cp_path.open('x') as stream:
    json.dump(cp, stream, indent=2)
    stream.write('\n')
fit = copy.deepcopy(a['fit'])
fit.update(writes=[work], deliverable=cp['deliverable'], stop=cp['stop'], rationale=cp['perspective'])
runtime = copy.deepcopy(a['runtime'])
runtime['available_slots'] = 2
rp = BASE / 'native-projector-implementer-positive-round6-preparation.json'
with rp.open('x') as stream:
    json.dump({'actual_senior_terminal_observation': ref(str(roster_path.relative_to(ROOT))),
               'scope': 'Actual terminal senior receipt and retained same-implementer completion are prerequisites. Fresh current capacity/settings and paired-role reads still required before the material input event; this preparation is not dispatch or current live-state proof.',
               'inheritance': 'Same original native identity and exact inherited model/effort, no overrides.'}, stream, indent=2)
    stream.write('\n')
runtime['evidence'] = [ref(str(rp.relative_to(ROOT)))]
payload = {'assignment_id': aid, 'role': role, 'fit': fit, 'runtime': runtime,
           'context': [baseline_ref('PROJECTOR'), *st['baseline']['inputs'], *extra, ref(str(cp_path.relative_to(ROOT)))],
           'reason': 'Genuine current senior acceptance with same unchanged canonical source; necessary integrated positive typed successor work only, stopping for genuine designated final RB reviews before later positive and causal-negative acceptance. Original criteria, exact own-root grant and full later plan remain intact.'}
out = BASE / 'inputs-handoff-G5-PROJECTOR-IMPL-positive-round6-pending.json'
with out.open('x') as stream:
    json.dump(payload, stream, indent=2)
    stream.write('\n')
print(json.dumps({'contract': ref(str(cp_path.relative_to(ROOT))), 'instructions': ref(str(ip.relative_to(ROOT))), 'pending': ref(str(out.relative_to(ROOT))), 'context_count': len(payload['context']), 'writes': fit['writes'], 'acceptance': acceptance_id}))
