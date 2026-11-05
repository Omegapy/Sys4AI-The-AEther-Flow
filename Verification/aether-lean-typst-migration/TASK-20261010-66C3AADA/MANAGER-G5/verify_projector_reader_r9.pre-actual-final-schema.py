"""Conditional sole-owner R9 registration and verification after actual final stop.

Requires the exact final manager inspection, separate native/writer terminal,
and current material-thread evidence. No worker or native validator is invoked.
"""
from team import *

def read_exact(r):
    assert ref(r["path"]) == r
    return json.loads((ROOT/r["path"]).read_bytes())

s = state()
initial_revision = s['revision']
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
o = s['orchestration']
a = o['assignments']['G5-PROJECTOR-IMPL']
assert a['state'] == 'active' and a['round'] == 9
assert a['acceptance_id'] == 'G5-ACCEPTANCE-PROJECTOR-R9'
ir = ref(BASE / 'projector-final-reader-r9-manager-inspection.json')
i = read_exact(ir)
assert i['status'] == 'passed' and i['task_revision'] == initial_revision
assert ref(i['task_snapshot']['path']) == i['task_snapshot']
assert (ROOT/i['task_snapshot']['path']).read_bytes() == (TASKDIR/'task.json').read_bytes()
tr = i['handoff']
assert ref(tr['path']) == tr
t = read_exact(tr)
assert t['result'] == i['result']
r = read_exact(t['result'])
assert r['acceptance'] == a['acceptance_id'] and r['round'] == 9
assert r['task_revision'] == initial_revision and r['owner']['baseline'] == a['baseline']
assert (ROOT/r['owner']['admission']['path']).read_bytes() == (TASKDIR/'task.json').read_bytes()
criteria = o['subtasks']['PROJECTOR']['baseline']['criteria']
assert [x['criterion'] for x in r['criteria']] == criteria
assert i['criteria'] == r['criteria']
terminal = read_exact(i['terminal'])
assert terminal['all_owned_handles_stopped'] and terminal['owner_observed_final_writer_exit']['exit_code'] == 0
assert terminal['handoff'] == tr
assert i['manager_native_or_semantic_reruns'] == 0
assert r['all_native_processes_terminal'] and not r['remaining_native_processes']
assert not r['forbidden_pure_entry_attempts']
# Actual current manager inspection must bind all twelve complete associations and distinguish
# retained observations from genuinely new invocations; no automatic native campaign.
assert i['native_association_count'] == 12 and i['qualification_reruns'] == 0
assert i['native_applicability_complete'] and i['current_pure_acceptance_observed']
assert i['actual_same_file_mutation_restoration_observed']
assert isinstance(i['new_native_operations'], int) and i['new_native_operations'] >= 0
negative_values = [read_exact(x) for x in r['negatives']]
rejections = [read_exact(x['rejection']) for x in negative_values]
assert [x['observed_error'] for x in rejections] == ['formal_unapproved_axiom', 'formal_dependency_semantics_changed']
assert all(not x['accepted'] for x in rejections)
resources = read_exact(r['resources'])
assert i['resource_association_count'] == 12
# Current final inspection must separately bind the exact authorized2b selected profile and unchanged other protections; actual resource schema is inspected before execution.
assert i['resource_limits_preserved'] and i['measured_workload_resource_judgment']=='sufficient'
resource_observation = i['resource_observation_summary']
assert isinstance(resource_observation,str) and resource_observation.strip()


def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)


def event_one(label, kind, data, summary, next_step):
    before = state()['revision']
    req = keep(label + '-request.json', {
        'label': label, 'kind': kind, 'data': data, 'summary': summary,
        'evidence': [ir['path'] + ' SHA256 ' + ir['sha256'],
                     tr['path'] + ' SHA256 ' + tr['sha256'],
                     i['terminal']['path'] + ' SHA256 ' + i['terminal']['sha256']],
        'current_summary': 'Original009 R9 final integrated evidence and actual owner stop are inspected. '
        'Current positive/native/review and both causal negatives/restorations/resource observations '
        'remain distinct from prior history. All33requirements/34units/ninepapers remain;015 stays active and affected Pilot/Research/corpus/Foundations renewals remain.',
        'next_step': next_step})
    result = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'),
                             str(ROOT / req['path'])], cwd=ROOT)
    if result.returncode:
        raise SystemExit(result.returncode)
    assert state()['revision'] == before + 1


