"""Prepare the same native owner's exact R12 handoff; no canonical write or wake."""
from team import *
import datetime
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2); stream.write('\n')
    return ref(path)

s = state(); o = s['orchestration']; a = o['assignments']['G5-NATIVE']; st = o['subtasks']['NATIVE-TRUST']
assert s['revision'] == 1235 and o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert a['state'] == 'completed' and a['round'] == st['round'] == 11
assert a['native_id'] == '/root/migration_manager_g5/native_trust'
runtime_verified = owner.verified_current(o, 'RUNTIME', s, ROOT, TASKDIR)
assert runtime_verified['result_id'] == 'G5-RESULT-RUNTIME-R8' and runtime_verified['round'] == 8
plan_path = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan = json.loads(plan_path.read_bytes()); units = {row['task_id']: row for row in plan['tasks']}
assert plan['revision'] == 408 and ref(plan_path)['sha256'] == '9c809d7903fdd8ff6069e3e5909eff7a7df2a8b2971f7c5b31f1c92f0a4e8320'
assert units['TASK-006']['status'] == 'completed' and units['TASK-007']['status'] == 'in_progress'
assert len(plan['requirements']) == 33 and len(plan['tasks']) == 34
assert units['TASK-007']['acceptance_criteria'] + units['TASK-008']['acceptance_criteria'] == st['baseline']['criteria'] and len(st['baseline']['criteria']) == 6
catalog_path = BASE / 'catalog-native-four-module-r12.json'
catalog = json.loads(catalog_path.read_bytes())
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
selected = next(row for row in catalog['valid_roles'] if row['name'] == 'physics-delivery-engineer')
assert all(selected[key] == a['role'][key] for key in ('agents_sha256', 'role_sha256'))
role = dict(a['role'], catalog=ref(catalog_path))
settings_ref = ref(BASE / 'native-four-module-r12-settings.json')
settings = json.loads((ROOT / settings_ref['path']).read_bytes())
assert settings['native_equality'] and settings['effective_model'] == 'gpt-6-astra' and settings['effective_effort'] == 'xhigh'
assert settings['retained_actual_completion'] == a['observations'][-1]
assert settings['current_native_only_roster']['result']['agents'] == [{'agent_name': a['native_id'], 'agent_status': 'completed'}]
assert settings['available_slots'] >= 1
awareness_ref = ref(BASE / 'native-four-module-r12-scoped-awareness.json')
awareness = json.loads((ROOT / awareness_ref['path']).read_bytes())
assert len(awareness) == 3 and all(row['returncode'] == 0 and row['result']['curator_awareness']['state'] == 'clear' for row in awareness)
own = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE'
pre = BASE / 'native-four-module-r12-preimages'; pre.mkdir()
runner = ROOT / 'tools/physics/run_confined.py'; raw = runner.read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'e720f6208c94694c849551772ace5b7cfdf476b65e247a3ae82c007e64d063fe'
with (pre / 'run_confined.py').open('xb') as stream: stream.write(raw)
old_path = b'control_records/physics/runtime-selection-dependency-v1.json'
old_hash = b'f627588b9b857a3a6444ced5261f87d929ddab958d42649959dacf75218bc525'
assert raw.count(old_path) == raw.count(old_hash) == 1
selection = ref('control_records/physics/runtime-selection-four-module-r7.json')
assert selection['sha256'] == 'b0cfa830185c29ed8dc1d610b144b0793acde29faea17a556075d7966e5e4bd3'
post = raw.replace(old_path, selection['path'].encode()).replace(old_hash, selection['sha256'].encode())
assert hashlib.sha256(post).hexdigest() == '0dba0538bdb50df4ba1aa1e88701f3bf259282caa74a764889bbf53be6141ceb'
change = dict(path='tools/physics/run_confined.py', preimage=ref(pre / 'run_confined.py'),
    preimage_sha256=hashlib.sha256(raw).hexdigest(), postimage_sha256=hashlib.sha256(post).hexdigest(),
    allowed_delta='Only NATIVE_SELECTION.path and NATIVE_SELECTION.sha256; every other byte, including decimal2000000000, unchanged.')
profiles = [ref(path) for path in sorted((ROOT / 'control_records/physics/native-profiles').glob('*.json'))]
preserved = keep('native-four-module-r12-preserved-profiles.json', dict(profiles=profiles,
    rule='Every prior profile remains exact. Create one current initial_qualification profile through the real API with the exact human-authorized2000000000 ceiling and unchanged other limits; no pilot-calibration claim.'))
