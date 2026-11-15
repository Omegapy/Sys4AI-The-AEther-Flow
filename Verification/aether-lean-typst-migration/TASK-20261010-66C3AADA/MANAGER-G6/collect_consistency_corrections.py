"""Register exact stopped Consistency manuscript corrections and retained proof."""

from functools import partial
import sys

from collect_consistency_candidates import inspect_claims, run_reference
from collect_dynamics_candidates import process_identities
from collect_dynamics_corrections import collect
from collect_geometry_reviews import references
from dynamics_solver_admission import aid, contract
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_consistency import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, ROOT, TASK, artifact, read, ref


def inspect(task, fixed, actions, *, scope_id=SID, unit='TASK-018', paused_checkpoint=None, paper_content=None):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from native_delivery import _record
    from records_v2 import span
    from run_confined import native_processes
    from source_records import retained_scope

    current_task, current_plan = ref(TASK), ref(PLAN)
    saved = None
    if paused_checkpoint:
        pause = load(paused_checkpoint)
        assert pause['canonical_pause_complete'] and pause['plan']['selected_unit'] == unit
        assert pause['authority']['generation'] == task['orchestration']['generation']
        assert pause['authority']['canonical_writer'] == ACTOR and task['revision'] > pause['task']['revision']
        saved = pause['closure_note']
        boundary = load(load(pause['settlement'])['stopped'])
        head, plan = boundary['task'], boundary['plan']
        assert saved['admitted_revision'] == fixed == load(saved['admitted_task'])['revision']
        assert (head['sha256'], plan['sha256']) == (saved['admitted_task']['sha256'], saved['admitted_plan']['sha256'])
        assert task['orchestration']['subtasks'][scope_id]['digest'] == saved['baseline']['sha256']
    else:
        assert task['revision'] == fixed
        head, plan = current_task, current_plan
    o = task['orchestration']
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    live = native_processes()
    corrections = {}
    for slot in actions:
        details = load(contract(slot, scope_id))
        status = statuses.get(details['native_id'])
        if not paused_checkpoint or status is not None:
            assert set(status) == {'completed'}
        a = o['assignments'][aid(slot, scope_id)]
        assert a['state'] == ('completed' if saved else 'active') and a['native_id'] == details['native_id']
        release_ref = ref(ROOT / details['release_directory'] / f'{scope_id.lower()}-mapped-correction-release-r{fixed}.json')
        release = load(release_ref)
        packet = load(release['packet'])
        handoff_ref = ref(release['handoff'])
        h = load(handoff_ref)
        if saved:
            assert saved['candidate_status'][slot] == 'sealed_correction'
            prior_stop = saved['stopped_solvers'][slot]
            assert (prior_stop['release'], prior_stop['handoff'], prior_stop['terminal']) == (release_ref, handoff_ref, h['terminal'])
        assert release['task'] == h['task'] == head and release['plan'] == h['plan'] == plan
        assert h['status'] == 'sealed_and_stopped' and h['release'] == release_ref and h['packet'] == release['packet']
        assert h['binding'] == release['binding'] and h['supersedes'] == packet['supersedes']
        assert h['originating_candidate'] == packet['candidate'] == artifact(task, o['candidates'][packet['supersedes']]['artifact_id'])
        scope = ROOT / details['work']
        assert h['retained_admission']['sha256'] == head['sha256']
        assert retained_scope(h['binding'], h['retained_admission']) == scope
        previous = load(packet['candidate'])
        assert h['formal_module_pairs'] == packet['retained_formal_evidence'] == previous['formal_module_pairs']
        assert h['public_formal_acceptance'] == 'unverified' and h['source_to_GR_recovery'] is False
        common = load(details['common_packet'])
        paper = load(common['paper_packet'])
        assert {k: h['counts'][k] for k in common['counts']} == common['counts']
        native_source = paper['native_entrypoint']
        selected, former = h['selected_sources'], previous['selected_sources']
        assert set(selected) == set(former) == set(paper['proposed_exclusive_writes'])
        source = selected[native_source]['source']
        assert former[native_source]['source'] == packet['source_preimage']
        assert all(item['preimage'] == {'state': 'absent'} for item in selected.values())
        changed = sorted(path for path in selected if selected[path] != former[path])
        if paper_content is None:
            assert changed == [native_source] and source != packet['source_preimage']
        else:
            assert load(h['source_delta']) == {
                'previous_sources': former, 'selected_sources': selected, 'changed_destinations': changed,
                'retained_draft': None if changed else previous['current_draft']['record'],
            }
            assert all(selected[path]['source']['sha256'] != former[path]['source']['sha256'] for path in changed)
            assert 'shared_source_checks' in h
        if 'shared_source_checks' in h:
            checks = load(h['shared_source_checks'])
            expected_checks = {row['id'] for row in packet['shared_source_obligations']}
            assert len(checks['checks']) == len(expected_checks) and {row['id'] for row in checks['checks']} == expected_checks
            assert checks['source'] == source and checks['draft'] == h['current_draft']['record']
            if scope_id != SID:
                assert all(row['outcome'] in ('passed', 'not_applicable') and row['evidence'] for row in checks['checks'])
            if paper_content is not None:
                for check in checks['checks']:
                    for leaf in references(check):
                        read(leaf)
                    for extent in check['native_source_spans']:
                        span(extent)
        if packet['evidence_scope'].endswith('/mapped-correction-v3'):
            assert 'shared_source_checks' in h
        selected_refs = [selected[path]['source'] for path in changed]
        for ref_ in (*selected_refs, h['source_delta'], h['claim_dispositions']):
            assert (ROOT / ref_['path']).is_relative_to(ROOT / packet['evidence_scope'])
            read(ref_)
        inspect_claims(h, paper, unit=unit)
        if paper_content is not None:
            _, omissions = paper_content(h, common)
            assert not omissions
        checkpoints = h['board_checkpoints']
        assert {'before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'} <= set(checkpoints)
        for value in checkpoints.values():
            board = load(value) if set(value) == {'path', 'sha256'} else value
            assert board['version'] == 1 and board['remaining'] == 0
        draft = h['current_draft']
        record, draft_scope = _record(ROOT / draft['record']['path'])
        assert draft_scope == scope and record['owner'] == h['binding'] and record['state'] == 'pending_review'
        assert draft['source'] == source and record['manifest'] == draft['manifest']
        if paper_content is not None:
            if changed:
                assert record['owner_admission']['sha256'] == head['sha256'] and draft != previous['current_draft']
                assert (ROOT / draft['record']['path']).is_relative_to(ROOT / packet['evidence_scope'])
            else:
                assert draft == previous['current_draft'] and record['owner_admission']['sha256'] == previous['task']['sha256']
        doc, = record['documents']
        assert doc['id'] == paper['document_id'] and doc['page_count'] == draft['page_count'] >= 1
        detail = load(doc['detail'])
        selected_delivery = [detail[key] for key in ('compile_run', 'query_run', 'pdf_run')]
        terminal_ref = h['terminal']
        terminal = load(terminal_ref)
        assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == h['binding']
        assert terminal['new_lean_runs'] == 0 and terminal['all_native_runs_reaped']
        terminal_context = terminal['current_matching']
        if terminal_context:
            assert saved and set(terminal_context) == {'task', 'plan', 'source', 'record', 'build_parent_returns',
                                                       'additional_board_checkpoints', 'prior_terminal'}
            assert terminal_context['task'] == head and terminal_context['plan'] == plan
            assert terminal_context['source'] == source and terminal_context['record'] == draft['record']
            for result in terminal_context['build_parent_returns']:
                assert result['exit_code'] == 0 and result['terminal_chunk']
                assert load(result['observed_return']) == result['result']
            assert terminal_context['build_parent_returns'][-1]['result']['record'] == draft['record']
        runs = [run_reference(row) for row in terminal['native_runs']]
        if paper_content is not None:
            assert terminal['current_matching'] == [] and terminal['new_native_runs'] == len(runs)
            assert terminal['retained_terminal'] == previous['terminal']
            historical = load(terminal['retained_terminal'])
            assert historical['all_native_runs_reaped']
            historical_runs = [run_reference(row) for row in historical['native_runs']]
            if changed:
                assert set((item['path'], item['sha256']) for item in runs).isdisjoint(
                    (item['path'], item['sha256']) for item in historical_runs)
            else:
                assert not runs and all(run in historical_runs for run in selected_delivery)
            runs = [*runs, *historical_runs]
        assert all(run in runs for run in selected_delivery)
        identities = set(process_identities(terminal))
        for leaf in runs:
            observed = load(leaf)
            assert observed['terminal_reaped'] and observed['descendants_terminal'] and not observed['remaining_processes']
            assert not observed['descendant_inventory_unknown'] and observed['elapsed_seconds'] <= 300
            assert observed['peak_sampled_rss_bytes'] <= 4 << 30
            if leaf in selected_delivery:
                assert observed['status'] == 'passed'
            identities.update(process_identities(observed))
        assert identities and not [(pid, start) for pid, start in identities if pid in live and tuple(live[pid]['start']) == start]
        for leaf in references(h):
            if leaf['path'] == head['path'] and leaf != current_task:
                if leaf == head:
                    assert h['retained_admission']['sha256'] == head['sha256']
                else:
                    assert leaf == previous['task']
                    assert retained_scope(previous['binding'], previous['retained_admission']) == scope
            elif leaf['path'] == plan['path'] and leaf != current_plan:
                assert saved and leaf == plan and saved['admitted_plan']['sha256'] == leaf['sha256']
            else:
                read(leaf)
        stopped = last_stop(details['native_id'], release['native_identity'])
        if saved:
            assert stopped == prior_stop['stop']
        corrections[slot] = {'handoff': handoff_ref, 'terminal': terminal_ref, 'previous_candidate': packet['candidate'],
                             'supersedes': packet['supersedes'], 'source': source, 'source_delta': h['source_delta'],
                             'release': release_ref, 'native_stop': stopped, 'retained_admission': h['retained_admission']}
    assert ref(TASK) == current_task and ref(PLAN) == current_plan
    return {'status': f'exact_{scope_id.title()}_mapped_corrections_reconciled', 'task': current_task, 'plan': current_plan,
            **({'retained_admitted_task': saved['admitted_task'], 'retained_admitted_plan': saved['admitted_plan'],
                'pause_checkpoint': paused_checkpoint} if saved else {}),
            'actual_roster': roster, 'corrections': corrections}


if __name__ == '__main__':
    fixed = int(sys.argv[1])
    version, *slots = sys.argv[2:] if sys.argv[2].isdigit() else [2, *sys.argv[2:]]
    assert slots and set(slots) <= {'A', 'B'}
    collect(partial(inspect, fixed=fixed, actions=slots), scope=SID,
            inspection_name=f'consistency-correction-stop-inspection-r{fixed}.json', version=int(version))
