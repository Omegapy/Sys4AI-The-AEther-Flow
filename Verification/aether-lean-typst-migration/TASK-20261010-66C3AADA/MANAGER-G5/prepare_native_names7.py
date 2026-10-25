"""Restore existing native qualification authority after actual read-only stop."""
from team import *

s = state()
assert s['revision'] == 534
sid, aid = 'NATIVE-TRUST', 'G5-NATIVE'
a = s['orchestration']['assignments'][aid]
assert a['state'] == 'completed'
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
assert cat['fingerprint'] == '1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
role = copy.deepcopy(a['role'])
role['catalog'] = ref(save('catalog-G5-NATIVE-round7.json', cat))
profiles = [ref(str(p.relative_to(ROOT))) for p in sorted((ROOT / 'control_records/physics/native-profiles').glob('*.json'))]
preservation = ref(save('native-round7-protected-profiles.json', {'profiles': profiles,
    'rule': 'The exact original native qualification authority directory grant is restored solely for legitimate qualification/engineering calls. No existing profile may change, and no new profile creation is requested or allowed for this correction; same exact R5 selected profiles and runner remain current.'}))
previous = json.loads((BASE / 'contract-G5-NATIVE-round6.json').read_text())
selected = previous['additional_context'] + [preservation, ref(v + 'MANAGER-G5/native-round6-read-ack.json')]
instructions = previous['instructions'].replace('round6', 'round7')
instructions = instructions.replace('through qualified current execution', 'through the unchanged confined native qualification/engineering route (qualification=None with original owner authority)')
instructions = instructions.replace('Exact staged source/diff', 'Exact staged source/diff')
instructions += (
    '\n\nThis round supersedes only the round6 native-authority mistake; round6 stopped after reads with zero writes/native calls. NativeSession qualification=None legitimately requires the exact control_records/physics/native-profiles grant; consuming own R5 boundary qualification is prohibited by its candidate-write exclusion. That original owner authority is restored in this baseline/fit. Run synthetic diagnosis and affected exporter/import probes honestly as qualification/engineering, never claim they are independent qualified scientific consumer executions. No gate or runner semantics is changed. All existing native profiles listed in the exact preservation input remain byte-identical; no new profile is needed or authorized. '
    'The engineering checks still execute in the same bounded OS process policy and immutable execution leaves. If final current acceptance needs a qualified consumer outside your writable qualification root, report that exact remaining manager-routed consumer gate after staged repair/current import qualification; do not impersonate another assignment or move qualification files. Preserve original R5 OS boundary and all PDF evidence; new affected import qualification uses proper owner authority and new immutable tags. '
    'Read the current11 context refs and19 selected refs, send exact acknowledgement, remain live waiting for assignment.reads, then admitted collaboration checkpoint and release. Use new own round7 evidence/result/guide; round6 had no files in your namespace. This is the same bounded requested name repair and exact review-before-live-adoption requirement, not new scope.')
packet = save('inputs-G5-NATIVE-round7.json', {'selected_inputs': selected, 'instructions': instructions,
    'prior_contract': ref(v + 'MANAGER-G5/contract-G5-NATIVE-round6.json'), 'scope': 'Same name repair with legitimate pre-existing qualification authority, protected current profile bytes and honest engineering status.'})
bl = copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
bl['inputs'].append(ref(packet))
bl['writes'].append('control_records/physics/native-profiles')
bl['deliverable'] = bl['deliverable'].replace('round6', 'round7')
event('subtask.revise', {'subtask_id': sid, 'baseline': bl,
    'reason': 'Actual reads-only owner stop534 resolves native route admission: original exact qualification-authority grant restored, all existing profiles protected. Same name correction and original six criteria; no runtime/code changes at this rebind.'})
contract = copy.deepcopy(previous)
contract.update(role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], writes=bl['writes'],
    instructions=instructions, additional_context=selected, deliverable=bl['deliverable'])
cp = save('contract-G5-NATIVE-round7.json', contract)
runtime = copy.deepcopy(a['runtime'])
runtime['evidence'] = [ref(save('native-G5-NATIVE-round7.json', {
    'observation': 'Actual list_agents confirms same native_trust completed at reads-only boundary with zero writes/native checks/open handles; reconciled534. Root/manager running, two available slots.',
    'inheritance': 'Same retained identity, exact model/effort; no overrides.',
    'fit': 'Restore original qualification-owner grant solely to admit engineering/import-qualification operations; all profile bytes remain protected.'}))]
fit = copy.deepcopy(a['fit'])
fit.update(writes=bl['writes'], deliverable=bl['deliverable'])
context = [baseline_ref(sid), *bl['inputs'], ref(cp)]
save('inputs-handoff-G5-NATIVE-round7-pending.json', {'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': runtime, 'context': context, 'reason': 'Reconciled reads-only scope correction restores legitimate original qualification authority, preserving all existing profile bytes and native gates.'})
print(json.dumps({'revision': state()['revision'], 'contract': ref(cp), 'packet': ref(packet), 'profiles': len(profiles), 'selected': len(selected), 'context': context}), flush=True)
