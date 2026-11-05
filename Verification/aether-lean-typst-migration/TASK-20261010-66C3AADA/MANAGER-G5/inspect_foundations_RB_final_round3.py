"""Inspect the real stopped R3 reviewer packet without rerunning its readers."""
from operate import ROOT, BASE, TASKDIR, ref, state
import datetime
import hashlib
import json
import pathlib

W = TASKDIR / 'artifacts/orchestration/work/G5-FOUNDATIONS-RB/round3'
B = W.parent.parent / 'G5-FOUNDATIONS-B/round3'
OUT = BASE / 'foundations-RB-round3-final-inspection.json'
checked = {}

def check(r):
    p = ROOT / r['path']
    if r['path'] not in checked:
        assert p.is_file() and not p.is_symlink(), r
        h = hashlib.sha256()
        size = 0
        with p.open('rb') as f:
            while chunk := f.read(1 << 20):
                h.update(chunk)
                size += len(chunk)
        assert h.hexdigest() == r['sha256'], r
        checked[r['path']] = dict(path=r['path'], sha256=r['sha256'], bytes=size)
    else:
        assert checked[r['path']]['sha256'] == r['sha256'], r
    if 'bytes' in r:
        assert checked[r['path']]['bytes'] == r['bytes']
    return p

def load(r):
    return json.loads(check(r).read_bytes())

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

def pointer(d, p):
    for k in p.strip('/').split('/'):
        k = k.replace('~1', '/').replace('~0', '~')
        d = d[int(k)] if isinstance(d, list) else d[k]
    return d

assert not OUT.exists()
task_ref = ref(TASKDIR / 'task.json')
assert task_ref['sha256'] == '1e1a32308caf71a0e7fb3f2e05536600ef5f793aca15f4be476846171e26ab72'
s = state()
assert s['revision'] == 1391 and s['orchestration']['writer'] == '/root/migration_manager_g5'
rref = ref(W / 'review-round3.json')
assert rref['sha256'] == '63d47e5e8ac318c589ab347446be9a13d03b245465ae1f267019b3d313dc9062'
r = load(rref)
assert r['assignment'] == 'G5-FOUNDATIONS-RB' and r['candidate_id'] == 'G5-CANDIDATE-FOUNDATIONS-B-R3'
assert r['verdict'] == 'pass' and r['mandatory_candidate_revision_findings'] == []
contract = load(r['contract'])
assert len(r['criteria']) == 3 and [x['criterion'] for x in r['criteria']] == contract['criteria']
assert all(x['status'] == 'passed' for x in r['criteria'])
refs(r)
tref = ref(BASE / 'foundations-RB-round3-native-terminal-observation.json')
t = load(tref)
assert t['source'] == rref
assert t['receipt']['result']['agents'] == [{'agent_name': r['actor'], 'agent_status': 'completed'}]
assert t['reported_active_handles'] == [] and t['reported_writes_stopped']
assert [x['exit_code'] for x in t['actual_writer_terminals']] == [0, 0]
handoff = load(t['terminal_handoff'])
assert handoff['review'] == rref and handoff['final_review_writer']['exit_code'] == 0
assert handoff['known_current_live_handles'] == [] and handoff['preservation_mismatches'] == []
refs(handoff)
preservation = load(r['preservation'])
assert len(preservation['references']) == preservation['count'] == handoff['preservation_reference_count'] == 313
assert preservation['mismatches'] == []
assert len({x['path'] for x in preservation['references']}) == 313
refs(preservation['references'])

audit = load(ref(W / 'assigned-audit-result.json'))
at = load(ref(W / 'assigned-audit-terminal.json'))
assert len(audit['checks']) == 46 and at['exit_code'] == 1 and at['terminal_chunk'] == '449bd7'
failed = {x['check']: x for x in audit['checks'] if not x['passed']}
expected = {'FoundationsB.Core complete structural closure', *(
    'FoundationsB.' + x + ' complete structural closure' for x in (
        'LorentzSignature', 'ClockRate', 'RelativeVelocity', 'Observer', 'Examples'))}
assert set(failed) == set(audit['errors']) == expected
assert failed['FoundationsB.Core complete structural closure']['error'] == "KeyError: 'header'"
assert all(x['error'] == 'AssertionError: line bound' for k, x in failed.items() if not k.startswith('FoundationsB.Core '))
assert sum(x['passed'] and 'detail' in x and x['detail'].get('status') == 'passed' for x in audit['checks']) == 32
assert sum(x['passed'] and 'detail' in x and x['detail'].get('status') == 'memory_limit' for x in audit['checks']) == 6
assert audit['native_calls'] == 0
follow = load(ref(W / 'structural-followup-result.json'))
ft = load(ref(W / 'structural-followup-terminal.json'))
assert follow['passed'] and follow['native_calls'] == follow['qualified_execution_replays'] == 0
assert ft['exit_code'] == 0 and ft['terminal_chunk'] == 'f3252f'
assert [(x['module'], x['rows'], x['owned']) for x in follow['results']] == [
    ('FoundationsB.Core', 7064, 64), ('FoundationsB.RestTrace', 9118, 3)]
assert all(x['passed'] and not x['unsafe_or_partial_all_rows'] and not x['owned_missing_bodies'] for x in follow['results'])
refs(follow)

