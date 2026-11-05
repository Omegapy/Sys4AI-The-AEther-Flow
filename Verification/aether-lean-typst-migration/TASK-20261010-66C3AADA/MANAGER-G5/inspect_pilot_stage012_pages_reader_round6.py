"""Record actual manager page views and exact, bounded draft-production evidence."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

R = Path.cwd()
B = R / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
Q = B.parent / 'work/G5-PILOT-DELIVERY/round6'
checked = {}

def ref(path):
    p = Path(path)
    if not p.is_absolute(): p = R / p
    return {'path': str(p.relative_to(R)), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}

def exact(r):
    assert set(r) == {'path', 'sha256'} and ref(r['path']) == r, r
    checked[r['path']] = r
    return R / r['path']

def load(r): return json.loads(exact(r).read_bytes())

task = R / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
task_before = ref(task)
assert task_before['sha256'] == 'e4edf64116671b9ce204b9171cc69045e9f729c3053d3755829cadb668b3be30'
build = load(ref(Q/'build-stage012-result.json'))
terminal = load(ref(Q/'build-stage012-terminal.json'))
assert terminal['terminal']['exit_code'] == 0 and 'session_id' not in terminal['terminal']
assert terminal['remaining_handles'] == [] and terminal['terminal']['chunk_id'] == '4a6ce0'
assert build['result']['status'] == 'awaiting_all_page_review'
candidate_ref = build['result']['record']; candidate = load(candidate_ref)
assert candidate['state'] == 'pending_review'
manifest = load(candidate['manifest'])
review_ref = ref(Q/'layout-review-stage012.json'); review = load(review_ref)
obs_ref = ref(Q/'page-observations-stage012.json'); obs = load(obs_ref)
assert review['candidate'] == obs['candidate'] == candidate_ref
assert obs['layout_review'] == review_ref and obs['all_selected_pages_viewed']
assert obs['native_operation_counts'] == {'new':3,'reused':3}
writer = load(ref(Q/'page-review-writer-terminal.json'))
assert writer['actual_return']['exit_code'] == 0 and writer['remaining_handles'] == []
prior_ref = obs['prior_manager_footer_observation']; prior = load(prior_ref)
assert prior_ref['sha256'] == 'fc29c5f5431935821764cbff46046070c2451f857708b470abf24f5ae65beb3c'
assert prior['footer_observation'] == obs['footer_scope']['retained']
assert {d['id'] for d in candidate['documents']} == {d['id'] for d in prior['documents']} == {d['id'] for d in review['documents']}
assert len(candidate['documents']) == len(prior['documents']) == len(review['documents']) == 2
for r in candidate['implementation'] + [candidate['runtime'], candidate['owner_admission'], candidate['prior_record']]: exact(r)
prior_record = load(candidate['prior_record'])
assert candidate['implementation'] == prior_record['implementation'] and candidate['runtime'] == prior_record['runtime']
assert len(candidate['accounting']['reused_jobs']) == 1
reused_root = candidate['accounting']['reused_jobs'][0]['root']
documents = []; pairs = []; runs = []; all_pages = []
for d in candidate['documents']:
    old = next(v for v in prior['documents'] if v['id'] == d['id'])
    rd = next(v for v in review['documents'] if v['id'] == d['id'])
    declaration = next(v for v in manifest['documents'] if v['id'] == d['id'])
    detail = load(d['detail']); reused = str(Path(d['detail']['path']).parent) == reused_root
    assert detail['document_contract'] == declaration
    assert d['page_count'] == detail['page_count'] == old['page_count'] == len(d['page_previews']) == len(old['pages'])
    assert len(d['outputs']) == len(detail['outputs']) == 1
    assert detail['outputs'] == d['outputs'] and detail['page_previews'] == d['page_previews']
    assert rd['pdf'] == d['outputs'][0] and rd['pages'] == d['page_previews']
    assert rd['pages_inspected'] == list(range(1,d['page_count']+1)) and rd['context_sufficient'] and not rd['material_clipping']
    current_outputs = d['outputs'] + d['page_previews']; old_outputs = [old['pdf']] + old['pages']
    assert len(current_outputs) == len(old_outputs)
    for now, before in zip(current_outputs,old_outputs):
        assert exact(now).read_bytes() == exact(before).read_bytes() and now['sha256'] == before['sha256']
        pairs.append({'current':now,'prior':before,'hash_equal':True,'byte_equal':True})
    for r in d['sources']: exact(r)
    for entry in detail['source_bundle']:
        assert exact(entry['original']).read_bytes() == exact(entry['staged']).read_bytes()
    info = load(detail['inspection']); meta = info['metadata']
    assert not meta['author'] and not meta['creationDate'] and not meta['modDate']
    query = load(detail['query_run']); labels = json.loads(query['stdout'])
    reported_labels = next(v['labels'] for v in obs['query_observations'] if v['document_id'] == d['id'])
    assert labels == reported_labels and all(x['matches'] == 1 for x in labels)
    assert len({x['label'] for x in labels}) == len(labels)
    for op in ('compile_run','query_run','pdf_run'):
        run = load(detail[op]); expected = next(v for v in obs['selected_native_records'] if v['document_id'] == d['id'] and v['operation'] == op)
        assert expected['reference'] == detail[op] and expected['reused'] == reused
        assert {k:run[k] for k in expected['terminal']} == expected['terminal']
        assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal']
        assert not run['errors'] and not run['remaining_processes'] and not run['descendant_inventory_unknown']
        assert run['stop_reason'] is None and run['policy_sha256'] == hashlib.sha256(run['policy'].encode()).hexdigest()
        assert '(deny default)' in run['policy'] and run['argv'][0] == expected['executable']
        assert len(expected['selected_execution_forms']) == run['policy'].count('(allow process-exec') == 1
        assert expected['selected_execution_forms'][0] in run['policy']
        assert run['profile'] == expected['profile'] and run['qualification'] == expected['qualification']
        exact(run['profile']); exact(run['qualification'])
        assert run['elapsed_seconds'] == expected['elapsed_seconds']
        runs.append(expected)
    all_pages += d['page_previews']
    documents.append({'id':d['id'],'detail':d['detail'],'pdf':d['outputs'][0],'pages':d['page_previews'],'page_count':d['page_count'],'metadata':meta,'inspection':detail['inspection'],'unique_labels':labels,'document_milliseconds':detail['elapsed_milliseconds'],'native_reused':reused})
assert len(all_pages) == 3 and sum(len(x['unique_labels']) for x in documents) == 19
assert {x['path'] for x in all_pages} == set(obs['actual_views']['paths'])
source_inspection_ref = ref(B/'pilot-stage012-manager-source-inspection-reader-round6.json')
source_inspection = load(source_inspection_ref)
assert source_inspection['status'] == 'source_semantic_and_exact_data_delta_passed_delivery_pending'
assert ref(task) == task_before
value = {
 'observer':'/root/migration_manager_g5','observed_at':datetime.now(timezone.utc).isoformat(),
 'status':'all_selected_draft_pages_and_bounded_native_reuse_inspected_promotion_pending',
 'candidate':candidate_ref,'layout_review':review_ref,'worker_page_observation':obs_ref,'source_inspection':source_inspection_ref,
 'actual_manager_views':{'tool':'view_image','detail':'original','all_three_selected_pages':all_pages,'new_render_or_crop':False},
 'documents':documents,'prior_whole_output_equalities':pairs,
 'visual_observations':[
 {'document':'observer-rest-projector-pilot','page':1,'finding':'Complete abstract and hypotheses, fixed ordered g(u,v), positive c and normalized u, orthogonality cancellation and resolved equation references are legible. No material clipping, overlap or missing glyph. Correct Ellis & van Elst citation and complete manuscript credit visible.'},
 {'document':'observer-rest-projector-pilot','page':2,'finding':'Idempotence uses the same normalization and orthogonality identity. R2 witness and separately attributable nonzero-vector argument, interpretation, dimensional limitations, exclusions and APA reference are legible; no material clipping or overlap. van Elst, Cargèse, Lachièze-Rey, year, pages and arXiv URL visible. Tiny footer not independently resolved in this full-page display.'},
 {'document':'observer-rest-projector-incomplete-note','page':1,'finding':'Clearly marked research draft, unresolved specification and not accepted proof. All four sections and projector equation legible; no obstruction or source-recovery theorem implied. No material clipping or overlap. Tiny footer not independently resolved in this full-page display.'}],
 'footer_scope':{'retained_manager_observation':prior_ref,'retained_observation':prior['footer_observation'],'applicability':'All five selected PDF/PNG files independently hash- and byte-equal to exact prior manager-observed outputs, with equal per-document page counts and complete paired lengths before comparison. Prior footer crop observation remains attributable; no fresh crop or pixel measurement claimed.'},
 'native_runs':runs,'native_operation_counts':{'new_by_owner':3,'reused_by_owner':3,'new_by_manager':0},
 'build_terminal':ref(Q/'build-stage012-terminal.json'),'build_wrapper_seconds':build['wrapper_seconds'],
 'no_tex_scope':'Exact actual admitted deny-default execution forms permit only pinned Typst or isolated native_pdf Python; no assertion of global TeX uninstallation.',
 'read_scope':'Original combined metadata displays were truncated; bounded six-run terminal/executable/qualification/policy-form/query and prior visual scope projection recovered the needed fields. Complete policy hashes checked mechanically; no full policy textual reread claimed.',
 'task_before':task_before,'task_after':ref(task),'checked_refs':list(checked.values()),
 'limits':['Draft promotion and original012 final owner handoff remain separate pending operations.','No original013 scientific acceptance, whole Research validation, native replay, changed resource cap or whole-plan completion.','The unchanged note shares its future accepted edition with the main document; current scientific/freshness checks for that edition remain required.']}
out=B/'pilot-stage012-manager-page-observations-reader-round6.json'
with out.open('x') as f: json.dump(value,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(out),'checked_refs':len(checked),'pages':len(all_pages),'outputs_equal':len(pairs),'task_unchanged':True}))
