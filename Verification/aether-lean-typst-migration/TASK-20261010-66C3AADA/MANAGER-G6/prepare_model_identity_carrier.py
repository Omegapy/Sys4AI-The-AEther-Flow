"""Bind the stopped independent ModelIdentity owner to the exact carrier scope."""

from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

from task_operations import MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state, task_state

FOLDER = 'native-proof-memory-r1697'
NAMESPACE = MANAGER / FOLDER
TARGET = 'G6-FOUNDATIONS-INTEGRATION-TARGETS'
CONTRACT_NAME = f'{TARGET}-ModelIdentity-carrier-contract-r1753.json'


def include(name, sha):
    item = ref(NAMESPACE / name)
    assert item['sha256'] == sha, item
    return item


def covered(target, scopes):
    return any(target == prefix or target.startswith(prefix.rstrip('/') + '/') for prefix in scopes)


def main():
    task = state()
    assert task['revision'] == 1753 and ref(TASK)['sha256'] == '18a8ad739b7eb22275c922f867b09c7e2b478b57c4faf43e3aeb1c7d2a2b13b2'
    current = task['orchestration']['assignments'][TARGET]
    assert current['state'] == 'completed' and current['round'] == 2
    previous_contract = include(f'{TARGET}-ModelIdentity-contract-r1749-v2.json',
                                '4f406deee285fb2baaf40d7f094168cd82b7ce633612dab543db0150264d1813')
    packet_ref = include('foundations-model-identity-dependent-carrier-packet-r1753.json',
                         'a5deafe3636a89ec1a228df68447386be911c91f8e66bef77f19867021276223')
    packet = json.loads(read(packet_ref))
    previous_stop = include('foundations-model-identity-target-stopped-inspection-r1751.json',
                            'fc0238e1461c716a0d8d4d4313bd74315fc7ed091f5c5ff081dfefae8732d9b6')
    previous_outcome = artifact(task, f'{TARGET}-R2-MODEL-IDENTITY-TYPES-WITNESS')
    assert previous_outcome['sha256'] == 'befd4665e2e24633b1b9601e21134df25914680137181599c3bbabd100fc46c2'
    prior = json.loads(read(previous_contract))
    stop = json.loads(read(previous_stop))
    assert stop['handoff']['sha256'] == previous_outcome['sha256']
    assert stop['current_witness'] == packet['preserved_witness']
    assert len(stop['observed_pids_absent']) == 30
    assert prior['fit'] == current['fit'] and prior['round'] == current['round']
    task_state.orch.role(prior['role'], ROOT)
    for item in prior['required_reads_in_order']:
        read(item)
    assert packet['protected_independent_Logic'] == prior['selected_Logic']
    logic = json.loads(read(prior['selected_Logic']))
    closure = json.loads(read(logic['exact_independent_reference_closure']))
    assert len(closure['exact_refs']) == 183
    for item in closure['exact_refs']:
        if item['path'] == '/usr/bin/sandbox-exec':
            assert hashlib.sha256(Path(item['path']).read_bytes()).hexdigest() == item['sha256']
        else:
            assert covered(item['path'], prior['reads']), item
    assert packet['same_proof_targets'] == stop['current_selected_types']
    additional = [packet_ref, previous_stop, previous_outcome, packet['exact_scope'], packet['expected_row_projection'],
                  packet['exact_correspondence_specification']]
    for item in additional:
        read(item)
    contract_path = (NAMESPACE / CONTRACT_NAME).relative_to(ROOT).as_posix()
    reads = list(dict.fromkeys([*prior['reads'], *(item['path'] for item in additional), contract_path]))
    exact_scope = json.loads(read(packet['exact_scope']))
    assert covered(exact_scope['preserve_existing_witness']['path'], reads)
    assert not covered(exact_scope['exact_earlier_current_difference']['path'], reads)
    new_workspace = f"{prior['work']}/model-identity-carrier-r1755"
    assert not (ROOT / new_workspace).exists()
    assert not any(covered(item['path'], [new_workspace]) for item in closure['exact_refs'])
    assert not covered(stop['handoff']['path'], [new_workspace])
    fit = deepcopy(prior['fit'])
    fit.update(
        objective='Complete the independently authored ModelIdentity carrier dependency environment for Foundations TASK-015.',
        deliverable='A qualified trusted carrier and complete export with exact strict environment comparison and retained witness dependency equality, followed by the exact stopped handoff.',
        risk='Changing a theorem type, treating placeholders as proof, exposing an originating candidate proof, changing operative Logic or treating the finite witness as physical model recovery.',
        stop='Stop after actual exact trusted-carrier comparison and witness dependency validation or the first bounded refusal, preserving the prior typed carrier, witness and Logic.',
        reads=reads,
    )
    contract = {
        **prior, 'operation': 'complete_current_independent_ModelIdentity_dependent_carrier',
        'packet': packet_ref, 'prior_observed_stop': previous_stop, 'verified_typed_witness_handoff': previous_outcome,
        'context_before_contract': [prior['baseline'], prior['policy'], prior['selected_Logic'], previous_outcome, packet_ref],
        'reads': reads, 'fit': fit, 'new_attempt_workspace': new_workspace,
        'bootstrap': 'Read only. Reopen the twelve ordered required reads, six committed context references, native identity and effective selected settings. Wait for fresh current admission and separate substantive release.',
        'preserve_prior_evidence': 'Only fresh ModelIdentity carrier attempt files under the new attempt workspace. Preserve existing Logic, typed carrier, replayed witness and records. The existing native owner requires the exact registered generic root.',
        'prior_science_without_originating_proofs': 'Use the hash-only projection and supplied exact structural specification. Do not read the originating candidate theorem bodies or its complete export.',
    }
    contract_ref = keep(f'{FOLDER}/{CONTRACT_NAME}', encoded(contract))
    assert contract_ref['path'] == contract_path
    context = [*contract['context_before_contract'], contract_ref]
    task_state.orch.fit(fit, ROOT)
    prepared = keep(f'{FOLDER}/foundations-model-identity-carrier-prepared-r1753.json', encoded({
        'status': 'prepared_exact_same_completed_native_model_identity_carrier_context', 'at': datetime.now(timezone.utc).isoformat(),
        'task': ref(TASK), 'contract': contract_ref, 'context': context, 'previous_contract': previous_contract, 'previous_observed_stop': previous_stop,
        'exact_read_count': len(reads), 'independent_logic_closure_count': len(closure['exact_refs']),
        'write_root_required_by_existing_owner': fit['writes'], 'confined_new_attempt_workspace': new_workspace,
        'role': contract['role'], 'native': contract['expected_native_id'], 'expected_thread': contract['expected_thread_id'],
    }))
    print(json.dumps({'prepared': prepared, 'contract': contract_ref, 'context': context, 'read_grants': len(reads)}, indent=2))


if __name__ == '__main__':
    main()
