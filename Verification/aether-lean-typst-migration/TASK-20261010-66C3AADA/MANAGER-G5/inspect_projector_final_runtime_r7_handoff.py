"""Final stopped-handoff inspection, reusing the just-completed exact core check."""
from team import *

s = state()
assert s['revision'] == 1153 and s['orchestration']['writer'] == '/root/migration_manager_g5'
w = ROOT / 'Verification/aether-lean-typst-migration' / TASK / 'work/G5-PROJECTOR-IMPL/round7-final'
tr = ref(w / 'terminal-handoff.json')
assert tr['sha256'] == '356e86034477eef7a80b1a40d82f5e785c5e1d949875b5390ed9534fcd4979c6'
t = json.loads((ROOT / tr['path']).read_bytes())
cr = ref(BASE / 'projector-final-runtime-r7-core-inspection.json')
assert cr['sha256'] == '536302d49764fb7077aeee55e0798159011d13f40eaefabb526f72c242ab0cf4'
core = json.loads((ROOT / cr['path']).read_bytes())
assert t['result'] == core['result'] and t['criteria'] == core['criteria']
r = json.loads((ROOT / t['result']['path']).read_bytes())
assert t['criteria'] == r['criteria']
terminal_ref = ref(BASE / 'projector-final-runtime-r7-terminal-observation.json')
terminal = json.loads((ROOT / terminal_ref['path']).read_bytes())
assert terminal['handoff'] == tr and terminal['all_owned_handles_stopped']
assert terminal['owner_observed_final_writer_exit']['chunk_id'] == '048e88'
assert terminal['owner_observed_final_writer_exit']['exit_code'] == 0
rows = terminal['actual_receipt']['result']['agents']
row = next(x for x in rows if x['agent_name'] == t['native_id'])
assert isinstance(row['agent_status'], dict) and 'completed' in row['agent_status']
assert t['stop']['all_owned_native_processes_terminal'] and t['stop']['all_owned_helper_sessions_terminal']
assert t['stop']['active_handles'] == [] and t['stop']['all_work_and_writes_stop_after_this_packet']
assert not any(t['prohibited_actions_taken'].values())
assert not t['unexpected_substantive_failures'] and not t['pure_acceptance']['forbidden_entry_attempts']
assert t['positive_formal'] == r['positive_formal'] and t['final_positive_reopen'] == r['final_positive_reopen']
assert t['scientific_review'] == r['independent_scientific_review']
assert t['nonvacuity_review'] == r['independent_nonvacuity_review']
assert t['negatives'] == r['negatives'] and t['resources'] == r['resources']
assert t['preservation']['evidence'] == r['restoration_and_preservation']
assert t['collaboration']['checkpoints'] == r['checkpoints']
assert t['owner'] == r['owner'] and t['task_revision_during_final_work'] == 1153
assert (ROOT / t['owner']['admission']['path']).read_bytes() == (TASKDIR / 'task.json').read_bytes()
for name in ['final_producer', 'final_admission_checkpoints']:
    record = t['actual_terminals'][name]
    returns = json.loads((ROOT / record['complete_returns']['path']).read_bytes())
    assert returns[0]['session_id'] == record['session_id']
    assert returns[-1]['chunk_id'] == record['terminal_chunk']
    assert returns[-1]['exit_code'] == record['exit_code'] == 0 and not returns[-1].get('session_id')
    emitted = [json.loads(line) for x in returns for line in x['output'].splitlines() if line.strip()]
    children = [x for x in emitted if 'command' in x]
    assert len(children) == 6
    for child in children:
        envelope = json.loads((ROOT / child['reference']['path']).read_bytes())
        assert all(child[k] == envelope[k] for k in envelope)
        assert envelope['exit_code'] == 0 and envelope['stderr'] == ''
        value = json.loads(envelope['stdout'])
        assert value['remaining'] == 0 and not value.get('items') and not value.get('requests')
    if name == 'final_producer':
        assert len(returns) == 34 and emitted[-1] == {'status': 'passed', 'result': t['result']}
assert t['actual_negative_errors'] == ['formal_unapproved_axiom', 'formal_dependency_semantics_changed']
assert t['negative_gate_states'] == [{'axiom-audit': 'failed', 'target-match': 'passed'},
                                      {'axiom-audit': 'passed', 'target-match': 'failed'}]
assert not t['all_negative_records_accepted']
assert (ROOT / t['final_temporary']['path']).read_bytes() == (ROOT / t['canonical_source']['path']).read_bytes()
sequence = json.loads((ROOT / t['temporal_source_sequence']['path']).read_bytes())
assert sequence['same_temporary_path'] == t['final_temporary']['path']
assert [x['step'] for x in sequence['observations']] == list(range(1, 7))


