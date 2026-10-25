"""Inspect actual R12 admission/checkpoints and seal a new bounded work release."""
from team import *
import datetime
import collections

def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2); stream.write('\n')
    return ref(path)

work = BASE.parent / 'work/G5-NATIVE/round12'
s = state(); a = s['orchestration']['assignments']['G5-NATIVE']
assert s['revision'] == 1238 and a['round'] == 12 and a['state'] == 'active'
assert a['native_id'] == '/root/migration_manager_g5/native_trust'
contract_path = BASE / 'contract-G5-NATIVE-four-module-r12.json'
assert ref(contract_path)['sha256'] == 'f14988ed8b78e97f157dbafe3af912389b639c87c6b3b4cef0f38ae22409d9eb'
contract = json.loads(contract_path.read_bytes())
public = json.loads((work / 'public-admission.json').read_bytes())
summary = json.loads((work / 'checkpoint-summary.json').read_bytes())
outer = json.loads((work / 'checkpoint-outer-terminal.json').read_bytes())
tool_results = json.loads((work / 'checkpoint-tool-results.json').read_bytes())
assert ref(work / 'public-admission.json')['sha256'] == '4db5d3615e3abded1a6a4f9e489072f864f32a682050e29d11ef86e5b2efab2c'
assert ref(work / 'checkpoint-summary.json')['sha256'] == 'caf0b2b29727234b96632d4ef52be5d77c60709327d52b8873d9d679b0f96a47'
assert ref(work / 'checkpoint-outer-terminal.json')['sha256'] == '5dfb7a6dda4a91ea866431493444cbd6219358a6efb9944833c2cc366fcca243'
assert public['status'] == 'passed' and public['task_revision'] == summary['task_revision'] == outer['task_revision'] == 1238
assert public['binding'] == outer['binding']
assert public['binding']['actor'] == a['native_id'] and public['binding']['assignment'] == 'G5-NATIVE'
assert public['public_admitted_scope'] == str(work.parent.relative_to(ROOT))
assert public['raw_copy_is_admission'] is False and outer['raw_copy_is_admission'] is False
raw_task = (TASKDIR / 'task.json').read_bytes()
assert raw_task == (ROOT / public['public_snapshot']['path']).read_bytes()
assert raw_task == (ROOT / public['raw_integrity_copy']['path']).read_bytes()
assert json.loads(raw_task) == json.loads((ROOT / public['public_task_record']['path']).read_bytes())
assert public['provider']['profile'] == 'current'
assert summary['status'] == 'checkpoint_only_complete' and summary['stable_task_bytes'] is True
assert summary['native_calls'] == summary['source_changes'] == summary['profiles_created'] == 0
assert summary['substantive_work_performed'] is False
assert outer['actual_outer_exit'] == 0 and outer['actual_session_id'] == 10494
assert outer['actual_terminal_chunk'] == '35112a' and outer['actual_writer_pid'] == 96828
assert tool_results['results'][-1]['chunk_id'] == '35112a' and tool_results['results'][-1]['exit_code'] == 0
assert tool_results['results'][-1].get('session_id') is None
assert outer['receipt_writer_pid'] == 96885 and outer['helper_count'] == 11
assert outer['pending_remaining'] == outer['unread'] == 0 and outer['visible_messages'] == 29
assert outer['all_helpers_returned_zero_and_reaped'] is True and outer['new_read_receipts_needed'] is False
assert outer['named_pid_observation']['returncode'] == 1 and outer['named_pid_observation']['stdout'] == ''
prior = json.loads((work.parent / 'round11/final-checkpoint.json').read_bytes())
prior_items = [item for page in prior['pages'] for item in json.loads(page['stdout'])['items']]
helpers, sources = [], []
for row in summary['digests']:
    d = json.loads((ROOT / row['reference']['path']).read_bytes())
    assert d['remaining'] == 0 and d['returned'] == 29 and d['unread_peer'] == []
    assert d['exact_sources_match_retained_round11'] is True
    items = [item for page in d['pages'] for item in json.loads(page['stdout'])['items']]
    assert [item['source'] for item in items] == [item['source'] for item in prior_items]
    assert all(item['reported_reading'] or item['message']['assignment'] == 'G5-NATIVE' for item in items)
    for page in d['pages']:
        assert page['returncode'] == 0 and page['terminal_reaped'] is True and page['stderr'] == ''
        assert page['argv'][page['argv'].index('--assignment') + 1] == 'G5-NATIVE'
        assert page['argv'][page['argv'].index('--actor') + 1] == a['native_id']
    helpers.extend(d['pages']); sources.extend(item['source'] for item in items)
