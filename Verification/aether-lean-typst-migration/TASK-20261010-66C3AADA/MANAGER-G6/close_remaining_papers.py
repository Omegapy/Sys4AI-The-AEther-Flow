"""Verify, integrate and close the remaining original manuscript units."""

from copy import deepcopy
from functools import partial
import hashlib
import json
import os
from pathlib import Path
import sys

from close_exact_closure_note import PROCEDURES, check_material, independent_visual
from collect_consistency_integration import inspect as inspect_integration
from collect_consistency_synthesis import inspect as inspect_synthesis
from collect_consistency_candidates import run_reference
from collect_dynamics_candidates import process_identities
from collect_dynamics_integration import collect as integrate
from collect_dynamics_reviews import collect as reviews, inspect as inspect_reviews
from collect_dynamics_synthesis import collect as synthesize
from dynamics_integration_admission import admission, reserve
from geometry_board import preserve
from paper_evidence import INSTALLED_FIELDS, SOURCE_FIELDS, procedure as shard_procedure
from prepare_geometry import PLAN, load
from prepare_remaining_papers import PAPER_OWNERS, inspect_paper_content, owner_support
from record_geometry_plan_closure import owner as plan_owner
from task_operations import MANAGER, ROOT, TASK, artifact, ref, state


def selected_procedure(unit, slot):
    scope = PAPER_OWNERS[unit]
    common = load(load(ref(MANAGER / f'{scope.lower()}-prepared.json'))['common'])
    paper = load(common['paper_packet'])
    counts = common['counts']
    procedure = deepcopy(PROCEDURES[slot])
    if slot == 'SEN':
        procedure['requirement'] = (
            f'Select one exact current candidate and {counts["proposed_exclusive_writes"]} Typst source files after both mapped approvals. '
            f'Reopen all {counts["claims"]} exact claim and owner dispositions and all {counts["dependency_reuse"]} reuse edges. '
            'Use empty originating_modules, an inline or exactly referenced declaration_inventory with empty modules and declarations '
            'objects, and empty retained_individual_duties. '
            'Set reused_owner_evidence to exact fitted shared_import_support. Each new interpretive home retains its exact destination, '
            'scoped native span and source evidence. Preserve inherited proof statuses and all individually remaining duties. '
            'In review_objections include each current and any fitted earlier rejected review, with exact review_id, review ref and disposition. '
            'Inspect every selected page. Do not start native runs.'
        )
    else:
        procedure['concrete_source_counts'] = common['original_coverage']['counts']
        procedure['native_span_correspondence'] = (
            'Rebind every accepted locator by replacing its exact original candidate source with its own byte-identical installed source '
            'and replacing its composition reference where present. Retain exact original occurrences and metadata. For each shared '
            'fragment, keep its distinct source identity and do not reassign its span to the main file. The uniqueness key for rebound '
            'native spans is source path, line range and SHA-256. Preserve the exact accepted_source_coverage_aggregate.'
        )
        procedure['requirement'] = (
            f'Install only the {len(paper["proposed_exclusive_writes"])} exact accepted absent-preimage Typst sources through no-clobber installation. '
            'Use the accepted composition, font, library, bibliography and evidence bytes and the correct per-source manifest bindings. '
            'Rebuild one fresh qualified research draft from the installed sources, inspect every page, and reconcile all native process '
            'identities. Keep original and protected files and inherited scientific status. Make no Lean runs or publication changes.'
        )
        if unit == 'TASK-023':
            procedure['source_installation_checkpoint'] = (
                'Preserve the exact immutable staged bytes at each exclusive_staged_file reference after the no-clobber install. '
                'Keep staged and installed files separate regular single-link inodes, with identical accepted content and exact file hashes. '
                'Use protected_files and protected_files_reopened as destination-path keyed maps of direct path/SHA-256 references. '
                'Use an ordered array of exact run references for native_runs. Set the correspondence counts object to the exact common '
                'counts object and preserve the more detailed concrete_source_counts through the actual evidence leaves. '
                'Include the union of all native claim locator spans and every native label inventory span in rebound_native_spans. '
                'Reopen all these rows before sealing the handoff.'
            )
            procedure['correspondence_fields'] = [key for key in procedure['correspondence_fields'] if key not in INSTALLED_FIELDS]
            procedure['correspondence_fields'].append('correspondence_shards')
            procedure['correspondence_shards'] = shard_procedure('correspondence_shards', INSTALLED_FIELDS)
    if unit == 'TASK-023':
        procedure['source_coverage_shards'] = shard_procedure('coverage_shards', SOURCE_FIELDS)
    return procedure


