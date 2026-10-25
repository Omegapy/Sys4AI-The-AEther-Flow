from team import *

s = state()
assert s['revision'] == 795
a = s['orchestration']['assignments']['G5-PROJECTOR-SEN']
assert a['state'] == 'active' and a['round'] == 5
assert a['native_id'] == '/root/migration_manager_g5/projector_senior'
assert len(a['context']) == 22
for r in a['context']:
    assert ref(r['path']) == r, r
old_path = BASE / 'projector-senior-reads-round4.json'
old = json.loads(old_path.read_bytes())
for p, h in old['guidance'].items():
    assert ref(p)['sha256'] == h, p
for p, h in [(a['role']['agents_path'], a['role']['agents_sha256']), (a['role']['role_path'], a['role']['role_sha256'])]:
    assert ref(p)['sha256'] == h
ack = {
    'assignment': 'G5-PROJECTOR-SEN', 'native_id': a['native_id'],
    'task_revision': 795, 'role': a['role'], 'context': a['context'],
    'guidance': old['guidance'],
    'retained_complete_read_provenance': ref(str(old_path.relative_to(ROOT))),
    'source': 'Actual same-native collaboration.send_message acknowledgements, independently matched to all 22 committed references and retained guidance/role hashes by the manager.',
    'fresh_complete_reads': 'Contract and identical instructions; changed baseline/common packet; both complete current candidates and mapped reviews; current first barrier and manager snapshot; complete semantic manager and candidate operational inspections and page observations; old integrated terminal/full result and genuine integrated RB review; current A/B Lean and Typst sources, A procedure/calibration; actual negative results/adapter causes/semantics, all 12 resource operations and restoration observations. Integrated scientific/nonvacuity leaves and accepted formal record fully read as original owner evidence.',
    'retained_complete_reads': 'Unchanged SOUL, root role, SPECS, README, paired role, both physics policies, communication then specialization then adapter and collaborate, verified as all 12 guidance/role references. Unchanged policy, frozen memory/plan/sequencing, original Director timing and complete prior R4 synthesis retain prior reads with current hashes.',
    'bounded_computational_reads': 'All 51 selected inputs, 478 manager-review references and 171 operational-inspection references rehashed without mismatch (545211, 48435285, 25092596 bytes). Reference-only arrays structurally checked, not claimed as recursively expanded scientific reading. Display truncations repaired with exact disjoint semantic fields.',
    'historical_boundary': 'Historical Task778 live-path observation resolves to exact immutable A capture203b13f8, not current Task795 and not an operative trust edge. Original formal/review admissions and draft evidence remain attributed history; no transitive current publication claim.',
    'work_boundary': 'Same native identity and inherited settings, no nested agents. No writes, native calls, tests, current formal validators or substantive decisions before this gate. Awaiting admitted read-only collaboration checkpoint and explicit release.',
}
ar = ref(save('projector-senior-reads-round5.json', ack))
receipt = event('assignment.reads', {'assignment_id': 'G5-PROJECTOR-SEN', 'role_reads': {
    'agents_sha256': a['role']['agents_sha256'], 'role_sha256': a['role']['role_sha256'],
    'evidence': 'Actual same-native fresh acknowledgement; all 22 committed inputs plus unchanged guidance/role hashes and accurate complete/retained/computational boundaries: ' + ar['path'] + ' SHA256 ' + ar['sha256'] + '. No substantive release before admitted collaboration checkpoint.'}})
save('projector-senior-reads-round5-receipt.json', receipt)
print(json.dumps({'revision': state()['revision'], 'acknowledgement': ar}), flush=True)
