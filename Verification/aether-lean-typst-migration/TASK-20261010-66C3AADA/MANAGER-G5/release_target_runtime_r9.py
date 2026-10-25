"""Seal the already-admitted target owner's bounded current substantive release."""
from operate import *
import datetime

s = state()
assert s['revision'] == 1103 and s['status'] == 'open'
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5 and s['orchestration']['stage'] == 'active'
a = s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']
st = s['orchestration']['subtasks']['PROJECTOR-TARGETS']
assert a['state'] == 'active' and a['round'] == st['round'] == 9
assert a['baseline'] == st['digest'] == 'df9703e509a67ea1e5429e3a23406966b57270e187aa8bcdf424105e84d01cf3'
assert a['native_id'] == '/root/migration_manager_g5/projector_targets'
w = BASE.parent / 'work/G5-PROJECTOR-TARGETS/runtime-r9'
refs = {}
def add(r):
    p = ROOT / r['path']
    assert not pathlib.Path(r['path']).is_absolute()
    assert hashlib.sha256(p.read_bytes()).hexdigest() == r['sha256'], r
    refs[(r['path'], r['sha256'])] = {'path': r['path'], 'sha256': r['sha256']}
    return r
def read(p, expected=None):
    r = ref(p)
    if expected: assert r['sha256'] == expected
    add(r)
    return json.loads((ROOT / r['path']).read_bytes())
ad = read(w/'current-admission.json', '75b1b1be7601a9ca8d83ef45fc42ff692bfb644b51f63266896ce43ef2e524c2')
r = read(w/'admission-checkpoint-result.json', '9b3b8da527bba7d028d1800ef6d2fd64d8efe7c872524115d1a011a18323badd')
t = read(w/'admission-checkpoint-terminal.json', '7bf3a313e490982779d5cfb13924f7c995d64583e4de7a0f1804b6aa72a07f03')
assert r['status'] == 'passed' and r['task_revision'] == ad['task_revision'] == 1103
assert r['native_operations'] == r['substantive_target_operations'] == r['posts'] == 0
assert all(v == 0 for v in ad['guard_counts'].values())
assert ad['owner']['baseline'] == st['digest'] and ad['owner']['binding']['actor'] == a['native_id']
assert ad['owner']['binding']['assignment'] == a['assignment_id']
add(ad['owner']['admission'])
assert (ROOT/ad['owner']['admission']['path']).read_bytes() == (TASKDIR/'task.json').read_bytes()
assert t['helper']['session_id'] == 68890 and t['helper']['terminal_chunk'] == '8fb727'
assert t['helper']['exit_code'] == 0 and t['active_handles'] == [] and t['checkpoint_writes_complete']
assert t['checkpoint_reading']['read_exit_codes'] == [0, 0]
assert t['script']['sha256'] == '5a624a1af982a583dfdf9fcc368c8869918b23bd56debc854a956fb2d2aef0bd'
add(t['script'])
old = read(ROOT/t['checkpoint_reading']['compared_to']['path'], 'a3d04dc2c833ec6066800117fe20dd1f28ad7b104bcd0a07d7537fd8cc74bfba')
old_items = [i for p in old['pages'] for i in json.loads(p['stdout'])['items']]
assert len(old_items) == 11
summaries = []
all_items = []
for name, key in [('start-resume-checkpoint.json', 'start_resume'), ('shared-interface-checkpoint.json', 'shared_interface')]:
    cp = read(w/name)
    calls = cp['pages'] + [cp['digest'], cp['pending']]
    assert len(calls) == 4 and all(c['returncode'] == 0 and c['stderr'] == '' for c in calls)
    pages = [json.loads(p['stdout']) for p in cp['pages']]
    assert len(pages) == 2 and pages[0]['offset'] == 0 and pages[1]['offset'] == pages[0]['returned']
    assert pages[-1]['remaining'] == 0 and all(p['total'] == 11 for p in pages)
    items = [i for p in pages for i in p['items']]
    assert len(items) == len({i['message']['message_id'] for i in items}) == 11
    for i, previous in zip(items, old_items):
        assert i['message'] == previous['message'] and i['source'] == previous['source']
        add(i['source'])
        assert json.loads((ROOT/i['source']['path']).read_bytes())['payload'] == i['message']
        if i['handling'] != previous['handling']:
            assert i['message']['message_id'] == 'G5-PROJECTOR-TARGETS.target_reader_refresh_r8'
            assert i['handling'][-1]['operation_id'] == 'target_runtime_r9_manager_historical_read'
    d = json.loads(cp['digest']['stdout']); p = json.loads(cp['pending']['stdout'])
    assert d['items'] == items[:d['returned']] and d['returned'] == 8 and d['remaining'] == 3
    assert all(pg['checkpoint'] == d['checkpoint'] for pg in pages)
    assert p == r[key]['pending_result'] and p['requests'] == [] and p['remaining'] == 0 and p['wake'] is False
    assert r[key]['all_helper_exits'] == [0, 0, 0, 0] and r[key]['covered'] == 11
    summaries.append(dict(phase=cp['phase'], list_pages=2, covered=11, digest_returned=8, digest_remaining=3, pending=0, checkpoint=d['checkpoint'], actual_child_exits=[0,0,0,0]))
    all_items.append(items)