def verify_synthesis(task, fixed, *, unit):
    scope = PAPER_OWNERS[unit]
    support = owner_support(unit)
    counts = load(support)['counts']
    material = partial(check_material, support=support, counts=(counts['claims'], counts['reuse_edges']))
    common = load(task['orchestration']['subtasks'][scope]['baseline']['inputs'][1])
    checked = inspect_synthesis(task, fixed=fixed, scope=scope, unit=unit, material_check=material)
    for candidate in checked['candidate_ids']:
        source = artifact(task, task['orchestration']['candidates'][candidate]['artifact_id'])
        _, omissions = inspect_paper_content(load(source), common, support)
        assert not omissions
    return checked


def inspect_sequence_review_terminal(slot, handoff, terminal_ref, terminal, ready, live):
    assert slot == 'RB' and handoff['sha256'] == '690720596d56b611791328a6826adf156f63c4185b1334397d021ee6ef0f7fa5'
    assert terminal_ref['sha256'] == '8001a4b7853c9b01c8bf83db0b2b85e74f6070a1be15472aa567afa0c7748dbd'
    assert terminal['current_matching'] is True and terminal['new_native_runs'] == 0
    candidate = load(load(handoff)['mapped_candidate'])
    observations = [run_reference(item) for item in load(candidate['terminal'])['native_runs']]
    identities = set()
    for observation in observations:
        run = load(observation)
        assert run['terminal_reaped'] and run['descendants_terminal'] and not run['remaining_processes']
        identities.update(process_identities(run))
    matches = [pid for pid, start in identities if pid in live and tuple(live[pid]['start']) == start]
    assert len(observations) == len(identities) == 6 and not matches
    base = Path('/Users/alex.omegapy/.codex/sessions')
    session, = base.glob(f'????/??/??/{ready["source"]}')
    call_id = 'call_1522f5279423401eab43192d005f46ab'
    exact = {}
    with session.open('rb') as stream:
        for raw in stream:
            row = json.loads(raw)
            value = row['payload']
            if row['type'] == 'turn_context':
                turn = value['turn_id']
            if value.get('call_id') == call_id:
                assert turn == ready['turn_id']
                exact[value['type']] = (hashlib.sha256(raw).hexdigest(), value)
    call, value = exact['custom_tool_call']
    output, _ = exact['custom_tool_call_output']
    assert (call, output) == ('5a1664e2e09d7a81e8eb4385a6dabfd8cb1acfc340b54a3c8fb2bc097f6e1e5c',
                              '61dbc5d2983b3dc79e5282878ba9e1c7530a97b0b09405dd4095a40fb51ada3f')
    assert "'new_native_runs':0,'current_matching':True" in value['input']
    return preserve('sequence-overview-RB-terminal-field-disposition-r2210.json', {
        'task': terminal['task'], 'plan': terminal['plan'], 'review': handoff, 'terminal': terminal_ref,
        'actual_call_row_sha256': call, 'actual_output_row_sha256': output,
        'reviewer_assigned_new_native_runs': 0, 'originating_candidate_runs': observations,
        'manager_checked_process_identities': sorted(identities), 'manager_current_matching': matches,
        'disposition': 'The immutable review terminal contains a boolean literal. The review turn performed no new qualified runs. '
                       'Manager reopened all six originating qualified run receipts and observed no matching live PID and start pair. '
                       'Preserve the exact first verdict and correct the terminal field in the next assigned review.',
    })


