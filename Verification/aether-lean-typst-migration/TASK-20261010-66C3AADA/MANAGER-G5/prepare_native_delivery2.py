"""Rebind the same original011 owner to the adopted, qualified supervisor."""
from team import *
from track_progress import call, PLAN

sid, aid = 'NATIVE-DELIVERY', 'G5-NATIVE-DELIVERY'
s = state()
assert s['revision'] == 469
a = s['orchestration']['assignments'][aid]
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/native_delivery'
for key in ['RECORDS-ADMISSION', 'NATIVE-TRUST', 'PUBLICATION-INPUTS']:
    assert s['orchestration']['subtasks'][key]['verified']
p = call(['show', PLAN])['data']['canonical']
assert p['revision'] == 131
assert next(t for t in p['tasks'] if t['task_id'] == 'TASK-011')['status'] == 'in_progress'
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
assert ref('tools/physics/run_confined.py')['sha256'] == '7c1702fff4aba3a57d91a249397349f3e973c80821f69e7fd0612a37ed90ee66'
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
assert cat['fingerprint'] == '1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
role = copy.deepcopy(a['role'])
role['catalog'] = ref(save('catalog-G5-NATIVE-DELIVERY-round2.json', cat))
assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
assert ref(role['role_path'])['sha256'] == role['role_sha256']
previous = json.loads((BASE / 'inputs-G5-NATIVE-DELIVERY.json').read_text())
replacement = {
    artifact_ref('G5-NATIVE-R4-RESULT')['path']: artifact_ref('G5-NATIVE-R5-RESULT'),
    'tools/physics/run_confined.py': ref('tools/physics/run_confined.py'),
    'control_records/physics/native-profiles/initial-v1-output-interim256-r3.json': ref('control_records/physics/native-profiles/initial-v1-output-interim256-r5.json'),
    v + 'work/G5-NATIVE/boundary-qualification-r3.json': ref(v + 'work/G5-NATIVE/boundary-qualification-r5.json'),
}
selected = []
for old in previous['selected_inputs']:
    current = replacement.get(old['path'], old)
    assert ref(current['path']) == current
    selected.append(current)
selected += [artifact_ref('G5-NATIVE-DELIVERY-SUPERVISOR-STAGING')]
selected += [ref(v + path) for path in [
    'work/G5-NATIVE/guide-round5.md', 'work/G5-NATIVE/import-qualification-r5.json',
    'work/G5-NATIVE/round5-current-read-checks.json', 'work/G5-NATIVE/round5-focused-test-result.json',
    'MANAGER-G5/native-round5-inspection.json', 'MANAGER-G5/native-round5-manager-assessment.json',
    'MANAGER-G5/native-delivery-supervisor-inspection.json']]
