"""Inspect current native/typed return bytes without repeating the formal reader."""
from operate import *
import copy

w = BASE.parent/'work/G5-PROJECTOR-TARGETS/four-module-r10'
W = w.parent
s = state(); assert s['revision'] == 1275
def read(p): return json.loads(pathlib.Path(p).read_bytes())
checks = read(w/'checks.json'); assembly = read(w/'manager-assembly.json')
assert ref(w/'checks.json')['sha256'] == '8da36140e831f12258f66c2b7012ac610063f334ce4656035dcadea9cb0728c1'
assert ref(w/'manager-assembly.json')['sha256'] == '066d783d9d9e889be02cf7fb7d352bb906026c219ee46e039ba01a0a4a29b032'
assert checks['status'] == 'passed_for_current_target_preparation'
assert checks['new_native_operations_during_pure_checks'] == 0 and not any(checks['forbidden_entry_call_counts'].values())
assert not checks['proof_or_manager_approval'] and not assembly['owner_decisions_written']
assert assembly['target_payload_pending_trust_policy']['trust_policy'] is None
assert assembly['axiom_policy_payload_pending_review']['review'] is None
old = read(W/'runtime-r9/manager-assembly.json')
deltas = read(w/'typed-field-deltas.json')
assert ref(w/'typed-field-deltas.json')['sha256'] == '23400dfc97c5a5055f6541aa96340d2011af2d81bf0a607a41a44863e63d2754'
expected = {'serializer.json': {'toolchain'}, 'restProjector_orthogonal-type.json': {'serializer'},
    'restProjector_idempotent-type.json': {'serializer'},
    'environment.json': {'additional_imports','import_qualification','profile','qualification','serializer','toolchain','trusted_module'},
    'native-inventory.json': {'sources','toolchain','mechanisms','limitations'}, 'admissibility.json': {'compilation','replay'},
    'source-model.json': {'admissibility'}, 'question.json': {'admissible_models'}}
assert len(deltas['artifacts']) == len(expected)
for row in deltas['artifacts']:
    before = read(ROOT/row['predecessor']['path']); after = read(ROOT/row['successor']['path'])
    actual = [{'field': k, 'before': before.get(k), 'after': after.get(k)} for k in sorted(set(before)|set(after)) if before.get(k) != after.get(k)]
    assert actual == row['changed_fields']
    assert {x['field'] for x in actual} == expected[pathlib.Path(row['successor']['path']).name]
assert deltas['assembly_predecessor'] == ref(W/'runtime-r9/manager-assembly.json')
assert deltas['assembly_successor'] == ref(w/'manager-assembly.json')
assert deltas['assembly_changed_fields'] == [{'field': k, 'before': old.get(k), 'after': assembly.get(k)} for k in sorted(set(old)|set(assembly)) if old.get(k) != assembly.get(k)]
assert deltas['scientific_source_expression_universe_assumption_changes'] == []
target = assembly['target_payload_pending_trust_policy']; previous = old['target_payload_pending_trust_policy']
allowed = {'environment_closure','source_model','question','declarations','target_id','problem_version','toolchain'}
assert {k:v for k,v in target.items() if k not in allowed} == {k:v for k,v in previous.items() if k not in allowed}
for a,b in zip(target['declarations'], previous['declarations']):
    assert {k:v for k,v in a.items() if k not in {'serializer','elaborated_type'}} == {k:v for k,v in b.items() if k not in {'serializer','elaborated_type'}}
    new_type = read(ROOT/a['elaborated_type']['path']); old_type = read(ROOT/b['elaborated_type']['path'])
    original = read(W/(a['declaration'].split('.')[-1]+'-type-round3.json'))
    assert new_type['expression'] == old_type['expression'] == original['expression']
    assert new_type['universes'] == old_type['universes'] == original['universes']
policy = assembly['axiom_policy_payload_pending_review']; oldpolicy = old['axiom_policy_payload_pending_review']
assert {k:v for k,v in policy.items() if k not in {'trusted_execution_closure','native_mechanism_inventory','policy_id','toolchain'}} == {k:v for k,v in oldpolicy.items() if k not in {'trusted_execution_closure','native_mechanism_inventory','policy_id','toolchain'}}
q = read(ROOT/assembly['question']['path']); oq = read(ROOT/old['question']['path'])
assert {k:v for k,v in q['admissible_models'].items() if k != 'evidence'} == {k:v for k,v in oq['admissible_models'].items() if k != 'evidence'}
assert assembly['witness_source'] == old['witness_source']
chain = read(w/'native-chain.json'); oldchain = read(W/'runtime-r9/native-chain.json')
native_rows = []
for key in ['shared_compile','shared_export','template_compile','template_export','witness_compile','witness_replay']:
    ex = read(ROOT/chain[key]['path']); run = read(ROOT/ex['observation']['path'])
    assert ex['profile'] == chain['profile'] and ex['qualification'] == chain['qualification']
    assert ex['owner']['binding']['actor'] == '/root/migration_manager_g5/projector_targets'
    assert ex['owner']['baseline'] == s['orchestration']['subtasks']['PROJECTOR-TARGETS']['digest']
    assert ex['owner']['admission']['sha256'] == ref(TASKDIR/'task.json')['sha256']
    assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal']
    assert not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
    if key in ['template_compile','template_export','witness_compile','witness_replay']: assert ex['imports'] == [chain['shared_compile']]
    if key in ['shared_export','template_export']:
        prior = read(ROOT/oldchain[key]['path'])
        assert ex['output']['sha256'] == prior['output']['sha256']
    native_rows.append(dict(key=key, execution=chain[key], observation=ex['observation'], seconds=run['elapsed_seconds'],
        rss=run['peak_sampled_rss_bytes'], processes=run['peak_sampled_processes'], staging_bytes=run['peak_sampled_staging_bytes']))
