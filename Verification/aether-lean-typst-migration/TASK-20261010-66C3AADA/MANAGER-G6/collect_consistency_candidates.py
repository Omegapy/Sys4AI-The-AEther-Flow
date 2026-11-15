"""Reconcile the two sealed Consistency handoffs before mapped review."""

import sys

from collect_dynamics_candidates import collect, process_identities
from collect_geometry_reviews import references
from dynamics_solver_admission import aid, contract
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from inspect_geometry_delivery_closure import pointed
from paper_evidence import bounded_record
from prepare_consistency import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, ROOT, TASK, read, ref


FIXED = 1968


def run_reference(row):
    if set(row) == {'path', 'sha256'}:
        return row
    for key in ('run', 'observation', 'receipt', 'record'):
        if key in row:
            return row[key]
    raise ValueError('Missing exact native run reference.')


def inspect_claims(handoff, paper, *, unit='TASK-018'):
    claims = load(handoff['claim_dispositions'])
    observed, duties = set(), {}
    named_homes = {item['claim_id']: item['obligation']['id'] for item in paper['owned_obligation_resolution']}
    local_homes = set(paper['home_owner_claims'])
    for shard in claims['claim_shards']:
        leaf = bounded_record(shard)
        if unit == 'TASK-023' and set(leaf) == {'claims'}:
            assert isinstance(leaf['claims'], dict) and leaf['claims']
            assert all(key == row['claim'] and '/' not in key and '~' not in key
                       for key, row in leaf['claims'].items())
            rows = ((f'/claims/{key}', row) for key, row in leaf['claims'].items())
        else:
            rows = ((f'/rows/{number}', row) for number, row in enumerate(leaf['rows']))
        for locator, row in rows:
            claim = row['claim']
            assert claim not in observed and claims['claim_index'][claim] == {'leaf': shard, 'json_pointer': locator}
            assert row['frozen_claim'] == paper['claim_leaf_bindings'][claim] and row['source_to_GR_recovery'] is False
            observed.add(claim)
            assert (row['owner_unit'] == unit) == (claim in local_homes)
            if claim in local_homes - named_homes.keys():
                frozen = pointed(row['frozen_claim'])
                assert frozen['responsible_later_unit'] == unit and frozen['obligation'] is None
                assert frozen['disposition'] == row['disposition'] == 'interpretive_or_methodological'
                assert not row.get('named_duty') and row['public_acceptance'] == 'unverified'
            if claim in named_homes:
                duty = row['named_duty']
                precise = duty if isinstance(duty, dict) else row
                duties[claim] = duty['id'] if isinstance(duty, dict) else duty
                assert precise['retained_argument']
                if row['public_acceptance'] == 'unverified':
                    assert precise['specific_remaining_work']
                else:
                    assert unit != 'TASK-018' and row['public_acceptance'] == 'proved'
                    assert row['current_public_formal_record']
    assert observed == set(paper['claims']) == set(claims['claim_index'])
    assert duties == named_homes and set(duties.values()) == set(paper['owned_obligations'])
    if unit == 'TASK-018':
        assert len(claims['original_equation_labels']) == 17 and len(claims['original_citations']) == 4
    assert claims['source_view_group_ids'] == paper['source_view_ids'] and claims['dependency_reuse'] == paper['dependency_reuse']


def inspect_sources(handoff, paper, native, scope, *, unit='TASK-018'):
    selected = handoff['selected_sources']
    assert set(selected) == set(paper['proposed_exclusive_writes'])
    module_sources = {}
    for path, row in selected.items():
        assert row['preimage'] == {'state': 'absent'}
        assert not (ROOT / path).exists() and not (ROOT / path).is_symlink()
        source = row['source']
        assert (ROOT / source['path']).is_relative_to(scope)
        read(source)
        if path.endswith('.lean'):
            name = path.removeprefix('aether-flow-ontology/lean/').removesuffix('.lean').replace('/', '.')
            module_sources[name] = source
    formal = handoff['formal_module_pairs']
    assert set(formal) == set(module_sources)
    required_runs = []
    for module, row in formal.items():
        assert row['source']['sha256'] == module_sources[module]['sha256']
        build, replay = load(row['compile']), load(row['replay'])
        assert build['request']['module'] == replay['request']['module'] == module
        assert build['sources'] == replay['sources'] == [row['source']]
        assert replay['compile'] == row['compile'] and build['objects'] == replay['objects']
        assert build['imports'] == replay['imports']
        for result in (build, replay):
            assert result['profile'] == native['proof_profile'] and result['qualification'] == native['proof_boundary']
            assert result['owner']['binding'] == handoff['binding']
            observed = load(result['observation'])
            assert observed['status'] == 'passed' and observed['elapsed_seconds'] <= 300
            assert observed['peak_sampled_rss_bytes'] <= 8 << 30
            required_runs.append(result['observation'])
    inspect_claims(handoff, paper, unit=unit)
    return required_runs