assert all_items[0] == all_items[1]
for rr in a['context']: add(rr)
contract = read(BASE/'contract-G5-PROJECTOR-TARGETS-runtime-r9.json', '5ac4eb9e65d4d4dbb15c7c38e61dc86b5dd9d8a76caa39e94710bfa6c83e0171')
assert contract['writes'] == a['fit']['writes']
assert len(a['context']) == ad['context_count'] == 56
remaining = [5,6,7,11,12,15,19,21,22,49,50,52]
assert ad['before_use_semantics_remaining_context_indexes'] == remaining
for name in ['target-runtime-r9-read-inspection.json','target-runtime-r9-manager-historical-read-receipt.json','target-runtime-r9-admission-settings.json','target-runtime-r9-awareness.json','native-reader-stage-target-runtime-r9-reads-execution.json']:
    add(ref(BASE/name))
assert (TASKDIR/'task.json').read_bytes() == (ROOT/ad['owner']['admission']['path']).read_bytes()
def keep(name, value):
    p = BASE/name
    with p.open('x') as f:
        json.dump(value, f, indent=2); f.write('\n')
    return ref(p)
inspection = keep('target-runtime-r9-admission-inspection.json', dict(
    status='passed_for_substantive_release', task_revision=1103, assignment=a['assignment_id'], native_id=a['native_id'], baseline=st['digest'],
    admission=ref(w/'current-admission.json'), result=ref(w/'admission-checkpoint-result.json'), terminal=ref(w/'admission-checkpoint-terminal.json'),
    snapshot=ad['owner']['admission'], checkpoints=summaries,
    historical_messages='All 11 complete message payloads and source identities equal the retained R8 final checkpoint. Only historical R8 manager-reading handling changed, as separately recorded. Bodies, limits and requested dispositions read in full; historical target/execution edges are not claimed current.',
    actual_terminal=dict(session=68890, chunk='8fb727', exit_code=0, attribution='Actual owner terminal observation, not a manager-consumed session; separate receipt writer 037bf7 exit 0 reported by owner.'),
    references=list(refs.values()), reference_count=len(refs), reference_bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()), mismatches=[],
    before_use_semantics_remaining_context_indexes=remaining,
    reading_limits='Current metadata/ownership/checkpoint inspection and reference integrity only. Initial oversized checkpoint display truncated; all 11 required message bodies/limits/requests recovered in bounded display d302da and complete payload values compared programmatically. No current profile, native execution, scientific or target approval inferred.'))
release = keep('target-runtime-r9-NEW-release.json', dict(
    kind='new_substantive_release', at=datetime.datetime.now(datetime.timezone.utc).isoformat(), task_revision=1103,
    assignment=a['assignment_id'], native_id=a['native_id'], baseline=st['digest'],
    contract=ref(BASE/'contract-G5-PROJECTOR-TARGETS-runtime-r9.json'), input_packet=ad['packet'],
    read_inspection=ref(BASE/'target-runtime-r9-read-inspection.json'), read_commit_execution=ref(BASE/'native-reader-stage-target-runtime-r9-reads-execution.json'),
    admission_inspection=inspection, current_snapshot=ad['owner']['admission'], criteria=contract['criteria'], writes=contract['writes'],
    before_use_semantics_remaining_context_indexes=remaining,
    instructions='Execute the complete bounded target R9 contract now. Finish the 12 honestly deferred semantic reads before their dependent use. Use genuine current public producer/profile/qualification admission for the affected shared/template compile/export and independent witness compile/replay. Preserve exact scientific source/type/assumptions and derivation history; no boundary/import qualification replay or tool/profile/runtime/cap edits. Return the full current operative graph and immutable typed successors with all manager approval fields pending, genuine comparisons and the three original criteria. Complete before-candidate/final collaboration checkpoints, preserve failures and actual operation/outer-writer terminals, then stop all helpers and writes. No further root approval gate.',
    scope='All 33 requirements, 34 units and nine papers retained. Same separate full scientific team and later integrated source/review/formal/negative gates remain; no PDF job or sealed Foundations content is authorized here.'))
print(json.dumps(dict(inspection=inspection, release=release, references=len(refs), task_revision=s['revision'])), flush=True)
