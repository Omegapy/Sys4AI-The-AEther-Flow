"""Inspect actual integrated-review admission/checkpoints; no producer replay."""
from team import *

W = TASKDIR / 'artifacts/orchestration/work/G5-PROJECTOR-RB/round8-integrated'
raw = (TASKDIR / 'task.json').read_bytes(); s = json.loads(raw)
assert s['revision'] == 1314
task_sha = hashlib.sha256(raw).hexdigest(); seen = {}
def read(r):
    p = ROOT / r['path']; data = p.read_bytes()
    assert hashlib.sha256(data).hexdigest() == r['sha256'], r
    seen[(r['path'], r['sha256'])] = len(data)
    return json.loads(data)
def refs(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            p = ROOT / v['path']; data = p.read_bytes()
            assert hashlib.sha256(data).hexdigest() == v['sha256'], v
            seen[(v['path'], v['sha256'])] = len(data)
        for x in v.values(): refs(x)
    elif isinstance(v, list):
        for x in v: refs(x)
h_ref = ref(W / 'admission-checkpoint-handoff.json')
assert h_ref['sha256'] == '972044567daa13c7063d3b75a28e89223a620b2c3d38b8ae09503c5bea958d5a'
h = read(h_ref); refs(h)
ad = read(h['public_admission']); own = read(h['owner'])
assert (ROOT / h['admission']['path']).read_bytes() == raw
assert h['task_before_sha256'] == h['task_after_sha256'] == task_sha
assert own['admission'] == h['admission'] and own['baseline'] == s['orchestration']['subtasks']['PROJECTOR']['digest']
assert own['binding']['assignment'] == 'G5-PROJECTOR-RB' and own['binding']['actor'] == '/root/migration_manager_g5/projector_rb'
assert h['admitted_scope'] == s['orchestration']['assignments']['G5-PROJECTOR-RB']['fit']['writes'][0]
assert ad['producer_snapshot_return_observed'] and ad['owner_current_verified'] and ad['retained_scope_matches_current']
assert len(ad['public_operations']) == 6
assert all(x['success'] and x['task_before_sha256'] == x['task_after_sha256'] == task_sha for x in ad['public_operations'])
assert h['native_calls'] == ad['native_calls'] == 0 and not h['scientific_validation_or_draft_work'] and not h['owned_helpers_running']
terms = read(h['actual_outer_returns'])
term_ids = [('admission', 28860, 'a611ef'), ('start', 74004, 'bb7044'), ('shared_interface', 65974, 'f557be')]
for name, sid, chunk in term_ids:
    assert terms[name]['initial']['session_id'] == sid
    t = terms[name]['terminal']; assert t['chunk_id'] == chunk and t['exit_code'] == 0 and 'session_id' not in t
rw = terms['read_acknowledgement_writer']; assert rw['chunk_id'] == '6c86f9' and rw['exit_code'] == 0 and 'session_id' not in rw
assert json.loads(rw['output'])['read_acknowledgement'] == h['read_acknowledgement']
count = 0
for coverage, key in zip(h['coverage'], ['start', 'shared_interface']):
    cp = read(coverage['checkpoint']); refs(cp)
    assert cp['children_all_waited'] and cp['task_sha256'] == cp['task_after_sha256'] == task_sha
    assert coverage['full_current_content_read'] and coverage['pending_count'] == coverage['remaining_pages'] == 0 and not coverage['receipt_required']
    lines = [json.loads(line) for ret in [terms[key]['initial'], terms[key]['terminal']] for line in ret['output'].splitlines() if line.strip()]
    for page in coverage['pages']:
        child = read(page['reference']); result = json.loads(child['stdout'])
        assert child['exit_code'] == page['actual_exit_code'] == 0 and child['stderr'] == page['actual_stderr'] == ''
        assert child['task_before_sha256'] == child['task_after_sha256'] == task_sha
        assert result == page['actual_result'] and result['remaining'] == 0
        assert result.get('items', []) == [] and result.get('requests', []) == []
        emitted = next(x for x in lines if x.get('record') == page['reference'])
        assert emitted['result'] == result and emitted['exit_code'] == child['exit_code']
        row = next(x for x in cp['results'] if x['reference'] == page['reference'])
        assert row['result'] == result and row['mode'] == page['mode'] and row['page'] == page['page'] == 0
        count += 1
assert count == 6
mref = ref(BASE / 'projector-round8-integrated-rb-manager-start-interface-checkpoint.json'); m = read(mref)
prev = json.loads((BASE / 'projector-round8-impl-positive-manager-start-interface-checkpoint.json').read_bytes())
assert m['task_revision'] == 1314 and m['task_sha256'] == task_sha
assert m['items'] == prev['items'] and len(m['items']) == 1 and m['pending']['requests'] == [] and m['pending']['remaining'] == 0
assert all(x['returncode'] == 0 and x['stderr'] == '' for x in m['actual_children'])
scripts = [ref(W / name) for name in ['capture_admission.py', 'collaboration_checkpoint.py']]; refs(scripts)
assert (TASKDIR / 'task.json').read_bytes() == raw
out = BASE / 'projector-final-RB-four-module-round8-admission-inspection.json'
value = dict(status='passed', task_revision=1314, task_sha256=task_sha, handoff=h_ref,
    public_admission=h['public_admission'], public_task_capture=h['admission'], owner=h['owner'],
    checkpoints=[x['checkpoint'] for x in h['coverage']], actual_returns=h['actual_outer_returns'],
    actual_terminals=[dict(operation=n, session_id=sid, chunk_id=c, exit_code=0) for n,sid,c in term_ids],
    actual_handoff_writer=dict(chunk_id='bf3a6e', exit_code=0, attribution='Actual same-native message reports synchronous successful packet-writer return; no invented manager-consumed session.'),
    read_acknowledgement_writer_full_return_verified=True, reference_count=len(seen), reference_bytes=sum(seen.values()), mismatches=[],
    current_empty_participant_children=count, manager_checkpoint=mref,
    manager_actual_terminal=dict(session_id=27904, chunk_id='a84954', exit_code=0),
    unchanged_grant_after_reads=ref(BASE / 'projector-final-RB-four-module-round8-reads-terminal.json'),
    source_scripts=scripts, historical_manager_item_unchanged=True,
    scope='Complete actual handoff/public admission/owner/terminal packet read eafcbd+ef75e6 and both drivers deba9e+6002fc. All6child contents equal saved returns and emitted outer rows; exact provider capture equals current1314. Initial admission return is explicitly abbreviated metadata, with six actual public operation observations preserved in the exact durable record; not claimed full raw initial output. Manager historical timing item remains exact, pendingempty. No semantic/native/draft replay or approval inferred.')
with out.open('x') as f: json.dump(value, f, indent=2); f.write('\n')
print(json.dumps(ref(out)), flush=True)
