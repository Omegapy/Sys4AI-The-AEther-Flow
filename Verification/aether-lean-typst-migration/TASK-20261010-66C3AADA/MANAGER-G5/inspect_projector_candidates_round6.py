from operate import *
import time

started = time.monotonic()
assert state()['revision'] == 946
refs = {}
summaries = {}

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

for tag in ['A', 'B']:
    own = TASKDIR / 'artifacts/orchestration/work' / ('G5-PROJECTOR-' + tag)
    cr = ref(str((own / 'candidate-round6.json').relative_to(ROOT)))
    current = read(cr)
    previous = json.loads((own / 'candidate-round5.json').read_bytes())
    assert current['source'] == previous['source']
    assert ref(current['source']['path']) == current['source']
    formal = current['formal']
    app = formal['audit'] if tag == 'A' else formal['current_applicability']
    pure = read(app)
    if tag == 'A':
        assert pure['status'] == 'passed_lower_evidence' and pure['native_process_attempts'] == 0
        statements = pure['current_statement_results']
        draft = current['draft_delivery']
        candidate = read(draft['candidate_record'])
        detail_ref = draft['document_detail']
        accepted = read(draft['accepted_draft_record'])
        pointer = read(draft['current_pointer'])
        read(current['current_tool_returns'])
        read(current['implementation_procedure'])
        read(current['calibration_proposal'])
        read(draft['composition'])
        gates = formal['gates']
    else:
        assert pure['status'] == 'current' and pure['native_attempts'] == 0 and pure['process_attempts'] == []
        statements = pure['statements']
        draft = current['draft']
        candidate = read(draft['pending_review_record'])
        detail_ref = candidate['documents'][0]['detail']
        accepted = read(draft['promoted_owner_result']['record'])
        pointer = read(draft['promoted_owner_result']['current_pointer'])
        read(ref(str((own / 'operational-tool-results06.json').relative_to(ROOT))))
        read(formal['typed_successors'])
        gates = {key: formal[key] for key in ['target_match', 'axiom_audit', 'kernel_recheck']}
    assert len(statements) == 2
    assert all(row['status'] == 'current' and row['proof'] == 'unverified' for row in statements)
    typed_diffs = []
    for new_ref, old_ref in zip(formal['declaration_exports'], previous['formal']['declaration_exports']):
        new = read(new_ref)
        old = json.loads((ROOT / old_ref['path']).read_bytes())
        changed = [key for key in sorted(set(old) | set(new)) if old.get(key) != new.get(key)]
        assert set(changed) == {'target', 'environment_closure'}, changed
        typed_diffs.append({'current': new_ref, 'retained': old_ref, 'changed_fields': changed})
    read(formal['input_closure'])
    for r in gates.values():
        read(r)
    detail = read(detail_ref)
    read(draft['manifest'])
    read(draft['layout_review'])
    inspection = read(detail['inspection'])
    assert detail['page_count'] == 3 and len(detail['page_previews']) == 3
    assert detail['elapsed_milliseconds'] <= 300000
    assert inspection['metadata']['author'] == ''
    runs = {}
    for key in ['compile_run', 'query_run', 'pdf_run']:
        run = read(detail[key])
        assert run['status'] == 'passed' and run['exit_code'] == 0
        assert run['terminal_reaped'] and run['descendants_terminal']
        assert not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
        runs[key] = {k: run[k] for k in ['status', 'exit_code', 'elapsed_seconds', 'terminal_reaped', 'descendants_terminal', 'descendant_inventory_unknown', 'remaining_processes', 'errors', 'profile', 'qualification', 'peak_sampled_rss_bytes', 'peak_sampled_staging_bytes']}
    assert any(r['path'] == 'aether-flow-ontology/publication/shared/bibliography.yml' and r['sha256'] == '28cb37b30a50ec7a5b78a0d4d0a1acc9850c42697c0949d03cd1f2edbfc97acf' for r in detail['sources'])
    assert accepted['documents'] == candidate['documents']
    summaries[tag] = {'candidate': cr, 'source': current['source'], 'pure_applicability': app, 'public_statement_count': 2, 'public_statement_proof_status': 'unverified', 'typed_declaration_differences': typed_diffs, 'document': detail_ref, 'document_elapsed_milliseconds': detail['elapsed_milliseconds'], 'page_count': 3, 'runs': runs, 'accounting': candidate['accounting']}

checked = []
temporal = []
total = 0
for (path, digest), r in sorted(refs.items()):
    actual = ref(path)
    if actual != r:
        assert path == str((TASKDIR / 'task.json').relative_to(ROOT)) and digest == '61a70d31ffd257a1b511488a3d4ae3622a9634d974457e7cb8131c68b15b6191', (r, actual)
        capture = ref(str((TASKDIR / 'artifacts/orchestration/work/G5-PROJECTOR-A/current-read-admission-round6.json').relative_to(ROOT)))
        assert capture['sha256'] == digest
        temporal.append({'historical_live_path_at_read': r, 'exact_retained_capture': capture, 'disposition': 'Actual Task936 admission snapshot; current canonical Task946 is a later serial owner state, not the retained evidence subject.'})
        continue
    checked.append(r)
    total += (ROOT / path).stat().st_size

assert state()['revision'] == 946
report = {'status': 'exact_reference_and_operational_inspection_passed', 'task_revision': 946, 'candidate_read_boundary': ref(str((BASE / 'projector-r6-mapped-native-roster.json').relative_to(ROOT))), 'first_assessment_barrier': ref(str((BASE / 'projector-r6-first-assessment-barrier.json').relative_to(ROOT))), 'scope': 'Full current candidate packets, both pure audit sources/results, exact Lean sources, full current Typst and prior/current narrative diffs were read by manager after both actual mapped continuations. This driver rehashes direct and explicitly expanded typed/draft/native-operation evidence; it does not rerun the formal validator, parse raw Lean exports or call a native producer.', 'summaries': summaries, 'checked_references': checked, 'unique_current_references': len(checked), 'bytes_rehashed': total, 'temporal_references': temporal, 'unexplained_mismatches': 0, 'native_calls': 0, 'formal_reader_calls': 0, 'page_inspection': ref(str((BASE / 'projector-r6-page-postview-and-footer-pixels.json').relative_to(ROOT))), 'manager_semantic_observation': 'No mandatory source, mathematical or layout issue found in this inspection. Both unchanged ordered bilinear proofs and concrete witnesses retain their exact bounded claims. Current typed records and actual public statements remain lower evidence; mapped final reviews, senior selection, genuine integrated-source review and actual current formal positive/causal-negative acceptance remain pending. No full-plan or corpus acceptance.', 'metadata_attribution': 'B pure report retains prior formal_evidence metadata inside its nested historical dictionary, while its actual current checks/top-level statements and final candidate current-validation fields bind formal-applicability06. This is retained provenance, not new integrated acceptance.', 'elapsed_seconds': time.monotonic() - started}
out = BASE / 'projector-r6-candidate-operational-inspection.json'
with out.open('x') as stream:
    json.dump(report, stream, indent=2)
    stream.write('\n')
print(json.dumps({'reference': ref(str(out.relative_to(ROOT))), 'refs': len(checked), 'bytes': total, 'temporal': len(temporal)}))
