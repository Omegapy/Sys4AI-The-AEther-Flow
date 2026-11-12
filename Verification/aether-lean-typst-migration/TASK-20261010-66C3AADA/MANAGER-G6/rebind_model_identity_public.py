"""Record the originating owner's actual same-native context and READY receipts."""

from datetime import datetime, timezone
from hashlib import sha256
import argparse
import json
import sys

from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER, NATIVE, ORIGIN, THREAD, load
from record_foundations_reads import native_observation
from task_operations import MANAGER, ROOT, TASK, encoded, event, keep, read, ref, state, task_state

MANAGER_THREAD = '01a1cbbd-d550-7bb3-ba1d-9a705137b449'
PHASES = {
    'model-identity-public': (
        'ModelIdentity public checks','previous_completed_typed_return',
        'Use the same originating implementer for one exact reviewed nine-theorem ModelIdentity public proof and two exact separate inductive statements. Preserve all native runs and evidence.',
    ),
    'ordered-projector': (
        'ordered Projector proof candidate','previous_completed_model_public_stop',
        'Use the same originating implementer for the exact unchanged RestSpace compile, complete export, fresh replay and two typed theorem exports. Preserve independent targets and accepted source evidence.',
    ),
    'ordered-projector-public': (
        'ordered Projector public proof check','previous_completed_projector_stop',
        'Use the same originating implementer for one genuine public check of the two exact independently reviewed ordered Projector theorems. Preserve every previous native run.',
    ),
}


