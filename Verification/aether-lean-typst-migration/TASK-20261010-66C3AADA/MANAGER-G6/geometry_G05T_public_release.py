"""Bind the originating owner to the exact reviewed local G05T public check."""

from datetime import datetime, timezone
import json
import subprocess
import sys

from collect_geometry_G05T_candidate import LEAF as CANDIDATE
from collect_geometry_reviews import put
from geometry_admission import contract, inspect_identity
from geometry_assignment import TOOLS
from geometry_corrected_reviews import output
from geometry_initial_stop import latest_roster
from geometry_integration_release import IMPL, last_stop
from geometry_manuscript_corrections import sent
from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


REVIEW = 'G6-GEOMETRY-RB-R1-G05T-FORMAL-REVIEWS'
PREPARED = MANAGER / 'geometry-G05T-originating-public-prepared.json'
FIXED = 1895
BOUND = FIXED + 1


def stage():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import formal_check as formal
    import records_v2 as records

    task = state()
    assert task['revision'] == FIXED
    o = task['orchestration']
    a = o['assignments'][IMPL]
    assert a['state'] == 'completed'
    details = load(contract('IMPL'))
    candidate_ref, review_ref = artifact(task, CANDIDATE), artifact(task, REVIEW)
    candidate, review = load(candidate_ref), load(review_ref)
    approval = load(candidate['target_approval'])
    target = records.target(candidate['target'])
    leaves = {kind: review[kind] for kind in ('scientific_review', 'nonvacuity_review')}
    evidence = []
    for kind, reference in leaves.items():
        value = formal._leaf(reference, kind)
        assert value['decision'] == 'approved' and value['target'] == candidate['target']
        assert value['exports'] == candidate['exports'] and value['source_model'] == target['source_model']
        owner, _ = formal._owned(reference, value)
        assert owner['function'] == 'reviewer' and owner['assignment_id'] == 'G6-GEOMETRY-RB'
        assert value['owner']['binding'] != candidate['binding'] and not value['recovery_claim']
        evidence.extend(records.refs(value))
    assert approval['decision'] == 'approved' and approval['target'] == candidate['target']
    prior_source = load(candidate['source_handoff'])
    for path, exact in prior_source['installed_sources'].items():
        assert ref(path) == exact
    directory = ROOT / details['release_directory']
    work = details['work'] + '/round1/G05T-public-check'
    precedent = ref(MANAGER.parent / 'work/G6-FOUNDATIONS-IMPL/decomposition-public-r1820/public.py')
    packet = output(directory / 'geometry-G05T-originating-public-input-r1895.json', {
        'kind': 'exact_reviewed_G05T_local_public_proof_input', 'assignment': IMPL, 'native_id': details['native_id'],
        'plan': ref(PLAN), 'baseline': details['baseline'], 'policy': details['policy'], 'acceptance': details['acceptance_id'],
        'synthesis': details['synthesis'], 'candidate': candidate_ref, 'review': review_ref, **leaves,
        'target': candidate['target'], 'approval': candidate['target_approval'], 'source_model': target['source_model'],
        'exports': candidate['exports'], 'names': candidate['ordered_declarations'],
        'input_closure': candidate['input_closure'],
        'gate_leaves': {k: candidate[k] for k in ('target_match', 'axiom_audit', 'kernel_recheck')},
        'runs': [candidate[k] for k in ('candidate_compile', 'candidate_export', 'trusted_export', 'replay')],
        'native_limits': candidate['proof_limits'],
        'python_limits': {'total_seconds': 300, 'memory_bytes': 8 << 30, 'diagnostic_bytes': 65536, 'raw_line_bytes': 8 << 20},
        'precedent': precedent, 'work': details['work'], 'evidence_work': work,
        'handoff': work + '/GEOMETRY-IMPL-R1-G05T-PUBLIC-HANDOFF.json',
        'scope': 'Use the exact existing native and independent review leaves. Assemble the current formal_check owner admission and standard payload, then invoke the installed formal_check.publish_check exactly once under the unchanged bounded Python supervisor. Retain the actual public producer return or exact refusal and terminal process evidence. No new Lean runs or canonical source changes are needed. Reopen the source and current draft and preserve the four collaboration checkpoints.',
    })
    catalog_raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                           '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(catalog_raw)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    role = {**a['role'], 'catalog': keep('geometry-G05T-originating-public-role-catalog-r1895.json', catalog_raw)}
    role_row = next(x for x in catalog['valid_roles'] if x['name'] == role['name'])
    assert (role['agents_sha256'], role['role_sha256']) == (role_row['agents_sha256'], role_row['role_sha256'])
    context = [details['baseline'], *o['subtasks'][SID]['baseline']['inputs'], details['synthesis'], candidate_ref, review_ref,
               candidate['target'], candidate['target_approval'], packet]
    assert len(context) == len({r['path'] for r in context}) == 10
    for reference in context:
        read(reference)
    additions = [x['path'] for x in [*context, *leaves.values(), *evidence, precedent] if not x['path'].startswith('/')]
    reads = list(dict.fromkeys([*a['fit']['reads'], *additions]))
    reads = [p for p in reads if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in reads)]
    fit = {**a['fit'], 'reads': reads}
    result = keep(PREPARED.name, encoded({'task': ref(TASK), 'plan': ref(PLAN), 'at': datetime.now(timezone.utc).isoformat(),
        'native': details['native_id'], 'role': role, 'packet': packet, 'context': context, 'fit': fit}))
    print(json.dumps({'prepared': result, 'packet': packet, 'context': context, 'read_paths': len(reads)}), flush=True)