pending = json.loads((ROOT / summary['pending']['path']).read_bytes())
assert pending['returncode'] == 0 and pending['terminal_reaped'] is True and pending['stderr'] == ''
assert json.loads(pending['stdout']) == summary['pending_result']
assert summary['pending_result']['remaining'] == 0 and summary['pending_result']['requests'] == []
helpers.append(pending); assert len(helpers) == 11
references = {}
def collect(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
            references[(value['path'], value['sha256'])] = {key: value[key] for key in ('path', 'sha256')}
        for item in value.values(): collect(item)
    elif isinstance(value, list):
        for item in value: collect(item)
for value in [public, summary, outer, sources]: collect(value)
for name in ['public-admission.json', 'checkpoint-summary.json', 'checkpoint-outer-terminal.json',
             'checkpoint-tool-results.json', 'checkpoints.py', 'read-acknowledgement.json']:
    collect(ref(work / name))
collect(ref(contract_path)); collect(ref(BASE / 'native-four-module-r12-read-inspection.json'))
collect(ref(BASE / 'native-four-module-r12-post-followup-settings.json'))
total = 0
for binding in references.values():
    assert ref(ROOT / binding['path']) == binding, binding['path']
    total += (ROOT / binding['path']).stat().st_size
assert (ROOT / 'tools/physics/run_confined.py').read_bytes() == (ROOT / contract['installed_change']['preimage']['path']).read_bytes()
for binding in json.loads((BASE / 'native-four-module-r12-preserved-profiles.json').read_bytes())['profiles']:
    assert ref(ROOT / binding['path']) == binding
inspection = keep('native-four-module-r12-admission-inspection.json', dict(status='passed',
    task_revision=1238, task_sha256=hashlib.sha256(raw_task).hexdigest(), contract=ref(contract_path),
    public_admission=ref(work / 'public-admission.json'), supported_snapshot=public['public_snapshot'],
    raw_copy_is_admission=False, public_task_return=public['public_task_record'],
    checkpoints=ref(work / 'checkpoint-summary.json'), actual_outer_terminal=ref(work / 'checkpoint-outer-terminal.json'),
    outer_exit=0, actual_outer_chunk='35112a', receipt_writer_observation=dict(pid=96885, actual_chunk='9391ac', exit_code=0,
        source='Actual terminal separately relayed by the same native owner; receipt file did not self-certify its own exit.'),
    helper_count=11, all_helper_returns_zero_and_reaped=True, current_message_count=29,
    retained_sources_exact=True, unread_peers=0, pending=0, references=list(references.values()),
    reference_count=len(references), reference_bytes=total, mismatches=[],
    substantive_reads=['Full public-admission, summary, outer record and checkpoint driver read at73097f/90648d; exact actual tool terminal/page return fields inspected; full current source-version equality checked against retained final checkpoint.'],
    limits='No duplicate notice reading/receipt or native validation; shared-message content remains exact retained history, not new scientific evidence. Later candidate-revision/final checkpoints remain mandatory.'))
release = keep('native-four-module-r12-work-release.json', dict(schema_version=1,
    status='new_substantive_release', task_id=TASK, execution_id='EXEC-LEAN-TYPST-20261010', generation=5,
    task_revision=1238, task_sha256=hashlib.sha256(raw_task).hexdigest(), assignment_id='G5-NATIVE',
    native_id=a['native_id'], round=12, baseline=a['baseline'], contract=ref(contract_path),
    material_packet=ref(BASE / 'native-four-module-r12-material-inputs.json'),
    read_acknowledgement=ref(work / 'read-acknowledgement.json'),
    committed_read_terminal=dict(session_id=84985, actual_chunk='600cbd', exit_code=0,
        execution=ref(BASE / 'native-reader-stage-native-four-module-r12-reads-execution.json')),
    current_admission=public['public_snapshot'], admission_inspection=inspection,
    current_settings=ref(BASE / 'native-four-module-r12-post-followup-settings.json'),
    current_provider_bindings=ref(BASE / 'native-four-module-r12-provider-binding-inspection.json'),
    criteria=contract['criteria'], writes=contract['writes'], protected=contract['protected'],
    installed_change=contract['installed_change'], native_limits=contract['native_limits'],
    instructions='Proceed with the exact current R12 contract. Before the two-field runner edit, take the candidate-revision checkpoint, verify the exact live preimage/current grant and save the exact proposed diff. Only the specified selection path/hash may change; require expected runner postimage0dba0538bdb50df4ba1aa1e88701f3bf259282caa74a764889bbf53be6141ceb and preserve every other byte, including decimal2000000000. Create the current initial_qualification profile with its real human authority and unchanged other limits. Perform the genuinely affected eight boundary observations and four import phases with the actual public producers, then pure current readers and actual old-profile/qualification-only refusals. Keep complete declarations, expressions, universes, transitive axiom/dependency coverage and existing trust limits. Reuse exact unchanged recipes/evidence only where real currentness permits. Report concrete installation and qualification milestones separately, preserve all actual failures/terminals, and return a complete six-criterion immutable handoff with stopped writers. No further root acknowledgement is required; any actual unexpected drift/refusal or needed wider source change returns to the manager before scope expansion.',
    separate_remaining='Original Foundations representative previously blocked COMPLETE export under lawful refreshed inputs; separate PDF/target/scientific owners and every later original unit. All33 requirements/34units/ninepapers and six logical Foundations functions remain; partial candidates stay sealed.',
    issued_at=datetime.datetime.now(datetime.timezone.utc).isoformat()))
assert (TASKDIR / 'task.json').read_bytes() == raw_task
print(json.dumps(dict(inspection=inspection, release=release, references=len(references), bytes=total,
    task_revision=1238, native_calls=0, canonical_mutations=0)), flush=True)
