"""Inspect both completed native owners at their common frozen Task head."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from threading import Event
import json
import os
import subprocess
import sys
import time

import formal_check as formal
import records_v2 as records
from adopt_foundations_ordered_projector import selected_rows
from inspect_foundations_public_proof import log_rows
from run_confined import _supervise_native, native_profile
from source_records import reference, task_record
from task_operations import MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, keep, read, ref, state

FOLDER = 'native-proof-memory-r1697'
PREFIX = f'{FOLDER}/foundations-paired-stopped-r1772'
PROJECTOR = 'G6-FOUNDATIONS-INTEGRATION-TARGETS'
REVIEWER = 'G6-FOUNDATIONS-RB'
PROJECTOR_WORK = MANAGER.parent / f'work/{PROJECTOR}/ordered-projector-r1772'
REVIEW_WORK = TASK_DIR / f'artifacts/orchestration/work/{REVIEWER}/round6/model-identity-review-r1772'
TASK_SHA = '73d025b66a054ba184cfaf82d972e6d74b3cf9ab7db066ebd7f971bb76be0ddc'
NATIVE = {
    PROJECTOR: ('/root/migration_manager_g6/foundations_integration_targets',
                '01a1cdd7-8c66-7c62-821a-bf259c2632dc', '01a1cec8-8aba-7611-bace-26cb4f6f603c'),
    REVIEWER: ('/root/migration_manager_g6/foundations_rb',
               '01a1cc6d-bb97-7d12-9b67-a144342e499e', '01a1cec8-64d5-78f0-9a99-7e84ed0746ec'),
}
PROJECTOR_RELEASE = MANAGER / f'releases/FOUNDATIONS-INTEGRATION-TARGETS/{PROJECTOR}/ordered-projector-r1772.json'


def load(ref_value):
    return json.loads(read(ref_value))


def exact(path, digest):
    result = ref(path)
    assert result['sha256'] == digest, result
    return result


def roster():
    expected = 'call_969d139e548e4b979391013c3eba2f49'
    request = None
    for row, digest in log_rows('01a1cbbd-d550-7bb3-ba1d-9a705137b449'):
        item = row.get('payload', {})
        if item.get('call_id') != expected:
            continue
        if item['type'] == 'function_call':
            assert item['namespace'] == 'collaboration' and item['name'] == 'list_agents'
            assert json.loads(item['arguments']) == {}
            request = digest
        elif item['type'] == 'function_call_output':
            actual = json.loads(item['output'])
            assert request == '8fb1b5909727da248bb2b9ef65bf167453ddbdab6040233287041305c57b84fc'
            assert digest == '751ca72ce2fcba0e3c16ca6256764a5d9ba0ac3b06649473307eac73668543ca'
            for actor, _, _ in NATIVE.values():
                result, = [a for a in actual['agents'] if a['agent_name'] == actor]
                assert set(result['agent_status']) == {'completed'}
            return {'tool':'collaboration.list_agents','result':actual}, {
                'call_sha256':request,'result_sha256':digest,'at':row['timestamp']}
    raise AssertionError('Missing actual completed paired roster.')


def native_terminal(assignment, command_sessions):
    actor, thread, turn = NATIVE[assignment]
    observed = {}
    for row, digest in log_rows(thread):
        item = row.get('payload', {})
        if item.get('turn_id') != turn:
            continue
        command = item.get('item', {})
        if item.get('type') == 'item_completed' and command.get('process_id') in command_sessions:
            assert command['type'] == 'CommandExecution' and command['exit_code'] == 0
            observed[command_sessions[command['process_id']]] = {
                'id':command['id'],'session':command['process_id'],'exit_code':0,'sha256':digest}
        if item.get('type') == 'task_complete':
            observed['completion'] = {'sha256':digest,'at':row['timestamp']}
    assert set(observed) == {*command_sessions.values(), 'completion'}, observed
    return {'actor':actor,'thread':thread,'turn':turn,**observed}


def stopped(pids):
    run = subprocess.run(['/bin/ps','-p',','.join(map(str,sorted(pids))),'-o','pid=,ppid=,stat=,comm='],
                         capture_output=True,text=True,timeout=10)
    assert run.returncode == 1 and not run.stdout and not run.stderr, run
    return sorted(pids)


def board_check(lane, kind, check, historical_notice):
    argv = check['argv']
    run = subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=30)
    assert run.returncode == 0 and not run.stderr, run.stderr
    out = json.loads(run.stdout)
    assert out['remaining'] == 0
    if lane == 'projector':
        assert out['total'] == 0 and not out['items']
    else:
        assert out['total'] == 1
        item, = out['items']
        assert item['source'] == historical_notice and not item['message']['material']
        assert item['message']['message_id'] == 'MANAGER-G6.notice1617'
    return lane,kind,{'argv':argv,'actual_exit':run.returncode,'actual_output':out}


def inspect_projector(task, task_ref, final_board, earlier):
    release_ref = exact(PROJECTOR_RELEASE,'f483b7b874d4212fb136919bd1a0306218c78a80807559498a5e3659d368d280')
    release = load(release_ref)
    handoff_ref = exact(PROJECTOR_WORK/'handoff.json','e72a6c60e314e3563a44030df962de729c67ab49076caacac262554a7fc9dbf6')
    stop_ref = exact(PROJECTOR_WORK/'stopped-handoff-terminal.json',
                     'c114e9b3b3395d9d0f87d7ebc13db51a92177a13c7e326ab90726c961dffc119')
    handoff, stop = map(load,(handoff_ref,stop_ref))
    assert handoff['status'] == 'current_independent_ordered_Projector_verified_and_stopped'
    assert handoff['task'] == release['task'] == task_ref and handoff['release'] == release_ref
    assert stop['handoff'] == handoff_ref and stop['ps'] == {'exit_code':1,'rows':[]}
    assert stop['actual_final_command'] == {'session':96077,'terminal_chunk':'4d86d7','exit_code':0,'pid':2406}
    terminal = native_terminal(PROJECTOR,{'96077':'handoff_writer','51224':'stop_writer'})
    assert terminal['completion']['sha256'] == 'e265cd7283f0d6e98417b6474f67879c72f0ed5ab167a8e421da3ca5aa49f01c'
    pids = stopped({*handoff['process_terminal']['known_pids'],handoff['handoff_writer_pid']})
    assert len(pids) == 17
    for check in handoff['before_final_handoff'].values():
        output, observation = map(load,(check['output'],check['terminal']))
        assert output['remaining'] == output['total'] == 0
        assert observation['exit_code'] == 0 and observation['waited']
        assert observation['output'] == check['output'] and read(observation['stderr']) == b''
    assert handoff['strict_result']['sha256'] == 'b170d327606cc6716fff10a84e6e49c97c4c9a1c98632d8b6c7ec2efee3121d5'
    assert handoff['strict_terminal']['sha256'] == '60321ae57487032b86b0935a7cedfd413cf4ec2188766772685eda38c1459601'
    strict, strict_terminal, native = map(load,(handoff['strict_result'],handoff['strict_terminal'],handoff['native_result']))
    observation = strict_terminal['observation']
    assert observation['exit_code'] == 0 and observation['terminal_reaped'] and observation['descendants_terminal']
    assert not observation['remaining_processes'] and not observation['errors']
    assert json.loads(observation['stdout']) == handoff['strict_result']
    assert strict['task'] == native['task'] == task_ref and strict['native_result'] == handoff['native_result']
    assert handoff['query_count'] == strict['query_count'] == native['query_count'] == 6667
    assert strict['complete_environment_comparison'] == handoff['complete_environment_comparison'] == {
        'changed':[],'current_rows':6658,'extra':[],'headers_equal':True,'missing':[],'old_rows':6658,
        'raw_byte_identity':True,'structural_equality':True}
    assert strict['current_raw_bytes'] == strict['historical_raw_bytes'] == 248223034
    current, old = handoff['current_independent_raw'], handoff['historical_independent_raw']
    assert current == strict['current_independent_raw'] and old == strict['historical_independent_raw'] == release['historical_independent_raw']
    assert current['path'] != old['path']
    assert current['sha256'] == old['sha256'] == '2216009fc3e2a88a5e4acf850536e9d9eb107e2ce40ad15de1620cc307bc9589'
    assert reference(current).stat().st_size == reference(old).stat().st_size == 248223034
    shared, template, witness = handoff['shared'],handoff['template'],handoff['witness']
    chain = {
        'shared_compilation':shared['compile'],'trusted_template_compile':template['compile'],
        'trusted_template_export':template['export'],'witness_compilation':witness['compile'],'witness_replay':witness['replay']}
    selected_imports = [chain['shared_compilation']]
    expected = {
        'shared_compilation':('compile',release['shared_source'],[]),
        'trusted_template_compile':('compile',release['independent_template'],selected_imports),
        'trusted_template_export':('export',release['independent_template'],selected_imports),
        'witness_compilation':('compile',release['independent_witness'],selected_imports),
        'witness_replay':('replay',release['independent_witness'],selected_imports),
    }
    runs, metrics = {}, {}
    for name, leaf in chain.items():
        run, observation, owner = formal._execution(leaf)
        phase, source, imports = expected[name]
        assert run['phase'] == phase and run['sources'] == [source] and run['imports'] == imports
        assert run['profile'] == release['native_profile'] and run['qualification'] == release['native_boundary']
        assert owner['assignment_id'] == PROJECTOR and observation['exit_code'] == 0
        assert observation['terminal_reaped'] and observation['descendants_terminal'] and not observation['remaining_processes']
        runs[name] = run
        metrics[name] = {k:observation[k] for k in ('exit_code','elapsed_seconds','peak_sampled_rss_bytes')}
    assert runs['trusted_template_export']['output'] == current
    assert runs['trusted_template_export']['compile'] == chain['trusted_template_compile']
    assert runs['witness_replay']['compile'] == chain['witness_compilation']
    chain_ref = exact(MANAGER/FOLDER/'foundations-projector-decomposition-exact-chain-r1737.json',
                      'f7d3b97896b34ad1af4fabc03161bf21b128367b28c374e77b78d2493f355809')
    target = records.target(load(chain_ref)['projector']['target'])
    rows = selected_rows(current,set(handoff['ordered_theorem_statements']))
    assert set(rows) == set(handoff['typed_leaves']) == {x['declaration'] for x in target['declarations']}
    for item in target['declarations']:
        name = item['declaration']
        row = rows[name]
        old_type = formal._leaf(item['elaborated_type'],'elaborated_type')
        new_type = formal._leaf(handoff['typed_leaves'][name],'elaborated_type')
        assert old_type['expression'] == new_type['expression'] == row['type']
        assert old_type['universes'] == new_type['universes'] == row['universes']
        assert row['kind'] == 'theorem' and row['origin'] == item['module']
    preimages = release['protected_existing_model_refs']
    assert preimages == earlier['protected_existing_model_identity_refs']
    assert len(preimages) == handoff['prior_ModelIdentity_protected_count'] == 56
    for item in preimages:
        reference(item)
    read(handoff['prior_Logic'])
    current_orch = task['orchestration']
    baseline = current_orch['subtasks']['FOUNDATIONS-INTEGRATION-TARGETS']['digest']
    assert baseline == release['baseline']['sha256']
    return {
        'status':'passed_exact_stopped_independent_ordered_Projector_inspection',
        'assignment':PROJECTOR,'baseline':baseline,'task':task_ref,
        'handoff':handoff_ref,'worker_stop':stop_ref,'release':release_ref,**chain,
        'typed_statements':handoff['typed_leaves'],'exact_environment':strict['complete_environment_comparison'],
        'metrics':metrics,'all_owned_processes_stopped':True,'observed_pids_absent':pids,
        'actual_native_terminal':terminal,'manager_final_collaboration':final_board,'material_threads':[],
        'prior_ModelIdentity_refs_unchanged':preimages,'prior_Logic':handoff['prior_Logic'],
    }


def inspect_review(task,task_ref,final_board):
    handoff_ref = exact(REVIEW_WORK/'model-identity-review-handoff.json',
                        '6c140cf63912735aaa1bfbed5964868e0e4929956342200f870125d4414bdeba')
    stop_ref = exact(REVIEW_WORK/'review-stopped-terminal.json','54035137fe893ae71533d7e1862450fdc8d557d8b4b89fcc411a8759e746356e')
    handoff, stop = map(load,(handoff_ref,stop_ref))
    assert handoff['task'] == task_ref and handoff['revision'] == stop['task_revision'] == 1772
    assert stop['review_handoff'] == handoff_ref and stop['binding'] == handoff['binding']
    assert stop['last_substantive_writer'] == {'actual_exec_command_exit':0,'pid':2540}
    assert stop['receipt_writer_pid'] == 2562 and not stop['post_return_process_table']['remaining']
    pids = stopped({*stop['post_return_process_table']['checked_pids'],stop['receipt_writer_pid']})
    terminal = native_terminal(REVIEWER,{'13910':'handoff_writer','27194':'stop_writer'})
    assert terminal['completion']['sha256'] == '3be51a2b7760840f52910a0216837fdbfb3e77a18b82189fc708dc9e496a20ae'
    assert terminal['thread'] == handoff['native_thread'] == stop['native_thread']
    assert terminal['turn'] == handoff['native_turn'] == stop['native_turn']
    assert handoff['selected_settings'] == {'effort':'max','model':'gpt-6.1-sol'}
    current = task['orchestration']['assignments'][REVIEWER]
    assert current['function'] == 'reviewer' and current['state'] == 'active' and current['native_id'] == terminal['actor']
    assert handoff['candidate'] == artifact(task,'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CANDIDATE')
    assert task_record(handoff['binding'],handoff['retained_admission']) == task
    assert handoff['first_current_assessment']['sha256'] == '6b92667b9206fa9b23929fe6151dd2de25d54c94949805c91be2178bd3a0741f'
    assert handoff['first_original_mapped_assessment']['sha256'] == 'a3b7be2d77a2bcf5efa87a20e5cb410f9aa9a1c7338e9407cf031f246520a806'
    first = load(handoff['first_current_assessment'])
    read(handoff['first_original_mapped_assessment'])
    assert first['other_current_verdicts_consumed'] == handoff['peer_current_verdicts_consumed'] == 0
    assert first['physical_duty_open'] == handoff['physical_duty_open']
    assert handoff['new_public_checked_credit'] == handoff['native_Lean_launches'] == handoff['public_proof_operations'] == 0
    assert handoff['independent_typed_and_finite_inspection']['sha256'] == 'fc63c79938e422297db7055b1c5fe635ad5127f8c1ef5c6eed5145407ee72bd2'
    inspected = load(handoff['independent_typed_and_finite_inspection'])
    assert inspected['exports'] == handoff['theorem_exports'] == first['theorem_exports']
    assert inspected['shared_rows'] == 535 and len(inspected['exact_witness_imported_row_digests']) == 8
    assert [r['matter'] for r in inspected['finite_witness_table']] == [False,True]
    assert all(r['probe'] == 'Unit' and r['source_range'] == r['transported_range'] == [expected]
               for r,expected in zip(inspected['finite_witness_table'],[5,13]))
    assert len(handoff['two_inductive_statements']) == 2
    assert all(x['classification']=='statement_only' and x['full_current_and_frozen_row_equal']
               for x in handoff['two_inductive_statements'])
    target = records.target(handoff['target'])
    assert len(target['declarations']) == len(handoff['theorem_exports']) == 9
    assert target['source_model'] == handoff['source_model']
    for name,digest,scope in (
        ('scientific_review','1b631c8c293fc0fbd2b25008bef9b0d6face5e0ea8475f37a27460f8903fed38',
         {'assumptions','definitions','instances','coercions','origin','domain','noncircularity'}),
        ('nonvacuity_review','fd8020fe911bbd59c92bd9faf96db1b10313b260a4b0e942fa63efda3e89f35e',
         {'admissible_model','hypotheses_satisfied'}),
    ):
        leaf = handoff[name]
        assert leaf['sha256'] == digest
        value = formal._leaf(leaf,name)
        formal._exact(value)
        owner,_ = formal._owned(leaf,value)
        assert owner == current and value['owner']['admission'] == handoff['retained_admission']
        assert value['decision'] == 'approved' and not value['recovery_claim'] and set(value['scope']) == scope
        assert value['target'] == handoff['target'] and value['source_model'] == handoff['source_model']
        assert value['exports'] == handoff['theorem_exports'] and value['evidence']
    worker_board = handoff['collaboration']['before_final_handoff']
    for entry in worker_board:
        checkpoint = load(entry['ref'])
        process = checkpoint['process']
        output = json.loads(process['stdout'])
        assert entry['count'] == output['remaining'] == output['total'] == 0 and entry['exit'] == 0
        assert entry['pid'] == process['pid'] and entry['pid'] in pids
        assert entry['exit'] == process['exit'] and not process['stderr']
        assert entry['digest'] == checkpoint['checkpoint'] == output['checkpoint']
        assert checkpoint['binding'] == handoff['binding'] and checkpoint['task_revision'] == 1772
    return {
        'status':'passed_exact_stopped_independent_ModelIdentity_review_inspection',
        'assignment':REVIEWER,'task':task_ref,'handoff':handoff_ref,'worker_stop':stop_ref,
        'scientific_review':handoff['scientific_review'],'nonvacuity_review':handoff['nonvacuity_review'],
        'first_assessment':handoff['first_current_assessment'],'original_mapped_seal':handoff['first_original_mapped_assessment'],
        'exact_typed_and_witness_review':handoff['independent_typed_and_finite_inspection'],
        'actual_native_terminal':terminal,'observed_pids_absent':pids,'all_owned_processes_stopped':True,
        'manager_final_collaboration':final_board,'material_threads':[],
        'physical_duty_open':handoff['physical_duty_open'],
    }


def worker():
    task_ref = exact(TASK,TASK_SHA)
    task = state()
    assert task['revision'] == 1772
    earlier_ref = exact(MANAGER/FOLDER/'foundations-paired-manager-board-and-preimages-r1772.json',
                        '5e3957f5d45283a4d7295328fa8df9392dd07902a2cff5f7f1e5b783222cd1b3')
    earlier = load(earlier_ref)
    receipt, roster_evidence = roster()
    jobs = [(lane,kind,check,earlier['only_existing_nonmaterial_notice'])
            for lane,checks in earlier['actual_board'].items() for kind,check in checks.items()]
    final_board = {'projector':{},'reviewer':{}}
    with ThreadPoolExecutor(max_workers=4) as executor:
        for lane,kind,result in executor.map(lambda job:board_check(*job),jobs):
            final_board[lane][kind] = result
    review = inspect_review(task,task_ref,final_board['reviewer'])
    projector = inspect_projector(task,task_ref,final_board['projector'],earlier)
    assert ref(TASK) == task_ref
    at = datetime.now(timezone.utc).isoformat()
    bindings = {'at':at,'actual_roster_receipt':receipt,'actual_roster_log':roster_evidence}
    inspected = {}
    for key,payload in (('model-identity-review',review),('ordered-projector',projector)):
        inspected[key] = keep(f'{FOLDER}/foundations-{key}-stopped-inspection-r1772.json',encoded({**bindings,**payload}))
    print(json.dumps(inspected),flush=True)


def supervise():
    task = exact(TASK,TASK_SHA)
    profile = load(ref(PROJECTOR_RELEASE))['native_profile']
    limits = native_profile(profile)['limits']
    assert (limits['observed_rss_bytes'],limits['total_seconds']) == (8589934592,300)
    prior = [
        exact(MANAGER/f'{PREFIX}-manager-terminal.json',
              '26dc8840a54fe48894f1d2c471732b93cc26697a5561101a48451c212acba125'),
        exact(MANAGER/f'{PREFIX}-manager-terminal-v2.json',
              '4502484f911c665c1b6bc63444bb0bff1860b5cddebb1c14b1e74dc23f2a2078'),
        exact(MANAGER/f'{PREFIX}-manager-terminal-v3.json',
              '046f2485385f42f924df017dededa90a32333e4703d7d4284340e7ec33d2897d'),
    ]
    staging = MANAGER / f'{PREFIX}-stage-v4'
    staging.mkdir()
    argv = [str(ROOT/'.venv/bin/python'),'-B',__file__,'worker']
    env = {'PATH':'/usr/bin:/bin','PYTHONPATH':f'{MANAGER}:{ROOT/"tools/physics"}','LANG':'en_US.UTF-8'}
    observation, launched = _supervise_native(argv,env,cwd=ROOT,staging=staging,limits=limits,
                                                timeout=limits['total_seconds'],cancel=Event())
    result = keep(f'{PREFIX}-manager-terminal-v4.json',encoded({
        'status':observation['status'],'task':task,'observations':observation,'limits':limits,
        'elapsed_seconds':time.monotonic()-launched,'supervisor_pid':os.getpid(),'script':ref(__file__),
        'prior_local_wrapper_refusals':prior,
    }))
    print(json.dumps({'terminal':result,'stdout':observation['stdout'],'stderr':observation['stderr']}),flush=True)
    assert observation['status'] == 'passed' and observation['exit_code'] == 0 and observation['terminal_reaped']
    assert observation['descendants_terminal'] and not observation['remaining_processes']


if __name__ == '__main__':
    (worker if sys.argv[1:] == ['worker'] else supervise)()