def inspect(task, fixed=FIXED, *, scope_id=SID, unit='TASK-018', delivery_rebind=False, terminal_check=None):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from native_delivery import _record
    from run_confined import native_processes
    from source_records import reference, retained_scope

    assert task['revision'] == fixed
    head, plan = ref(TASK), ref(PLAN)
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    live = native_processes()
    solvers = {}
    for slot in ('A', 'B'):
        details = load(contract(slot, scope_id))
        assert set(statuses[details['native_id']]) == {'completed'}
        assignment = task['orchestration']['assignments'][aid(slot, scope_id)]
        assert assignment['state'] == 'active' and assignment['native_id'] == details['native_id']
        phase = 'mapped-delivery-read' if delivery_rebind else 'scientific'
        release_ref = ref(ROOT / details['release_directory'] / f'{scope_id.lower()}-{phase}-release-r{fixed}.json')
        release = load(release_ref)
        handoff_ref = ref(release['handoff'])
        handoff = load(handoff_ref)
        sealed = handoff.get('status')
        if sealed is None:
            assert 'status' not in details['procedure']['handoff_fields']
        else:
            assert sealed == 'sealed_and_stopped'
        assert handoff['release'] == release_ref
        assert handoff['source_to_GR_recovery'] is False
        if unit == 'TASK-018':
            assert handoff['public_formal_acceptance'] == 'unverified'
        else:
            assert handoff['public_formal_acceptance'] in ('unverified', 'mixed', 'proved')
        assert handoff['task'] == release['task'] == head and handoff['plan'] == release['plan'] == plan
        assert handoff['binding'] == release['binding'] and handoff['retained_admission']['sha256'] == head['sha256']
        scope = ROOT / details['work']
        assert retained_scope(handoff['binding'], handoff['retained_admission']) == scope
        common = load(details['common_packet'])
        counts = common['counts']
        assert {name: handoff['counts'][name] for name in counts} == counts
        paper = load(common['paper_packet'])
        expected_runs = inspect_sources(handoff, paper, common['native'], scope, unit=unit)

        draft = handoff['current_draft']
        for leaf in references(draft):
            read(leaf)
        record, delivery_scope = _record(ROOT / draft['record']['path'])
        assert delivery_scope == scope and record['owner'] == handoff['binding']
        assert record['state'] == 'pending_review' and record['manifest'] == draft['manifest']
        document, = record['documents']
        assert document['id'] == paper['document_id'] and document['page_count'] == draft['page_count'] >= 1
        detail = load(document['detail'])
        expected_runs.extend(detail[key] for key in ('compile_run', 'query_run', 'pdf_run'))
        checkpoints = handoff['board_checkpoints']
        assert {'before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'} <= set(checkpoints)
        for checkpoint in checkpoints.values():
            digest = load(checkpoint) if set(checkpoint) == {'path', 'sha256'} else checkpoint
            assert digest['version'] == 1 and digest['remaining'] == 0

        terminal_ref = handoff['terminal']
        terminal = load(terminal_ref)
        assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == handoff['binding']
        assert terminal['all_native_runs_reaped']
        current_matching = terminal['current_matching']
        if current_matching and terminal_check is None:
            assert unit == 'TASK-020'
            assert set(current_matching) == {'task', 'plan', 'source', 'record', 'build_parent_returns'}
            assert current_matching['task'] == head and current_matching['plan'] == plan
            assert current_matching['source'] == draft['source'] and current_matching['record'] == draft['record']
            parent_returns = current_matching['build_parent_returns']
            assert parent_returns and parent_returns[-1]['result']['record'] == draft['record']
            for returned in parent_returns:
                assert returned['exit_code'] == 0 and returned['terminal_chunk']
                assert load(returned['observed_return']) == returned['result']
                assert returned['result']['status'] == 'awaiting_all_page_review'
                read(returned['result']['record'])
        runs = [run_reference(row) for row in terminal['native_runs']]
        assert all(item in runs for item in expected_runs)
        known = set(process_identities(terminal))
        prior_refusals = []
        for terminal_row, leaf in zip(terminal['native_runs'], runs, strict=True):
            run = load(leaf)
            assert run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown']
            assert not run['remaining_processes']
            if 'record' in terminal_row:
                assert all(terminal_row[key] == run[key] for key in ('status', 'exit_code', 'terminal_reaped',
                           'descendants_terminal', 'observed_processes', 'remaining_processes'))
            if leaf in expected_runs:
                assert run['status'] == 'passed' and run['exit_code'] == 0
            known.update(process_identities(run))
            if run['status'] != 'passed':
                prior_refusals.append(leaf)
        assert known and not [(pid, start) for pid, start in known if pid in live and tuple(live[pid]['start']) == start]
        terminal_observation = None
        if current_matching and terminal_check is not None:
            terminal_observation = terminal_check(slot, handoff_ref, terminal_ref, terminal, known)
        prior_head = None
        if delivery_rebind:
            recovery = load(release['packet'])
            previous = load(recovery['prior_partial'])
            prior_head = load(release['prior_release'])['task']
            retained = previous['retained_admission']
            assert previous['task'] == prior_head and retained['sha256'] == prior_head['sha256']
            assert retained_scope(handoff['binding'], retained) == scope
        for leaf in references(handoff):
            if leaf != prior_head:
                reference(leaf)
        identity = release.get('native_identity') or load(release['actual_verified_ready'])['observed']
        stopped = last_stop(details['native_id'], identity)
        solvers[slot] = {'handoff': handoff_ref, 'terminal': terminal_ref, 'release': release_ref,
                         'native_stop': stopped, 'checked_process_identities': len(known),
                         'checked_terminal_runs': len(runs), 'retained_refusals': prior_refusals,
                         'coverage': counts, 'draft_page_count': document['page_count']}
        if terminal_observation:
            solvers[slot]['independent_terminal_observation'] = terminal_observation
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'status': f'both_exact_{scope_id.title()}_solvers_reconciled', 'task': head, 'plan': plan, 'actual_roster': roster,
            'solvers': solvers}


if __name__ == '__main__':
    collect(inspect, scope=SID, inspection_name=f'consistency-solver-stop-inspection-r{FIXED}.json')
