"""Commit both observed non-waking handoffs before either native owner is woken."""

import json

from inspect_foundations_public_proof import log_rows
from task_operations import MANAGER, TASK, encoded, event, keep, read, ref, state

FOLDER = 'native-proof-memory-r1697'
HEAD = 1768
MANAGER_THREAD = '01a1cbbd-d550-7bb3-ba1d-9a705137b449'
PROJECTOR = 'foundations_integration_targets'
REVIEWER = 'foundations_rb'


def load(reference):
    return json.loads(read(reference))


def observations():
    calls = {}
    outcomes = {}
    for row, digest in log_rows(MANAGER_THREAD):
        value = row.get('payload', {})
        if value.get('type') == 'function_call' and value.get('namespace') == 'collaboration':
            operation = value['name']
            arguments = json.loads(value['arguments'])
            label = 'roster' if operation == 'list_agents' and arguments == {} else arguments.get('target')
            if label == 'roster' or operation == 'send_message' and label in {PROJECTOR, REVIEWER}:
                calls[value['call_id']] = (label, operation, digest)
        if value.get('type') == 'function_call_output' and value.get('call_id') in calls:
            label, operation, source = calls[value['call_id']]
            outcomes[label] = {'at':row['timestamp'],'tool':'collaboration.'+operation,'actual_call_sha256':source,
                               'actual_result_sha256':digest,'output':value['output']}
    return outcomes


def exact(path, digest):
    result = ref(MANAGER / FOLDER / path)
    assert result['sha256'] == digest
    return result


def main():
    task = state()
    boundary = ref(TASK)
    assert task['revision'] == HEAD and boundary['sha256'] == 'f57f61f8cf27348493731e754bbcc9d15a28ecb9c9ade7317f0cf69610778029'
    references = {
        REVIEWER: exact('foundations-model-identity-review-prepared-r1768.json',
                        '719e18464a713e2c95eeecaf1b003a01f6844acfb0a538e83312104ade58f44b'),
        PROJECTOR: exact('foundations-projector-current-prepared-r1768.json',
                         '5f2977ae0690d71e0729c056f2214e6498bbe0204dfef23462ec95fd400203e8'),
    }
    messages = {
        REVIEWER: 'Queue the exact same-native ModelIdentity independent scientific and nonvacuity review on the unchanged Foundations R6 slot. This is a non-waking notice. Ordered context is bound by `MANAGER-G6/native-proof-memory-r1697/G6-FOUNDATIONS-RB-ModelIdentity-review-contract-r1768.json` SHA-256 `0e370bb39981568dd751a300dcafe609f63155b56c6282245f3ff4be45c335ac`, and exact packet `foundations-model-identity-review-packet-r1768.json` SHA-256 `3bdd8a49e4a89835ca2b1cd3354ffb92298efab8f9b0ae6a3d70518c5b85b16b` in that directory. The contract identifies the eight preceding exact references in order and is itself ninth. Preserve your first mapped assessment. Wait for the common committed context head, read-only wake, current and retained admission, and a separate substantive release.',
        PROJECTOR: 'Queue the exact same-native round-3 independent ordered Projector preparation. This is a non-waking notice. Ordered context is bound by `MANAGER-G6/native-proof-memory-r1697/G6-FOUNDATIONS-INTEGRATION-TARGETS-Projector-current-contract-r1768.json` SHA-256 `a55fe02e1c47bae33e72ce828aff4c0e0d0c2994f76ff279081542be25ef0522`, and exact packet `foundations-independent-projector-input-preparation-r1762.json` SHA-256 `bbe85cf7024bc147e612f3958416e7d970a938c5a132bd952548ace4780f7ec6` in that directory. The contract identifies the five preceding exact references in order and is itself sixth. Preserve every selected earlier ModelIdentity/Logic reference. Wait for the common committed context head, read-only wake, current and retained admission, and a separate substantive release.',
    }
    actual = observations()
    roster = actual['roster']
    visible = json.loads(roster.pop('output'))
    occupied = sum(row['agent_status'] in ('running','pending_init') for row in visible['agents'])
    assert occupied == 2
    assert all(actual[label]['output'] == '' and actual[label]['at'] <= roster['at'] for label in references)
    roster_ref = keep(f'{FOLDER}/foundations-model-review-and-projector-roster-r1768.json',encoded({
        **roster,'actual_result':visible,'task':boundary,'available_slots':2,'depth':2,
    }))
    for index, (label, prepared_ref) in enumerate(references.items()):
        prep = load(prepared_ref)
        contract = load(prep['contract'])
        assignment = task['orchestration']['assignments'][contract['assignment_id']]
        assert prep['task'] == boundary and assignment['state'] == 'completed'
        assert assignment['native_id'] == prep['native_id'] == contract['expected_native_id']
        for item in prep['context']:
            read(item)
        sent = keep(f'{FOLDER}/foundations-paired-{label}-sent-r1768.json',encoded({
            **actual[label],'arguments':{'target':label,'message':messages[label]},
            'task_pre_pair':boundary,'preparation':prepared_ref,'context':prep['context'],
        }))
        data = {
            'assignment_id':contract['assignment_id'],'role':prep['role'],'fit':prep['fit'],'context':prep['context'],
            'runtime':{'available_slots':2-index,'depth':2,'evidence':[roster_ref],
                       'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent']},
            'receipt':{'tool':'collaboration.send_message','native_id':prep['native_id'],
                       'artifact_sha256s':[item['sha256'] for item in prep['context']],
                       'evidence':f"Exact actual non-waking input delivery {sent['path']} SHA-256 {sent['sha256']}."},
            'reason':('Review the exact stopped ModelIdentity theorem candidate and finite witness on the unchanged mapped Foundations R6 assignment.'
                      if label == REVIEWER else
                      'Use the same independent target owner and exact round-3 Projector inputs with protected previous Logic and ModelIdentity bytes.'),
        }
        task = event(task['revision'],'assignment.inputs',data,
                     'Committed the exact existing ModelIdentity reviewer inputs.' if label == REVIEWER else 'Committed the exact existing independent Projector target inputs.',
                     f'Actual non-waking send and ordered input digests are retained at {sent["sha256"]}.',
                     'Wake both exact actors read-only at the common committed head after both inputs events are visible.')
    assert task['revision'] == 1770
    print(json.dumps({'paired_committed_head':ref(TASK),'revision':task['revision']}),flush=True)


if __name__ == '__main__':
    main()
