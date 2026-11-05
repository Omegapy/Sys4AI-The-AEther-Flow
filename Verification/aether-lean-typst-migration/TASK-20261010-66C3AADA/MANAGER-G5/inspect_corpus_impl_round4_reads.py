"""Exact current read-gate inspection; no scientific or producer validation."""
from team import *

W = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round4'
def load(p): return json.loads(p.read_bytes())
def two(r): return {k: r[k] for k in ('path', 'sha256')}
def keep(name, value):
    p = BASE / name
    with p.open('x') as f: json.dump(value, f, indent=2); f.write('\n')
    return ref(p)

s = state(); assert s['revision'] == 1369 and s['status'] == 'open'
a = s['orchestration']['assignments']['G5-CORPUS-IMPL']
assert a['state'] == 'active' and a['round'] == 4
assert a['native_id'] == '/root/migration_manager_g5/corpus_impl'
cr = ref(BASE / 'contract-G5-CORPUS-IMPL-round4.json')
assert cr['sha256'] == '20bae9c9833b112315d0e26274cd81647c24c957a0a9cf948e27cc6243e891ec'
c = load(ROOT / cr['path'])
ar = ref(W / 'read-acknowledgement.json')
assert ar['sha256'] == '40a431f5fa32adaf94045d756ae839fc922ded6bf589bf6cd0bee1e2cfa32313'
v = load(ROOT / ar['path'])
tr = ref(W / 'read-acknowledgement-terminal.json')
assert tr['sha256'] == '39cf210630749637a3d06c276d26faa0444ee5201c603a0ad0f83655d5951f77'
t = load(ROOT / tr['path'])
assert two(t['acknowledgement']) == ar
assert t['actual_acknowledgement_tool_result']['exit_code'] == 0
assert t['actual_acknowledgement_tool_result']['chunk_id'] == 'e1f6ae'
assert t['writer_stopped_observation']['returncode'] == 1
assert not t['writer_stopped_observation']['stdout'] and not t['writer_stopped_observation']['stderr']
assert v['assignment_id'] == c['assignment_id'] == 'G5-CORPUS-IMPL'
assert v['native_id'] == a['native_id'] and v['round'] == 4 and v['generation'] == 5
assert v['execution_id'] == s['orchestration']['execution_id']
assert v['acceptance_id'] == a['acceptance_id'] == 'G5-ACCEPTANCE-CORPUS-R4'
assert v['synthesis_id'] == 'G5-SYNTHESIS-CORPUS-R4'
assert two(v['contract']) == cr and v['criteria'] == c['criteria']
obs = v['current_authority_observation']
assert obs['task_revision'] == s['revision'] and obs['task_sha256'] == ref(TASKDIR / 'task.json')['sha256']
for key in ('assignment_id','native_id','state','function','round','baseline','acceptance_id','settings','role'):
    assert obs['own_fields'][key] == a[key], key
assert obs['writes'] == a['fit']['writes'] == c['writes']
assert obs['context_matches_prepared'] and obs['acceptance_matches_capture1368']
coverage = v['current_worker_context_coverage']
assert [two(r['reference']) for r in coverage] == a['context']
fresh = v['fresh_full_reads']; retained = v['retained_full_reads_attributable_to_this_same_actor']
assert len(fresh) == 12 and len(retained) == 18
assert set(c['required_reads']) <= {r['path'] for r in fresh + retained}
assert all(r['sha256'] == r['prior_exact_sha256'] for r in retained)
prior = load(W.parent / 'round3/read-acknowledgement.json')
prior_reads = {r['path']: r['sha256'] for r in prior['fresh_full_reads'] + prior['retained_full_reads_attributable_to_this_same_actor']}
assert all(prior_reads.get(r['path']) == r['sha256'] for r in retained)
index_row = next(r for r in coverage if r['mode'] == 'complete_index_field_coverage_by_fresh_changed_and_retained_exact')
index = load(ROOT / index_row['reference']['path']); old_index = load(ROOT / index_row['retained_source']['path'])
assert set(index_row['fresh_fields']).isdisjoint(index_row['retained_exact_fields'])
assert set(index_row['fresh_fields']) | set(index_row['retained_exact_fields']) == set(index)
assert all(index[k] == old_index[k] for k in index_row['retained_exact_fields'])
instruction = BASE / 'corpus-implementer-instructions-round4-preparation.md'
assert instruction.read_text() in c['instructions']
checks = {r['path']: two(r) for r in v['all_current_reference_checks']}
packet = load(BASE / 'inputs-G5-CORPUS-round4.json')
assert len(checks) == 111 and v['current_hash_mismatches'] == []
assert all(checks.get(r['path']) == two(r) for r in packet['selected_inputs'])
assert all(checks.get(r['path']) == two(r) for r in a['context'])
assert v['admission_state']['required_reads_only'] and not v['admission_state']['map_written']
assert two(v['map_preimage']) == ref(ROOT / 'Research/lean-migration-map.json')
prior_files = load(ROOT / v['own_prior_file_inventory']['path'])
assert len(prior_files['files']) == v['own_prior_file_count'] == 90
refs = {}
def walk(x):
    if isinstance(x, dict):
        if isinstance(x.get('path'), str) and isinstance(x.get('sha256'), str):
            r = two(x); assert r['path'] not in refs or refs[r['path']] == r
            refs[r['path']] = r
        for y in x.values(): walk(y)
    elif isinstance(x, list):
        for y in x: walk(y)
walk(v); walk(t); walk(prior_files)
refs[ar['path']] = ar; refs[tr['path']] = tr
total = 0
for r in refs.values():
    assert ref(ROOT / r['path']) == r, r
    total += (ROOT / r['path']).stat().st_size
assert state()['revision'] == 1369
out = keep('corpus-IMPL-round4-read-inspection.json', {
    'status': 'passed_required_read_gate_only', 'task_revision': 1369,
    'task': ref(TASKDIR / 'task.json'), 'assignment_id': a['assignment_id'], 'native_id': a['native_id'],
    'acknowledgement': ar, 'acknowledgement_terminal': tr, 'contract': cr,
    'fresh_full_reads': 12, 'retained_exact_reads': 18, 'current_context_count': 17,
    'required_paths_covered': True, 'selected_current_reference_count': 111,
    'prior_file_count': 90, 'references': list(refs.values()), 'reference_count': len(refs), 'reference_bytes': total,
    'mismatches': [], 'manager_reads': ['0c8a27 full current metadata/context/limits', 'c7a955 complete fresh/retained read rows', 'b37dae full actual acknowledgement terminal'],
    'actual_writer_terminal': {'chunk_id': 'e1f6ae', 'exit_code': 0, 'pid': 75323, 'receipt_serializer_chunk': '14ebce', 'receipt_serializer_exit_code': 0, 'attribution': 'Actual same-native owner message and exact saved tool-result receipt; manager did not consume worker session.'},
    'before_use_duties': v['before_use_duties'], 'reading_limits': v['reading_limits'],
    'limits': 'Current accountable reads and exact reference identity only. Index retained fields verified by exact value equality; finite contract nine document rows and full downstream scientific/data/pointer/owner checks remain before application after a NEW release. No public producer/native/Research invocation or implementation credit.'})
print(json.dumps({'inspection':out,'refs':len(refs),'bytes':total}), flush=True)