upstream = []
for dependency in st['baseline']['dependencies']:
    current = owner.verified_current(o, dependency, s, ROOT, TASKDIR)
    upstream.extend(artifact_ref(identity) for identity in current['artifacts'])
    upstream.extend(current['inspection'])
current_observation = keep('native-four-module-r12-current-observation.json', dict(
    at=datetime.datetime.now(datetime.timezone.utc).isoformat(), task_revision=s['revision'],
    runtime_verification=runtime_verified, plan_revision=408, same_native=a['native_id'],
    canonical_state=a['state'], latest_canonical_observation=a['observations'][-1],
    role_pair_full_read='c2cd70', catalog=role['catalog'], native_settings=settings_ref,
    scoped_awareness=awareness_ref, available_slots=settings['available_slots'],
    actual_terminal='Fresh actual native-only list_agents reports the same R11 owner completed with both writers exit0 and no handles, alongside retained exact canonical terminal evidence.',
    settings_disposition='Global defaulthigh is distinct from actual unchanged root/G5/native gpt-6-astra/xhigh; same-native followup without overrides, actual post-wake check before substantive release.',
    full_scope='All33 requirements,34 units,nine papers,six logical Foundations functions and sealed stopped partials remain.'))
runtime_root = BASE.parent / 'work/G5-RUNTIME/four-module-adoption-v1'
names = ['tools/physics/formal_check.py', 'tools/physics/source_records.py', 'tools/physics/records_v2.py',
    'tools/physics/native_delivery.py', 'tools/physics/native_pdf.py', 'tools/physics/schema/formal-runtime-v1.json',
    'aether-flow-ontology/lean/Tools/Export.lean', 'tests/physics/test_native_formal_adapter.py',
    'tests/physics/test_formal_reader_reuse.py', 'control_records/physics/runtime-selection-dependency-v1.json',
    'tools/runtime/runtime-inputs.json', selection['path']]
names += [own + '/round11/' + name for name in ['result.json', 'result-leaf.json', 'guide.md', 'qualify.py',
    'check_current.py', 'boundary-qualification.json', 'import-qualification.json', 'final-outer-terminal.json']]
sources = [ref(path) for path in names] + [ref(runtime_root / name) for name in ['result.json', 'result-leaf.json',
    'installed-change-manifest.json', 'final-runtime-applicability.json', 'final-handoff-terminal.json',
    'apply-attempt1/observation.json', 'apply-outer-terminal.json', 'compatibility/observation.json',
    'compatibility-outer-terminal.json', 'final-applicability-outer-terminal.json']]
sources += [ref(BASE / name) for name in ['runtime-four-module-adoption-r8-final-manager-inspection.json',
    'runtime-four-module-adoption-r8-native-terminal-observation.json', 'runtime-r8-current-material-assessment.json',
    'runtime-round8-tracking-terminal.json', 'native-output-r11-final-manager-inspection.json',
    'native-output-r11-final-native-observation.json', 'export-ceiling-2000000000-human-authority.json']]
sources += [change['preimage'], preserved, current_observation, settings_ref, awareness_ref, *upstream]
sources = list({row['path']: {key: row[key] for key in ('path', 'sha256')} for row in sources}.values())
assert len(sources) < 200 and all((ROOT / row['path']).stat().st_size <= 250000 for row in sources)
assert all(row['path'] != 'tools/physics/run_confined.py' for row in sources)
original = (BASE / 'native-four-module-successor-r12-conditional-instructions.md').read_text()
paragraphs = original.split('\n\n'); assert paragraphs[0].startswith('This is conditional preparation only.')
paragraphs[0] = 'This is the actual SAME G5-NATIVE round12 material handoff after genuine RUNTIME R8 verification at Task1235, current five-target material assessment, completed original006 and active007 at Plan408. The original runtime owner is actually stopped. First continuation is required-reading only, then committed assignment.reads, current public admission and participant checkpoints, and a NEW substantive release before any runner edit, profile creation or native operation.'
instructions = '\n\n'.join(paragraphs)
ip = BASE / 'native-four-module-r12-instructions.md'
with ip.open('x') as stream: stream.write(instructions)
b = copy.deepcopy(st['baseline'])
b.update(objective='Adopt the exact verified four-module runtime selection in the native runner and renew genuinely affected boundary/import qualification under the human-authorized ceiling.',
    authority='Authorized full-plan local engineering implementation, exact human decimal2000000000 ceiling and actual current RUNTIME R8 verification; selection-reference-only runner mutation by the same owner.',
    deliverable='Exact runner reference successor, one genuine current initial_qualification profile, eight actual boundary and four import phases, complete six-criterion engineering result and stopped handoff.',
    rationale='Same originating physics delivery/systems engineer owns confined execution and exact provenance, without dependency provisioning or scientific acceptance.',
    implementation_required=True, writes=[own, 'tools/physics/run_confined.py', 'control_records/physics/native-profiles'],
    stop='Return complete immutable six-criterion engineering evidence and actual terminal handoff; stop every helper/writer. Separate downstream PDF/target/scientific/Foundations full-export and later plan gates remain.')
