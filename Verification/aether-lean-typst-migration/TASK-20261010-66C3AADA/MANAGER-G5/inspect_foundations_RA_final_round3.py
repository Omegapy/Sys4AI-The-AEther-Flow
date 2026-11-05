"""Bounded manager inspection of the actual stopped RA return; no producer calls."""
import datetime
import hashlib
import json
import pathlib

from operate import ROOT, BASE, TASKDIR, ref, state

W = TASKDIR / 'artifacts/orchestration/work/G5-FOUNDATIONS-RA/round3'
OUT = BASE / 'foundations-RA-round3-final-inspection.json'
EXPECTED_TASK = '1e1a32308caf71a0e7fb3f2e05536600ef5f793aca15f4be476846171e26ab72'
checked = {}


def check(r):
    assert isinstance(r, dict) and isinstance(r['path'], str)
    p = ROOT / r['path']
    assert p.is_file() and not p.is_symlink(), r
    b = p.read_bytes()
    assert hashlib.sha256(b).hexdigest() == r['sha256'], r
    if 'bytes' in r:
        assert len(b) == r['bytes'], r
    old = checked.get(r['path'])
    current = {'path': r['path'], 'sha256': r['sha256'], 'bytes': len(b)}
    assert old is None or old == current, r
    checked[r['path']] = current
    return p


def load(r):
    return json.loads(check(r).read_text())


