"""Bind and verify mapped Relativistic manuscript and one-module proof corrections."""

from datetime import datetime, timezone
from functools import partial
import hashlib
import json
import sys

from collect_consistency_candidates import inspect_sources, run_reference
from collect_dynamics_candidates import process_identities
from collect_dynamics_corrections import collect
from collect_geometry_reviews import references
from consistency_mapped_corrections import bind, release
from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_geometry import PLAN, deduplicate, load, rel
from prepare_relativistic import SID, UNIT
from relativistic_review_isolation import EDITION, identity
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref, state


VERSION = 2
LOCAL_MODULE = 'AEtherFlow.GRBenchmark.LocalMeasurements'
REDSHIFT_MODULE = 'AEtherFlow.GRBenchmark.CosmologicalRedshift'


def original_span(source, start, end):
    raw = read(source).splitlines(keepends=True)
    assert 0 < start <= end <= len(raw)
    return {'source': source, 'start_line': start, 'end_line': end,
            'span_sha256': hashlib.sha256(b''.join(raw[start - 1:end])).hexdigest()}


def shared_source_obligations(source):
    rows = (
        ('R07-radial-orientation', [(154, 160), (200, 205)],
         'Check a fixed inward and outward comoving pair on the corresponding regular monotone radial branch. Show the signed coordinate change or equivalent positive comoving separation for both branches; the same fixed separation holds for neighboring crests.'),
        ('R07-received-frequency', [(200, 205)],
         'In the phase-derivative or equivalent frequency step, make the positive received frequency and nonzero denominator explicit. Preserve positive scale factor, regular arrival map, instantaneous ν_E/ν_R=a_R/a_E and the separate static-lapse result.'),
        ('R08-local-observer-split', [(207, 220)],
         'For future tangent X and observer u, verify α=−g(u,X)/c²>0, v⃗=P(X)/α, v=||P(X)||/α and positive proper time. For normalized future four-velocity identify α with Γ. Keep the scalar calculation, exact G12/G13 source and the separately unresolved full correspondence and G05T status distinct.'),
        ('R01-monopole', [(73, 83)],
         'Check the original leading exterior potential in a spherical isolated exterior or leading far-zone monopole regime, with free-fall inward and static support outward under the adopted weak-field premises. Retain the model/specification duty.'),
        ('S02-context-only', [(191, 198)],
         'Check that the mapped Relativistic dark-energy occurrence is only family context for S02. Bind direct literature evidence through the frozen B:O-related and B:S-related sources and TASK-022 home. Preserve the local D12/D14 support and actual five citations.'),
    )
    return [{'id': name, 'frozen_source_spans': [original_span(source, a, b) for a, b in spans], 'check': check}
            for name, spans, check in rows]


def materialize(value):
    return load(value) if set(value) == {'path', 'sha256'} else value


def exact_checks(path, mapped, obligations, *, source_key='source'):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from records_v2 import span

    value = materialize(path)
    assert value[source_key] == mapped
    rows = value['checks']
    assert len({row['id'] for row in rows}) == len(rows)
    assert {row['id'] for row in obligations} <= {row['id'] for row in rows}
    for row in rows:
        assert row['evidence'] and (row['outcome'] in ('pass', 'passed', 'not_applicable') or row['outcome'].startswith(
            ('corrected_and_checked_', 'checked_context_only_', 'corrected_dispositions_')))
        for location in row.get('native_source_spans', []):
            assert location['source'] == mapped
            span(location)
    return value


def revalidation_stop(scope, slot):
    value = load(ref(ROOT / scope / 'round1/relativistic-policy-revalidation-handoff.json'))
    terminal = value['terminal']
    terminal = load(terminal) if set(terminal) == {'path', 'sha256'} else terminal
    base = load(load(value['packet'])['previous_release'])['native_identity']
    return identity(aid_path(slot), base['thread_id'], terminal['native_turn_id'])


def aid_path(slot):
    return load(contract(slot, SID))['native_id']


def same_native_pair(current, previous):
    keys = ('source', 'compile', 'replay', 'imports', 'observations')
    return all(current[key] == previous[key] for key in keys)


