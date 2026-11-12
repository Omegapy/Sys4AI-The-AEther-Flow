"""Record both read-only READY acknowledgements at one shared input head."""

from datetime import datetime, timezone
import json
import sys

from record_foundations_reads import native_observation
from task_operations import MANAGER, ROOT, TASK, encoded, event, keep, read, ref, state, task_state

FOLDER = 'native-proof-memory-r1697'
REVISION = 1770
INPUT_HEAD = 'a432d88f84220bc79fc999446e00d8bae78456a5d27cf6b57f3f59dfc77e9c47'
PREPARED = {
    'reviewer': ('foundations-model-identity-review-prepared-r1768.json',
                 '719e18464a713e2c95eeecaf1b003a01f6844acfb0a538e83312104ade58f44b'),
    'projector': ('foundations-projector-current-prepared-r1768.json',
                  '5f2977ae0690d71e0729c056f2214e6498bbe0204dfef23462ec95fd400203e8'),
}


def load(reference):
    return json.loads(read(reference))


def main():
    acknowledgements = json.load(sys.stdin)
    assert set(acknowledgements) == set(PREPARED)
    initial = state()
    head = ref(TASK)
    assert (initial['revision'],head['sha256']) == (REVISION,INPUT_HEAD)
    checked = []
    for label,(filename,sha) in PREPARED.items():
        prepared_ref = ref(MANAGER/FOLDER/filename)
        assert prepared_ref['sha256'] == sha
        prepared = load(prepared_ref)
        contract = load(prepared['contract'])
        assignment = initial['orchestration']['assignments'][contract['assignment_id']]
        role = assignment['role']
        ready = acknowledgements[label]
        assert assignment['state'] == 'active' and assignment['fit'] == contract['fit']
        assert assignment['context'] == prepared['context']
        assert (ready['task_revision'],ready['task_sha256']) == (REVISION,INPUT_HEAD)
        assert ready['native_id'] == assignment['native_id'] == contract['expected_native_id']
        assert ready['thread_id'] == contract['expected_thread_id']
        assert (ready['model'],ready['effort']) == ('gpt-6.1-sol','max')
        assert ready['role_agents_sha256'] == role['agents_sha256'] and ready['role_sha256'] == role['role_sha256']
        assert ready['catalog_sha256'] == role['catalog']['sha256']
        assert ready['ordered_context_sha256s'] == assignment['input_receipt']['artifact_sha256s']
        assert ready['ordered_context_sha256s'] == [item['sha256'] for item in prepared['context']]
        assert ready['required_reads'] == len(contract['required_reads_in_order']) == 12
        assert ready['context_reads'] == len(prepared['context']) == (9 if label == 'reviewer' else 6)
        assert ready['failed_reads'] == ready['writes'] == ready['native_calls'] == ready['proof_calls'] == 0
        for item in [*contract['required_reads_in_order'],*prepared['context'],role['catalog']]:
            read(item)
        task_state.orch.role(role, ROOT)
        direct = native_observation(ready)
        evidence = keep(f'{FOLDER}/foundations-paired-{label}-ready-r1770.json',encoded({
            'status':'verified_exact_read_only_native_ready','at':datetime.now(timezone.utc).isoformat(),
            'shared_task':head,'preparation':prepared_ref,'contract':prepared['contract'],'actual_ready':ready,
            'direct_native_observation':direct,'exact_role_catalog':role['catalog'],
            'ordered_role_and_governance':contract['required_reads_in_order'],'ordered_context':prepared['context'],
        }))
        checked.append((label,contract['assignment_id'],role,evidence))
    task = initial
    for label,assignment_id,role,evidence in checked:
        task = event(task['revision'],'assignment.reads',{'assignment_id':assignment_id,'role_reads':{
            'agents_sha256':role['agents_sha256'],'role_sha256':role['role_sha256'],
            'evidence':f"Same native selected settings and exact read-only role/context at shared r1770. {evidence['path']} SHA-256 {evidence['sha256']}."}},
            'Verified the exact ModelIdentity review role and input reads.' if label == 'reviewer' else 'Verified the exact independent Projector target role and input reads.',
            f'The actual selected settings and shared current role/context evidence are retained at {evidence["sha256"]}.',
            'Hold one common head for both fresh current and retained admissions, followed by separately scoped releases.')
    assert task['revision'] == 1772
    print(json.dumps({'shared_admission_head':ref(TASK),'revision':task['revision']}),flush=True)


if __name__ == '__main__':
    main()
