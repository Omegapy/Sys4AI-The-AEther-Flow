"""Nonexecuting until genuine current senior acceptance and actual terminal evidence exist."""
from team import *

s = state()
o = s['orchestration']
st = o['subtasks']['PROJECTOR']
assert st['round'] == 5
acceptance_id = 'G5-ACCEPTANCE-PROJECTOR-R5'
acceptance = o['acceptances'][acceptance_id]
sy = o['syntheses'][acceptance['synthesis_id']]
assert sy['round'] == 5 and sy['baseline'] == st['digest']
assert sy['assignment_id'] == 'G5-PROJECTOR-SEN'
assert sy['candidate_ids'] == ['G5-CANDIDATE-PROJECTOR-A-R5', 'G5-CANDIDATE-PROJECTOR-B-R5']
assert sy['review_ids'] == ['G5-REVIEW-PROJECTOR-A-R5', 'G5-REVIEW-PROJECTOR-B-R5']
assert o['assignments']['G5-PROJECTOR-SEN']['state'] == 'completed'
roster = ref(str((BASE / 'projector-senior-round5-terminal-roster.json').relative_to(ROOT)))
rows = json.loads((ROOT / roster['path']).read_bytes())['receipt']['result']['agents']
observed = next(x for x in rows if x['agent_name'] == o['assignments']['G5-PROJECTOR-SEN']['native_id'])['agent_status']
assert observed == 'completed' or isinstance(observed, dict) and set(observed) == {'completed'}
aid = 'G5-PROJECTOR-IMPL'
a = o['assignments'][aid]
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/projector_impl'
assert a['function'] == 'implementer' and a['slot'] == 'IMPLEMENTER'
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
cr = ref(save('catalog-projector-implementer-round5.json', cat))
role = copy.deepcopy(a['role'])
role['catalog'] = cr
current = next(x for x in cat['valid_roles'] if x['name'] == role['name'])
for key in ('agents_sha256', 'role_sha256'):
    assert current[key] == role[key]
assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
assert ref(role['role_path'])['sha256'] == role['role_sha256']
work = 'Verification/aether-lean-typst-migration/' + TASK + '/work/' + aid
assert work in a['fit']['writes'] and work in st['baseline']['writes']
policy = json.loads((ROOT / artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes())
assert policy['participants'][aid]['namespace'] == work + '/collaboration'
prior_terminal = artifact_ref('G5-PROJECTOR-IMPL-R4-RESULT')
prior = json.loads((ROOT / prior_terminal['path']).read_bytes())['result']
assert prior['sha256'] == 'e9a484d70415131aa4ebf5870931777be8c3365a01feaff31113ee3af13a36c8'
result = json.loads((ROOT / prior['path']).read_bytes())
assert ref(result['installed_source']['path']) == result['installed_source']
prep = BASE / 'projector-implementer-instructions-round5-preparation.md'
text = prep.read_text()
paragraphs = text.split('\n\n')
assert paragraphs[1].startswith('This is preparation only.')
paragraphs[1] = ('The manager has genuinely accepted ' + acceptance_id + ' from current synthesis ' + sy['synthesis_id'] + '. This exact contract supplies that accepted artifact and current inspection. Resume only the same distinct G5-PROJECTOR-IMPL under fresh material input, read and release gates; no work is released by this file alone. Preserve all original three criteria and six originating roles. Writes are narrowed to the original exact own work root for new evidence only; canonical Lean, Research, all old artifacts, framework, runtime, profiles, qualifications, targets/models and other owners remain unchanged.')
instructions = '\n\n'.join(paragraphs)
ip = BASE / 'projector-implementer-instructions-round5.md'
assert not ip.exists()
ip.write_text(instructions)
extra = [artifact_ref(sy['artifact_id']), ref(str((BASE / 'projector-senior-manager-inspection-round5.json').relative_to(ROOT))), prior_terminal, prior,
         artifact_ref('G5-PROJECTOR-RB-R4-INTEGRATED-REVIEW'), result['positive_formal'], result['independent_scientific_review'], result['independent_nonvacuity_review'],
         result['resources'], *result['negatives'], result['final_temporary'], ref(str(ip.relative_to(ROOT))), ref(str(prep.relative_to(ROOT)))]
for r in [*st['baseline']['inputs'], *extra]:
    assert ref(r['path']) == r, r
cp = json.loads((BASE / 'contract-G5-PROJECTOR-IMPL-final-round4.json').read_bytes())
cp.update(role=role, baseline=baseline_ref('PROJECTOR'), inputs=st['baseline']['inputs'], additional_context=extra,
          objective=st['baseline']['objective'], criteria=st['baseline']['criteria'], writes=[work],
          protected=list(dict.fromkeys([*st['baseline']['protected'], result['installed_source']['path'], 'Research/Problems/observer-rest-projector'])),
          instructions=instructions,
          perspective='Same distinct original implementer validates current applicability of the exact already-integrated source, formal/review and actual semantic-negative/resource campaign. No new scientific argument, owner impersonation or native rerun.',
          deliverable='Immutable round5 implementation-applicability result with each original criterion, actual current own lease, genuine pure current validation, exact original positive/reviewer/negative/restoration/resource evidence, zero native/process attempts and preservation/terminal proof.',
          stop='Current applicability supports every original criterion, or a concrete preserved current-reader gate requires its genuine owner; all owned shells terminal and writes stopped.')
cp_path = save('contract-G5-PROJECTOR-IMPL-round5.json', cp)
fit = copy.deepcopy(a['fit'])
fit.update(writes=[work], deliverable=cp['deliverable'], stop=cp['stop'], rationale=cp['perspective'])
runtime = copy.deepcopy(a['runtime'])
runtime['available_slots'] = 2
runtime['evidence'] = [ref(save('native-projector-implementer-round5-preparation.json', {
    'actual_senior_terminal_observation': roster,
    'scope': 'Actual current senior terminal observation and retained original implementer completion. Only root/manager active at this serial boundary; two of four slots available. Omission is not a fresh stop observation.',
    'inheritance': 'Same native continuation with original exact inherited model/effort and no overrides or new agent.'}))]
payload = {'assignment_id': aid, 'role': role, 'fit': fit, 'runtime': runtime,
           'context': [baseline_ref('PROJECTOR'), *st['baseline']['inputs'], *extra, ref(cp_path)],
           'reason': 'Actual current senior acceptance; same distinct implementer current pure applicability under unchanged original criteria. Narrow only product writes, retain exact workspace root and every existing owner/version gate.'}
save('inputs-handoff-G5-PROJECTOR-IMPL-round5-pending.json', payload)
print(json.dumps({'contract': ref(cp_path), 'instructions': ref(str(ip.relative_to(ROOT))), 'context': payload['context'], 'writes': fit['writes'], 'acceptance': acceptance_id}), flush=True)
