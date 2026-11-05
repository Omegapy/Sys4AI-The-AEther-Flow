from team import *

w = BASE.parent / 'work/G5-PILOT-DELIVERY/round5'
raw = (TASKDIR / 'task.json').read_bytes()
assert state()['revision'] == 1325
task_sha = hashlib.sha256(raw).hexdigest()
assert task_sha == '4ad35f6e1946ba53e60f2a7c7ecab0fcf881f75804ad066f49670336bf80e612'
refs = {}
historical = []
old_target = {'path':'aether-flow-ontology/publication/shared/bibliography.yml','sha256':'bdb99b1c200dd9528ce75f660ef7beeada746fe053d34ac885819a506bb15560'}

def walk(v, history=False):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            r = {k:v[k] for k in ['path','sha256']}
            if r == old_target:
                assert history
                if r not in historical: historical.append(r)
            elif (r['path'],r['sha256']) not in refs:
                assert ref(r['path']) == r, r
                refs[(r['path'],r['sha256'])] = r
        for x in v.values(): walk(x, history)
    elif isinstance(v, list):
        for x in v: walk(x, history)

def load(p, history=False):
    r = ref(p); walk(r)
    v = json.loads((ROOT / r['path']).read_bytes()); walk(v, history)
    return v

h = load(w/'admission-checkpoint-handoff.json')
writer = load(w/'admission-checkpoint-handoff-writer-return.json')
helper = load(w/'checkpoint-helper-result.json')
outer = load(w/'checkpoint-shell-returns.json')
assert h['task_revision'] == helper['task_revision'] == 1325 and h['round'] == 5
assert h['native_id'] == '/root/migration_manager_g5/pilot_delivery'
assert h['owner'] == helper['owner'] and h['admission'] == helper['admission']
assert (ROOT/h['admission']['path']).read_bytes() == raw
assert helper['task_before'] == helper['task_after'] == h['current_before_after']['before'] == h['current_before_after']['after']
assert helper['driver']['sha256'] == 'd4fb347646752ff9f3ee2af4b5b77fab27e3cf21b4eb3ca2cd5d3f5e78a94c94'
assert not h['active_owned_shells'] and h['status'] == 'checkpoint_only_complete_pending_NEW012_release'
assert writer['handoff'] == ref(w/'admission-checkpoint-handoff.json')
wr = writer['actual_tool_return']
assert wr['chunk_id'] == '016f9d' and wr['exit_code'] == 0 and not wr.get('session_id')
assert json.loads(wr['output'])['handoff'] == writer['handoff']
assert outer['session_id'] == outer['returns'][0]['session_id'] == 15497
assert outer['terminal'] == outer['returns'][-1]
assert outer['terminal']['chunk_id'] == 'e86700' and outer['terminal']['exit_code'] == 0 and not outer['terminal'].get('session_id')
emitted = [json.loads(line) for row in outer['returns'] for line in row['output'].splitlines() if line.strip()]
children = [x for x in emitted if 'receipt' in x]
assert len(children) == len(helper['checkpoints']) == 6
assert [x['receipt'] for x in children] == helper['checkpoints']
manager = load(BASE/'pilot-round5-manager-start-interface-checkpoint.json', True)
assert len(manager['items']) == 1 and not manager['pending']['requests'] and manager['pending']['remaining'] == 0
message = manager['items'][0]
assert message['message']['message_id'] == 'G5-PILOT-DELIVERY.apa_particle_pilot01'
assert message['source']['sha256'] == 'da00dd9c8dc3633657dc3e21fd17b9eb6957bfc6b2011e5aac971cc0760cc374'
payloads = []
for observation, emitted_child, r in zip(h['actual_checkpoint_content_read']['observations'], children, helper['checkpoints']):
    child = load(ROOT/r['path'])
    assert child['exit_code'] == emitted_child['exit_code'] == 0 and child['stderr'] == ''
    assert observation['reference'] == r and observation['payload_sha256'] == hashlib.sha256(child['stdout'].encode()).hexdigest()
    value = json.loads(child['stdout']); walk(value, True)
    assert value['remaining'] == 0
    if child['view'] == 'pending':
        assert value['requests'] == [] and observation['returned'] == 0
    else:
        assert value['returned'] == value['total'] == observation['returned'] == 1
        assert [(x['message'], x['source']) for x in value['items']] == [(message['message'], message['source'])]
        payloads.append(child['stdout'])
assert len(set(payloads)) == 1
for r in manager['actual_processes']:
    child = load(ROOT/r['path'])
    assert child['returncode'] == 0 and child['stderr'] == ''
notification = load(ROOT/manager['actual_recipient_notification']['path'])
assert notification['payload']['version'] == 2 and notification['payload']['state'] == 'notified'
assert notification['payload']['recipient'] == notification['payload']['assignment'] == 'MANAGER-G5'
assessment = load(BASE/'pilot-round5-manager-start-assessment.json', True)
assert assessment['eligible'] and assessment['pending'] == []
disposition = load(BASE/'pilot-round5-required-read-exposure-disposition.json')
assert disposition['status'] == 'bounded_continuation_supported_before_read_commit'
assert h['exposure_disposition'] == ref(BASE/'pilot-round5-required-read-exposure-disposition.json')
assert len(historical) == 1 and historical == [old_target]
assert (TASKDIR/'task.json').read_bytes() == raw
out = {'status':'passed','task_revision':1325,'task_sha256':task_sha,'handoff':ref(w/'admission-checkpoint-handoff.json'),'public_admission':h['admission'],'owner':h['owner'],'driver':helper['driver'],'actual_helper_returns':h['actual_helper_terminals'],'actual_helper_terminal':{'session_id':15497,'chunk_id':'e86700','exit_code':0},'actual_writer':ref(w/'admission-checkpoint-handoff-writer-return.json'),'actual_writer_terminal':{'chunk_id':'016f9d','exit_code':0},'manager_checkpoint':ref(BASE/'pilot-round5-manager-start-interface-checkpoint.json'),'manager_actual_terminal':ref(BASE/'pilot-round5-manager-post-notification-terminal.json'),'current_manager_assessment':ref(BASE/'pilot-round5-manager-start-assessment.json'),'exposure_disposition':h['exposure_disposition'],'raw_read_preimage':h['raw1324_integrity_preimage'],'scope':'Full handoff/writer af3559 and full public driver/helper/actual outer returns85da13 read. All6 actual child outputs compared; all4 current/unread payloads exactly equal, each contains the same fully read historical APA source/target; pendingempty. Current public1325 capture byte-equals canonical Task. Actual new manager recipient receipt is separate from historical sender uncertainty and prior reading. No scientific/native/delivery check replay.','historical_target_classification':{'targets':historical,'source':message['source'],'current_bibliography':h['historical_notice']['current_bibliography'],'current_source_owner_result':h['historical_notice']['current_source_owner_result'],'limit':'Exact old target is history bound by the immutable notice, not rehashed as a current live bibliography claim. No edge omitted or historical bytes relabeled.'},'reference_check':{'references':len(refs),'bytes':sum((ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[]},'checked_references':list(refs.values()),'remaining':'NEW original012 substantive release; before-use/current semantic/native/all-page draft duties, later separate original013 and full remaining scope.'}
p = BASE/'pilot-delivery-round5-admission-inspection.json'
with p.open('x') as f: json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'references':len(refs),'historical_targets':len(historical)}),flush=True)
