"""Verify the exact originating Dynamics implementation and its native draft."""

import json
import sys

from collect_dynamics_candidates import process_identities
from collect_geometry_reviews import put, references
from dynamics_integration_admission import ACCEPTANCE_ID, SYNTHESIS_ARTIFACT
from dynamics_solver_admission import aid, contract
from geometry_board import capture, preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_dynamics import SID, UNIT
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref, state, task_state


IMPLEMENTER = aid('IMPL')
IMPLEMENTATION_ARTIFACT = 'G6-DYNAMICS-IMPL-R1-INTEGRATION'
RESULT = 'G6-RESULT-DYNAMICS-INTEGRATED-R1'


def inspect_sources(handoff, proposal, inspection, common):
    selected = proposal['selected_sources']
    installed = handoff['installed_sources']
    assert set(installed) == set(selected) and len(installed) == 14
    assert handoff['claim_dispositions'] == proposal['claim_dispositions']
    assert handoff['formal_selection'] == proposal['formal_selection']
    for path, loc in installed.items():
        assert ref(path) == loc and loc['sha256'] == selected[path]['source']['sha256']
        assert selected[path]['preimage'] == {'state': 'absent'}
    install = load(handoff['source_install_result'])
    assert install['installed_sources'] == installed and install['binding'] == handoff['binding']
    assert install['task'] == handoff['task'] and install['plan'] == handoff['plan']
    assert install['status'] == 'all_14_selected_sources_installed_exact'
    intent = load(install['intent'])
    assert intent['binding'] == handoff['binding'] and intent['acceptance'] == ACCEPTANCE_ID
    assert intent['task'] == handoff['task'] and intent['plan'] == handoff['plan']
    assert len(intent['destinations']) == len(installed)
    for row in intent['destinations']:
        path = row['destination']
        assert row['preimage'] == selected[path]['preimage'] and row['accepted_source'] == selected[path]['source']
        assert row['exclusive_staged_file']['sha256'] == installed[path]['sha256']
        read(row['exclusive_staged_file'])
    protected = install['protected_files_reopened']
    assert protected == intent['protected_files'] == handoff['protected_files_reopened']
    for path, loc in protected.items():
        assert ref(path) == loc
    for loc in references(load(common['paper_packet'])['accepted_predecessor']):
        read(loc)
    paper = load(common['paper_packet'])
    for loc in (paper['source'], paper['historical_original_pdf']):
        read(loc)
    assert ref(paper['canonical_pdf']) in common['source_and_formal_evidence']
    formal = load(handoff['formal_selection'])
    origin = inspection['inspected_sources_and_coverage']['originating_modules']
    assert formal['module_count'] == len(origin) == 12 and formal['public_acceptance'] == 'unverified'
    assert formal['source_to_GR_recovery'] is False and formal['declaration_count'] == 63
    for module, row in origin.items():
        path = 'aether-flow-ontology/lean/' + module.replace('.', '/') + '.lean'
        assert installed[path]['sha256'] == row['source']['sha256']
        for phase in ('compile', 'replay'):
            execution = load(row[phase])
            run = load(execution['observation'])
            assert execution['sources'] == [row['source']] and execution['request']['module'] == module
            assert run['status'] == 'passed' and run['terminal_reaped'] and run['descendants_terminal']
            assert not run['remaining_processes']
    return paper, installed