def actual_tool(call_id, function):
    request = None
    for row, digest in log_rows(MANAGER_THREAD):
        item = row.get('payload', {})
        if item.get('call_id') != call_id:
            continue
        if item['type'] == 'function_call':
            assert item['namespace'] == 'collaboration' and item['name'] == function
            request = {'arguments':json.loads(item['arguments']),'call_sha256':digest}
            if function == 'send_message' and item.get('encrypted_content'):
                request['persisted_message_encrypted'] = True
        if item['type'] == 'function_call_output':
            assert request
            return {**request,'tool':f'collaboration.{function}','actual_result':item['output'],
                    'result_sha256':digest,'at':row['timestamp']}
    raise AssertionError(f'Missing actual {function} result.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation',choices=['inputs','reads'])
    parser.add_argument('prepared_revision',type=int)
    parser.add_argument('--phase',choices=PHASES,default='model-identity-public')
    parser.add_argument('--send-call')
    parser.add_argument('--roster-call')
    parser.add_argument('--attempt',type=int,default=1)
    args = parser.parse_args()
    r = args.prepared_revision
    label = f'foundations-originating-{args.phase}'
    source = ref(MANAGER/FOLDER/f'{label}-prepared-r{r}.json')
    prep = load(source)
    contract = load(prep['contract'])
    packet = load(prep['packet'])
    task_ref = ref(TASK)
    task = state()
    current = task['orchestration']['assignments'][ORIGIN]
    assert current['native_id'] == NATIVE and prep['thread'] == THREAD
    role = prep['role']
    task_state.orch.role(role,ROOT)
    context = prep['context']
    digests = [item['sha256'] for item in context]
    subject, completion_key, reason = PHASES[args.phase]
    completed = prep[completion_key]
    if args.operation == 'inputs':
        assert task['revision'] == r and task_ref == prep['task'] and current['state'] == 'completed'
        sent = actual_tool(args.send_call,'send_message')
        assert sent['arguments']['target'] in (NATIVE,'foundations_impl') and sent['actual_result'] == ''
        if sent.get('persisted_message_encrypted'):
            message = sys.stdin.read().rstrip('\n')
            sent['persisted_message_field_sha256'] = sha256(sent['arguments'].pop('message').encode()).hexdigest()
            sent['message_as_sent_in_current_tool_call'] = message
        else:
            message = sent['arguments']['message']
        assert all(x in message for x in digests)
        offsets = [message.index(x) for x in digests]
        assert offsets == sorted(offsets)
        roster = actual_tool(args.roster_call,'list_agents')
        roster_value = json.loads(roster['actual_result'])
        statuses = roster_value['agents']
        active = [row for row in statuses if row['agent_status'] in ('running','pending_init')]
        assert all(x['agent_name'] != NATIVE for x in active)
        capacity = 4-len(active)
        assert 0 < capacity <= 2
        actual_roster = keep(f'{FOLDER}/{label}-roster-r{r}.json',encoded({
            **roster,'actual_result':roster_value,'task':task_ref,'available_slots':capacity,
        }))
        receipt = keep(f'{FOLDER}/{label}-sent-r{r}.json',encoded({
            **sent,'task':task_ref,'ordered_context':context,'preparation':source,
            'completed_previous_owner':completed,'native_capacity':actual_roster,
        }))
        after = event(r,'assignment.inputs',{'assignment_id':ORIGIN,'role':role,'fit':prep['fit'],'context':context,
            'runtime':{'available_slots':capacity,'depth':2,'evidence':[actual_roster],
                       'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent']},
            'receipt':{'tool':'collaboration.send_message','native_id':NATIVE,'artifact_sha256s':digests,
                       'evidence':f'Actual non-waking public-only context delivery {receipt["path"]} SHA-256 {receipt["sha256"]}.'},
            'reason':reason},
            f'Rebound the same originating implementer for the exact {subject}.',
            f'The complete known operative reference audit and actual non-waking receipt are bound by {source["sha256"]}.',
            'Reopen the exact role and inputs read-only before current admission and substantive release.',attempt=args.attempt)
        assert after['orchestration']['assignments'][ORIGIN]['context'] == context
        print(json.dumps({'input_revision':after['revision'],'receipt':receipt,'task':ref(TASK)}),flush=True)
        return
    assert task['revision'] == r+1 and current['state'] == 'active'
    assert current['fit'] == prep['fit'] and current['context'] == context
    ready = json.load(sys.stdin)
    assert ready['task_revision'] == r+1 and ready['task_sha256'] == task_ref['sha256']
    assert ready['native_id'] == NATIVE and ready['thread_id'] == THREAD
    assert (ready['model'],ready['effort']) == ('gpt-6.1-sol','max')
    assert ready['role_agents_sha256'] == role['agents_sha256'] and ready['role_sha256'] == role['role_sha256']
    assert ready['catalog_sha256'] == role['catalog']['sha256']
    assert ready['ordered_context_sha256s'] == current['input_receipt']['artifact_sha256s'] == digests
    if args.phase == 'model-identity-public':
        assert ready['inductive_type_sha256s'] == [x['sha256'] for x in packet['two_exact_inductive_type_leaves']]
    else:
        assert ready['projector_target_sha256'] == packet['target']['sha256']
        if args.phase == 'ordered-projector':
            assert ready['shared_import_sha256'] == packet['candidate_imports'][0]['sha256']
            assert ready['exact_query'] == packet['ordered_query']
        else:
            assert ready['ordered_theorem_export_sha256s'] == [x['sha256'] for x in packet['theorem_exports']]
    assert ready['ordered_role_policy_reads'] == len(contract['required_reads_in_order'])
    assert ready['ordered_context_reads'] == len(context)
    assert ready['current_grant_count'] == len(contract['reads']) and ready['actual_send_and_wake_observed']
    assert ready['failed_reads'] == ready['writes'] == ready['native_calls'] == ready['public_calls'] == 0
    for exact in [*contract['required_reads_in_order'],*context,role['catalog']]:
        read(exact)
    direct = native_observation(ready)
    if ready.get('session_row_sha256') or ready.get('turn_row_sha256'):
        from pathlib import Path
        path = Path('/Users/alex.omegapy/.codex/sessions/2026/11/11')/direct['source']
        with path.open('rb') as stream:
            digested = {}
            for raw in stream:
                row = json.loads(raw)
                payload = row['payload']
                if row['type']=='session_meta' and payload['id']==THREAD:
                    digested['session_row_sha256']=sha256(raw).hexdigest()
                if row['type']=='turn_context' and payload['turn_id']==ready['turn_id']:
                    digested['turn_row_sha256']=sha256(raw).hexdigest()
                    break
        assert digested == {key:ready[key] for key in digested} and len(digested) == 2
    record = keep(f'{FOLDER}/{label}-ready-r{r+1}.json',encoded({
        'status':'verified_exact_read_only_native_ready','at':datetime.now(timezone.utc).isoformat(),'task':task_ref,
        'preparation':source,'contract':prep['contract'],'actual_native_ready':ready,'direct_native_observation':direct,
        'ordered_role_and_governance':contract['required_reads_in_order'],'ordered_context':context,
    }))
    after = event(r+1,'assignment.reads',{'assignment_id':ORIGIN,'role_reads':{
        'agents_sha256':role['agents_sha256'],'role_sha256':role['role_sha256'],
        'evidence':f'Exact current native and selected settings READY, role and scientific context {record["path"]} SHA-256 {record["sha256"]}.'}},
        f'Verified the originating implementer’s exact role and input reads for the {subject}.',
        f'Current unchanged native identity, selected model and reasoning effort, and all current exact reads are bound by {record["sha256"]}.',
        'Complete fresh current and retained admission with the selected exact limits before the substantive release.',attempt=args.attempt)
    assert after['revision'] == r+2
    print(json.dumps({'admission_revision':after['revision'],'ready':record,'task':ref(TASK)}),flush=True)


if __name__ == '__main__':
    main()