semantic = load(ref(W / 'semantic-and-applicability-review.json'))
candidate_index = load(ref(B / 'claim-final-data/index.json'))
candidate_rows = {x['claim_id']: x for sr in candidate_index['claim_shards'] for x in load(sr)['claims']}
assert len(semantic['claims']) == len(candidate_rows) == 63
edges = 0
for row in semantic['claims']:
    original = pointer(load(row['original_frozen_row']['leaf']), row['original_frozen_row']['json_pointer'])
    cr = candidate_rows[row['claim_id']]
    assert row['original_frozen_row'] == cr['selected_source_row']
    assert row['canonical_disposition_retained'] == original['disposition']
    assert row['home'] == original['proposed_home'] and row['owner'] == cr['responsible_unit']
    assert row['home_owner'] == cr['is_home_owner'] and row['new_checked_credit'] is False
    assert row['candidate_individual_remaining_duties_retained'] == cr['remaining_duties']
    for edge in row['current_phase_bindings_checked']:
        m = load(edge['selected_module_leaf'])
        assert edge['selected_source'] == m['selected_source']
        for field, phase in [('current_compile', 'compile'), ('current_complete_export', 'complete_export'), ('current_replay', 'current_replay')]:
            value = m[phase]
            if value is None:
                assert edge[field] is None
            else:
                assert edge[field] == value['execution']
                assert edge[field + '_status'] == value['native']['status']
        assert edge['historical_replay'] == m['historical_replay']
        edges += 1
assert edges == semantic['module_edges_verified'] == 27

nr = r['native_review_delivery']
a = load(nr['record'])
c = load(a['candidate'])
layout = load(nr['layout_review'])
pointer_value = load(nr['current_pointer'])
fresh = load(nr['final_freshness'])
assert set(a) == set(c)
assert {k for k in a if a[k] != c[k]} == {'candidate', 'layout_review', 'state'}
assert c['state'] == 'pending_review' and a['state'] == 'accepted'
assert c['candidate'] is None and c['layout_review'] is None
assert a['candidate'] == layout['candidate'] and a['layout_review'] == nr['layout_review']
assert a['manifest'] == nr['manifest']
assert pointer_value['state'] == fresh['result']['status'] == 'current'
assert pointer_value['record'] == fresh['result']['record'] == nr['record']
assert pointer_value['latest_failure'] is None and pointer_value['publication'] is None
assert fresh['result']['checkpoint'] == 'final_delivery'
assert len(a['documents']) == len(layout['documents']) == 1
d = a['documents'][0]
assert d['page_count'] == len(d['page_previews']) == nr['pages'] == 4
assert layout['documents'][0]['pages'] == d['page_previews']
assert layout['documents'][0]['pdf'] == d['outputs'][0]
visual_ref = ref(BASE / 'foundations-RB-round3-review-page-inspection.json')
visual = load(visual_ref)
assert visual['pages'] == d['page_previews'] and visual['candidate'] == a['candidate']
assert visual['all_pages_directly_viewed'] is True
refs(a)
refs(c)
detail = load(d['detail'])
assert len(handoff['native_children']) == 3
for child in handoff['native_children']:
    assert child['reference'] == detail[child['phase']]
    run = load(child['reference'])
    assert run['status'] == 'passed' and run['exit_code'] == 0
    assert run['terminal_reaped'] and run['descendants_terminal']
    assert not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']

cp = load(ref(W / 'final-checkpoint/summary.json'))
assert cp['task_unchanged'] == task_ref
for entry in cp['checkpoint'].values():
    assert entry['total'] == 0 and entry['items'] == [] and entry['complete_permitted_coverage']
    for page in entry['pages']:
        value = load(page['result'])
        execution = load(page['execution'])
        assert value['items'] == [] and value['remaining'] == value['total'] == 0
        assert execution['exit_code'] == 0 and execution['process_joined']
pending = load(cp['pending']['result'])
pe = load(cp['pending']['execution'])
assert pending['requests'] == [] and pending['remaining'] == 0
assert pe['exit_code'] == 0 and pe['process_joined']
for name in ('build', 'promote', 'freshness'):
    term = load(ref(W / 'review-delivery' / (name + '-terminal.json')))
    assert term['exit_code'] == 0
assert ref(TASKDIR / 'task.json') == task_ref
out = dict(kind='manager_stopped_mapped_reviewer_final_inspection',
    assignment_id=r['assignment'], candidate_id=r['candidate_id'], source=rref, outcome='passed',
    criteria_count=3, criteria=r['criteria'], task_revision=1391, task_observed=task_ref,
    baseline=contract['baseline'], terminal_observation=tref,
    final_writer_terminal_confirmed=True, owned_processes_stopped=True,
    full_final_review_read='6a32d2', full_terminal_checkpoint_read='582a47',
    semantic_read=ref(BASE / 'foundations-RB-round3-semantic-read-observation.json'),
    semantic_phase_edges_compared=edges, manager_visual_inspection=visual_ref,
    actual_original_audit=ref(W / 'assigned-audit-result.json'),
    actual_missing_only_followup=ref(W / 'structural-followup-result.json'),
    audit_outcome_scope='32 current successful execution readers plus6 failure contexts verified; original Core shape and5 line refusals remain. Missing-only follow-up completes Core/RestTrace protocol/all-row safety. No repeated producer or whole-Research validation.',
    preservation=r['preservation'], preservation_reference_count=313,
    accepted_review=nr['record'], freshness=nr['final_freshness'],
    material_remaining=r['formal_acceptance_blockers'], disclosure=r['independence'],
    learning_proposal=r['learning']['proposal'],
    all_direct_final_and_selected_transitive_refs=sorted(checked.values(), key=lambda x: x['path']),
    reference_count=len(checked), reference_bytes=sum(x['bytes'] for x in checked.values()),
    mismatches=[], native_calls=0, canonical_events=0,
    next='Register both actual mapped passes, preserve all limitations for the distinct senior and later integrated gates.',
    inspector=ref(pathlib.Path(__file__)), created_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
with OUT.open('x') as f:
    json.dump(out, f, indent=2)
    f.write('\n')
print(json.dumps({'result': ref(OUT), 'references': len(checked), 'bytes': out['reference_bytes'], 'outcome': out['outcome']}))