instructions = previous['instructions'] + (
    '\n\nROUND2 CURRENT INPUT HANDOFF: Resume the SAME G5-NATIVE-DELIVERY identity for all original011 criteria, with unchanged product write grants and no other live writer. '
    'Your exact staged supervisor candidate7c1702fff4aba3a57d91a249397349f3e973c80821f69e7fd0612a37ed90ee66 was adopted by the native owner. '
    'Genuine affected qualification and producer/consumer evidence passed, manager independently verified original007/008 at Task469, and complete collaboration assessment has no pending threads. '
    'Current selected inputs explicitly replace the old native result, runner, profile and boundary qualification; prior round1 inputs/contracts and staged failure/history remain immutable historical records. '
    'Read complete current contract, mandatory role guidance and direct context/selected evidence before returning exact read acknowledgement. Wait for fresh assignment.reads admission and explicit work release before edits or native operations. '
    'Proceed with the original implementation: native delivery lifecycle and genuinely qualified pinned Python/PyMuPDF route using the reviewed private supervisor. The helper supplies mechanics, not admission or qualification authority. '
    'Current Typst initial profile is the selected qualified interim256MiB R5 profile; default128MiB is distinct and is not independently boundary-qualified in R5. No limit or native-owner edits are authorized here. '
    'Preserve both research_draft/incomplete-note delivery and accepted_result. Candidate/reviewer PDFs must remain usable before final scientific acceptance with truthful provisional/incomplete status, while accepted-result publication retains formal/correspondence gates. '
    'Render page observations from actual candidate PDF bytes, with exact Python/interpreter/module/runtime/configuration pins and bounded qualified process lifecycle. '
    'The strict records_v2.validate_family reader checks already-published canonical PDF bytes: treat a reviewed v2 successor before replacement as a prepublication candidate, and apply the strict current-family reader only after declared replacements. Do not weaken current-family validation or commit a successor early. '
    'Old projector-specific target graph and old runner-bound execution leaves remain explicitly stale history. NATIVE-DELIVERY depends only on current RECORDS-ADMISSION, NATIVE-TRUST and PUBLICATION-INPUTS. Do not refresh scientific targets, use their old graph as current, or wait for original009. '
    'The independent target owner and full original009 team will be rebound after delivery stabilizes. Actual parser/render/layout/citation outcomes and corpus publication remain their assigned later real-pilot/final-batch units; preserve known1997 citation punctuation as unverified until actual rendering. '
    'Keep all failures, current producer guidance and all four original criterion dispositions in immutable result-round2.json and guide-round2.md. Engineering boundary probes and focused lifecycle fixtures are permitted; they do not establish pilot content/layout acceptance. '
    'Keep existing shared upstream files protected. If a new concrete shared correction is necessary, stage exact bytes/preimages/diff and stop for proper owner adoption; do not continue work on stale current-subtask admission. '
    'Use all four collaboration checkpoints, report concrete interface findings promptly, and stop writes at final handoff. No new nested agents, canonical Task/plan edits, knowledge publication, source science, corpus PDF/family publication or Git actions.'
)
packet = save('inputs-G5-NATIVE-DELIVERY-round2.json', {'selected_inputs': selected, 'instructions': instructions,
    'prior_contract_history': ref(v + 'MANAGER-G5/contract-G5-NATIVE-DELIVERY.json'),
    'scope': 'Original011 implementation with current adopted supervisor and native qualification; same owner and original criteria.',
    'plan_revision': p['revision'], 'native_verified_revision': 469})
baseline = copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
baseline['inputs'] = [ref(packet) if x['path'] == v + 'MANAGER-G5/inputs-G5-NATIVE-DELIVERY.json' else x for x in baseline['inputs']]
baseline['deliverable'] = 'Original011 native lifecycle and qualified actual PDF processing; immutable result-round2.json and guide-round2.md with all four original criteria and explicit later real-pilot/final-batch limits.'
event('subtask.revise', {'subtask_id': sid, 'baseline': baseline,
    'reason': 'Existing native owner adopted the exact reviewed supervisor and genuinely qualified new runner-bound framework, verified469. Rebind same original011 owner to current inputs and dependency versions; preserve all original criteria and write scope.'})
contract = json.loads((BASE / 'contract-G5-NATIVE-DELIVERY.json').read_text())
contract.update(role=role, baseline=baseline_ref(sid), inputs=baseline['inputs'],
    instructions=instructions, additional_context=selected, deliverable=baseline['deliverable'])
cp = save('contract-G5-NATIVE-DELIVERY-round2.json', contract)
runtime = copy.deepcopy(a['runtime'])
runtime['evidence'] = [ref(save('native-G5-NATIVE-DELIVERY-round2.json', {
    'observation': 'Actual collaboration.list_agents returned root/manager running, same native_delivery and native_trust completed. Two available slots, no product writer active. Same existing delivery native selected for non-waking material input handoff.',
    'inheritance': 'Same native identity and exact inherited root model/effort; no override or replacement.',
    'scope': 'Original011 after completed native-owner prerequisite; scientific target/solver work remains unstarted.'}))]
fit = copy.deepcopy(a['fit'])
fit.update(deliverable=baseline['deliverable'], stop=baseline['stop'])
context = [baseline_ref(sid), *baseline['inputs'], ref(cp)]
save('inputs-handoff-G5-NATIVE-DELIVERY-round2-pending.json', {'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': runtime, 'context': context, 'reason': 'Current adopted and genuinely qualified native supervisor enables same-owner original011 implementation; original category, criteria, product writes and all later acceptance gates preserved.'})
print(json.dumps({'revision': state()['revision'], 'contract': ref(cp), 'packet': ref(packet), 'context': context, 'selected_count': len(selected)}))
