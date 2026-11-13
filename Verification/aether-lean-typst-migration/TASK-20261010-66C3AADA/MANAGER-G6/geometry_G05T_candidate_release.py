"""Bind and release the exact originating integrated G05T native candidate run."""

from datetime import datetime, timezone
import json
import subprocess
import sys

from collect_geometry_initial_integration import AID, COMPLETE, IMPL, LEAVES
from collect_geometry_reviews import put
from geometry_admission import contract, inspect_identity
from geometry_assignment import TOOLS
from geometry_corrected_reviews import output
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from geometry_manuscript_corrections import sent
from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


PREPARED = MANAGER / 'geometry-G05T-originating-candidate-prepared.json'
BOUND = COMPLETE + 1


def stage():
    task = state()
    assert task['revision'] == COMPLETE
    o = task['orchestration']
    selected = load(contract('IMPL'))
    assignment = o['assignments'][IMPL]
    assert assignment['state'] == 'completed' and assignment['acceptance_id'] == selected['acceptance_id']
    adoption_ref = ref(MANAGER / f'geometry-G05T-approved-target-r{COMPLETE}-v2/adoption.json')
    approved = load(adoption_ref)
    assert approved['status'] == 'exact_independent_G05T_target_approved' and approved['task'] == ref(TASK) and approved['plan'] == ref(PLAN)
    source_stage = artifact(task, LEAVES[IMPL])
    target_support = artifact(task, LEAVES[AID])
    assert approved['registered_target_support'] == target_support
    integrated = load(source_stage)
    tensor_source, = [r for p, r in integrated['installed_sources'].items() if p.endswith('/RestProjectorTensor.lean')]
    assert ref(tensor_source['path']) == tensor_source
    env = load(approved['environment'])
    assert env['additional_imports'] == approved['candidate_imports'] and len(env['additional_imports']) == 2
    directory = ROOT / selected['release_directory']
    work = selected['work'] + '/round1/G05T-native-candidate'
    packet = output(directory / 'geometry-G05T-originating-candidate-input-r1889.json', {
        'kind': 'geometry_G05T_exact_integrated_candidate', 'assignment': IMPL, 'native_id': selected['native_id'],
        'acceptance': selected['acceptance_id'], 'synthesis': selected['synthesis'], 'baseline': selected['baseline'],
        'policy': selected['policy'], 'plan': ref(PLAN), 'current_source_handoff': source_stage, 'independent_support': target_support,
        'adoption': adoption_ref, 'target': approved['target'], 'target_approval': approved['approval'],
        'environment': approved['environment'], 'trusted_export': approved['trusted_export'],
        'source': tensor_source, 'module': 'AEtherFlow.GRBenchmark.RestProjectorTensor',
        'source_root': 'aether-flow-ontology/lean', 'imports': approved['candidate_imports'],
        'names': approved['ordered_theorems'], 'profile': env['profile'], 'qualification': env['qualification'],
        'proof_limits': integrated['proof_limits'], 'work': selected['work'], 'evidence_work': work,
        'handoff': work + '/GEOMETRY-IMPL-R1-G05T-NATIVE-CANDIDATE-HANDOFF.json',
        'scope': 'Run the installed compile_module, export_module and replay_module for the exact installed candidate source and the exact approved two import records. Generate the seven exact declaration_export leaves and bounded structural/environment/axiom/replay evidence. Preserve all canonical sources and the qualified draft. Return an exact stopped handoff for separate scientific and nonvacuity review. Public publish_check follows those independent reviews.',
    })
    catalog_raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                           '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(catalog_raw)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    role = {**assignment['role'], 'catalog': keep('geometry-G05T-originating-role-catalog-r1889.json', catalog_raw)}
    entry = next(row for row in catalog['valid_roles'] if row['name'] == role['name'])
    assert (entry['agents_sha256'], entry['role_sha256']) == (role['agents_sha256'], role['role_sha256'])
    context = [selected['baseline'], *o['subtasks'][SID]['baseline']['inputs'], selected['synthesis'], source_stage, target_support,
               approved['target'], approved['approval'], packet]
    assert len(context) == len({r['path'] for r in context}) == 10
    for reference in context:
        read(reference)
    additions = [r['path'] for r in [*context, adoption_ref, *approved['trusted_references']] if not r['path'].startswith('/')]
    reads = list(dict.fromkeys([*assignment['fit']['reads'], *additions]))
    reads = [p for p in reads if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in reads)]
    fit = {**assignment['fit'], 'reads': reads}
    receipt = keep(PREPARED.name, encoded({'task': ref(TASK), 'plan': ref(PLAN), 'at': datetime.now(timezone.utc).isoformat(),
        'native': selected['native_id'], 'role': role, 'packet': packet, 'context': context, 'fit': fit}))
    print(json.dumps({'prepared': receipt, 'packet': packet, 'context': context, 'read_paths': len(reads)}), flush=True)


