"""Inspect observed R11 bytes and deltas without repeating native or public readers."""
from operate import *
import copy
w = BASE.parent/'work/G5-PROJECTOR-TARGETS/reader-r11'
prior = w.parent/'four-module-r10'
def read(p): return json.loads(pathlib.Path(p).read_bytes())
s = state(); assert s['revision'] == 1475
c = read(w/'checks.json'); a = read(w/'manager-assembly.json'); old = read(prior/'manager-assembly.json')
assert ref(w/'checks.json')['sha256'] == '7859ec7e84c5fbde1b41b4ef63789a468bb6b3aa9c5b21ac4cad8e19c48bde6b'
assert ref(w/'manager-assembly.json')['sha256'] == '812b8425d7973c82f8ed611511309e2d50ed189c2e1778c905671ca16632a318'
assert c['status'] == 'passed_for_reader_only_target_refresh' and c['new_native_operations'] == 0
assert c['retained_native_operations'] == 6 and not any(c['forbidden_entry_call_counts'].values())
assert not c['proof_or_manager_approval'] and not a['owner_decisions_written']
d = read(w/'typed-field-deltas.json'); assert len(d['artifacts']) == 2
for row in d['artifacts']:
    before = read(ROOT/row['predecessor']['path']); after = read(ROOT/row['successor']['path'])
    delta = [{'field':k,'before':before.get(k),'after':after.get(k)} for k in sorted(set(before)|set(after)) if before.get(k) != after.get(k)]
    assert delta == row['changed_fields']
    assert {x['field'] for x in delta} == ({'adapter'} if pathlib.Path(row['successor']['path']).name == 'environment.json' else {'sources'})
assert d['assembly_predecessor'] == ref(prior/'manager-assembly.json') and d['assembly_successor'] == ref(w/'manager-assembly.json')
assert d['assembly_changed_fields'] == [{'field':k,'before':old.get(k),'after':a.get(k)} for k in sorted(set(old)|set(a)) if old.get(k) != a.get(k)]
assert not d['scientific_source_expression_universe_assumption_changes'] and not d['native_record_changes']
target = a['target_payload_pending_trust_policy']; ot = old['target_payload_pending_trust_policy']
assert {k:v for k,v in target.items() if k not in ('environment_closure','target_id')} == {k:v for k,v in ot.items() if k not in ('environment_closure','target_id')}
assert target['trust_policy'] is None and a['axiom_policy_payload_pending_review']['review'] is None
policy = a['axiom_policy_payload_pending_review']; op = old['axiom_policy_payload_pending_review']
allowed = ('trusted_execution_closure','native_mechanism_inventory','policy_id')
assert {k:v for k,v in policy.items() if k not in allowed} == {k:v for k,v in op.items() if k not in allowed}
for key in ('question','source_model','admissibility','shared_compile','shared_export','template_compile','trusted_template_export','witness_source','witness_compile','witness_replay'):
    assert a[key] == old[key]
exports = read(w/'export-type-checks.json')
for x,decl in zip(exports['type_checks'],target['declarations']):
    assert x['declaration'] == decl['declaration'] and x['retained_type'] == decl['elaborated_type']
    t = read(ROOT/x['retained_type']['path']); original = read(ROOT/x['original_type']['path'])
    assert t['expression'] == original['expression'] and t['universes'] == original['universes']
assert len(exports['type_checks']) == len(target['declarations']) == 2
native = read(w/'retained-native-applicability.json'); chain = read(prior/'native-chain.json')
assert native['status'] == 'passed' and native['new_native_executions'] == 0 and len(native['executions']) == 6
for row in native['executions']:
    assert row['execution'] == chain[row['key']]
    ex = read(ROOT/row['execution']['path']); ob = read(ROOT/ex['observation']['path'])
    assert row['original_owner'] == ex['owner'] and ex['owner']['baseline'] == native['original_worker_admission']['baseline']
    assert row['profile'] == ex['profile'] == chain['profile'] and row['qualification'] == ex['qualification'] == chain['qualification']
    assert ob['status'] == 'passed' and ob['exit_code'] == 0 and ob['terminal_reaped'] and ob['descendants_terminal']
    assert not ob['remaining_processes'] and not ob['descendant_inventory_unknown']