event_one('projector-impl-r9-final-stop', 'assignment.observe', {
    'assignment_id': a['assignment_id'], 'receipt': terminal['actual_receipt'],
    'changes': [tr, t['result'], r['positive_formal']]},
    'Reconcile actual same final implementer native completion, actual writer exit and stopped owned handles.',
    'Register the immutable complete R9 result; no mapped-review or proposal decision is replaced.')
assert ref(tr['path']) == tr
event_one('projector-impl-r9-final-artifact', 'artifact.register', {
    'artifact_id': 'G5-PROJECTOR-IMPL-R9-RESULT', 'assignment_id': a['assignment_id'],
    'source_path': tr['path']},
    'Register the exact final R9 terminal handoff with all original criterion evidence and actual terminals.',
    'Record the current implementation result and then verify all three unchanged original009 criteria.')
registered_result = artifact_ref('G5-PROJECTOR-IMPL-R9-RESULT')
assert registered_result['sha256'] == tr['sha256']
assert (ROOT/registered_result['path']).read_bytes() == (ROOT/tr['path']).read_bytes()
checks = [ir, i['core_inspection'], i['terminal'], tr, t['result'], r['positive_formal'],
          r['positive_publication'], r['final_positive_reopen'], r['independent_scientific_review'],
          r['independent_nonvacuity_review'], *r['negatives'], r['restoration_and_preservation'],
          r['resources'], r['lineage'], i['current_board_digest']]
assert all(ref(x['path']) == x and (ROOT / x['path']).stat().st_size <= 250000 for x in checks)
event_one('projector-r9-final-result', 'result.record', {
    'result_id': 'G5-RESULT-PROJECTOR-R9', 'assignment_id': a['assignment_id'],
    'acceptance_id': a['acceptance_id'], 'baseline': a['baseline'], 'round': 9,
    'artifact_ids': ['G5-PROJECTOR-IMPL-R9-RESULT'],
    'changes': [tr, t['result'], r['positive_formal'], *[x['rejected_attempt'] for x in rejections]],
    'checks': checks, 'limitations': r['limits']},
    'Record current R9 actual positive acceptance, genuine distinct reviews, both intended causal errors, exact restoration and twelve-association measured resource sufficiency.',
    'Verify original009 against the current complete six-function evidence and preserved original scope.')
evidence = [
    'Canonical selected B source f4d49749 remains byte-exact. Four complete authenticated Native R12 positive '
    'associations preserve exact retained/new invocation attribution for compilation/export/trusted lookup/replay and current complete typed '
    'Expr/universe/import/helper/axiom checks against independently owned Target R11. Genuine separate '
    'RB science/nonvacuity leaves bind those exact exports and concrete product model. Real current '
    'publish_check and final validate_record accept the positive record ' + r['positive_formal']['sha256']
    + ' under actual final IMPL admission' + str(r['task_revision']) + '. Both original identities retain ordered real bilinearity, '
    'positive c and normalization; current A/B, mapped passes and accepted SEN selection remain exact.',
    'Genuine same designated RB current integrated admission independently reviewed the current integrated source, '
    'exports, full helper/import/axiom closure and concrete admissible model. Its exact scientific '
    'and nonvacuity leaves ' + r['independent_scientific_review']['sha256'] + ' / '
    + r['independent_nonvacuity_review']['sha256'] + ' label adopted-GR pointwise local algebra, with '
    'recovery_claim=false. No source recovery, global foliation, universal dimension, positive-definite '
    'rest metric or dynamics claim is introduced. Original six functions and historical timing/first-'
    'assessment attribution remain preserved; the genuine current publication reader verifies the leaves.',
    'The exact accepted mutable temporary candidate is actually restored between and after the two minimal variants. '
    'Eight complete negative Native R12 associations preserve immutable variant inputs, actual source/path applicability and authentic terminal '
    'observations, with retained runs distinguished from genuinely new invocations. Real public publication calls reject the incomplete helper for formal_unapproved_axiom '
    'and the changed idempotence target for formal_dependency_semantics_changed, with truthful failed '
    'gates; positive reviews never approve either variant. Exact canonical/temporary equality and all '
    'prior sources/runs are preserved. All twelve associations and actual current reader measurements '
    'have a separate current applicability/resource judgment under unchanged limits: '
    + resource_observation + '. No unperformed native invocation or universal future resource guarantee is claimed. Final positive '
    'reopening follows both intended rejections, restorations and resource judgment. Actual final driver, '
    'writer and native completion are separately recorded in the manager terminal observation.'
]
arts = ['G5-PROJECTOR-IMPL-R9-RESULT', 'G5-PROJECTOR-IMPL-R9-POSITIVE',
        'G5-PROJECTOR-SEN-R9-SYNTHESIS', 'G5-PROJECTOR-RA-R9-REVIEW',
        'G5-PROJECTOR-RB-R9-REVIEW', 'G5-PROJECTOR-RB-R9-INTEGRATED-REVIEW']