def bind():
    task = state()
    assert task['revision'] == COMPLETE
    p = load(ref(PREPARED))
    assert p['task'] == ref(TASK) and p['plan'] == ref(PLAN)
    roster = latest_roster()
    states = {r['agent_name']: r['agent_status'] for r in roster['receipt']['result']['agents']}
    assert {k for k, v in states.items() if v == 'running'} == {'/root', ACTOR}
    assert {k for k, v in states.items() if v == 'pending_init'} <= {p['native']}
    previous = load(ref(MANAGER / 'geometry-integration-current-admissions-r1885.json'))['slots'][IMPL]['actual_native']
    stopped = last_stop(p['native'], previous)
    queued = keep('geometry-G05T-originating-candidate-queue-r1889.json', encoded({
        'actual_send': sent(p['native'], p['at']), 'packet': p['packet'], 'context': p['context'], 'last_stop': stopped,
    }))
    runtime = keep('geometry-G05T-originating-candidate-runtime-r1889.json', encoded({
        'actual_roster': roster, 'same_native': p['native'], 'last_stop': stopped, 'available_slots': 2,
        'effective_settings': ['gpt-6.1-sol', 'max'],
    }))
    receipt = {'tool': 'collaboration.send_message', 'native_id': p['native'], 'artifact_sha256s': [r['sha256'] for r in p['context']],
               'evidence': f'Actual queued originating proof input {queued["path"]} SHA-256 {queued["sha256"]}.'}
    data = {'assignment_id': IMPL, 'role': p['role'], 'fit': p['fit'], 'context': p['context'], 'receipt': receipt,
            'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [runtime]},
            'reason': 'Run the installed integrated G05T native candidate route against the exact approved independent target.'}
    after = put(task, 'assignment.inputs', data, 'Bound the exact current independent G05T proof target to the originating implementer.',
                f'Exact same-native stop and queued context SHA-256 {queued["sha256"]}.',
                'Wake the exact same implementer, verify actual context and release the scoped native candidate run.')
    assert after['revision'] == BOUND
    evidence = keep(f'geometry-G05T-originating-candidate-bound-r{BOUND}.json', encoded({
        'task': ref(TASK), 'plan': ref(PLAN), 'prepared': ref(PREPARED), 'stopped': stopped, 'queued': queued,
    }))
    print(json.dumps({'bound': evidence, 'task': ref(TASK)}), flush=True)


def release(ack):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope

    task = state()
    p = load(ref(PREPARED))
    bound_ref = ref(MANAGER / f'geometry-G05T-originating-candidate-bound-r{BOUND}.json')
    b = load(bound_ref)
    assert task['revision'] == BOUND and b['task'] == ref(TASK) and b['plan'] == ref(PLAN)
    assert ack['native_id'] == p['native'] and ack['thread_id'] == b['stopped']['thread'] and ack['turn_id'] != b['stopped']['turn']
    assert ack['packet'] == p['packet']['sha256'] and ack['context'] == [r['sha256'] for r in p['context']]
    assert ack['non_waking_handoff_visible'] and (ack['agents'], ack['role']) == (p['role']['agents_sha256'], p['role']['role_sha256'])
    observed = inspect_identity(ack)
    roster = latest_roster()
    assert any(r['agent_name'] == p['native'] and r['agent_status'] == 'running' for r in roster['receipt']['result']['agents'])
    o = task['orchestration']
    assert o['assignments'][IMPL]['context'] == p['context'] and o['assignments'][IMPL]['fit'] == p['fit']
    binding = {'task_path': b['task']['path'], 'assignment': IMPL, 'actor': p['native'],
               'execution': o['execution_id'], 'generation': o['generation']}
    scope = admitted_scope(binding)
    packet = load(p['packet'])
    assert rel(scope) == packet['work'] and ref(packet['source']['path']) == packet['source']
    directory = (ROOT / p['packet']['path']).parent
    admission = output(directory / f'geometry-G05T-originating-candidate-admission-r{BOUND}.json', {
        'task': b['task'], 'plan': b['plan'], 'binding': binding, 'scope': rel(scope), 'packet': p['packet'],
        'native_identity': observed, 'ready': ack, 'actual_roster': roster, 'bound': bound_ref,
    })
    evidence = output(directory / f'geometry-G05T-originating-candidate-release-r{BOUND}.json', {
        'kind': 'exact_current_geometry_G05T_integrated_candidate_release', 'task': b['task'], 'plan': b['plan'],
        'binding': binding, 'baseline': packet['baseline'], 'policy': packet['policy'], 'packet': p['packet'],
        'admission': admission, 'handoff': packet['handoff'],
        'release': 'Use the exact approved source, imports and declaration targets with the existing installed native owner. Retain the current admission, four board checkpoints, exact output, and stopped-process evidence for independent review.',
    })
    print(json.dumps({'release': evidence, 'admission': admission, 'handoff': packet['handoff']}), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'release':
        release(json.load(sys.stdin))
    else:
        {'stage': stage, 'bind': bind}[sys.argv[1]]()
