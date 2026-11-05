"""Inspect actual public admission and checkpoint returns without producer replay."""
from team import *

D = BASE.parent / 'work/G5-PROJECTOR-IMPL/round8-positive'
raw = (TASKDIR / 'task.json').read_bytes()
s = json.loads(raw)
assert s['revision'] == 1310
a = s['orchestration']['assignments']['G5-PROJECTOR-IMPL']
assert a['state'] == 'active' and a['round'] == 8
assert a['acceptance_id'] == 'G5-ACCEPTANCE-PROJECTOR-R8'
seen = {}

def check(r):
    p = ROOT / r['path']
    data = p.read_bytes()
    assert hashlib.sha256(data).hexdigest() == r['sha256'], r['path']
    seen[(r['path'], r['sha256'])] = len(data)
    return data

def refs(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            check(v)
        for x in v.values():
            refs(x)
    elif isinstance(v, list):
        for x in v:
            refs(x)

h = json.loads((D / 'admission-checkpoint-handoff.json').read_bytes())
assert ref(D / 'admission-checkpoint-handoff.json')['sha256'] == '4d330a716af5eaa09907e402476699544d1f279c34b7321683f90cf8452408d1'
refs(h)
assert h['task_revision'] == 1310 and h['issues'] == []
assert h['owner']['baseline'] == a['baseline']
assert check(h['owner']['admission']) == raw
ad = json.loads(check(h['admission']))
assert ad['status'] == 'admitted' and ad['owner'] == h['owner']
assert ad['acceptance'] == a['acceptance_id'] and ad['writes'] == a['fit']['writes']
assert ad['calls'] == ['source_records.admitted_scope', 'source_records._task_snapshot', 'source_records.task_record exact saved reopen', 'records_v2.owner current=True']
assert h['writes_and_processes']['active_handles'] == []
assert h['writes_and_processes']['native_production_calls'] == h['writes_and_processes']['semantic_validators'] == 0
assert h['agent_reading']['actual_returned_content_read'] is True
outer = json.loads(check(h['outer_returns']))
assert outer['session_id'] == 34566
last = outer['returns'][-1]
assert last['chunk_id'] == '1a6f68' and last['exit_code'] == 0 and 'session_id' not in last
actual_lines = [json.loads(line) for ret in outer['returns'] for line in ret['output'].splitlines() if line.strip()]
child_lines = [v for v in actual_lines if 'reference' in v]
assert len(child_lines) == len(h['actual_commands_and_content']) == 6
for v in h['actual_commands_and_content']:
    child = json.loads(check(v['reference']))
    assert child['exit_code'] == v['exit_code'] == 0 and child['stderr'] == v['stderr'] == ''
    decoded = json.loads(child['stdout'])
    assert decoded == v['decoded'] and decoded['remaining'] == 0
    assert decoded.get('items', []) == [] and decoded.get('requests', []) == []
    if 'items' in decoded:
        assert decoded['offset'] == decoded['returned'] == decoded['total'] == 0
    emitted = next(x for x in child_lines if x['reference'] == v['reference'])
    assert all(emitted[k] == val for k, val in child.items())
for r in h['checkpoints']:
    cp = json.loads(check(r)); refs(cp)
    assert cp['admission'] == h['admission'] and len(cp['children']) == 3
    assert all(v['pages'] == 1 and v['remaining'] == v['returned'] == 0 for v in cp['coverage'].values())
result = json.loads(check(h['command_result'])); refs(result)
assert result['status'] == 'checkpoint_commands_complete' and result['checkpoints'] == h['checkpoints']
assert result['native_production_calls'] == result['formal_validator_calls'] == 0
writer_path = D / 'admission-handoff-writer-terminal.json'
writer = json.loads(writer_path.read_bytes())['result']
assert writer['chunk_id'] == 'afcd32' and writer['exit_code'] == 0 and 'session_id' not in writer
assert json.loads(writer['output'])['handoff'] == ref(D / 'admission-checkpoint-handoff.json')
manager_path = BASE / 'projector-round8-impl-positive-manager-start-interface-checkpoint.json'
m = json.loads(manager_path.read_bytes())
old = json.loads((BASE / 'projector-round8-senior-manager-start-interface-checkpoint.json').read_bytes())
assert m['task_revision'] == 1310 and m['task_sha256'] == hashlib.sha256(raw).hexdigest()
assert m['items'] == old['items'] and len(m['items']) == 1
assert m['pending']['remaining'] == 0 and m['pending']['requests'] == []
assert all(v['returncode'] == 0 and v['stderr'] == '' for v in m['actual_children'])
reads = BASE / 'projector-IMPL-positive-four-module-round8-reads-terminal.json'
rr = json.loads(reads.read_bytes())
assert rr['task_revision'] == 1310 and rr['task_sha256'] == m['task_sha256']
assert (TASKDIR / 'task.json').read_bytes() == raw
out = BASE / 'projector-IMPL-positive-four-module-round8-admission-inspection.json'
value = dict(status='passed', task_revision=1310, task_sha256=m['task_sha256'],
    handoff=ref(D / 'admission-checkpoint-handoff.json'), public_admission=h['admission'],
    public_task_capture=h['owner']['admission'], checkpoints=h['checkpoints'],
    actual_outer_terminal=dict(session_id=34566, chunk_id='1a6f68', exit_code=0),
    actual_writer=ref(writer_path), actual_writer_terminal=dict(chunk_id='afcd32', exit_code=0),
    reference_count=len(seen), reference_bytes=sum(seen.values()), mismatches=[],
    actual_child_returns=6, owner_current_unread_pending_empty=True,
    manager_checkpoint=ref(manager_path), manager_actual_terminal=dict(session_id=87736, chunk_id='a00ad5', exit_code=0),
    manager_historical_item_exact_unchanged=True, unchanged_grant_after_reads=ref(reads),
    historical_raw_read_preimage=h['historical_task_read']['reference'],
    scope='Complete admission handoff, current API driver and checkpoint contents read. Every direct selected reference rehashed; actual child outputs equal handoff and emitted tool-return rows. Provider capture equals current Task. Historical manager-only timing item remains exactly already assessed, with no new material notice. No native/formal validator rerun, no current science acceptance, no relabeling raw1309 reading as current1310 producer admission.')
with out.open('x') as f:
    json.dump(value, f, indent=2); f.write('\n')
print(json.dumps(ref(out)), flush=True)
