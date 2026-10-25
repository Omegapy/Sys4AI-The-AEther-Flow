from team import *
import time

started = time.monotonic()
s = state()
assert s['revision'] == 946
expected = {'G5-PROJECTOR-RA': '9d7d6e217fe5daf1563d1ae147e5ae0e7cfe49b6f1a462fb7eaf05392c453996',
            'G5-PROJECTOR-RB': '495ceed08a3ba0ffcea48281e0f1106a956867b8479b003eb80c741b16a12012'}
refs = {}
reviews = {}

def walk(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
            refs[(value['path'], value['sha256'])] = {'path': value['path'], 'sha256': value['sha256']}
        for child in value.values():
            walk(child)
    elif isinstance(value, list):
        for child in value:
            walk(child)

def read(r):
    assert ref(r['path']) == r, r
    walk(r)
    value = json.loads((ROOT / r['path']).read_bytes())
    walk(value)
    return value

roster = ref(str((BASE / 'projector-r6-reviewer-terminal-roster.json').relative_to(ROOT)))
actual = read(roster)
assert actual['tool'] == 'collaboration.list_agents'
pages = read(ref(str((BASE / 'projector-reviewers-r6-manager-page-observations.json').relative_to(ROOT))))
for aid, digest in expected.items():
    assignment = s['orchestration']['assignments'][aid]
    assert any(row['agent_name'] == assignment['native_id'] and isinstance(row['agent_status'], dict) and set(row['agent_status']) == {'completed'} for row in actual['result']['agents'])
    own = TASKDIR / 'artifacts/orchestration/work' / aid
    rr = ref(str((own / 'review-round6.json').relative_to(ROOT)))
    assert rr['sha256'] == digest
    r = read(rr)
    assert r['outcome'] == 'passed' and r['round'] == 6
    assert r['candidate'] == artifact_ref('G5-PROJECTOR-' + aid[-1] + '-R6-CANDIDATE')
    contract = read(r['contract'])
    assert contract['criteria'] == s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
    if aid.endswith('RA'):
        assert [row['requirement'] for row in r['criteria']] == contract['criteria']
        pure = read(r['operational_evidence']['pure_check'])
        final = read(r['operational_evidence']['current_handoff_check'])
        assert final['status'] == 'passed' and not final['native_process_attempts']
        read(r['historical_provenance']['preservation'])
        observations = read(r['review_delivery']['native_observations'])
        for row in observations['runs']:
            observed = read(row['reference'])
            for key in ['status', 'exit_code', 'elapsed_seconds', 'terminal_reaped', 'descendants_terminal', 'descendant_inventory_unknown', 'remaining_processes']:
                assert observed[key] == row[key]
        for failure in r['failures_this_round']:
            read(failure['record'])
        correction = read(r['own_editorial_correction']['change'])
        old = (ROOT / correction['previous']['path']).read_text()
        new = (ROOT / correction['current']['path']).read_text()
        assert old.count(correction['exact_old_text']) == 1 and old.replace(correction['exact_old_text'], correction['exact_new_text']) == new
        dr = r['review_delivery']
        record = read(dr['candidate_record'])
        detail_ref = dr['document_detail']
        for span in r['source_review']['original_source_spans']:
            raw = (ROOT / span['source']['path']).read_bytes()
            assert hashlib.sha256(b''.join(raw.splitlines(keepends=True)[span['start_line'] - 1:span['end_line']])).hexdigest() == span['span_sha256']
        checkpoint_refs = [r['collaboration'][key] for key in ['start', 'shared_interface', 'before_revision', 'final']]
        assert r['stop_state']['owned_operations_terminal'] and not r['stop_state']['live_shell_or_native_handles']
    else:
        assert [row['criterion'] for row in r['criterion_findings']] == [1, 2, 3]
        pure = read(r['performed_checks']['pure_current_audit'])
        final = read(r['performed_checks']['final_current_checks'])
        assert final['status'] == 'passed' and final['native_calls'] == 0 and not final['process_attempts']
        read(r['preservation']['prior_namespace'])
        receipts = read(r['handoff']['shell_receipts'])
        for key in ['pure_audit', 'draft_build', 'draft_promotion', 'final_current_check']:
            assert receipts[key]['observed_exit_code'] == 0 and receipts[key]['terminal_tool_chunk']
        dr = r['review_delivery']
        record = read(dr['build_record'])
        detail_ref = record['documents'][0]['detail']
        checkpoint_refs = r['collaboration']['checkpoints']
        assert r['handoff']['all_owned_handles_terminal'] and not r['handoff']['active_handles']
    assert pure['status'] == 'passed' and pure['native_calls'] == 0 and not pure['native_entry_attempts']
    for checkpoint in checkpoint_refs:
        cp = read(checkpoint)
        assert cp['exit_code'] == 0 and cp['stderr'] == ''
        body = json.loads(cp['stdout'])
        assert body['items'] == [] and body['total'] == body['returned'] == body['remaining'] == 0
    detail = read(detail_ref)
    accepted = read(dr.get('accepted_draft_record') or dr['accepted'])
    assert accepted['documents'] == record['documents']
    for key in ['manifest', 'layout_review', 'current_pointer', 'composition', 'label_inventory']:
        read(dr[key])
    inspection = read(detail['inspection'])
    assert inspection['metadata']['author'] == ''
    assert detail['page_count'] == (3 if aid.endswith('RA') else 4)
    assert detail['elapsed_milliseconds'] <= 300000
    page_observation = next(row for row in pages['documents'] if row['reviewer'] == aid.split('-')[-1])
    assert page_observation['detail'] == detail_ref and page_observation['outputs'] == detail['outputs']
    assert [row['page'] for row in page_observation['pages']] == detail['page_previews']
    runs = {}
    for key in ['compile_run', 'query_run', 'pdf_run']:
        run = read(detail[key])
        assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal']
        assert not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
        runs[key] = {k: run[k] for k in ['status', 'exit_code', 'elapsed_seconds', 'terminal_reaped', 'descendants_terminal', 'descendant_inventory_unknown', 'remaining_processes', 'errors', 'profile', 'qualification']}
    assert dr['freshness']['status'] == 'current'
    reviews[aid] = {'review': rr, 'candidate': r['candidate'], 'outcome': 'passed', 'criteria': r.get('criteria', r.get('criterion_findings')), 'pure_evidence_status': pure['status'], 'native_formal_calls': 0, 'selected_native_draft_runs': runs, 'whole_document_milliseconds': detail['elapsed_milliseconds'], 'retained_accounting': record['accounting'], 'scope': 'Exact assigned current proposal only; actual integrated current reviews/positive/causal-negative/resource acceptance remain separately owned.'}

total = 0
for r in refs.values():
    assert ref(r['path']) == r, r
    total += (ROOT / r['path']).stat().st_size
assert state()['revision'] == 946
report = {'status': 'passed_current_review_handoffs', 'task_revision': 946, 'reviews': reviews,
          'read_scope': 'Both full exact final packets, all criteria and attribution/limit fields, both full selected Typst sources and all seven selected actual page images read. Both full pure audit drivers and result semantics inspected; exact current direct references, expanded audit/final preservation and draft/native records checked. No raw-export validator or native operation repeated by manager.',
          'scientific_disposition': 'Both unchanged ordered bilinear proofs and concrete models satisfy the exact proposal scope. No mandatory defect found. Genuine mapped owners independently reviewed their exact source/model and current lower evidence; no new initial independent pass claimed. Current senior and separate implementation/final RB acceptance remain required.',
          'preserved_failures': 'RA schema-reader wrapper failure and exact correction are preserved with actual exit1 then exit0; its one inaccurate layout sentence was corrected in an immutable draft successor with one affected rebuild. Initial source/manifest/PDF/pages remain retained. Manager read-only page packaging initially used nonexistent detail.pdf and was corrected to outputs before report creation; no source/native operation occurred.',
          'checked_references': list(refs.values()), 'unique_reference_count': len(refs), 'bytes_rehashed': total, 'mismatches': 0,
          'first_assessment_barrier': ref(str((BASE / 'projector-r6-first-assessment-barrier.json').relative_to(ROOT))),
          'page_observations': ref(str((BASE / 'projector-reviewers-r6-manager-page-observations.json').relative_to(ROOT))),
          'root_support': 'Director source/pure-audit/all-six-candidate-page observations were withheld until both current first assessments; no mandatory issue reported and no substituted mapped verdict.',
          'collaboration': 'Both four-checkpoint sets are actual empty successful calls. No current reviewer posts or addressed receipt remains; current manager board disposition is still required before senior handoff.',
          'native_observation': roster, 'native_calls': 0, 'elapsed_seconds': time.monotonic() - started,
          'remaining': 'Serial actual stop/registered reviews, manager board disposition, same senior/current acceptance, distinct implementer typed stop, genuine final RB reviews and same implementer real positive/negative acceptance; original later units remain.'}
out = BASE / 'projector-reviews-manager-inspection-round6.json'
with out.open('x') as stream:
    json.dump(report, stream, indent=2)
    stream.write('\n')
print(json.dumps({'inspection': ref(str(out.relative_to(ROOT))), 'refs': len(refs), 'bytes': total, 'roster': roster}))
