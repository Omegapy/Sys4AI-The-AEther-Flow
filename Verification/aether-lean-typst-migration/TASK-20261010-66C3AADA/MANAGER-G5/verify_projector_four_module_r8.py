"""Conditional sole-owner R8 registration and verification after actual final stop.

Requires the exact final manager inspection, separate native/writer terminal,
and current material-thread evidence. No worker or native validator is invoked.
"""
from team import *

s = state()
initial_revision = s['revision']
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
o = s['orchestration']
a = o['assignments']['G5-PROJECTOR-IMPL']
assert a['state'] == 'active' and a['round'] == 8
assert a['acceptance_id'] == 'G5-ACCEPTANCE-PROJECTOR-R8'
ir = ref(BASE / 'projector-final-four-module-r8-manager-inspection.json')
i = json.loads((ROOT / ir['path']).read_bytes())
assert i['status'] == 'passed' and i['task_revision'] == initial_revision
assert ref(i['task_snapshot']['path']) == i['task_snapshot']
assert (ROOT/i['task_snapshot']['path']).read_bytes() == (TASKDIR/'task.json').read_bytes()
tr = i['handoff']
assert ref(tr['path']) == tr
t = json.loads((ROOT / tr['path']).read_bytes())
assert t['result'] == i['result']
r = json.loads((ROOT / t['result']['path']).read_bytes())
assert r['acceptance'] == a['acceptance_id'] and r['round'] == 8
assert r['task_revision'] == initial_revision and r['owner']['baseline'] == a['baseline']
assert (ROOT/r['owner']['admission']['path']).read_bytes() == (TASKDIR/'task.json').read_bytes()
criteria = o['subtasks']['PROJECTOR']['baseline']['criteria']
assert [x['criterion'] for x in r['criteria']] == criteria
assert i['criteria'] == r['criteria']
terminal = json.loads((ROOT / i['terminal']['path']).read_bytes())
assert terminal['all_owned_handles_stopped'] and terminal['owner_observed_final_writer_exit']['exit_code'] == 0
assert terminal['handoff'] == tr
assert i['manager_native_or_semantic_reruns'] == 0
assert r['all_native_processes_terminal'] and not r['remaining_native_processes']
assert not r['forbidden_pure_entry_attempts']
assert (r['native_positive_runs_repeated'], r['new_native_operations'], r['current_campaign_native_operations']) == (0, 8, 12)
negative_values = [json.loads((ROOT / x['path']).read_bytes()) for x in r['negatives']]
rejections = [json.loads((ROOT / x['rejection']['path']).read_bytes()) for x in negative_values]
assert [x['observed_error'] for x in rejections] == ['formal_unapproved_axiom', 'formal_dependency_semantics_changed']
assert all(not x['accepted'] for x in rejections)
resources = json.loads((ROOT / r['resources']['path']).read_bytes())
assert resources['operation_count'] == 12
# Current final inspection must separately bind the exact authorized2b selected profile and unchanged other protections; actual resource schema is inspected before execution.
minimum_output_headroom = min(x['selected_output_bytes']['unused'] for x in resources['headroom'].values())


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
        'current_summary': 'Original009 R8 final integrated evidence and actual owner stop are inspected. '
        'Current positive/native/review and both causal negatives/restorations/resource observations '
        'remain distinct from prior history. All33requirements/34units/ninepapers and later012/013/014/015 remain.',
        'next_step': next_step})
    result = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'),
                             str(ROOT / req['path'])], cwd=ROOT)
    if result.returncode:
        raise SystemExit(result.returncode)
    assert state()['revision'] == before + 1


event_one('projector-impl-r8-final-stop', 'assignment.observe', {
    'assignment_id': a['assignment_id'], 'receipt': terminal['actual_receipt'],
    'changes': [tr, t['result'], r['positive_formal']]},
    'Reconcile actual same final implementer native completion, actual writer exit and stopped owned handles.',
    'Register the immutable complete R8 result; no mapped-review or proposal decision is replaced.')
event_one('projector-impl-r8-final-artifact', 'artifact.register', {
    'artifact_id': 'G5-PROJECTOR-IMPL-R8-RESULT', 'assignment_id': a['assignment_id'],
    'source_path': tr['path']},
    'Register the exact final R8 terminal handoff with all original criterion evidence and actual terminals.',
    'Record the current implementation result and then verify all three unchanged original009 criteria.')
checks = [ir, i['core_inspection'], i['terminal'], tr, t['result'], r['positive_formal'],
          r['positive_publication'], r['final_positive_reopen'], r['independent_scientific_review'],
          r['independent_nonvacuity_review'], *r['negatives'], r['restoration_and_preservation'],
          r['resources'], r['lineage'], i['current_board_digest']]