event_one('projector-r9-final-verification', 'subtask.verify', {
    'subtask_id': 'PROJECTOR', 'baseline': a['baseline'], 'round': 9,
    'result_id': 'G5-RESULT-PROJECTOR-R9', 'acceptance_id': a['acceptance_id'], 'artifacts': arts,
    'criteria': [{'criterion': c, 'evidence': e} for c, e in zip(criteria, evidence)],
    'inspection': [ir, i['core_inspection'], i['terminal'], i['final_RB_inspection'],
                   i['senior_inspection'], i['senior_assessment'], i['current_board_digest']]},
    'Verify all three original009 criteria through the complete actual R9 team, current formal/causal evidence and measured restoration/resource outcomes.',
    'Record current material-thread disposition, then append observed R9 evidence to completed original009 without lifecycle changes;015 remains active and affected downstream renewal follows.')
assert state()['revision'] == initial_revision + 4
digest = read_exact(i['current_board_digest'])
assert digest['remaining'] == 0
assert len(digest['items']) == 1
assert digest['items'][0]['message']['message_id'] == 'MANAGER-G5.projector_r4_timing_disposition'
rows = []
artifact = artifact_ref('G5-PROJECTOR-IMPL-R9-RESULT')
for item in digest['items']:
    for target in item['message']['targets'] or [None]:
        rows.append({'message_id': item['message']['message_id'], 'target': target,
                     'disposition': 'addressed', 'owner': 'MANAGER-G5',
                     'decision_kind': 'verification', 'decision_id': 'PROJECTOR',
                     'evidence': [ir, artifact, i['final_RB_inspection']],
                     'reason': 'Historical R4 Director early page-view timing and actual receipt limitations '
                     'remain attributable; no pristine or new initial-independence claim. Current R9 mapped '
                     'first assessments/passes and accepted SEN remain exact. Genuine final RB and same '
                     'IMPL current positive/two causal negatives/restoration/twelve-operation judgment '
                     'renew original009 evidence only; affected scientific Pilot/shared-edition/Research, corpus, Foundations and later full-plan duties remain.'})
payload = keep('projector-final-reader-r9-manager-assessment-payload.json',
               {'subtask': 'PROJECTOR', 'assessments': rows})
assessment = collab('G5-POLICY-PROJECTOR', 'assess', extra=('--payload-file', payload['path']))
assert assessment['eligible'] and not assessment['pending']
assessment_ref = keep('projector-final-reader-r9-manager-assessment.json', assessment)
print(json.dumps({'revision': state()['revision'], 'verified': 'PROJECTOR',
                  'result': 'G5-RESULT-PROJECTOR-R9', 'assessment': assessment_ref}), flush=True)
