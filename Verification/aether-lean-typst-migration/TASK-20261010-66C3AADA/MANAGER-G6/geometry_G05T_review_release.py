"""Release the exact G05T scientific and nonvacuity review to the existing B reviewer."""

from datetime import datetime, timezone
import json
import subprocess
import sys

from collect_geometry_G05T_candidate import COMPLETE, LEAF
from collect_geometry_reviews import put
from geometry_admission import contract, inspect_identity
from geometry_assignment import TOOLS
from geometry_board import capture
from geometry_corrected_reviews import output
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from geometry_manuscript_corrections import sent
from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


RB = 'G6-GEOMETRY-RB'
PREPARED = MANAGER / 'geometry-G05T-scientific-review-prepared.json'
BOUND = COMPLETE + 1


def stage():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import formal_check as formal

    task = state()
    assert task['revision'] == COMPLETE
    o = task['orchestration']
    own = load(contract('RB'))
    reviewer = o['assignments'][RB]
    assert reviewer['state'] == 'completed' and reviewer['native_id'] == own['native_id']
    candidate = artifact(task, LEAF)
    h = load(candidate)
    assert h['status'] == 'ready_for_independent_scientific_and_nonvacuity_review'
    previous = artifact(task, 'G6-GEOMETRY-RB-R1-V2-REVIEW-LEAF')
    mapped = load(previous)
    assert mapped['outcome'] == 'passed'
    adoption = load(ref(MANAGER / 'geometry-G05T-approved-target-r1889-v2/adoption.json'))
    assert h['target'] == adoption['target'] and h['target_approval'] == adoption['approval']
    board = capture('G05T-pre-review')
    seen = load(board)
    assert seen['task'] == ref(TASK) and not seen['material']
    formal_sources = [h['input_closure'], h['target_match'], h['axiom_audit'], h['kernel_recheck'], *h['exports']]
    # These are the actual stable formal leaves. Their typed retained owners stop
    # traversal before historical Task snapshots can become live references.
    candidate_closure = formal._trusted_references(formal_sources)
    catalog_raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                           '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(catalog_raw)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    role = {**reviewer['role'], 'catalog': keep('geometry-G05T-scientific-review-role-catalog-r1892.json', catalog_raw)}
    entry = next(r for r in catalog['valid_roles'] if r['name'] == role['name'])
    assert (entry['agents_sha256'], entry['role_sha256']) == (role['agents_sha256'], role['role_sha256'])
    directory = ROOT / own['release_directory']
    work = own['work'] + '/round1/G05T-scientific-nonvacuity-review'
    packet = output(directory / 'geometry-G05T-scientific-review-input-r1892.json', {
        'kind': 'exact_independent_geometry_G05T_review_input', 'assignment': RB, 'native_id': own['native_id'],
        'plan': ref(PLAN), 'baseline': own['baseline'], 'policy': own['policy'], 'common': own['common_packet'],
        'previous_mapped_review': previous, 'current_mapped_candidate': mapped['mapped_candidate'], 'contract': contract('RB'),
        'candidate': candidate, 'target': h['target'], 'approval': h['target_approval'],
        'source_model': adoption['source_model'], 'admissibility': adoption['admissibility'],
        'question': adoption['question'], 'source': h['source'], 'exports': h['exports'],
        'ordered_declarations': h['ordered_declarations'], 'current_gate_evidence': formal_sources[:4],
        'native_runs': [h['candidate_compile'], h['candidate_export'], h['replay']],
        'bounded_candidate_comparison': h['bounded_python_comparison'], 'board_snapshot': seen['snapshot'],
        'independent_trusted_comparison': adoption['independent_comparison'], 'work': own['work'], 'review_work': work,
        'handoff': work + '/GEOMETRY-RB-R1-G05T-FORMAL-REVIEWS-HANDOFF.json',
        'scientific_scope': ['assumptions', 'definitions', 'instances', 'coercions', 'origin', 'domain', 'noncircularity'],
        'nonvacuity_scope': ['admissible_model', 'hypotheses_satisfied'],
        'scope': 'Review all seven actual export leaves against the approved adopted-GR question and source model. Check the Lorentz witness, explicit metric duality and finite-basis inverse-column correspondence from their exact qualified evidence. Produce separate formal_scientific_review and formal_nonvacuity_review leaves for the identical export list, using actual retained owner and exact evidence. Preserve the prior independent B verdict, four scoped board checkpoints and terminal handoff. Keep new scoped proof status, rank/signature, global or source recovery distinct. New native execution is unnecessary when the existing exact evidence suffices.',
    })
    context = [own['baseline'], *o['subtasks'][SID]['baseline']['inputs'], mapped['mapped_candidate'], contract('RB'),
               previous, candidate, h['target'], h['target_approval'], packet]
    assert len(context) == len({item['path'] for item in context}) == 11
    for item in context:
        read(item)
    exact = [*context, *adoption['trusted_references'], *candidate_closure, seen['snapshot'],
             h['bounded_python_comparison'], adoption['independent_comparison']]
    additions = [r['path'] for r in exact if not r['path'].startswith('/')]
    reads = list(dict.fromkeys([*reviewer['fit']['reads'], *additions]))
    reads = [p for p in reads if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in reads)]
    fit = {**reviewer['fit'], 'reads': reads}
    receipt = keep(PREPARED.name, encoded({'task': ref(TASK), 'plan': ref(PLAN), 'at': datetime.now(timezone.utc).isoformat(),
        'native': own['native_id'], 'role': role, 'packet': packet, 'context': context, 'fit': fit, 'board': board}))
    print(json.dumps({'prepared': receipt, 'packet': packet, 'context': context, 'read_paths': len(reads)}), flush=True)