assert all(ref(x['path']) == x and (ROOT / x['path']).stat().st_size <= 250000 for x in checks)
event_one('projector-r8-final-result', 'result.record', {
    'result_id': 'G5-RESULT-PROJECTOR-R8', 'assignment_id': a['assignment_id'],
    'acceptance_id': a['acceptance_id'], 'baseline': a['baseline'], 'round': 8,
    'artifact_ids': ['G5-PROJECTOR-IMPL-R8-RESULT'],
    'changes': [tr, t['result'], r['positive_formal'], *[x['rejected_attempt'] for x in rejections]],
    'checks': checks, 'limitations': r['limits']},
    'Record current R8 actual positive acceptance, genuine distinct reviews, both intended causal errors, exact restoration and twelve-operation measured sufficiency.',
    'Verify original009 against the current complete six-function evidence and preserved original scope.')
evidence = [
    'Canonical selected B source f4d49749 remains byte-exact. Four actual current Native R12 positive '
    'operations provide current integrated compilation/export/trusted lookup/replay and complete typed '
    'Expr/universe/import/helper/axiom checks against independently owned Target R10. Genuine separate '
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
    'One new temporary candidate is actually restored between and after the two minimal variants. '
    'Eight new current Native R12 operations preserve immutable variant inputs and authentic terminal '
    'observations. Real public publication calls reject the incomplete helper for formal_unapproved_axiom '
    'and the changed idempotence target for formal_dependency_semantics_changed, with truthful failed '
    'gates; positive reviews never approve either variant. Exact canonical/temporary equality and all '
    'prior sources/runs are preserved. The twelve-operation current campaign uses the retained four '
    'positive and eight new negative measurements, under unchanged limits; tightest selected-output '
    'headroom is ' + str(minimum_output_headroom) + ' bytes for the measured workloads only. Final positive '
    'reopening follows both intended rejections, restorations and resource judgment. Actual final driver, '
    'writer and native completion are separately recorded in the manager terminal observation.'
]
arts = ['G5-PROJECTOR-IMPL-R8-RESULT', 'G5-PROJECTOR-IMPL-R8-POSITIVE',
        'G5-PROJECTOR-SEN-R8-SYNTHESIS', 'G5-PROJECTOR-RA-R8-REVIEW',
        'G5-PROJECTOR-RB-R8-REVIEW', 'G5-PROJECTOR-RB-R8-INTEGRATED-REVIEW']
event_one('projector-r8-final-verification', 'subtask.verify', {
    'subtask_id': 'PROJECTOR', 'baseline': a['baseline'], 'round': 8,
    'result_id': 'G5-RESULT-PROJECTOR-R8', 'acceptance_id': a['acceptance_id'], 'artifacts': arts,
    'criteria': [{'criterion': c, 'evidence': e} for c, e in zip(criteria, evidence)],
    'inspection': [ir, i['core_inspection'], i['terminal'], i['final_RB_inspection'],
                   i['senior_inspection'], i['senior_assessment'], i['current_board_digest']]},
    'Verify all three original009 criteria through the complete actual R8 team, current formal/causal evidence and measured restoration/resource outcomes.',
    'Record the current material-thread disposition, then track original009 completion and original012 activation.')
assert state()['revision'] == initial_revision + 4
digest = json.loads((ROOT / i['current_board_digest']['path']).read_bytes())
assert digest['remaining'] == 0
assert len(digest['items']) == 1
assert digest['items'][0]['message']['message_id'] == 'MANAGER-G5.projector_r4_timing_disposition'
rows = []
artifact = artifact_ref('G5-PROJECTOR-IMPL-R8-RESULT')
for item in digest['items']:
    for target in item['message']['targets'] or [None]:
        rows.append({'message_id': item['message']['message_id'], 'target': target,
                     'disposition': 'addressed', 'owner': 'MANAGER-G5',
                     'decision_kind': 'verification', 'decision_id': 'PROJECTOR',
                     'evidence': [ir, artifact, i['final_RB_inspection']],
                     'reason': 'Historical R4 Director early page-view timing and actual receipt limitations '
                     'remain attributable; no pristine or new initial-independence claim. Current R8 mapped '
                     'first assessments/passes and accepted SEN remain exact. Genuine final RB and same '
                     'IMPL current positive/two causal negatives/restoration/twelve-operation judgment '
                     'complete original009 evidence only; later scientific pilot and corpus work remain.'})
payload = keep('projector-final-four-module-r8-manager-assessment-payload.json',
               {'subtask': 'PROJECTOR', 'assessments': rows})
assessment = collab('G5-POLICY-PROJECTOR', 'assess', extra=('--payload-file', payload['path']))
assert assessment['eligible'] and not assessment['pending']
assessment_ref = keep('projector-final-four-module-r8-manager-assessment.json', assessment)
print(json.dumps({'revision': state()['revision'], 'verified': 'PROJECTOR',
                  'result': 'G5-RESULT-PROJECTOR-R8', 'assessment': assessment_ref}), flush=True)