def prepare_corrections(fixed):
    task, head, plan = state(), ref(TASK), ref(PLAN)
    o = task['orchestration']
    subtask = o['subtasks'][SID]
    verdicts = ref(MANAGER / f'relativistic-mapped-reviews-r{fixed}.json')
    selected = load(verdicts)
    assert task['revision'] == fixed and selected['task'] == head and selected['plan'] == plan
    assert selected['baseline'] == subtask['digest'] and subtask['round'] == 2
    actions = {}
    for slot in ('A', 'B'):
        row = selected['reviews'][f'R{slot}']
        assert row['outcome'] == 'rejected'
        verdict = load(row['artifact'])
        candidate_ref = artifact(task, o['candidates'][row['candidate_id']]['artifact_id'])
        candidate = load(candidate_ref)
        assert verdict['mapped_candidate'] == candidate_ref
        aid_ = aid(slot, SID)
        origin = o['assignments'][aid_]
        details = load(contract(slot, SID))
        assert origin['state'] == 'completed' and origin['native_id'] == details['native_id']
        scope, directory = details['work'], details['release_directory']
        common = load(details['common_packet'])
        paper = load(common['paper_packet'])
        shared = shared_source_obligations(paper['source'])
        source = candidate['selected_sources'][paper['native_entrypoint']]['source']
        required = verdict['required_corrections']
        assert required and any(row_['outcome'] == 'rejected' for row_ in verdict['criteria_findings'])
        diagnostic = ref(MANAGER / f'relativistic-{slot}-manager-local-proof-row-shape.json')
        measured = load(diagnostic)['bound_observation']
        assert load(measured)['candidate'] == candidate_ref
        review_context = [row['artifact'], verdict['first_assessment'], diagnostic, measured]
        extra = [*review_context, *references(required)]
        for path in deduplicate(extra):
            read(path)
        packet = preserve(f'{directory.removeprefix(rel(MANAGER) + "/")}/relativistic-mapped-correction-v{VERSION}-r{fixed}.json', {
            'kind': 'exact_Relativistic_mapped_source_and_local_proof_correction', 'task_before_binding': head, 'plan': plan,
            'assignment': aid_, 'slot': slot, 'native': origin['native_id'], 'baseline': artifact(task, 'baseline_' + subtask['digest']),
            'round': subtask['round'], 'policy': subtask['baseline']['inputs'][0], 'candidate': candidate_ref, 'supersedes': row['candidate_id'],
            'mapped_review': row['artifact'], 'first_assessment': verdict['first_assessment'], 'required_corrections': required,
            'shared_source_obligations': shared, 'source_preimage': source, 'draft_preimage': candidate['current_draft']['record'],
            'retained_formal_evidence': candidate['formal_module_pairs'], 'local_proof_diagnostic': diagnostic,
            'source_scope': scope, 'evidence_scope': scope + f'/round1/mapped-correction-v{VERSION}',
            'handoff': scope + f'/round1/mapped-correction-v{VERSION}/RELATIVISTIC-{slot}-R1-V{VERSION}-HANDOFF.json',
            'handoff_fields': ['status', 'task', 'plan', 'binding', 'release', 'packet', 'retained_admission', 'originating_candidate',
                               'supersedes', 'counts', 'selected_sources', 'claim_dispositions', 'formal_module_pairs', 'formal_declarations',
                               'formal_exports', 'public_formal_acceptance', 'source_to_GR_recovery', 'current_draft',
                               'local_proof_attempt', 'shared_source_checks', 'source_delta', 'board_checkpoints', 'terminal'],
            'terminal_fields': ['task', 'plan', 'binding', 'all_native_runs_reaped', 'current_matching', 'native_runs'],
            'scientific_release': [
                'Apply the mandatory mapped corrections and check all shared original-source obligations on only your mapped current draft. Record each check and its own applicable current source, claim row and rendered page.',
                'Make one admitted proof-body-only revision to the named LocalMeasurements clock lemma. Keep all existing statement text, definitions, imports, trust assumptions and other theorem bodies exact. Use the independently reviewed direct algebra instead of the broad normalization. Preserve the original declaration evidence.',
                'Run only one new qualified LocalMeasurements compile and, if it passes, one fresh replay and one full qualified export at 300 seconds/8 GiB and the unchanged 2,000,000,000-byte output cap. Inspect exact row bounds and compare pre/post elaborated types; use the installed structural reader. No CosmologicalRedshift rerun or proof change. Preserve both exact redshift size and oversized imported row evidence and the individual R07 proof and chart obligations.',
                'Keep the new LocalMeasurements source only if exact scope, compile/replay and statement comparison are observed and its structural evidence improves. Otherwise retain the original Lean source and qualified pair, preserve the actual stopped/refused new attempt, and record exact structural and public remaining work on R02/R08.',
                'Keep public formal acceptance unverified until the independently frozen target, exact run, trust and source-correspondence gates are current. Keep the two original owner lanes and the exact G05T limit distinct.',
                'Rebuild only the current corrected research draft through the existing qualified Typst/PDF owner and inspect all current pages. Retain all exact scientific and source refs and all current and prior native terminal evidence.',
            ],
        })
        context = deduplicate([*origin['context'], *review_context, packet])
        paths = list(dict.fromkeys([*origin['fit']['reads'], *[item['path'] for item in [*context, *extra]]]))
        reads = [path for path in paths if not any(path != q and path.startswith(q.rstrip('/') + '/') for q in paths)]
        actions[slot] = {'assignment': aid_, 'native': origin['native_id'], 'role': origin['role'], 'context': context,
                         'packet': packet, 'fit': {**origin['fit'], 'reads': reads}, 'stop_identity': revalidation_stop(scope, slot)}
    assert ref(TASK) == head and ref(PLAN) == plan
    save_actions('corrections', fixed, actions, verdicts)