def refs(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            check(v)
        else:
            for x in v.values():
                refs(x)
    elif isinstance(v, list):
        for x in v:
            refs(x)


assert not OUT.exists()
s = state()
assert s['revision'] == 1391 and ref(TASKDIR / 'task.json')['sha256'] == EXPECTED_TASK
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5
contract = load(ref(BASE / 'contract-G5-FOUNDATIONS-RA-round3.json'))
rref = ref(W / 'review.json')
assert rref['sha256'] == '09565daf304b405268ae5288223a7d0613c4fb34771d5f8c253e576d168bf178'
r = load(rref)
assert r['assignment_id'] == 'G5-FOUNDATIONS-RA'
assert r['candidate_id'] == 'G5-CANDIDATE-FOUNDATIONS-A-R3'
assert r['outcome'] == 'pass' and r['mandatory_candidate_corrections'] == []
assert [x['criterion'] for x in r['criteria']] == contract['criteria']
assert len(r['criteria']) == 3 and all(x['status'] == 'passed' for x in r['criteria'])
refs(r)
terminal_ref = ref(BASE / 'foundations-RA-round3-native-terminal-observation.json')
terminal = load(terminal_ref)
assert terminal['receipt']['result']['agents'] == [
    {'agent_name': '/root/migration_manager_g5/foundations_ra', 'agent_status': 'completed'}]
assert terminal['source'] == rref and terminal['reported_active_handles'] == []
assert terminal['reported_writes_stopped'] is True
assert [(x['chunk_id'], x['exit_code']) for x in terminal['actual_writer_terminals']] == [
    ('dec9ac', 0), ('82e7e0', 0), ('df406a', 0)]
refs(terminal)
receipt = load(terminal['final_receipt'])
addendum = load(terminal['attribution_addendum'])
assert receipt['review'] == rref and receipt['prior_exec_handles_closed'] is True
assert receipt['native_children_remaining'] == [] and receipt['mismatches'] == []
assert addendum['review'] == rref and addendum['active_prior_handles'] == []
assert addendum['remaining_native_children'] == []
refs(receipt)
refs(addendum)
assert receipt['genuine_immutable_public_owner_admission']['sha256'] == EXPECTED_TASK

preservation = load(receipt['preservation'])
preserved = []
for shard in preservation['shards']:
    rows = load(shard)
    assert isinstance(rows, list)
    for row in rows:
        check(row)
        preserved.append(row)
assert len({x['path'] for x in preserved}) == len(preserved) == preservation['files'] == 253
assert sum(x['bytes'] for x in preserved) == preservation['bytes'] == 22153789
assert receipt['verified_files'] == 253 and receipt['verified_bytes'] == 22153789

ledger = load(r['terminal_ledger'])
assert ledger['outstanding_prior_exec_sessions'] == [] and ledger['native_children_remaining'] == []
assert ledger['substantive_work_complete'] is True
assert len(ledger['native_runs']) == ledger['native_run_count'] == 6
native = []
for row in ledger['native_runs']:
    n = load(row['record'])
    for key in ('status', 'exit_code', 'terminal_reaped', 'descendants_terminal',
                'descendant_inventory_unknown', 'remaining_processes', 'errors'):
        assert n[key] == row[key], (row['record'], key)
    assert n['status'] == 'passed' and n['exit_code'] == 0
    assert n['terminal_reaped'] and n['descendants_terminal']
    assert not n['descendant_inventory_unknown'] and not n['remaining_processes'] and not n['errors']
    native.append({k: row[k] for k in ('record', 'status', 'exit_code', 'terminal_reaped', 'descendants_terminal')})
assert any(x['operation'] == 'own-build-v1' and x['exit_code'] == 1 for x in ledger['outer_terminals'])
assert any(x['operation'] == 'own-build-v2' and x['exit_code'] == 0 for x in ledger['outer_terminals'])
assert any(x['operation'] == 'review-promotion-and-freshness' and x['exit_code'] == 0 for x in ledger['outer_terminals'])

nr = r['native_review']
accepted = load(nr['accepted'])
promotion = load(nr['promotion'])
candidate = load(promotion['candidate'])
layout = load(nr['all_page_layout'])
pointer = load(nr['current_pointer'])
freshness = load(nr['freshness'])
assert set(accepted) == set(candidate)
assert {k for k in accepted if accepted[k] != candidate[k]} == {'candidate', 'layout_review', 'state'}
assert candidate['state'] == 'pending_review' and accepted['state'] == 'accepted'
assert candidate['candidate'] is None and candidate['layout_review'] is None
assert accepted['candidate'] == promotion['candidate'] == layout['candidate']
assert accepted['layout_review'] == nr['all_page_layout'] == promotion['layout']
assert accepted['manifest'] == nr['manifest'] == promotion['manifest'] == freshness['manifest']
assert pointer['record'] == nr['accepted'] == promotion['result']['record'] == freshness['result']['record']
assert pointer['state'] == 'current' and pointer['latest_failure'] is None
assert pointer['publication'] is None
assert freshness['result']['status'] == 'current' and freshness['native_calls'] == 0
assert freshness['result']['checkpoint'] == 'final_delivery'
assert len(accepted['documents']) == len(layout['documents']) == 1
d = accepted['documents'][0]
ld = layout['documents'][0]
assert d['page_count'] == nr['pages'] == len(d['page_previews']) == 4
assert ld['pages'] == d['page_previews'] and ld['pdf'] == d['outputs'][0]
assert ld['pages_inspected'] == [1, 2, 3, 4] and ld['material_clipping'] is False
for x in (accepted, candidate, layout, pointer, promotion, freshness):
    refs(x)

final_reading = load(r['collaboration']['before_final'])
final = load(final_reading['result'])
assert final['task_revision'] == 1391 and final['current_public_context_rechecked']
assert final_reading['actual_outer']['exit_code'] == 0
for cp in final['checkpoints'].values():
    assert cp['total'] == cp['remaining'] == 0
    for page in cp['pages']:
        body = load(page)
        assert body['items'] == [] and body['remaining'] == body['total'] == 0
pending = load(final['pending'])
assert pending['requests'] == [] and pending['remaining'] == 0
for process in final['processes']:
    p = load(process)
    assert p['returncode'] == 0 and p['joined'] is True
assert r['remaining_native_jobs'] == [] and r['remaining_exec_sessions_before_this_writer'] == []
assert r['new_lean_compile_export_replay_jobs'] == r['new_whole_research_validation_calls'] == 0
assert ref(TASKDIR / 'task.json')['sha256'] == EXPECTED_TASK

out = {
    'kind': 'manager_stopped_mapped_reviewer_final_inspection',
    'assignment_id': r['assignment_id'], 'candidate_id': r['candidate_id'],
    'source': rref, 'outcome': 'passed', 'criteria_count': 3,
    'task_revision': 1391, 'task_observed': ref(TASKDIR / 'task.json'),
    'immutable_owner_admission': receipt['genuine_immutable_public_owner_admission'],
    'baseline': contract['baseline'], 'terminal_observation': terminal_ref,
    'final_writer_terminal_confirmed': True, 'owned_processes_stopped': True,
    'criteria': r['criteria'],
    'manual_scientific_inspection': {
        'core_full_scientific_fields_and_all_63_judgments': ['7790dc partial initial display', 'c89777 complete bounded recovery'],
        'final_aggregate': ['a43156 partial initial display', 'ffdf1c bounded recovery', 'a0e587 exact complete criteria and remaining selected fields'],
        'retained_manager_candidate_source_and_row_reads': ['29fea0', 'c33423', '1c7b90', 'd29ee5', '9c4d6d', '51b90b'],
        'limitation': 'Exact reviewer comparisons and current sources support proposal eligibility, not new integrated formal/scientific acceptance. Repeated qualification quotation bodies were not all re-read manually by manager.'},
    'manager_visual_inspection': {'pages': d['page_previews'], 'all_pages_directly_viewed': True,
        'detail': 'original', 'findings': 'All four pages readable; no material clipping, overlap, missing glyph, omitted table row or mandatory layout correction. Title A wraps legibly. Three reader refusals are explicit.',
        'source': nr['source'], 'accepted': nr['accepted']},
    'actual_native_terminals': native, 'preservation': receipt['preservation'],
    'preservation_files': 253, 'preservation_bytes': 22153789,
    'retained_common_observation_scope': 'Owner already reopened its exact common dependency shards; no repeated 4.8GB common validation or native job was run by this inspector.',
    'learning_checkpoint': r['learning_checkpoint'],
    'attribution_addendum': terminal['attribution_addendum'],
    'material_remaining': r['findings'], 'acceptance_limits': r['acceptance_limits'],
    'all_direct_final_and_selected_transitive_refs': sorted(checked.values(), key=lambda x: x['path']),
    'reference_count': len(checked), 'reference_bytes': sum(x['bytes'] for x in checked.values()),
    'mismatches': [], 'native_calls': 0, 'canonical_events': 0,
    'next': 'Hold1391 while original RB audit/final work completes; register both exact stopped reviews, then independent senior selection and all later gates.',
    'inspector': ref(pathlib.Path(__file__)),
    'created_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
with OUT.open('x') as f:
    json.dump(out, f, indent=2)
    f.write('\n')
print(json.dumps({'result': ref(OUT), 'references': len(checked), 'bytes': out['reference_bytes'],
                  'outcome': out['outcome'], 'native_calls': 0, 'canonical_events': 0}))