def keep(name, value):
    p = BASE / name
    with p.open('x') as out:
        json.dump(value, out, indent=2)
        out.write('\n')
    return ref(p)


policy = artifact_ref('G5-POLICY-PROJECTOR')
argv = [PYTHON, '-B', '.agents/skills/collaborate/scripts/collaborate.py', '--project-root', str(ROOT),
        '--task-path', str((TASKDIR / 'task.json').relative_to(ROOT)), '--assignment', 'MANAGER-G5',
        '--actor', '/root/migration_manager_g5', '--execution', 'EXEC-LEAN-TYPST-20261010',
        '--generation', '5', '--policy-path', policy['path'], '--policy-sha256', policy['sha256'],
        'digest', '--items', '20']
actual = subprocess.run(argv, capture_output=True, text=True)
digest_return = keep('projector-final-runtime-r7-manager-digest-return.json', {
    'command': argv, 'exit_code': actual.returncode, 'stdout': actual.stdout, 'stderr': actual.stderr})
assert actual.returncode == 0 and not actual.stderr
digest = json.loads(actual.stdout)
assert digest['remaining'] == 0 and digest['total'] == len(digest['items']) == 1
prior = json.loads((BASE / 'projector-senior-runtime-r7-manager-final-digest.json').read_bytes())
assert [(x['message'], x['source']) for x in digest['items']] == [(x['message'], x['source']) for x in prior['items']]
assert digest['items'][0]['message']['message_id'] == 'MANAGER-G5.projector_r4_timing_disposition'
dr = keep('projector-final-runtime-r7-manager-digest.json', digest)
reused = {(x['path'], x['sha256']): x for x in core['checked_refs']}
fresh = {}


def walk(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            key = (value['path'], value['sha256'])
            if key not in fresh and key not in reused:
                assert ref(value['path']) == value, value
                fresh[key] = value
        else:
            for item in value.values():
                walk(item)
    elif isinstance(value, list):
        for item in value:
            walk(item)


for value in [tr, t, terminal_ref, terminal, cr, sequence, dr, digest, digest_return]:
    walk(value)
out = {'status': 'passed', 'task_revision': 1153, 'task_snapshot': t['owner']['admission'],
       'handoff': tr, 'result': t['result'], 'terminal': terminal_ref, 'core_inspection': cr,
       'core_actual_terminal': ref(BASE / 'projector-final-runtime-r7-core-inspection-terminal.json'),
       'final_RB_inspection': ref(BASE / 'projector-final-RB-runtime-round7-manager-inspection.json'),
       'senior_inspection': ref(BASE / 'projector-senior-runtime-r7-final-inspection.json'),
       'senior_assessment': ref(BASE / 'projector-senior-runtime-r7-final-manager-assessment.json'),
       'current_board_digest': dr, 'digest_actual_return': digest_return, 'criteria': t['criteria'],
       'semantic_scope': 'Full sealed driver, actual result/positive record/both error tracebacks/temporal restorations/final positive and complete twelve-operation resource report were read. Exact current two identities and genuine separate scientific/nonvacuity review retain original scientific limits. Core inspection checked527refs/3121542996bytes without a semantic/native rerun.',
       'terminal_scope': 'Full final aggregate1ffef8 and temporal/memory/provenance records048719 read; all34 actual producer returns and checkpoint command outputs inspected. Producer22691/6d55ee and separate final writer048e88 exit0; direct original native completed. Actual sealed result assembly and terminal-phase elapsed values are attributed separately in the terminal observation.',
       'discussion_disposition': 'Same exact historical R4 timing item/version/source/targets as accepted R7 senior; deviation remains attributable with no new initial-independence claim. Final verification assessment uses the supported current verification after its actual event.',
       'reference_check': {'fresh_additional_refs': len(fresh), 'fresh_bytes': sum((ROOT / x['path']).stat().st_size for x in fresh.values()), 'reused_exact_core_refs': len(reused), 'core_inspection_sha256': cr['sha256'], 'mismatches': []},
       'checked_additional_refs': list(fresh.values()), 'manager_native_or_semantic_reruns': 0,
       'limitations': r['limits'], 'remaining_scope': t['remaining'],
       'memory_completion': 'No distinct new durable lesson from this successful exact current renewal. Original operational failures/corrections and pending proposals remain preserved; no shared memory publication or frozen-input mutation. Full Task completion checkpoint remains separate.'}
for key in ['core_actual_terminal', 'final_RB_inspection', 'senior_inspection', 'senior_assessment']:
    assert ref(out[key]['path']) == out[key]
assert state()['revision'] == 1153
p = keep('projector-final-runtime-r7-manager-inspection.json', out)
print(json.dumps({'inspection': p, 'terminal': terminal_ref, 'digest': dr,
                  'additional_refs': len(fresh), 'reused_core_refs': len(reused)}), flush=True)
