"""Current final-stage reading provenance, without formal/native work."""
from team import *

raw = (TASKDIR / 'task.json').read_bytes(); s = json.loads(raw)
assert s['revision'] == 1317
a = s['orchestration']['assignments']['G5-PROJECTOR-IMPL']
assert a['state'] == 'active' and a['round'] == 8 and a['acceptance_id'] == 'G5-ACCEPTANCE-PROJECTOR-R8'
W = BASE.parent / 'work/G5-PROJECTOR-IMPL/round8-final'
ar = ref(W / 'read-acknowledgement.json')
assert ar['sha256'] == '0a42396c3bc22fd41f0e9f754bdc99f680e9ffe66481b7499bb8ca3f25c02b47'
v = json.loads((ROOT / ar['path']).read_bytes())
assert v['task_revision'] == 1317 and v['task_at_read'] == ref(TASKDIR / 'task.json')
assert v['role'] == a['role'] and v['ordered_context'] == a['context']
assert v['baseline']['sha256'] == a['baseline'] and v['acceptance_id'] == a['acceptance_id']
c = json.loads((ROOT / v['contract']['path']).read_bytes())
packet = json.loads((ROOT / a['context'][2]['path']).read_bytes())
assert v['selected_inputs'] == packet['selected_inputs'] and len(v['selected_inputs']) == 52
assert len(v['ordered_context']) == 34 and [r['path'] for r in v['required_reads']] == c['required_reads']
assert v['context_hash_mismatches'] == v['selected_hash_mismatches'] == v['reading_issues'] == v['actual_input_issues'] == []
assert all(x == 0 for x in v['operations_before_ack'].values())
assert v['scope_acknowledgement']['writes'] == a['fit']['writes']
assert v['scope_acknowledgement']['original_three_criteria'] == c['criteria']
assert v['scope_acknowledgement']['selected_output_bytes'] == 2000000000
assert v['scope_acknowledgement']['profile_purpose'] == 'initial_qualification'
covered = [x['reference'] for x in v['fresh_complete_readings']]
covered += v['retained_exact_readings']['contexts']
covered += [x['reference'] for x in v['bounded_or_integrity_only'] if 'reference' in x]
assert all(r in covered for r in a['context'])
assert v['required_reads'] == v['retained_exact_readings']['guidance']
positive = json.loads((BASE.parent / 'work/G5-PROJECTOR-IMPL/round8-positive/positive-handoff.json').read_bytes())
assert v['scope_acknowledgement']['current_positive_runs'] == positive['runs']
g = v['genuine_review_binding_comparisons']
science = json.loads((ROOT / g['scientific']['path']).read_bytes())
nonvac = json.loads((ROOT / g['nonvacuity']['path']).read_bytes())
assert set(science) == set(nonvac) and {k for k in science if science[k] != nonvac[k]} == {'kind', 'scope'}
assert len(set(science) - {'kind', 'scope'}) == 9
for leaf in [science, nonvac]:
    assert leaf['owner'] == g['distinct_review_owner'] and leaf['owner']['binding']['actor'] != a['native_id']
    assert leaf['owner']['binding']['assignment'] == 'G5-PROJECTOR-RB'
    assert leaf['decision'] == 'approved' and not leaf['recovery_claim']
    assert all(leaf[k] == positive[k] for k in ['target', 'source_model', 'exports'])
writer_ref = ref(W / 'read-writer-terminal.json')
writer = json.loads((ROOT / writer_ref['path']).read_bytes())['result']
assert writer['chunk_id'] == '513874' and writer['exit_code'] == 0 and 'session_id' not in writer
assert json.loads(writer['output'])['reference'] == ar
seen = {}
def walk(x):
    if isinstance(x, dict):
        if isinstance(x.get('path'), str) and isinstance(x.get('sha256'), str):
            data = (ROOT / x['path']).read_bytes()
            assert hashlib.sha256(data).hexdigest() == x['sha256'], x
            seen[(x['path'], x['sha256'])] = len(data)
        for item in x.values(): walk(item)
    elif isinstance(x, list):
        for item in x: walk(item)
walk(v); walk(ar); walk(writer_ref)
assert (TASKDIR / 'task.json').read_bytes() == raw
preimage = BASE / 'projector-IMPL-final-four-module-round8-read-task1317-preimage.json'
with preimage.open('xb') as f: f.write(raw)
out = BASE / 'projector-IMPL-final-four-module-round8-read-inspection.json'
result = dict(status='passed_required_reading_only', task_revision=1317, task_sha256=hashlib.sha256(raw).hexdigest(),
    acknowledgement=ar, contract=v['contract'], role=a['role'], baseline=a['baseline'],
    actual_writer=writer_ref, actual_writer_terminal=dict(chunk_id='513874', exit_code=0),
    context_count=34, required_guidance_count=9, selected_count=52,
    reference_count=len(seen), reference_bytes=sum(seen.values()), mismatches=[],
    genuine_review_comparison='Nine exact shared fields plus actual kind/scope differences; distinct RB owner and exact positive exports/target/model verified, recovery_claim false.',
    raw_read_task_preimage=ref(preimage), before_use_duties=v['before_use_duties'],
    retained_read_provenance=v['retained_exact_readings']['prior_positive_read_acknowledgement'],
    read_scope='Full metadata/current scope/fresh and bounded reading rows fef269, required/retained contexts and ordered guidance55592b, actual writer cb7563 read. All34 context refs covered by declared fresh/retained/bounded reading;52 selected refs equal unchanged common packet with inherited reading limits retained. All exact refs hashed without recursive semantic/native validation or fresh full raw-array reading claims. Current raw1317 observation remains distinct from future public admission.',
    input_issues=[], next_gate='Commit reads, then current public admission/checkpoints and NEW substantive final release.')
with out.open('x') as f: json.dump(result, f, indent=2); f.write('\n')
print(json.dumps(dict(inspection=ref(out), references=len(seen), bytes=sum(seen.values()), preimage=ref(preimage))), flush=True)