b['protected'] = list(dict.fromkeys([path for path in b['protected'] if path not in b['writes']] +
    [row['path'] for row in profiles] + ['tools/physics/formal_check.py', 'tools/physics/source_records.py',
    'tools/physics/records_v2.py', 'tools/physics/native_pdf.py', 'tests/physics/test_native_formal_adapter.py',
    'tests/physics/test_formal_reader_reuse.py', selection['path'], 'tools/runtime/runtime-inputs.json']))
policy = artifact_ref('G5-POLICY-NATIVE-TRUST')
contract = dict(task_id=TASK, execution_id=o['execution_id'], generation=5, assignment_id='G5-NATIVE',
    native_id=a['native_id'], subtask='NATIVE-TRUST', proposed_round=12, role=role, criteria=b['criteria'],
    requirements=b['requirements'], reads=b['reads'], writes=b['writes'], protected=b['protected'],
    sources=sources, policy=policy, current_observation=current_observation, installed_change=change,
    instructions_file=ref(ip), instructions=instructions,
    required_reads=['SOUL.md', 'ROLE.md', 'SPECS.md', 'README.md', role['agents_path'], role['role_path'],
        'Policies/physics-research.md', 'Policies/physics-publication.md', '.agents/skills/communication/SKILL.md',
        '.agents/skills/collaborate/SKILL.md'],
    native_limits=dict(total_seconds=300, observed_rss_bytes=4294967296, observed_processes=16,
        diagnostic_bytes=65536, staging_entries=4096, staging_output_bytes=2000000000,
        profile_purpose='initial_qualification', human_authority=ref(BASE / 'export-ceiling-2000000000-human-authority.json')),
    scope='Original generic engineering owner only. No sealed Foundations body, nested agent, Task/Plan/role/shared-memory mutation, Git mutation or external distribution.')
cp = keep('contract-G5-NATIVE-four-module-r12.json', contract); b['inputs'] = [policy, cp]
for key in ['category', 'criteria', 'requirements', 'dependencies', 'slots', 'reads']:
    assert b[key] == st['baseline'][key]
fit = copy.deepcopy(a['fit'])
for key in ['objective', 'writes', 'reads', 'deliverable', 'stop', 'rationale', 'authority']: fit[key] = b[key]
definition = dict(subtask_id='NATIVE-TRUST', baseline=b,
    reason='Current RUNTIME R8 is genuinely verified and original007 active. Adopt only its runner selection reference and renew actually affected qualification. Preserve all six original criteria, same owner, decimal2000000000 ceiling, all other limits and separate downstream scientific duties.')
owner.validate_event_data('subtask.revise', definition)
prepared = keep('native-four-module-r12-prepared.json', dict(contract=cp, definition=definition, fit=fit,
    role=role, sources=sources, instructions=ref(ip), current_observation=current_observation,
    prior_context=a['context'], mutable_input_replacement=dict(old=ref(runner), new=change['preimage']),
    canonical_mutations=0, native_wakes=0))
request = keep('native-four-module-r12-revise-request.json', dict(label='native-four-module-r12-revise',
    kind='subtask.revise', data=definition, summary='Freeze the same native owner current four-module successor, preserving the authorized ceiling and all six original criteria.',
    evidence=[cp['path'] + ' SHA256 ' + cp['sha256'], prepared['path'] + ' SHA256 ' + prepared['sha256']],
    current_summary='Original006 completed;007 active after actual four-module installation/runtime verification. Native boundary/import qualification is next; all33 requirements/34units/ninepapers and sealed Foundations remain.',
    next_step='Observe actual revision terminal, then nonwaking exact material input, committed assignment.inputs, same-native followup, actual settings verification, current reads/admission/checkpoints and NEW substantive release.'))
print(json.dumps(dict(contract=cp, prepared=prepared, request=request, sources=len(sources),
    preserved_profiles=len(profiles), runner_postimage=change['postimage_sha256'])), flush=True)
