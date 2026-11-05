"""Inspect the actual stopped R9 aggregate; retain the successful complete core check."""
from team import *


def read(r):
    assert ref(r['path']) == r, r
    return json.loads((ROOT/r['path']).read_bytes())


def keep(name, value):
    p = BASE/name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)


initial = ref(TASKDIR/'task.json')
assert initial['sha256'] == '8c6bc2dcdd60caaa0b26f130e66e2284889beb8571bc8dcef1b1fee7c7bca5cc'
s = state()
assert s['revision'] == 1529 and s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5
a = s['orchestration']['assignments']['G5-PROJECTOR-IMPL']
assert a['state'] == 'active' and a['round'] == 9
d = BASE.parent/'work/G5-PROJECTOR-IMPL/round9-final'
tr = ref(d/'terminal-handoff.json')
assert tr['sha256'] == '6fdd842efa40c7beb1b703c304cf7f54f54528334e852e99fc6e434c895f3a2e'
t = read(tr)
r = read(t['result'])
assert t['result']['sha256'] == '5110a801619857fc849c7a9a1435af75a0a56df9b277b77b59610cb1b7d3a73a'
cr = ref(BASE/'projector-final-reader-r9-core-inspection.json')
assert cr['sha256'] == 'e0ca28a21ee6a0bfdae25b02cbc5f6309916de611b0fe3d7725a6c26b30b1002'
core = read(cr)
rawcore = read(core['result_core'])
assert r['result_core'] == core['result_core']
assert {k:r[k] for k in rawcore if k != 'status'} == {k:v for k,v in rawcore.items() if k != 'status'}
assert r['status'] == 'all_original009_current_criteria_evidenced_pending_manager_verification'
assert core['status'] == 'passed_core_evidence_pending_separate_final_owner_terminal'
assert r['task_revision'] == 1529 and r['owner'] == t['owner']
assert r['owner']['binding']['actor'] == a['native_id'] == t['native_id']
assert r['owner']['baseline'] == a['baseline']
assert r['acceptance'] == t['acceptance'] == a['acceptance_id'] == 'G5-ACCEPTANCE-PROJECTOR-R9'
assert (ROOT/r['owner']['admission']['path']).read_bytes() == (TASKDIR/'task.json').read_bytes()
assert r['criteria'] == core['criteria']
assert [x['criterion'] for x in r['criteria']] == s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
for key in ['contract','release','synthesis','positive_formal','final_positive','negatives','restoration','resources','lineage','actual_operation_terminals','memory_completion']:
    assert t[key] == r[key], key
assert r['new_native_runs'] == t['new_native_runs'] == 0
assert r['native_associations'] == t['retained_native_associations'] == 12
assert r['publish_check_calls'] == 3 and r['explicit_validate_record_calls'] == 1
assert r['temporary_mutations_and_restorations'] == t['actual_temporary_mutations_and_restorations'] == 4
assert r['native_and_process_entry_attempts'] == []
assert r['all_owned_operations_terminal'] and r['writes_stop_after_packet']
for key in ['remaining_helpers','remaining_native_processes']:
    assert r[key] == t[key] == []
assert not r['canonical_mutations'] and not t['canonical_mutations']
assert not t['nested_agents'] and not t['external_distribution'] and not t['whole_plan_complete']
assert r['scientific_records_authored'] == t['scientific_records_authored'] == 0
assert r['unexpected_current_failures'] == []
assert r['original_native_history_preserved'] and r['original_positive_stage_preserved'] and r['original_reader_failures_preserved']
terminal_ref = ref(BASE/'projector-final-reader-r9-terminal-observation.json')
terminal = read(terminal_ref)
assert terminal['handoff'] == tr and terminal['result'] == t['result'] and terminal['all_owned_handles_stopped']
row, = terminal['actual_receipt']['result']['agents']
assert row['agent_name'] == t['native_id'] and isinstance(row['agent_status']['completed'], str)
writer_ref = ref(t['actual_final_writer_return'])
writer = read(writer_ref)
assert writer['exit_code'] == 0 and writer['chunk_id'] == 'dbb386' and not writer.get('session_id')
assert terminal['owner_observed_final_writer_exit']['record'] == writer_ref
emitted = json.loads(writer['output'])
assert emitted['result'] == t['result'] and emitted['terminal_handoff'] == tr and emitted['memory_completion'] == t['memory_completion']
assert emitted['new_native_runs'] == 0 and emitted['retained_native_associations'] == 12 and emitted['remaining_helpers'] == []
assert len(t['actual_operation_terminals']) == 7
for summary in t['actual_operation_terminals']:
    actual = read(summary['complete_tool_returns'])
    assert isinstance(actual, list) and actual[0]['session_id'] == summary['session_id']
    assert actual[-1]['chunk_id'] == summary['actual_terminal_chunk'] and actual[-1]['exit_code'] == summary['exit_code'] == 0
    assert not actual[-1].get('session_id')