def inspect_flagship_consumed_staging(handoff, installation, intent):
    """Authenticate the earlier no-clobber swap without recreating its temp files."""
    assert handoff['task']['sha256'] == '7605e8d7768a8034293a31ecd3849acae9b347e90548d41b920161a4107ac750'
    assert handoff['source_install_result']['sha256'] == 'b097e153d4ab153059c1e66bbc3e531a94959b36aa4059a1185b4ef91be33f99'
    assert installation['intent']['sha256'] == 'cd30c812b29d58975e927ce2c2174e1186c08040a5ca271397e699a0b3799ca5'
    intake = Path(installation['intent']['path']).parent
    for change in intent['destinations']:
        destination = ROOT / change['destination']
        temporary = Path(change['exclusive_staged_file']['path'])
        assert temporary.parent == intake and temporary.suffix == '.stage'
        assert not os.path.lexists(ROOT / temporary) and destination.stat().st_nlink == 1
    thread, turn = ('01a1d67a-7c10-7140-9f3f-4e41bd1c6c77', '01a1d67a-7c46-7b22-917b-85f19c14d143')
    action, completed = ('call_cf8a81178ab649659761d291f7dba856', 'call_5a5a3b1192e4457ab3a16ad85cc4a0f7')
    wanted = {(action, 'custom_tool_call'): '2895c04d1b63b41845b30db34d86d4e75864ce9b6d8ef82be956862619a047bf',
              (completed, 'custom_tool_call_output'): '4003fe638c4603c89f2c6ebb378934ec19d50e610e36845397d883131dd059f2'}
    native = Path('/Users/alex.omegapy/.codex/sessions')
    session, = native.glob(f'????/??/??/*-{thread}.jsonl')
    active_turn, matched = None, {}
    with session.open('rb') as stream:
        for raw in stream:
            row = json.loads(raw)
            payload = row['payload']
            if row['type'] == 'turn_context':
                active_turn = payload['turn_id']
            key = payload.get('call_id'), payload.get('type')
            if active_turn == turn and key in wanted:
                assert hashlib.sha256(raw).hexdigest() == wanted[key]
                matched[key] = payload
    call = matched[(action, 'custom_tool_call')]['input']
    assert all(check in call for check in (
        'assert not os.path.lexists(dest)', 'reference(item[\'source\']); reference(staged[dest])',
        'os.link(staged_path, dest, follow_symlinks=False)', 'staged_path.unlink()',
        'sync_dir(dest.parent)', 'sync_dir(staged_path.parent)', 'dest.stat().st_nlink == 1',
    ))
    raw_output, = [item['text'] for item in matched[(completed, 'custom_tool_call_output')]['output']
                   if item['text'].startswith('{')]
    terminal = json.loads(raw_output)
    returned = json.loads(terminal['output'])
    assert terminal['exit_code'] == 0 and returned['intent'] == installation['intent']
    assert returned['result'] == handoff['source_install_result'] and returned['installed'] == handoff['installed_sources']
    assert returned['protected_reopened'] == len(installation['protected_files_reopened']) == 74
    preflight = ref(intake / 'source-install-preflight-recovery.json')
    assert preflight['sha256'] == '9236a1f0c3a0a2eba5257de3576dd05d364af92a13031ccf14a2a720c7035ab4'
    return preserve('flagship-article-consumed-install-staging-r2307.json', {
        'task': handoff['task'], 'plan': handoff['plan'], 'native_thread': thread, 'native_turn': turn,
        'source_preflight_recovery': preflight, 'installation': handoff['source_install_result'],
        'intent': installation['intent'], 'actual_tool_row_sha256s': dict(zip(('call', 'completed'), wanted.values())),
        'initial_manager_inspection_refusal': {'call_id': 'call_0b5426c689584bcc82baeae50216df85',
            'output_sha256': '5162c527f026acf750f7789afaf42a80c5d414b0dc610e11a09233efafeb7087',
            'cause': 'The collector expected the exact temporary staging file to remain after exclusive installation.'},
        'disposition': 'The observed no-clobber installation consumed each temporary link only after linking and syncing the exact accepted source. '
                       'Reopen the accepted input and installed destination bytes, protect the prior sources, and keep the successful receipt.',
    })


def verify_integration(task, release, *, unit):
    scope = PAPER_OWNERS[unit]
    install_check = inspect_flagship_consumed_staging if unit == 'TASK-022' else None
    checked = inspect_integration(task, release, scope=scope, unit=unit, scope_check=None, install_check=install_check)
    formal = load(checked['formal_selection'])
    assert not formal['originating_modules'] and not formal['retained_individual_duties']
    assert formal['reused_owner_evidence'] == owner_support(unit)
    assert checked['counts']['owned_obligations'] == 0
    counts = checked['counts']
    inspected_coverage = load(checked['draft']['source_coverage_inspection'])
    assert len(checked['installed_sources']) == counts['proposed_exclusive_writes']
    assert len(inspected_coverage['covered_claims']) == counts['claims']
    pages = checked['draft']['current']['page_count']
    checked['formal_result_limit'] = ('No newly owned Lean duty in this unit. Reused proof and interpretation retain their exact current '
                                      'or individually unresolved scope. Source-to-GR recovery remains open.')
    checked['criteria_observations'] = [
        f'Verified {counts["claims"]} exact owner rows and {counts["dependency_reuse"]} exact reuse edges with retained evidence and individual obligations.',
        f'Verified {inspected_coverage["original_lines"]} original lines, {len(inspected_coverage["frozen_source_requirements"])} '
        f'exact source requirements, the original equation and citation identifiers, and all {pages} fresh native draft pages.',
        f'Verified {counts["home_owner_claims"]} original interpretive homes in the exact accepted Typst sources with the two independent '
        'solvers and mapped reviewers, separate senior and implementer, and unchanged protected sources and PDFs.',
    ]
    return checked


