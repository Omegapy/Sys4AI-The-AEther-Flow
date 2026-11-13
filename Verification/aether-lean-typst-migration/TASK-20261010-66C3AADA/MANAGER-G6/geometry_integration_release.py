"""Prepare exact disjoint Geometry source and independent-target handoffs."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from collect_geometry_reviews import put
from collect_geometry_synthesis import ACCEPTANCE, LEAF
from geometry_admission import contract, implementation_release, inspect_identity
from geometry_assignment import TOOLS
from geometry_board import preserve
from geometry_corrected_reviews import output
from geometry_initial_stop import latest_roster
from geometry_manuscript_corrections import sent
from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


AID = 'G6-GEOMETRY-RA'
IMPL = 'G6-GEOMETRY-IMPL'
PREPARED = MANAGER / 'geometry-integration-initial-prepared.json'


def target_packet(task):
    own = load(contract('RA'))
    implementation = load(contract('IMPL'))
    common = load(own['common_packet'])
    frozen = load(common['paper_packet'])
    obligation, = [x for x in frozen['owned_obligation_resolution'] if x['claim_id'] == 'G05T']
    assert obligation['obligation']['id'] == 'OB-G05T'
    proposal = artifact(task, LEAF)
    assert implementation['synthesis'] == proposal and implementation['acceptance_id'] == ACCEPTANCE
    formal = load(implementation['formal_selection'])
    module, = [x for x in formal['modules'] if x['module'].endswith('.RestProjectorTensor')]
    semantics = {name: r['semantics_to_elaborate_independently'] for name, r in module['public_theorem_target_needs'].items()}
    assert len(semantics) == 7
    review = artifact(task, 'G6-GEOMETRY-RA-R1-V2-REVIEW-LEAF')
    verdict = load(review)
    assert verdict['outcome'] == 'passed'
    work = own['work'] + '/round1/independent-G05T-target'
    return {
        'kind': 'geometry_independent_G05T_target_preparation', 'assignment': AID, 'native_id': own['native_id'],
        'plan': ref(PLAN), 'baseline': own['baseline'], 'policy': own['policy'], 'memory': own['memory'],
        'common_packet': own['common_packet'], 'original_source': frozen['source'], 'frozen_packet': common['paper_packet'],
        'original_obligation': obligation, 'prior_mapped_review': review, 'mapped_candidate': verdict['mapped_candidate'],
        'accepted_synthesis': proposal, 'acceptance': ACCEPTANCE, 'module': module['module'], 'destination': module['destination'],
        'candidate_digest': module['candidate_source']['sha256'], 'semantics': semantics, 'native': common['native'],
        'trusted_ordered_dependency': formal['retained_Foundations_shared_sources'][0],
        'proof_contract': ref('docs/physics-research-records.md'), 'work': own['work'], 'target_work': work,
        'handoff': work + '/GEOMETRY-RA-G05T-TARGET-HANDOFF.json',
        'scope': 'Independently derive and seal the exact source-based seven-clause target before consulting B proof bodies. Prepare the separate trusted Lean type carrier, qualified compile/export and replay, exact expected elaborated types and a nonvacuous admissible Lorentz example. Provide the ordered finite-basis inverse-component correspondence or the precise retained open obligation. Use only the fixed reviewer work grant. The manager approves the independent target, and the separate implementer retains the selected candidate source.',
    }


def last_stop(native, observed):
    directory = Path('/Users/alex.omegapy/.codex/sessions')
    name = observed['source']
    assert Path(name).name == name and name.endswith(f'-{observed["thread_id"]}.jsonl')
    source, = directory.glob(f'????/??/??/{name}')
    latest, terminal, identity = None, None, None
    with source.open('rb') as stream:
        for raw in stream:
            row = json.loads(raw)
            value = row['payload']
            if row['type'] == 'session_meta' and value['id'] == observed['thread_id']:
                identity = value['source']['subagent']['thread_spawn']
            if row['type'] == 'turn_context':
                latest = value['turn_id']
            if row['type'] == 'event_msg' and value.get('type') == 'task_complete' and value['turn_id'] == observed['turn_id']:
                terminal = {'at': row['timestamp'], 'sha256': hashlib.sha256(raw).hexdigest()}
    assert identity['agent_path'] == native and latest == observed['turn_id'] and terminal
    return {'thread': observed['thread_id'], 'turn': latest, 'terminal': terminal}


def stage_and_reconcile(preflight):
    task = state()
    o = task['orchestration']
    assert task['revision'] == 1882 and o['assignments'][AID]['state'] == 'completed'
    original, ra = load(contract('IMPL')), load(contract('RA'))
    owner = o['assignments'][IMPL]
    assert owner['state'] == 'active' and owner['fit']['writes'] == original['writes']
    observed = load(ref(MANAGER / f'{IMPL}-verified-ready.json'))['observed']
    impl_stop = last_stop(original['native_id'], observed)
    roster = latest_roster()
    states = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert set(states[original['native_id']]) == {'completed'}
    missing = preflight['missing_reads']
    assert missing and len(missing) == len(set(missing)) and preflight['source_writes'] == preflight['native_runs'] == 0
    for destination, row in original['selected_sources'].items():
        assert row['preimage'] == {'state': 'absent'} and not (ROOT / destination).exists() and not (ROOT / destination).is_symlink()
        read(row['source'])
    for path in missing:
        assert not any(path == root or path.startswith(root.rstrip('/') + '/') for root in owner['fit']['reads'])
    verification = preserve('geometry-implementation-preflight-stop-r1882.json', {
        'task': ref(TASK), 'plan': ref(PLAN), 'preflight': preflight, 'original_native': observed, 'stop': impl_stop,
        'actual_roster': roster, 'confirmed_absent': list(original['selected_sources']),
    })
    catalog_raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                           '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(catalog_raw)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    catalog_name = 'geometry-integration-initial-role-catalog.json'
    cat = ref(MANAGER / catalog_name) if (MANAGER / catalog_name).exists() else keep(catalog_name, catalog_raw)
    assert read(cat) == catalog_raw
    release_dir = ROOT / original['release_directory']
    release_dir.mkdir(parents=True, exist_ok=True)
    impl_input = output(release_dir / 'geometry-integration-corrected-source-input.json', {
        'kind': 'exact_geometry_source_implementation_read_grant_correction',
        'contract': contract('IMPL'), 'acceptance': ACCEPTANCE, 'proposal': original['synthesis'],
        'additional_reads': missing, 'preflight': verification,
        'scope': 'Apply the exact selected canonical sources and verify an integrated Typst draft directly from the installed source after a separate current release. This is only the scoped read grant correction.',
    })
    target = target_packet(task)
    target_ref = output(ROOT / ra['release_directory'] / 'geometry-independent-G05T-target-input.json', target)
    baseline = o['subtasks'][SID]['baseline']
    target_context = [ra['baseline'], *baseline['inputs'], target['mapped_candidate'], contract('RA'),
                      target['prior_mapped_review'], target['accepted_synthesis'], target_ref]
    actions = {}
    for aid, own, packet, context, more_reads in (
        (IMPL, original, impl_input, [*owner['context'], impl_input], missing),
        (AID, ra, target_ref, target_context,
         [target['accepted_synthesis']['path'], target['prior_mapped_review']['path'], target_ref['path']]),
    ):
        assigned = o['assignments'][aid]
        role = {**assigned['role'], 'catalog': cat}
        entry = next(row for row in catalog['valid_roles'] if row['name'] == role['name'])
        assert (role['agents_sha256'], role['role_sha256']) == (entry['agents_sha256'], entry['role_sha256'])
        assert len(context) == len({r['path'] for r in context})
        for reference in context:
            read(reference)
        fit = {**assigned['fit'], 'reads': list(dict.fromkeys([*assigned['fit']['reads'], *more_reads]))}
        actions[aid] = {'native': own['native_id'], 'packet': packet, 'context': context, 'fit': fit, 'role': role}
    after = put(task, 'assignment.observe', {'assignment_id': IMPL, 'receipt': roster['receipt'], 'changes': [verification]},
                'Reconciled the stopped read-only Geometry implementer preflight.',
                f'Actual stopped native turn and unchanged source preimages SHA-256 {verification["sha256"]}.',
                'Bind the narrow exact read correction and the independent reviewer target context before waking either owner.')
    assert after['revision'] == 1883 and after['orchestration']['assignments'][IMPL]['state'] == 'completed'
    saved = keep(PREPARED.name, encoded({'task': ref(TASK), 'plan': ref(PLAN), 'at': datetime.now(timezone.utc).isoformat(),
                   'actions': actions, 'preflight': verification}))
    print(json.dumps({'prepared': saved, 'queues': {k: {'packet': v['packet'], 'native': v['native'], 'context': v['context']}
                     for k, v in actions.items()}}), flush=True)


def bind():
    task = state()
    prepared = load(ref(PREPARED))
    assert 1883 <= task['revision'] <= 1885 and prepared['plan'] == ref(PLAN)
    roster = latest_roster()
    status = {r['agent_name']: r['agent_status'] for r in roster['receipt']['result']['agents']}
    assert {name for name, value in status.items() if value == 'running'} == {'/root', ACTOR}
    assert {name for name, value in status.items() if value == 'pending_init'} <= {a['native'] for a in prepared['actions'].values()}
    stopped = {}
    for aid, action in prepared['actions'].items():
        if aid == IMPL:
            observed = load(ref(MANAGER / f'{IMPL}-verified-ready.json'))['observed']
        else:
            observed = load(ref(MANAGER / 'geometry-corrected-review-manager-admission-r1866.json'))['slots']['RA']['actual_identity']
        native = action['native']
        stopped[aid] = last_stop(native, observed)
        old = task['orchestration']['assignments'][aid]
        if old['context'] == action['context']:
            assert old['state'] == 'active'
            continue
        assert old['state'] == 'completed' and old['native_id'] == native
        for reference in action['context']:
            read(reference)
        queued = preserve(f'{aid}-geometry-integration-actual-queue.json', {
            'actual_send': sent(native, prepared['at']), 'native': native, 'packet': action['packet'],
            'exact_context': action['context'], 'previous_stopped_turn': stopped[aid], 'recipient_read_pending': True,
        })
        runtime = preserve(f'{aid}-geometry-integration-rebind-runtime.json', {
            'actual_roster': roster, 'available_slots': 2, 'selected_settings': ['gpt-6.1-sol', 'max'],
            'same_native': native, 'last_stopped': stopped[aid],
        })
        receipt = {'tool': 'collaboration.send_message', 'native_id': native,
                   'artifact_sha256s': [ref['sha256'] for ref in action['context']],
                   'evidence': f'Actual non-waking exact input send {queued["path"]} SHA-256 {queued["sha256"]}.'}
        data = {'assignment_id': aid, 'role': action['role'], 'fit': action['fit'], 'context': action['context'],
                'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [runtime]},
                'receipt': receipt, 'reason': 'Correct the exact canonical Typst read grant.' if aid == IMPL
                else 'Prepare the exact independent G05T target outside the accepted B candidate writes.'}
        task = put(task, 'assignment.inputs', data, f'Bound the exact same-native Geometry integration input to {aid}.',
                   f'Actual queued context and stopped identity SHA-256 {queued["sha256"]}.',
                   'Wake only the existing exact native identities after both rebinds commit.')
    assert task['revision'] == 1885
    bound = keep('geometry-integration-bound-r1885.json', encoded({'task': ref(TASK), 'plan': prepared['plan'],
                   'prepared': ref(PREPARED), 'stopped_native': stopped}))
    print(json.dumps({'bound': bound, 'task': ref(TASK)}), flush=True)


def release(acknowledgements):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope

    task = state()
    bound_ref = ref(MANAGER / 'geometry-integration-bound-r1885.json')
    bound = load(bound_ref)
    prepared = load(ref(PREPARED))
    assert task['revision'] == 1885 and bound['task'] == ref(TASK) and bound['plan'] == ref(PLAN)
    roster = latest_roster()
    status = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    o = task['orchestration']
    slots = {}
    for aid, action in prepared['actions'].items():
        ack = acknowledgements[aid]
        old = bound['stopped_native'][aid]
        assert ack['native_id'] == action['native'] and status[action['native']] == 'running'
        assert ack['thread_id'] == old['thread'] and ack['turn_id'] != old['turn']
        assert ack['packet'] == action['packet']['sha256'] and ack['context'] == [x['sha256'] for x in action['context']]
        assert ack['non_waking_handoff_visible'] and (ack['agents'], ack['role']) == (action['role']['agents_sha256'], action['role']['role_sha256'])
        actual = inspect_identity(ack)
        assert o['assignments'][aid]['context'] == action['context'] and o['assignments'][aid]['fit'] == action['fit']
        binding = {'task_path': bound['task']['path'], 'assignment': aid, 'actor': action['native'],
                   'execution': o['execution_id'], 'generation': o['generation']}
        scope = admitted_scope(binding)
        assert rel(scope) in action['fit']['writes']
        slots[aid] = {'actual_native': actual, 'ready': ack, 'binding': binding,
                      'packet': action['packet'], 'work': rel(scope)}
    assert set(o['assignments'][IMPL]['fit']['writes']).isdisjoint(o['assignments'][AID]['fit']['writes'])
    actual = keep('geometry-integration-current-admissions-r1885.json', encoded({
        'task': bound['task'], 'plan': bound['plan'], 'bound': bound_ref, 'slots': slots, 'actual_roster': roster,
    }))
    reviewer = slots[AID]
    packet = load(reviewer['packet'])
    directory = (ROOT / reviewer['packet']['path']).parent
    own_admission = output(directory / 'geometry-independent-G05T-target-admission-r1885.json', {
        'task': bound['task'], 'plan': bound['plan'], 'binding': reviewer['binding'], 'packet': reviewer['packet'],
        'work': reviewer['work'], 'native_identity': reviewer['actual_native'], 'manager_receipt': actual,
    })
    target = output(directory / 'geometry-independent-G05T-target-release-r1885.json', {
        'kind': 'exact_current_independent_G05T_target_release', 'task': bound['task'], 'plan': bound['plan'],
        'binding': reviewer['binding'], 'baseline': packet['baseline'], 'policy': packet['policy'],
        'packet': reviewer['packet'], 'admission': own_admission, 'handoff': packet['handoff'],
        'release': 'Use only the exact independent target scope and current qualified native owner. Retain exact admission, four board checkpoints, target evidence and stopped-process handoff.',
    })
    implementation_release(current_ready=actual)
    print(json.dumps({'manager_admissions': actual, 'independent_target': target, 'handoff': packet['handoff']}), flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['release']:
        release(json.load(sys.stdin))
    else:
        bind()