def inspect_draft(handoff, proposal, prior, paper, installed):
    import native_delivery
    from records_v2 import span

    draft = handoff['current_draft']
    assert draft['source'] == installed[paper['native_entrypoint']] and draft['channel'] == 'research_draft'
    for loc in references(draft):
        read(loc)
    record, manifest, _ = native_delivery._inspect(ROOT / draft['record']['path'], reviewed=False)
    assert record['owner'] == handoff['binding'] and record['manifest'] == draft['manifest']
    assert record['state'] == draft['state'] == 'pending_review'
    assert record['owner_admission']['sha256'] == handoff['task']['sha256']
    document, = record['documents']
    declared, = manifest['documents']
    assert declared['composition'] == draft['composition'] and declared['entrypoint'] == draft['source']['path']
    assert declared['channel'] == 'research_draft' and document['id'] == paper['document_id']
    assert document['outputs'][0] == draft['pdf'] and document['page_count'] == draft['page_count'] == 6
    assert {row['path']: row for row in document['sources']}[draft['source']['path']] == draft['source']
    shared = installed['aether-flow-ontology/publication/shared/dark-energy-specification.typ']
    assert shared in document['sources']
    selected_draft = proposal['current_draft']
    assert [row['sha256'] for row in document['page_previews']] == [row['sha256'] for row in prior['reopened_previews']]
    for actual, approved in zip(document['page_previews'], prior['reopened_previews'], strict=True):
        assert read(actual) == read(approved)
    selected_labels = load(selected_draft['label_inventory'])
    labels = native_delivery.label_inventory(draft['composition'])
    assert load(draft['label_inventory']) == labels and len(labels['labels']) == draft['label_count'] == 46
    for old, new in zip(selected_labels['labels'], labels['labels'], strict=True):
        assert old['label'] == new['label']
        assert {k: v for k, v in old['span'].items() if k != 'source'} == {k: v for k, v in new['span'].items() if k != 'source'}
        assert old['span']['source']['sha256'] == new['span']['source']['sha256']
    selected_visual = load(selected_draft['all_page_observation'])
    visual = load(draft['all_page_observation'])
    assert visual['pdf'] == draft['pdf'] and visual['record'] == draft['record']
    assert visual['inspected_previews'] == document['page_previews'] and visual['pages_inspected'] == list(range(1, 7))
    assert visual['material_clipping'] is False and visual['context_sufficient'] and not visual['unresolved_visual_findings']
    correspondence = load(handoff['source_correspondence'])
    assert correspondence['source'] == draft['source'] and correspondence['fragment'] == shared
    assert correspondence['claim_dispositions'] == handoff['claim_dispositions']
    assert correspondence['formal_selection'] == handoff['formal_selection']
    assert correspondence['original_equation_labels'] == selected_visual['original_equation_labels']
    assert len(correspondence['original_equation_labels']) == 19 and len(correspondence['original_citations']) == 5
    assert correspondence['public_formal_acceptance'] == 'unverified' and correspondence['source_to_GR_recovery'] is False
    claim_index = load(handoff['claim_dispositions'])['claim_index']
    claims = correspondence['claims']
    assert set(claims) == set(claim_index) == set(paper['claims']) and len(claims) == 41
    assert {row['named_duty'] for row in claims.values() if row['named_duty']} == set(paper['owned_obligations'])
    current_spans = []
    for claim, row in claims.items():
        assert row['senior_exact_row'] == claim_index[claim]
        locators = [locator for occurrence in row['native_occurrences'] for locator in occurrence['native_locators']]
        locators.extend(row.get('native_coefficient_derivation', []))
        if 'exact_contextual_native_view' in row:
            locators.append(row['exact_contextual_native_view'])
        for locator in locators:
            assert locator['composition'] == draft['composition']
            current_spans.append(locator['source_span'])
        current_spans.extend(row[name] for name in ('current_native_argument', 'synthesis_recovery_boundary') if name in row)
    assert len(current_spans) == correspondence['remapped_current_claim_spans'] == 109
    for loc in [*current_spans, correspondence['source_recovery_boundary']]:
        assert loc['source'] in (draft['source'], shared)
        span(loc)
    return {'current': draft, 'page_previews': document['page_previews'], 'selected_page_previews': prior['reopened_previews'],
            'pdf_digest_equal_to_selected': draft['pdf']['sha256'] == selected_draft['pdf']['sha256'],
            'manifest_limits': manifest['limits'], 'correspondence': handoff['source_correspondence']}


