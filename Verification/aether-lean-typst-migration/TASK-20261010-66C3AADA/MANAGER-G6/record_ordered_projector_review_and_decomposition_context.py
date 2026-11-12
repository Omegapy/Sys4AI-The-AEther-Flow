"""Record the two same-native exact inputs and then their shared read-only READYs."""

from datetime import datetime,timezone
from hashlib import sha256
import argparse
import json
from pathlib import Path
import sys

from prepare_model_identity_public import FOLDER,exact,load
from rebind_model_identity_public import actual_tool
from record_foundations_reads import native_observation
from task_operations import MANAGER,ROOT,TASK,encoded,event,keep,read,ref,state,task_state

ACTORS = {
    'reviewer':('foundations_rb','foundations-ordered-projector-review-prepared'),
    'decomposition':('foundations_integration_targets','foundations-decomposition-current-prepared'),
}
PUBLIC_ACTORS = {
    'public':('foundations_impl','foundations-originating-ordered-projector-public-prepared'),
    'decomposition':('foundations_integration_targets','foundations-decomposition-independent-import-prepared'),
}


def same_settings(ready,direct):
    assert ready['model'] == direct['model'] == 'gpt-6.1-sol'
    assert ready['effort'] == direct['effort'] == 'max'
    if 'session_row_sha256' in ready or 'turn_row_sha256' in ready:
        path = Path('/Users/alex.omegapy/.codex/sessions/2026/11/11')/direct['source']
        with path.open('rb') as stream:
            found = {}
            for raw in stream:
                row = json.loads(raw)
                value = row['payload']
                if row['type']=='session_meta' and value['id']==ready['thread_id']:
                    found['session_row_sha256']=sha256(raw).hexdigest()
                if row['type']=='turn_context' and value['turn_id']==ready['turn_id']:
                    found['turn_row_sha256']=sha256(raw).hexdigest()
                    break
        assert found == {key:ready[key] for key in found} and len(found)==2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation',choices=['inputs','reads'])
    parser.add_argument('preparation_revision',type=int)
    parser.add_argument('--roster-call')
    parser.add_argument('--public-and-import-renewal',action='store_true')
    args = parser.parse_args()
    r = args.preparation_revision
    actors = PUBLIC_ACTORS if args.public_and_import_renewal else ACTORS
    label = 'ordered-projector-public-and-decomposition' if args.public_and_import_renewal else 'ordered-projector-review-and-decomposition'
    data = json.load(sys.stdin)
    assert set(data) == set(actors)
    task_ref,task = ref(TASK),state()
    expected_revision = r if args.operation=='inputs' else r+2
    assert task['revision'] == expected_revision
    exact_preparations = {}
    for lane,(_,filename) in actors.items():
        source = ref(MANAGER/FOLDER/f'{filename}-r{r}.json')
        prep = load(source)
        contract = load(prep['contract'])
        assignment = task['orchestration']['assignments'][contract['assignment_id']]
        assert assignment['native_id'] == prep.get('native_id',prep.get('native')) == contract['expected_native_id']
        task_state.orch.role(prep['role'],ROOT)
        assert prep['role'] == contract['role']
        for item in [*prep['context'],*contract['required_reads_in_order']]:
            read(item)
        exact_preparations[lane] = (source,prep,contract,assignment)

    if args.operation=='inputs':
        actual_roster = actual_tool(args.roster_call,'list_agents')
        roster = json.loads(actual_roster.pop('actual_result'))
        active = [x for x in roster['agents'] if x['agent_status'] in ('running','pending_init')]
        assert len(active) == 2
        paths = {prep.get('native_id',prep.get('native')) for _,prep,_,_ in exact_preparations.values()}
        assert not any(row['agent_name'] in paths for row in active)
        capacity = keep(f'{FOLDER}/{label}-roster-r{r}.json',encoded({
            **actual_roster,'task':task_ref,'actual_result':roster,'available_slots':2,'depth':2,
        }))
        prepared_sends = {}
        for lane,(native,_) in actors.items():
            source,prep,contract,assignment = exact_preparations[lane]
            assert prep['task'] == task_ref and assignment['state']=='completed'
            sent = actual_tool(data[lane]['call_id'],'send_message')
            assert sent['arguments']['target'] in (native,assignment['native_id']) and sent['actual_result']==''
            message = data[lane]['exact_tool_message']
            if sent.get('persisted_message_encrypted'):
                sent['persisted_message_field_sha256']=sha256(sent['arguments'].pop('message').encode()).hexdigest()
            else:
                assert sent['arguments']['message']==message
            assert prep['contract']['sha256'] in message and prep['packet']['sha256'] in message
            prepared_sends[lane] = keep(f'{FOLDER}/{label}-{lane}-sent-r{r}.json',encoded({
                **sent,'message_as_sent_in_current_tool_call':message,'preparation':source,
                'task':task_ref,'context':prep['context'],'roster':capacity,
            }))
        for index,lane in enumerate(actors):
            source,prep,contract,assignment = exact_preparations[lane]
            sent = prepared_sends[lane]
            subject = {'reviewer':'mapped independent ordered Projector review',
                       'public':'originating ordered Projector public check',
                       'decomposition':'independent current Decomposition target'}[lane]
            task = event(task['revision'],'assignment.inputs',{
                'assignment_id':assignment['assignment_id'],'role':prep['role'],'fit':prep['fit'],'context':prep['context'],
                'runtime':{'available_slots':2-index,'depth':2,'evidence':[capacity],
                           'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent']},
                'receipt':{'tool':'collaboration.send_message','native_id':assignment['native_id'],
                           'artifact_sha256s':[item['sha256'] for item in prep['context']],
                           'evidence':f'Actual non-waking input delivery {sent["path"]} SHA-256 {sent["sha256"]}.'},
                'reason':f'Bind the same stopped selected native role to the exact current {subject} scope.'},
                f'Committed the exact existing {subject} inputs.',
                f'The actual native receipt and all ordered input references are retained at {sent["sha256"]}.',
                'Wake both exact native owners read-only after both committed inputs are present.')
        assert task['revision'] == r+2
        print(json.dumps({'paired_input_head':ref(TASK),'revision':task['revision']}),flush=True)
        return

    inspections = {}
    for lane in actors:
        source,prep,contract,assignment = exact_preparations[lane]
        ready = data[lane]
        assert assignment['state']=='active' and assignment['fit']==contract['fit'] and assignment['context']==prep['context']
        assert (ready['task_revision'],ready['task_sha256']) == (r+2,task_ref['sha256'])
        assert ready['native_id']==assignment['native_id'] and ready['thread_id']==contract['expected_thread_id']
        assert ready['role_agents_sha256']==prep['role']['agents_sha256']
        assert ready['role_sha256']==prep['role']['role_sha256'] and ready['catalog_sha256']==prep['role']['catalog']['sha256']
        assert ready['ordered_context_sha256s']==assignment['input_receipt']['artifact_sha256s']
        assert ready['ordered_context_sha256s']==[item['sha256'] for item in prep['context']]
        assert ready['ordered_role_policy_reads']==len(contract['required_reads_in_order'])
        assert ready['ordered_context_reads']==len(prep['context'])
        assert ready['current_grant_count']==len(contract.get('read_grants',contract.get('reads')))
        assert ready['actual_send_and_wake_observed']
        assert ready['failed_reads']==ready['writes']==ready['native_calls']==ready['public_calls']==0
        if lane=='decomposition':
            assert ready['candidate_body_reads']==0
            assert ready['protected_prior_refs_authenticated']==prep.get('prior_protected_ref_count',118)
            assert ready['current_import_modules_in_order']==[
                'AEtherFlow.GRBenchmark.RestSpace','AEtherFlow.GRBenchmark.RestProjectorModel']
        if lane=='public':
            packet=load(prep['packet'])
            assert ready['projector_target_sha256']==packet['target']['sha256']
            assert ready['ordered_theorem_export_sha256s']==[x['sha256'] for x in packet['theorem_exports']]
        direct = native_observation(ready)
        same_settings(ready,direct)
        inspections[lane] = keep(f'{FOLDER}/{label}-{lane}-ready-r{r+2}.json',encoded({
            'status':'verified_exact_read_only_native_ready','at':datetime.now(timezone.utc).isoformat(),
            'shared_input_head':task_ref,'preparation':source,'contract':prep['contract'],
            'actual_native_ready':ready,'direct_native_observation':direct,'ordered_context':prep['context'],
        }))
    for lane in actors:
        _,prep,contract,_ = exact_preparations[lane]
        role = prep['role']
        inspected = inspections[lane]
        task = event(task['revision'],'assignment.reads',{'assignment_id':contract['assignment_id'],'role_reads':{
            'agents_sha256':role['agents_sha256'],'role_sha256':role['role_sha256'],
            'evidence':f'Exact current same-native role, selected settings and ordered context from {inspected["path"]} SHA-256 {inspected["sha256"]}.'}},
            'Recorded the exact read-only native role and input confirmation.',
            f'Actual current identity, selected GPT-6.1 Sol/max and exact ordered context match {inspected["sha256"]}.',
            'Admit both current and retained owners at one shared held head before either substantive release.')
    assert task['revision']==r+4
    print(json.dumps({'common_admission_head':ref(TASK),'revision':task['revision']}),flush=True)


if __name__ == '__main__':
    main()