def save_actions(phase, fixed, actions, prior):
    result = preserve(f'relativistic-mapped-{phase}-prepared-r{fixed}.json', {
        'task': ref(TASK), 'plan': ref(PLAN), 'reviews': prior, 'at': datetime.now(timezone.utc).isoformat(), 'actions': actions})
    print(json.dumps({'prepared': result, 'actions': {slot: {'native': row['native'], 'packet': row['packet'],
                    'context': [item['sha256'] for item in row['context']]} for slot, row in actions.items()}}), flush=True)


def prepare_rechecks(fixed, first):
    task, head, plan = state(), ref(TASK), ref(PLAN)
    assert task['revision'] == fixed
    o = task['orchestration']
    subtask = o['subtasks'][SID]
    prior_ref = ref(MANAGER / f'relativistic-mapped-reviews-r{first}.json')
    prior = load(prior_ref)
    selected = load(ref(MANAGER / f'relativistic-current-corrected-candidate-set-r{fixed}.json'))
    assert selected['task'] == head and selected['plan'] == plan == prior['plan']
    assert selected['baseline'] == prior['baseline'] == subtask['digest']
    actions = {}
    for slot in ('RA', 'RB'):
        edition = selected['candidates'][slot[-1]]
        earlier = prior['reviews'][slot]
        previous = load(earlier['artifact'])
        assert earlier['outcome'] == 'rejected' and previous['mapped_candidate'] == edition['previous_candidate']
        details = load(contract(slot, SID, EDITION))
        owner = o['assignments'][details['assignment_id']]
        assert owner['state'] == 'completed' and owner['native_id'] == details['native_id']
        revised = load(edition['artifact'])
        assert revised['originating_candidate'] == edition['previous_candidate'] and revised['supersedes'] == earlier['candidate_id']
        assert artifact(task, o['candidates'][edition['candidate_id']]['artifact_id']) == edition['artifact']
        correction = load(revised['packet'])
        draft = revised['current_draft']
        document, = load(draft['record'])['documents']
        detail = load(document['detail'])
        claims = load(revised['claim_dispositions'])
        exact = deduplicate([edition['artifact'], revised['release'], revised['packet'], revised['retained_admission'],
                             revised['claim_dispositions'], *claims['claim_shards'], claims['source_coverage'],
                             *[revised[key] for key in ('shared_source_checks', 'local_proof_attempt')
                               if set(revised[key]) == {'path', 'sha256'}], revised['source_delta'],
                             *materialize(revised['local_proof_attempt'])['runs'].values(),
                             revised['terminal'], *references(draft), document['detail'], *document['page_previews'],
                             *(detail[key] for key in ('compile_run', 'query_run', 'pdf_run')),
                             earlier['artifact'], previous['first_assessment']])
        for item in exact:
            read(item)
        scope, directory = details['work'], details['release_directory']
        packet = preserve(f'{directory.removeprefix(rel(MANAGER) + "/")}/relativistic-mapped-recheck-v{VERSION}-r{fixed}.json', {
            'kind': 'exact_Relativistic_isolated_mapped_recheck', 'task_before_binding': head, 'plan': plan,
            'assignment': owner['assignment_id'], 'slot': slot, 'native': owner['native_id'],
            'baseline': details['baseline'], 'round': subtask['round'], 'policy': details['policy'],
            'mapped_candidate_id': edition['candidate_id'], 'mapped_candidate': edition['artifact'],
            'previous_candidate': edition['previous_candidate'], 'previous_review': earlier['artifact'],
            'first_assessment': previous['first_assessment'], 'exact_evidence': exact,
            'shared_source_obligations': correction['shared_source_obligations'],
            'scope': scope, 'handoff': scope + f'/round1/mapped-recheck-v{VERSION}/RELATIVISTIC-{slot}-R1-V{VERSION}-REVIEW-HANDOFF.json',
            'handoff_fields': [*details['review_protocol']['handoff_fields'], 'packet', 'previous_first_assessment', 'shared_source_checks'],
            'terminal_fields': details['review_protocol']['terminal_fields'],
            'verification': ('Reopen only your exact current mapped candidate and previous sealed assessment. Verify every mapped correction, '
                             'all shared original-source checks on your own revised edition, retained proof and export status, and every rendered page. '
                             'For the local proof revision verify exact type, import/trust, compile/replay/export and structural evidence. '
                             'Retain the separate redshift and G05T proof boundaries. Run all four current board checkpoints, make no new native runs, '
                             'and issue a separate exact current assessment. Preserve the original independent first-assessment leaf.'),
        })
        context = deduplicate([*owner['context'], edition['artifact'], earlier['artifact'], previous['first_assessment'], packet])
        paths = list(dict.fromkeys([*owner['fit']['reads'], *[item['path'] for item in [*context, *exact]]]))
        reads = [path for path in paths if not any(path != q and path.startswith(q.rstrip('/') + '/') for q in paths)]
        actions[slot] = {'assignment': owner['assignment_id'], 'native': owner['native_id'], 'role': owner['role'],
                         'context': context, 'packet': packet, 'fit': {**owner['fit'], 'reads': reads}}
    save_actions('rechecks', fixed, actions, prior_ref)