assert len(r['checkpoints']) == 4 and len(r['actual_checkpoint_content']) == 12
flat = []
for cpref in r['checkpoints']:
    cp = read(cpref)
    for coverage in cp['coverage'].values():
        assert coverage['remaining'] == 0 and coverage['returned'] == 0 and coverage['pages'] == 1
    flat.extend(cp['children'])
assert flat == [x['actual_command_envelope'] for x in r['actual_checkpoint_content']]
for item in r['actual_checkpoint_content']:
    envelope = read(item['actual_command_envelope'])
    assert envelope['exit_code'] == 0 and envelope['stderr'] == ''
    value = json.loads(envelope['stdout'])
    assert value == item['decoded_actual_stdout'] and value['remaining'] == 0
    assert not value.get('items') and not value.get('requests')
assert r['required_message_receipts'] == r['shared_posts'] == []
memory = read(r['memory_completion'])
assert memory['status'] == 'no_new_distinct_durable_finding'
for before in r['before_use']:
    read(before)

# Reuse the just-completed exact full inventory; only newly added terminal/aggregate refs are rehashed.
inventory = read(core['reference_inventory'])
assert inventory['count'] == core['reference_count'] == 898
assert inventory['bytes'] == core['reference_bytes'] == 4756260494
reused = {(x['reference']['path'],x['reference']['sha256']) for x in inventory['references']}
fresh = {}


def walk(value):
    if isinstance(value, dict):
        if set(value) == {'path','sha256'}:
            key = (value['path'],value['sha256'])
            if key not in reused and key not in fresh:
                assert ref(value['path']) == value, value
                fresh[key] = value
        else:
            for child in value.values():
                walk(child)
    elif isinstance(value, list):
        for child in value:
            walk(child)


prior_ref = ref(BASE/'projector-IMPL-final-reader-round9-manager-start-interface-checkpoint.json')
prior = read(prior_ref)
base = prior['actual_children'][0]['argv'][:-5]
assert base[-2:] == ['--policy-sha256','bb0e769ec19cf202f7fed9f5f743a6a0904f786e9e279954d356a36c34e3b8cb']
all_items, pages, returns = [], [], []
offset = 0
while True:
    argv = base + ['digest','--items','20','--offset',str(offset)]
    actual = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True)
    returns.append(keep('projector-final-reader-r9-manager-digest-return-'+str(offset)+'.json',
                        {'argv':argv,'exit_code':actual.returncode,'stdout':actual.stdout,'stderr':actual.stderr}))
    assert actual.returncode == 0 and actual.stderr == ''
    page = json.loads(actual.stdout)
    pages.append(keep('projector-final-reader-r9-manager-digest-page-'+str(offset)+'.json',page))
    all_items.extend(page['items'])
    if page['remaining'] == 0:
        break
    assert page['returned'] > 0 and len(pages) < 100
    offset += page['returned']