def close(unit, verification):
    task, head = state(), ref(TASK)
    scope = PAPER_OWNERS[unit]
    orchestration = task['orchestration']
    observed = orchestration['subtasks'][scope]['verified'][-1]
    assert task['status'] == 'open' and orchestration['stage'] == 'active'
    assert verification in observed['inspection'] and observed['result_id'] == f'G6-RESULT-{scope}-INTEGRATED-R1'
    final = load(verification)
    assert final['all_owned_processes_stopped'] and not final['material_threads']
    assert final['qualified_compile_replay_module_pairs'] == 0
    checked = load(final['exact_delivery_inspection'])
    criteria = checked['criteria_observations']
    current = load(ref(PLAN))
    original = next(row for row in current['tasks'] if row['task_id'] == unit)
    locator = f'{verification["path"]} SHA-256 {verification["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}'
    authority = f'The user resumed the full original migration. The confirmed generation 6 manager verifies original {unit}.'
    if original['status'] == 'in_progress':
        if not original['evidence'] or locator != original['evidence'][-1]['locator_or_command']:
            recorded, _ = plan_owner('record-evidence', unit, receipt_label=scope.lower(), payload={
                'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
                'observation_source': 'agent', 'authority_basis': authority,
                'summary': 'Verify exact manuscript correspondence, source homes and qualified integrated native delivery.',
                'description': ' | '.join([*original['acceptance_criteria'], *original['verification_steps']]),
                'locator_or_command': locator, 'observed_result': ' '.join(criteria),
            })
            assert recorded['plan']['canonical_committed'] and recorded['plan']['revision'] == current['revision'] + 1
        completed, _ = plan_owner('update-task', unit, receipt_label=scope.lower(), payload={
            'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': authority,
            'summary': f'Complete original {unit} after verifying source, ownership, scoped result evidence and native delivery.',
        })
        assert completed['plan']['canonical_committed']
    shown, show_ref = plan_owner('show', receipt_label=scope.lower())
    validated, validation_ref = plan_owner('validate', receipt_label=scope.lower())
    plan = shown['data']['canonical']
    units = {row['task_id']: row for row in plan['tasks']}
    completed_count = sum(row['status'] == 'completed' for row in units.values())
    assert plan['status'] == 'in_progress' and len(units) == 34 and len(plan['requirements']) == 33
    assert units[unit]['status'] == 'completed' and completed_count == int(unit.removeprefix('TASK-'))
    assert validated['data']['status'] == 'pass' and shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    assert ref(TASK) == head
    result = preserve(f'{scope.lower()}-managed-plan-closure-r{plan["revision"]}.json', {
        'task': head, 'task_revision': task['revision'], 'plan': ref(PLAN), 'plan_revision': plan['revision'],
        'unit': unit, 'units_complete': completed_count, 'units_total': 34, 'verification': verification,
        'show': show_ref, 'validation': validation_ref,
    })
    print(json.dumps({'completed': result}), flush=True)


if __name__ == '__main__':
    unit, action, *arguments = sys.argv[1:]
    scope = PAPER_OWNERS[unit]
    if action == 'collect-reviews':
        fixed = int(arguments[0])
        terminal_check = inspect_sequence_review_terminal if (unit, fixed) == ('TASK-021', 2210) else None
        reviews(scope=scope, inspect_reviews=partial(inspect_reviews, scope=scope, fixed=fixed, paper_protocol=True,
                                                     terminal_check=terminal_check),
                inspection_name=f'{scope.lower()}-mapped-review-stop-inspection-r{fixed}.json')
    elif action == 'selected-previews':
        independent_visual(int(arguments[0]), scope=scope)
    elif action == 'collect-synthesis':
        fixed = int(arguments[0])
        synthesize(partial(verify_synthesis, fixed=fixed, unit=unit), scope=scope, fixed=fixed)
    elif action == 'collect-integration':
        integrate(ref(arguments[0]), partial(verify_integration, unit=unit), scope=scope, unit_id=unit)
    elif action == 'close-plan':
        close(unit, {'path': arguments[0], 'sha256': arguments[1]})
    else:
        phase, slot = action.split('-')
        assert slot in ('SEN', 'IMPL') and phase in ('reserve', 'admit', 'release')
        if phase == 'reserve':
            reserve(slot, scope=scope, import_support=owner_support(unit), procedure=selected_procedure(unit, slot))
        else:
            admission(slot, release=phase == 'release', scope_id=scope, unit_id=unit)