def bind():
    task = state()
    p = load(ref(PREPARED))
    assert task['revision'] == FIXED and p['task'] == ref(TASK) and p['plan'] == ref(PLAN)
    roster = latest_roster()
    statuses = {r['agent_name']: r['agent_status'] for r in roster['receipt']['result']['agents']}
    assert {name for name, status in statuses.items() if status == 'running'} == {'/root', ACTOR}
    assert {name for name, status in statuses.items() if status == 'pending_init'} <= {p['native']}
    detail = load(contract('IMPL'))
    previous = load(ref(ROOT / detail['release_directory'] / 'geometry-G05T-originating-candidate-admission-r1890.json'))
    stopped = last_stop(p['native'], previous['native_identity'])
    queued = keep('geometry-G05T-originating-public-queue-r1895.json', encoded({
        'actual_send': sent(p['native'], p['at']), 'packet': p['packet'], 'context': p['context'], 'stopped': stopped}))
    runtime = keep('geometry-G05T-originating-public-runtime-r1895.json', encoded({
        'actual_roster': roster, 'stopped': stopped, 'same_native': p['native'], 'available_slots': 2,
        'effective_settings': ['gpt-6.1-sol', 'max']}))
    receipt = {'tool': 'collaboration.send_message', 'native_id': p['native'], 'artifact_sha256s': [r['sha256'] for r in p['context']],
               'evidence': f'Exact non-waking reviewed proof input {queued["path"]} SHA-256 {queued["sha256"]}.'}
    data = {'assignment_id': IMPL, 'role': p['role'], 'fit': p['fit'], 'context': p['context'], 'receipt': receipt,
            'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [runtime]},
            'reason': 'Bind the exact approved scientific and nonvacuity review leaves for the originating local public G05T producer.'}
    after = put(task, 'assignment.inputs', data, 'Bound the exact current reviewed G05T inputs for local public proof.',
                f'Actual same-native stop and exact queued context SHA-256 {queued["sha256"]}.',
                'Wake the exact originating producer and release the one bounded public call after verifying its current identity.')
    assert after['revision'] == BOUND
    result = keep(f'geometry-G05T-originating-public-bound-r{BOUND}.json', encoded({
        'task': ref(TASK), 'plan': ref(PLAN), 'prepared': ref(PREPARED), 'stopped': stopped, 'queued': queued}))
    print(json.dumps({'bound': result, 'task': ref(TASK)}), flush=True)


def release(ack):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope

    task = state()
    p = load(ref(PREPARED))
    bound = load(ref(MANAGER / f'geometry-G05T-originating-public-bound-r{BOUND}.json'))
    assert task['revision'] == BOUND and bound['task'] == ref(TASK) and bound['plan'] == ref(PLAN)
    assert ack['native_id'] == p['native'] and ack['thread_id'] == bound['stopped']['thread'] and ack['turn_id'] != bound['stopped']['turn']
    assert ack['packet'] == p['packet']['sha256'] and ack['context'] == [r['sha256'] for r in p['context']]
    assert ack['non_waking_handoff_visible'] and (ack['agents'], ack['role']) == (p['role']['agents_sha256'], p['role']['role_sha256'])
    observed = inspect_identity(ack)
    roster = latest_roster()
    assert any(r['agent_name'] == p['native'] and r['agent_status'] == 'running' for r in roster['receipt']['result']['agents'])
    o = task['orchestration']
    assert o['assignments'][IMPL]['fit'] == p['fit'] and o['assignments'][IMPL]['context'] == p['context']
    binding = {'task_path': bound['task']['path'], 'assignment': IMPL, 'actor': p['native'],
               'execution': o['execution_id'], 'generation': o['generation']}
    scope = admitted_scope(binding)
    packet = load(p['packet'])
    assert rel(scope) == packet['work']
    directory = (ROOT / p['packet']['path']).parent
    admission = output(directory / f'geometry-G05T-originating-public-admission-r{BOUND}.json', {
        'task': bound['task'], 'plan': bound['plan'], 'binding': binding, 'scope': rel(scope),
        'packet': p['packet'], 'ready': ack, 'native_identity': observed, 'actual_roster': roster})
    release_ref = output(directory / f'geometry-G05T-originating-public-release-r{BOUND}.json', {
        'kind': 'exact_current_G05T_originating_public_proof_release', 'task': bound['task'], 'plan': bound['plan'],
        'binding': binding, 'baseline': packet['baseline'], 'policy': packet['policy'], 'packet': p['packet'],
        'admission': admission, 'handoff': packet['handoff'],
        'release': 'Invoke the installed local public proof producer exactly once using the exact scoped review and native evidence. Record actual return or refusal and terminal evidence under the existing limits.'})
    print(json.dumps({'admission': admission, 'release': release_ref, 'handoff': packet['handoff']}), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'release':
        release(json.load(sys.stdin))
    else:
        {'stage': stage, 'bind': bind}[sys.argv[1]]()