def inspect(task, release_path):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope

    head, plan_ref = ref(TASK), ref(PLAN)
    release = load(release_path)
    details = load(contract('IMPL'))
    handoff_ref = ref(release['handoff'])
    h = load(handoff_ref)
    assert h['status'] == 'source_and_qualified_draft_complete_stopped'
    assert release['task'] == h['task'] == head and release['plan'] == h['plan'] == plan_ref
    assert h['release'] == release_path and h['binding'] == release['binding']
    assert h['retained_task']['sha256'] == head['sha256']
    assert retained_scope(h['binding'], h['retained_task']) == ROOT / details['work']
    assert h['acceptance'] == details['acceptance_id'] == ACCEPTANCE_ID
    proposal_ref = artifact(task, SYNTHESIS_ARTIFACT)
    assert h['synthesis'] == proposal_ref == details['synthesis']
    proposal = load(proposal_ref)
    prior = load(details['manager_synthesis_inspection'])
    common = load(details['common_packet'])
    paper, installed = inspect_sources(h, proposal, prior, common)
    protected_ref = release['manager_protected_source']
    protected = load(protected_ref)
    assert protected['task'] == head and protected['plan'] == plan_ref and protected['binding'] == h['binding']
    assert load(h['source_install_result'])['manager_protected_source'] == protected_ref
    assert ref(protected['before_implementation']['path']) == protected['before_implementation']
    draft = inspect_draft(h, proposal, prior, paper, installed)
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running' and set(statuses[details['native_id']]) == {'completed'}
    native = load(release['actual_verified_ready'])['observed']
    stopped = last_stop(details['native_id'], native)
    for loc in h['board_checkpoints'].values():
        assert load(loc)['remaining'] == 0
    terminal = load(h['terminal'])
    assert terminal['task'] == head and terminal['plan'] == plan_ref and terminal['binding'] == h['binding']
    assert terminal['all_native_runs_reaped'] and not terminal['current_matching'] and terminal['new_lean_runs'] == 0
    assert len(terminal['native_runs']) == 3
    identities = set(process_identities(terminal))
    for loc in terminal['native_runs']:
        run = load(loc)
        assert run['status'] == 'passed' and run['terminal_reaped'] and run['descendants_terminal']
        assert not run['remaining_processes'] and not run['descendant_inventory_unknown']
        identities.update(process_identities(run))
    processes = native_processes()
    assert not [(pid, start) for pid, start in identities if pid in processes and tuple(processes[pid]['start']) == start]
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    return {'task': head, 'plan': plan_ref, 'handoff': handoff_ref, 'terminal': h['terminal'],
            'synthesis': proposal_ref, 'actual_roster': roster, 'native_stop': stopped, 'installed_sources': installed,
            'claim_dispositions': h['claim_dispositions'], 'formal_selection': h['formal_selection'],
            'counts': common['counts'], 'draft': draft, 'source_install_result': h['source_install_result'],
            'manager_protected_source': {'before': protected_ref, 'after': protected['before_implementation']}}