def bind():
    task = state()
    assert task['revision'] == COMPLETE
    p = load(ref(PREPARED))
    assert p['task'] == ref(TASK) and p['plan'] == ref(PLAN)
    roster = latest_roster()
    status = {r['agent_name']: r['agent_status'] for r in roster['receipt']['result']['agents']}
    assert {name for name, value in status.items() if value == 'running'} == {'/root', ACTOR}
    assert {name for name, value in status.items() if value == 'pending_init'} <= {p['native']}
    observed = load(ref(MANAGER / 'geometry-corrected-review-manager-admission-r1866.json'))['slots']['RB']['actual_identity']
    stopped = last_stop(p['native'], observed)
    queued = keep('geometry-G05T-scientific-review-queue-r1892.json', encoded({
        'actual_send': sent(p['native'], p['at']), 'packet': p['packet'], 'exact_context': p['context'], 'stopped': stopped,
    }))
    runtime = keep('geometry-G05T-scientific-review-runtime-r1892.json', encoded({
        'actual_roster': roster, 'same_native': p['native'], 'stopped': stopped, 'available_slots': 2,
        'effective_settings': ['gpt-6.1-sol', 'max'],
    }))
    receipt = {'tool': 'collaboration.send_message', 'native_id': p['native'], 'artifact_sha256s': [r['sha256'] for r in p['context']],
               'evidence': f'Exact queued current independent review {queued["path"]} SHA-256 {queued["sha256"]}.'}
    data = {'assignment_id': RB, 'role': p['role'], 'fit': p['fit'], 'context': p['context'], 'receipt': receipt,
            'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [runtime]},
            'reason': 'Review the seven exact current integrated G05T exports and source model, preserving the independent B mapping.'}
    after = put(task, 'assignment.inputs', data, 'Bound the exact current integrated G05T evidence to the same independent B reviewer.',
                f'Actual non-waking input receipt and exact stopped identity SHA-256 {queued["sha256"]}.',
                'Verify the same native current context before releasing the independent scientific and nonvacuity review.')
    assert after['revision'] == BOUND
    result = keep(f'geometry-G05T-scientific-review-bound-r{BOUND}.json', encoded({
        'task': ref(TASK), 'plan': p['plan'], 'prepared': ref(PREPARED), 'stopped': stopped, 'queued': queued,
    }))
    print(json.dumps({'bound': result, 'task': ref(TASK)}), flush=True)


def release(ack):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope

    task = state()
    p = load(ref(PREPARED))
    b = load(ref(MANAGER / f'geometry-G05T-scientific-review-bound-r{BOUND}.json'))
    assert task['revision'] == BOUND and b['task'] == ref(TASK) and b['plan'] == ref(PLAN)
    assert ack['native_id'] == p['native'] and ack['thread_id'] == b['stopped']['thread'] and ack['turn_id'] != b['stopped']['turn']
    assert ack['packet'] == p['packet']['sha256'] and ack['context'] == [r['sha256'] for r in p['context']]
    assert ack['non_waking_handoff_visible'] and (ack['agents'], ack['role']) == (p['role']['agents_sha256'], p['role']['role_sha256'])
    native = inspect_identity(ack)
    roster = latest_roster()
    assert any(r['agent_name'] == p['native'] and r['agent_status'] == 'running' for r in roster['receipt']['result']['agents'])
    o = task['orchestration']
    assert o['assignments'][RB]['fit'] == p['fit'] and o['assignments'][RB]['context'] == p['context']
    binding = {'task_path': b['task']['path'], 'assignment': RB, 'actor': p['native'],
               'execution': o['execution_id'], 'generation': o['generation']}
    scope = admitted_scope(binding)
    packet = load(p['packet'])
    assert rel(scope) == packet['work']
    directory = (ROOT / p['packet']['path']).parent
    admission = output(directory / f'geometry-G05T-scientific-review-admission-r{BOUND}.json', {
        'task': b['task'], 'plan': b['plan'], 'binding': binding, 'scope': rel(scope), 'packet': p['packet'],
        'native_identity': native, 'ready': ack, 'actual_roster': roster,
    })
    release_ref = output(directory / f'geometry-G05T-scientific-review-release-r{BOUND}.json', {
        'kind': 'exact_current_G05T_independent_scientific_and_nonvacuity_review_release', 'task': b['task'], 'plan': b['plan'],
        'binding': binding, 'baseline': packet['baseline'], 'policy': packet['policy'], 'packet': p['packet'],
        'admission': admission, 'handoff': packet['handoff'],
        'release': 'Use the installed current scope, retain exact Task admission and four board checkpoints, and produce the exact independent scientific and nonvacuity verdict leaves and stopped handoff.',
    })
    print(json.dumps({'release': release_ref, 'admission': admission, 'handoff': packet['handoff']}), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'release':
        release(json.load(sys.stdin))
    else:
        {'stage': stage, 'bind': bind}[sys.argv[1]]()