assert len(all_items) == page['total']
assert [(x['message'],x['source']) for x in all_items] == [(x['message'],x['source']) for x in prior['items']]
assert len(all_items) == 1 and all_items[0]['message']['message_id'] == 'MANAGER-G5.projector_r4_timing_disposition'
digest = dict(page, items=all_items, returned=len(all_items), offset=0, remaining=0, pages=pages)
dr = keep('projector-final-reader-r9-manager-digest.json',digest)
pending_payload = read(ref(BASE/'projector-reader-r9-integrated-rb-manager-pending-corrected-payload.json'))
assert pending_payload == {'recipient':'MANAGER-G5'}
argv = base + ['pending','--payload-file',str((BASE/'projector-reader-r9-integrated-rb-manager-pending-corrected-payload.json').relative_to(ROOT))]
actual = subprocess.run(argv,cwd=ROOT,capture_output=True,text=True)
pending_return = keep('projector-final-reader-r9-manager-pending-return.json',{'argv':argv,'exit_code':actual.returncode,'stdout':actual.stdout,'stderr':actual.stderr})
assert actual.returncode == 0 and actual.stderr == ''
pending = json.loads(actual.stdout)
assert pending['remaining'] == 0 and pending['requests'] == []
resources = read(r['resources'])
summary = ('All twelve retained R8 native associations remain applicable under exact Native R12 initial_qualification purpose and unchanged 2,000,000,000-byte output / 300-second / 4,294,967,296-byte sampled RSS limits. '
           'Observed maxima across three cases are 83.857189 seconds, 3,332,292,608 sampled RSS bytes, 264,724,377 output bytes, and 8,019,901 bytes per raw line under 8,388,608. '
           'The current four real public calls took 199.278589, 130.503370, 116.870016 and 192.730181 seconds; their separate process-lifetime high-water readings reached at most 1,297,743,872 bytes. '
           'These are current reader measurements, not new native measurements or whole-wrapper deadlines. Finite exact-workload judgment is sufficient with all existing protections; no new pilot_calibrated profile or universal future guarantee.')
out = {k:core[k] for k in ['task_revision','task_snapshot','criteria','native_association_count','new_native_operations','qualification_reruns','native_applicability_complete','current_pure_acceptance_observed','actual_same_file_mutation_restoration_observed','resource_association_count','resource_limits_preserved','measured_workload_resource_judgment','current_public_measurements','prior_files','protected_refs','manager_native_or_semantic_reruns']}
out.update(status='passed', handoff=tr,result=t['result'],terminal=terminal_ref,core_inspection=cr,
           core_actual_terminal=ref(BASE/'projector-final-reader-r9-core-inspection-terminal.json'),
           final_RB_inspection=ref(BASE/'projector-final-RB-reader-round9-manager-inspection.json'),
           senior_inspection=ref(BASE/'projector-senior-reader-r9-final-inspection.json'),
           senior_assessment=ref(BASE/'projector-senior-reader-r9-final-manager-assessment.json'),
           current_board_digest=dr,digest_actual_returns=returns,pending_actual_return=pending_return,
           resource_observation_summary=summary,
           semantic_scope='Retained exact successful core inspection supplies complete current positive, both causal errors, same-file restoration, genuine scientific/nonvacuity leaves and twelve native association checks. Actual final aggregate equals every core field except its final status. No repeated native or public acceptance call.',
           terminal_scope='Actual seven original session terminals, separate final writer exit, all twelve checkpoint child outputs, exact final return and current same-native completed observation inspected. No owner session consumed.',
           discussion_disposition='Only the unchanged attributable historical R4 timing item and its two original targets remain. Existing exact SEN and manager dispositions are retained; final current verification assessment follows the real verification event. No pristine-context claim.',
           memory_completion='No distinct new durable finding from this successful exact renewal. Existing operational/schema corrections and scientific limitations remain in their original records. No new shared-memory publication or frozen-input mutation.',
           limitations=r['limits'],remaining_scope='Affected scientific Pilot/shared-edition/Research/corpus/Foundations and all remaining 33-requirement/34-unit/nine-paper scope; original015 active.')
for value in [tr,t,t['result'],r,cr,terminal_ref,terminal,writer_ref,memory,prior_ref,dr,digest,returns,pages,pending_return,out]:
    walk(value)
out['reference_check']={'reused_exact_core_refs':len(reused),'fresh_additional_refs':len(fresh),'mismatches':[],'core_inventory':core['reference_inventory']}
out['checked_additional_refs']=list(fresh.values())
assert ref(TASKDIR/'task.json') == initial and state() == s
result = keep('projector-final-reader-r9-manager-inspection.json',out)
print(json.dumps({'status':'passed','inspection':result,'reused_core_refs':len(reused),'fresh_refs':len(fresh),'checkpoint_children':12,'operation_terminals':7,'manager_native_or_semantic_reruns':0}),flush=True)