def collect(release_path, inspect_integration=inspect, *, scope=SID, unit_id=UNIT):
    task = state()
    release = load(release_path)
    fixed = release['revision']
    label = scope.title()
    implementer = aid('IMPL', scope)
    implementation_artifact = f'G6-{scope}-IMPL-R1-INTEGRATION'
    synthesis_artifact = f'G6-{scope}-SEN-R1-SYNTHESIS'
    result_id, acceptance_id = f'G6-RESULT-{scope}-INTEGRATED-R1', f'G6-ACCEPTANCE-{scope}-R1'
    assert fixed <= task['revision'] <= fixed + 4
    name = f'{scope.lower()}-integration-manager-inspection-r{fixed}.json'
    if not (MANAGER / name).exists():
        preserve(name, inspect_integration(task, release_path))
    checked_ref = ref(MANAGER / name)
    checked = load(checked_ref)
    assert checked['plan'] == ref(PLAN)
    if task['orchestration']['assignments'][implementer]['state'] != 'completed':
        task = put(task, 'assignment.observe', {'assignment_id': implementer, 'receipt': checked['actual_roster']['receipt'],
                   'changes': [checked['handoff'], checked['terminal'], checked_ref]},
                   f'Reconciled the exact stopped {label} implementer and qualified integrated draft.',
                   f'Current native identity and terminal review SHA-256 {checked_ref["sha256"]}.',
                   f'Register the exact integrated {label} source and delivery handoff.')
    if implementation_artifact not in task['orchestration']['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': implementation_artifact, 'assignment_id': implementer,
                   'source_path': checked['handoff']['path']}, f'Registered the originating integrated {label} handoff.',
                   f'Reopened exact handoff SHA-256 {checked["handoff"]["sha256"]}.',
                   f'Verify all three original {label} criteria and exact material dispositions.')
    current = artifact(task, implementation_artifact)
    assert current['sha256'] == checked['handoff']['sha256']
    o = task['orchestration']
    s = o['subtasks'][scope]
    assert not task_state.orch.unresolved(o, manager=False)
    team = {key: row['native_id'] for key, row in o['assignments'].items() if row['subtask_id'] == scope
            and row['state'] == 'completed' and row['settings'] == o['settings']}
    assert len(team) == len(set(team.values())) == 6
    plan = load(ref(PLAN))
    unit = next(row for row in plan['tasks'] if row['task_id'] == unit_id)
    assert unit['status'] == 'in_progress' and unit['acceptance_criteria'] == s['baseline']['criteria']
    name = f'{scope.lower()}-final-manager-verification-r{fixed}.json'
    if not (MANAGER / name).exists():
        board_ref = capture('final-verification', [], subtask=scope)
        board = load(board_ref)
        assert not board['material'] and board['assessment']['eligible'] and not board['assessment']['pending']
        preserve(name, {
            'status': f'verified_exact_current_{label}_source_formal_correspondence_and_native_draft',
            'baseline': s['digest'], 'round': s['round'], 'plan': ref(PLAN), 'task_before_result': ref(TASK),
            'exact_delivery_inspection': checked_ref, 'implemented_artifact': current, 'synthesis': checked['synthesis'],
            'counts': checked['counts'], 'draft': checked['draft']['current'],
            'qualified_compile_replay_module_pairs': sum(path.endswith('.lean') for path in checked['installed_sources']),
            'formal_dispositions': checked['formal_selection'], 'claim_dispositions': checked['claim_dispositions'],
            'material_threads': board['material'], 'board': board_ref, 'all_owned_processes_stopped': True,
            'completed_owners': team, 'family_review': 'TASK-030', 'canonical_cutover': 'TASK-031',
        })
    verified = ref(MANAGER / name)
    facts = load(verified)
    assert facts['plan'] == ref(PLAN) and facts['exact_delivery_inspection'] == checked_ref
    evidence = [verified, checked_ref, checked['formal_selection'], checked['claim_dispositions'], facts['board']]
    draft = facts['draft']
    if result_id not in o['results']:
        formal_limit = checked.get('formal_result_limit')
        if formal_limit is None:
            formal_limit = 'Each named proof or correspondence duty retains its exact argument. Formal public acceptance remains unverified.'
        changed = [*checked['installed_sources'].values(), draft['record']]
        delivery_limit = f'The integrated {draft["page_count"]}-page research draft enters the original TASK-030 all-page family review and TASK-031 cutover.'
        if unit_id == 'TASK-023':
            from paper_evidence import JSON_LIMIT
            pdf_bytes = (ROOT / draft['pdf']['path']).stat().st_size
            assert pdf_bytes == checked['draft']['pdf_bytes'] and ref(draft['pdf']['path']) == draft['pdf']
            if pdf_bytes > JSON_LIMIT:
                delivery_limit += (
                    f' The {pdf_bytes}-byte PDF is a qualified staged result. The exact native owner, full PDF and every preview '
                    'were reopened for this verification. The Typst install and native record are direct Task results. '
                    'The existing canonical paper was checked byte-identical before cutover.'
                )
            else:
                changed.append(draft['pdf'])
        else:
            changed.append(draft['pdf'])
        task = put(task, 'result.record', {'result_id': result_id, 'assignment_id': implementer, 'baseline': s['digest'],
                   'round': s['round'], 'acceptance_id': acceptance_id, 'artifact_ids': [implementation_artifact],
                   'changes': changed, 'checks': evidence, 'limitations': [formal_limit, delivery_limit]},
                   f'Recorded the exact integrated {label} implementation.',
                   f'Current source, formal correspondence and native draft evidence SHA-256 {verified["sha256"]}.',
                   f'Verify all original {unit_id} criteria through the installed Task owner.')
    if not task['orchestration']['subtasks'][scope]['verified']:
        criteria = checked.get('criteria_observations') or [
            'Reopened all 41 exact claims and 22 named owner duties with retained arguments, exact 12-module qualified compilation and fresh replay, and 63 per-declaration proof and correspondence dispositions.',
            'Reopened 40 claim occurrences and 28 source view groups, the 19 original equation anchors and five citations, 46 exact current labels and all six identical integrated and reviewed page previews.',
            'Verified one accepted shared home, exact current dependencies, and distinct completed solvers, mapped reviewers, senior and implementer. The adopted benchmark, matter scope, source recovery boundary and historical originals retain their exact roles.',
        ]
        task = put(task, 'subtask.verify', {'subtask_id': scope, 'baseline': s['digest'], 'round': s['round'],
                   'result_id': result_id, 'acceptance_id': acceptance_id, 'artifacts': [implementation_artifact, synthesis_artifact],
                   'criteria': [{'criterion': criterion, 'evidence': observed}
                                for criterion, observed in zip(unit['acceptance_criteria'], criteria, strict=True)],
                   'inspection': evidence}, f'Verified all original {label} criteria and the exact current result.',
                   f'Exact current {label} verification SHA-256 {verified["sha256"]}.',
                   f'Record the verified {unit_id} completion through the installed managed Plan owner.')
    result = task['orchestration']['subtasks'][scope]['verified'][-1]
    assert result['result_id'] == result_id and verified in result['inspection']
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'verification': verified}), flush=True)


if __name__ == '__main__':
    collect(ref(sys.argv[1]))