def inspect(task, fixed):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from native_delivery import _record
    from run_confined import native_processes
    from source_records import reference, retained_scope

    assert task['revision'] == fixed
    head, plan = ref(TASK), ref(PLAN)
    o, roster = task['orchestration'], latest_roster()
    status = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    live = native_processes()
    corrections = {}
    for slot in ('A', 'B'):
        details = load(contract(slot, SID))
        origin = o['assignments'][aid(slot, SID)]
        assert origin['state'] == 'active' and set(status[origin['native_id']]) == {'completed'}
        scope = ROOT / details['work']
        release_ref = ref(ROOT / details['release_directory'] / f'relativistic-mapped-correction-release-r{fixed}.json')
        admitted = load(release_ref)
        packet = load(admitted['packet'])
        handoff_ref = ref(admitted['handoff'])
        h = load(handoff_ref)
        assert h['task'] == admitted['task'] == head and h['plan'] == admitted['plan'] == plan
        assert h['release'] == release_ref and h['packet'] == admitted['packet'] and h['binding'] == admitted['binding']
        assert h['status'] == 'sealed_and_stopped' and h['supersedes'] == packet['supersedes']
        previous_ref = artifact(task, o['candidates'][packet['supersedes']]['artifact_id'])
        assert previous_ref == h['originating_candidate'] == packet['candidate']
        previous = load(previous_ref)
        assert h['retained_admission']['sha256'] == head['sha256'] and retained_scope(h['binding'], h['retained_admission']) == scope
        assert h['public_formal_acceptance'] == 'unverified' and h['source_to_GR_recovery'] is False
        common = load(details['common_packet'])
        paper = load(common['paper_packet'])
        assert {key: h['counts'][key] for key in common['counts']} == common['counts']
        source = h['selected_sources'][paper['native_entrypoint']]['source']
        assert source != packet['source_preimage'] and (ROOT / source['path']).is_relative_to(ROOT / packet['evidence_scope'])
        assert same_native_pair(h['formal_module_pairs'][REDSHIFT_MODULE], previous['formal_module_pairs'][REDSHIFT_MODULE])
        before_export = previous['formal_exports'][REDSHIFT_MODULE]
        after_export = h['formal_exports'][REDSHIFT_MODULE]
        run_keys = [key for key in ('result', 'execution', 'observation', 'output') if key in before_export]
        assert run_keys and all(before_export[key] == after_export[key] for key in run_keys)
        for path, selected in h['selected_sources'].items():
            if path.endswith('CosmologicalRedshift.lean'):
                assert selected == previous['selected_sources'][path]
        expected_native = inspect_sources(h, paper, common['native'], scope, unit=UNIT)
        attempt = materialize(h['local_proof_attempt'])
        assert attempt['task'] == head and attempt['plan'] == plan and attempt['previous_candidate'] == previous_ref
        assert attempt['module'] == LOCAL_MODULE and attempt['public_acceptance'] == 'unverified'
        assert set(attempt['runs']) <= {'compile', 'replay', 'export'} and 'compile' in attempt['runs']
        chosen = h['formal_module_pairs'][LOCAL_MODULE]
        if attempt['selected']:
            assert chosen['source'] != previous['formal_module_pairs'][LOCAL_MODULE]['source']
            assert attempt['same_statement_types'] and attempt['structural_result'] == 'complete_bounded_structural_read'
            assert chosen['compile'] == attempt['runs']['compile'] and chosen['replay'] == attempt['runs']['replay']
        else:
            assert same_native_pair(chosen, previous['formal_module_pairs'][LOCAL_MODULE]) and attempt['remaining']
        checks = exact_checks(h['shared_source_checks'], source, packet['shared_source_obligations'])
        assert checks['draft'] == h['current_draft']['record']
        draft = h['current_draft']
        record, actual_scope = _record(ROOT / draft['record']['path'])
        assert actual_scope == scope and record['state'] == draft['state'] == 'pending_review'
        assert record['owner'] == h['binding'] and draft['source'] == source and record['manifest'] == draft['manifest']
        document, = record['documents']
        assert document['id'] == paper['document_id'] and document['page_count'] == draft['page_count']
        detail = load(document['detail'])
        delivery_runs = [detail[key] for key in ('compile_run', 'query_run', 'pdf_run')]
        terminal = load(h['terminal'])
        assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == h['binding']
        assert terminal['all_native_runs_reaped'] and not terminal['current_matching']
        runs = [run_reference(row) for row in terminal['native_runs']]
        assert all(item in runs for item in delivery_runs)
        for path in attempt['runs'].values():
            execution = load(path)
            assert execution['request']['module'] == LOCAL_MODULE and execution['observation'] in runs
        for path in expected_native:
            read(path)
        known = set(process_identities(terminal))
        for path in runs:
            observation = load(path)
            assert observation['terminal_reaped'] and observation['descendants_terminal'] and not observation['remaining_processes']
            assert observation['elapsed_seconds'] <= 300 and observation['peak_sampled_rss_bytes'] <= 8 << 30
            if path in delivery_runs:
                assert observation['status'] == 'passed' and observation['peak_sampled_rss_bytes'] <= 4 << 30
            known.update(process_identities(observation))
        assert known and not [(pid, start) for pid, start in known if pid in live and tuple(live[pid]['start']) == start]
        for checkpoint in h['board_checkpoints'].values():
            assert load(checkpoint)['remaining'] == 0
        assert len(h['board_checkpoints']) == 4
        for item in references(h):
            if item['path'] == head['path'] and item != head:
                old = load(previous['release'])
                prior = load(load(old['packet'])['prior_partial'])
                assert item['sha256'] in (old['task']['sha256'], prior['retained_admission']['sha256'])
            else:
                reference(item)
        stopped = last_stop(details['native_id'], admitted['native_identity'])
        corrections[slot] = {'handoff': handoff_ref, 'terminal': h['terminal'], 'previous_candidate': previous_ref,
                             'supersedes': packet['supersedes'], 'source': source, 'source_delta': h['source_delta'],
                             'release': release_ref, 'native_stop': stopped, 'retained_admission': h['retained_admission']}
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'task': head, 'plan': plan, 'actual_roster': roster, 'corrections': corrections}


if __name__ == '__main__':
    command, value, *extra = sys.argv[1:]
    if command == 'prepare':
        prepare_corrections(int(value))
    elif command == 'prepare-rechecks':
        prepare_rechecks(int(value), int(extra[0]))
    elif command == 'bind':
        bind(int(value), scope=SID)
    elif command == 'bind-rechecks':
        bind(int(value), scope=SID, phase='rechecks')
    elif command == 'release':
        release(ref(value), json.load(sys.stdin), scope_id=SID)
    elif command == 'release-rechecks':
        release(ref(value), json.load(sys.stdin), scope_id=SID, phase='rechecks')
    else:
        assert command == 'collect'
        fixed = int(value)
        collect(partial(inspect, fixed=fixed), scope=SID, version=VERSION,
                inspection_name=f'relativistic-mapped-correction-stop-inspection-r{fixed}.json',
                revalidation='Originating native corrected the required source and formal dispositions and ran one exact LocalMeasurements-only proof-body revision attempt. Exact accepted or retained proof lineage is in the handoff.')