for name, session, chunk in [('native-outer-terminal.json',76230,'5a0816'),('typed-outer-terminal.json',49177,'c1fdf5')]:
    t = read(w/name)
    assert t['session_id'] == session and t['terminal_chunk'] == chunk and t['exit_code'] == 0
    assert not t.get('active_handles', t.get('active_native_handles'))
operative = read(w/'operative-evidence.json'); pres = read(w/'preservation.json')
before = read(ROOT/pres['before']['path'])
assert len(operative['closure']) == operative['closure_count'] == 245 and not operative['overlaps']
assert pres['status'] == 'passed' and pres['references_checked'] == len(before['references']) == 507 and not pres['mismatches']
for aid, grants in operative['actual_grants'].items(): assert s['orchestration']['assignments'][aid]['fit']['writes'] == grants
for r in operative['closure']:
    assert all(not(r['path'] == p or r['path'].startswith(p+'/')) for p in operative['excluded_roots'])
old_runner = checks['inventory_changed_sources'][0]['before']; current_runner = checks['inventory_changed_sources'][0]['after']
assert len(checks['inventory_changed_sources']) == 1
preimage = ref(BASE.parent/'work/G5-NATIVE/round10/runner-candidate.py')
assert preimage['sha256'] == old_runner['sha256'] and current_runner == ref('tools/physics/run_confined.py')
oldinv = read(ROOT/old['native_inventory']['path']); newinv = read(ROOT/assembly['native_inventory']['path'])
assert [x for x in oldinv['sources'] if x['path'] == old_runner['path']] == [old_runner]
assert [dict(before=a,after=b) for a,b in zip(oldinv['sources'],newinv['sources']) if a != b] == checks['inventory_changed_sources']
assert newinv['mechanisms'][:-1]==oldinv['mechanisms'][:-1] and newinv['limitations'][:-1]==oldinv['limitations'][:-1]
assert checks['selected_output_bytes']==chain['selected_output_bytes']==2000000000 and checks['profile_purpose']==chain['profile_purpose']=='initial_qualification'
assert not checks['pilot_calibration_claim'] and not checks['original_foundations_complete_export_credit']
refs = {}
def walk(v, temporal=False):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
            rr = {k:v[k] for k in ['path','sha256']}
            if temporal and rr == old_runner: rr = preimage
            refs[(rr['path'],rr['sha256'])] = rr
        else:
            for x in v.values(): walk(x, temporal)
    elif isinstance(v,list):
        for x in v: walk(x, temporal)
# The only changed live path in explicitly declared historical before-values is
# independently proven against the original inventory and immutable preimage.
checked = copy.deepcopy(checks)
checked['inventory_changed_sources'][0]['before'] = preimage
for row in deltas['artifacts']:
    walk(row['predecessor']); walk(row['successor'])
    for f in row['changed_fields']: walk(f['before'], True); walk(f['after'])
for f in deltas['assembly_changed_fields']: walk(f['before'], True); walk(f['after'])
names = ['checks.json','manager-assembly.json','native-chain.json','operative-evidence.json','preservation.json','preservation-before.json',
    'actual-native-evidence.json','export-type-checks.json','witness-source-checks.json','native-outer-terminal.json','typed-outer-terminal.json','required-read-completion.json']
for name in names:
    walk(ref(w/name))
    walk(checked if name == 'checks.json' else read(w/name))
walk(ref(w/'typed-field-deltas.json')); walk(preimage)
size = 0
for r in refs.values():
    p = ROOT/r['path']
    with p.open('rb') as f: digest = hashlib.file_digest(f,'sha256').hexdigest()
    assert digest == r['sha256'], r
    size += p.stat().st_size
assert state()['revision'] == 1275
out = dict(status='passed_current_preparation_core_pending_owner_final_and_manager_adoption', task_revision=1275,
    checks=ref(w/'checks.json'), assembly=ref(w/'manager-assembly.json'), deltas=ref(w/'typed-field-deltas.json'),
    references=list(refs.values()), reference_count=len(refs), reference_bytes=size, mismatches=[], native_rows=native_rows,
    operative_reference_count=245, preserved_reference_count=507,
    temporal_reference_disposition=dict(before=old_runner,preserved_preimage=preimage,after=current_runner),
    direct_inspection='Complete drivers, checks, assembly, selected typed/semantic fields and source/witness text read. Every declared typed field delta independently regenerated; complete Expr/universe objects exactly compared to retained R9/R3. Both full new export byte hashes independently equal retained R9; no new manager raw-export parsing or formal/native validation run.',
    source_and_meaning='Exact shared/template/witness and all scientific assumptions/meanings preserved. Template sorryAx remains unaccepted; permitted/forbidden axioms unchanged. Question/model successors only rebind the genuine current independent witness support.',
    native_terminals='Actual owner-observed 76230/5a0816 and 49177/c1fdf5 exits 0 preserved separately. Final owner writer/native completion remains pending.',
    remaining=['Owner final notice/checkpoint/result and actual final writer/native completion.','Genuine manager trust/policy/target/approval and full final graph/write exclusions.','Original full scientific team and later plan gates.'])
p = BASE/'target-four-module-r10-core-inspection.json'
with p.open('x') as f: json.dump(out,f,indent=2);f.write('\n')
print(json.dumps(dict(inspection=ref(p),references=len(refs),bytes=size)),flush=True)