operative = read(w/'operative-evidence.json'); pres = read(w/'preservation.json')
assert len(operative['closure']) == operative['closure_count'] == 245 and not operative['overlaps']
assert len(operative['actual_grants']) == 8
for aid,grants in operative['actual_grants'].items(): assert grants == s['orchestration']['assignments'][aid]['fit']['writes']
for r in operative['closure']:
    assert all(not (r['path'] == g or r['path'].startswith(g.rstrip('/')+'/')) for grants in operative['actual_grants'].values() for g in grants)
assert pres['status'] == 'passed' and pres['references_checked'] == 113 and not pres['mismatches']
before = read(ROOT/pres['before']['path']); assert len(before['references']) == 113
old_reader = c['inventory_changed_sources'][0]['before']; preimage = ref(BASE/'native-paired-reader-install-r13-preimages/formal_check.py')
assert old_reader['sha256'] == preimage['sha256'] and len(c['inventory_changed_sources']) == 1
assert c['inventory_changed_sources'][0]['after'] == ref('tools/physics/formal_check.py')
oldinv = read(ROOT/old['native_inventory']['path']); newinv = read(ROOT/a['native_inventory']['path'])
assert len(oldinv['sources']) == len(newinv['sources'])
assert [{'before':x,'after':y} for x,y in zip(oldinv['sources'],newinv['sources']) if x != y] == c['inventory_changed_sources']
t = read(w/'refresh-outer-terminal.json')
refs = {}
def walk(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
            r = {k:v[k] for k in ('path','sha256')}
            if r == old_reader: r = preimage
            refs[(r['path'],r['sha256'])] = r
        else:
            for x in v.values(): walk(x)
    elif isinstance(v,list):
        for x in v: walk(x)
for name in ['checks.json','manager-assembly.json','typed-field-deltas.json','retained-native-applicability.json','export-type-checks.json','retained-model-source-checks.json','operative-evidence.json','preservation.json','preservation-before.json','refresh-outer-terminal.json']:
    walk(ref(w/name)); walk(read(w/name))
walk(preimage)
size = 0
for r in refs.values():
    p = ROOT/r['path']
    with p.open('rb') as f: digest = hashlib.file_digest(f,'sha256').hexdigest()
    assert digest == r['sha256'], r
    size += p.stat().st_size
assert state()['revision'] == 1475
out = dict(status='passed_core_pending_final_owner_stop_and_manager_adoption', task_revision=1475,
    checks=ref(w/'checks.json'), assembly=ref(w/'manager-assembly.json'), deltas=ref(w/'typed-field-deltas.json'),
    references=list(refs.values()), reference_count=len(refs), bytes=size, mismatches=[],
    actual_refresh_terminal=ref(w/'refresh-outer-terminal.json'),
    reader_history=dict(before=old_reader,preimage=preimage,current=ref('tools/physics/formal_check.py')),
    scope='Complete running driver/checks/assembly and record fields inspected; exact two-artifact and assembly deltas independently regenerated, unchanged target fields and complete retained Expr/universe objects compared. All245 operative refs and113 selected preservation refs checked. No native or public reader replay.',
    reporting_limit='Both exports were completely structurally parsed by the owner; cross-export equality covers the full restProjector declaration row, not every shared-export row. Final clarification remains due.',
    remaining=['Actual final result/notice/checkpoint/writer/native stop.','Genuine current manager approval and final graph exclusion.','Original six-function scientific and later full-plan duties.'])
p = BASE/'target-reader-r11-core-inspection.json'
with p.open('x') as f: json.dump(out,f,indent=2);f.write('\n')
print(json.dumps(dict(inspection=ref(p),references=len(refs),bytes=size)),flush=True)
