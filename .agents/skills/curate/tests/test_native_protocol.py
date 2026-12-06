from contextlib import contextmanager
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import unittest

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / 'scripts'))
sys.path.insert(0, str(PACKAGE.parent / 'agent-task/scripts'))
import orchestration_state as orch
from curator_runtime import RuntimeCoordinator
from curator_runtime_codex import shape
from curator_policy import PolicyError, digest
native=orch.native


def observation(method, params, child=None, sequence=1):
    event={'method':method,'params':params}
    out={'schema_version':1,'backend':'codex-app-server-v2','session_id':'session-fixture',
        'sequence':sequence,'raw_sha256':hashlib.sha256(native.canonical(event)).hexdigest(),'event':event}
    if child is not None:out['child']=child
    return out


def launch(parent='parent-native', child='child-native'):
    return observation('item/completed',{'threadId':parent,'turnId':'turn-native','item':{
        'type':'collabAgentToolCall','id':'item-native','tool':'spawnAgent','status':'completed',
        'senderThreadId':parent,'receiverThreadIds':[child],'agentsStates':{child:{'status':'running'}}}},
        {'id':child,'parentThreadId':parent,'source':{'subAgent':{'thread_spawn':{
            'parent_thread_id':parent,'depth':1,'agent_path':None}}}})


class NativeProtocolTests(unittest.TestCase):
    def test_native_ids_lineage_and_no_forged_legacy_receipts(self):
        self.assertEqual(native.observation(launch(),launch=True,parent='parent-native'),'child-native')
        for field in ('parentThreadId','id'):
            receipt=launch();receipt['child'][field]='foreign'
            with self.assertRaises(native.NativeError):native.observation(receipt,launch=True,parent='parent-native')
        with self.assertRaises(native.NativeError):native.observation(launch(),launch=True,session='foreign')
        with self.assertRaises(orch.OrchestrationError):orch.receipt(launch(),launch=True,version=1)
        with self.assertRaises(native.NativeError):orch.receipt({'tool':'collaboration.spawn_agent','result':{'task_name':'/root/a'}},launch=True,version=2)

    def test_completed_turn_is_idle_and_missing_roster_is_not_stop(self):
        receipt=observation('turn/completed',{'threadId':'child-native','turn':{
            'id':'turn-native','items':[],'status':'completed','error':None}})
        self.assertEqual(native.observation(receipt,subject='child-native'),'idle')
        self.assertIsNone(native.observation(receipt,subject='another-native'))

    def test_only_live_transport_context_can_authorize_owner(self):
        authority=native.TransportAuthority('session-fixture')
        frame={'id':1,'method':'item/tool/call','params':{'callId':'call1','threadId':'manager-native',
            'turnId':'turn1','tool':'memory.publish','arguments':{}}}
        context=authority.capture(frame,1)
        with self.assertRaises(native.NativeError):native.require_live(context.binding(),'manager-native')
        with authority.invoke(context):
            self.assertIs(native.require_live(context.binding(),'manager-native'),context)
            forged=dict(context.binding());forged['thread_id']='worker-native'
            with self.assertRaises(native.NativeError):native.require_live(forged,'worker-native')
        with self.assertRaises(native.NativeError):authority.capture(frame,2)
        with self.assertRaises(TypeError):context.__reduce__()

    def test_team_capacity_retains_all_required_slots_and_uncertainty(self):
        for category,count in [('generic',1),('complex',4),('extra-complex',6)]:
            from curator_runtime import TEAMS
            coordinator=RuntimeCoordinator(None,'model','high',1)
            coordinator.reserve_team(category,'controller','0'*64,{x:'1'*64 for x in TEAMS[category]})
            first=coordinator.next_reservation()
            self.assertEqual(len(coordinator.pending),count-1)
            coordinator.uncertain(first.reservation)
            self.assertFalse(coordinator.capacity_ready())
            self.assertEqual(first.state,'launch_uncertain')

    def test_requested_settings_cannot_mark_an_actor_ready(self):
        coordinator=RuntimeCoordinator(None,'model','high',1)
        coordinator.reserve_team('generic','controller','0'*64,{'worker':'1'*64})
        actor=coordinator.next_reservation();actor.native_id='child-native';actor.state='bootstrap'
        with self.assertRaises(PolicyError):coordinator.ready(actor.reservation,{},{
            'model':'model','reasoningEffort':'high','profile_sha256':'1'*64,'observed':False},{})

    def test_bound_ready_idle_or_interrupted_session_does_not_free_capacity(self):
        from curator_runtime import TEAMS
        coordinator=RuntimeCoordinator(None,'model','high',1)
        coordinator.reserve_team('complex','controller','0'*64,{x:'1'*64 for x in TEAMS['complex']})
        actor=coordinator.next_reservation();actor.native_id='child-native'
        pending=list(coordinator.pending)
        for state in ('ready','idle','idle_unreconciled','stopped','failed'):
            actor.state=state
            with self.subTest(state=state):
                self.assertFalse(coordinator.capacity_ready())
                with self.assertRaises(PolicyError):coordinator.next_reservation()
                self.assertEqual(list(coordinator.pending),pending)

    def test_wire_ref_and_union_validation_rejects_unknown_fields(self):
        definitions={'Value':{'type':'object','properties':{'id':{'type':'string'}},'required':['id']}}
        shape({'id':'actual'},{'allOf':[{'$ref':'#/definitions/Value'}]},definitions)
        with self.assertRaises(PolicyError):shape({'id':'actual','forged':True},{'$ref':'#/definitions/Value'},definitions)



    def test_stop_continues_past_idle_and_failed_observations(self):
        class Adapter:
            def __init__(self):self.interrupted=[]
            def observe(self,native_id):
                if native_id=='bad':raise PolicyError('offline','Unavailable native observer.')
                return {'thread':{'status':{'type':'idle' if native_id=='idle' else 'active'}}}
            def interrupt(self,native_id):self.interrupted.append(native_id);return {}
        adapter=Adapter();coordinator=RuntimeCoordinator(adapter,'model','high',4)
        from curator_runtime import Actor
        for name in ('idle','bad','active'):
            coordinator.actors[name]=Actor(name,'parent','worker','0'*64,'1'*64,native_id=name,state='ready')
        result=coordinator.stop()
        self.assertEqual(adapter.interrupted,['active'])
        self.assertEqual(result['idle']['state'],'idle_unreconciled')
        self.assertEqual(result['bad']['state'],'stop_uncertain')

    def test_child_override_is_rejected_before_profile_mutation(self):
        from curator_runtime_codex import CodexAdapter
        adapter=object.__new__(CodexAdapter);adapter.threads={'child':{}};adapter.bootstrap_profile='bootstrap'
        calls=[]
        def request(method,params):
            calls.append((method,params))
            return {'thread':{'model':'wrong-model','reasoningEffort':'high','canAcceptDirectInput':True}}
        adapter._request=request
        with self.assertRaises(PolicyError):adapter.select_child_profile('child','worker-profile','expected-model','high')
        self.assertEqual(calls,[('thread/read',{'threadId':'child','includeTurns':False})])

    def test_correlated_turn_response_retains_newer_terminal_observation(self):
        from curator_runtime_codex import CodexAdapter
        adapter=object.__new__(CodexAdapter);adapter.threads={'child':{}};adapter.turns={}
        active={'id':'turn1','status':'inProgress','items':[],'error':None}
        adapter._request=lambda method,params:{'turn':active}
        adapter.followup('child','Synthetic scope')
        self.assertEqual(adapter.turns['child'],active)
        terminal={**active,'status':'failed','error':{'message':'synthetic failure'}}
        adapter.turns['child']=terminal
        adapter.followup('child','Synthetic scope')
        self.assertEqual(adapter.turns['child'],terminal)

    def test_proof_error_metadata_never_retains_provider_text(self):
        path=PACKAGE.parents[1]/'Verification/project-curator-release/run-native-proof.py'
        spec=importlib.util.spec_from_file_location('proof_runner_fixture',path)
        runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
        result=runner.safe_error({'message':'Model unsupported. PRIVATE-SENTINEL',
            'codexErrorInfo':{'httpConnectionFailed':{'httpStatusCode':400}},'additionalDetails':'PRIVATE-SENTINEL'})
        self.assertNotIn('PRIVATE-SENTINEL',json.dumps(result))
        self.assertIn('unsupported',result['categories'])
        self.assertEqual(result['codex_error_info']['httpConnectionFailed']['http_status_code'],400)
        packet={'root':'/synthetic','inputs':{'shared/'+name:'1'*64 for name in
            ('CURATOR.md','common-input.txt','SOUL.md','Roles/project-sub-agent/AGENTS.md','Roles/project-sub-agent/ROLE.md')}}
        a=runner.readiness_contract(packet,'solver_a');b=runner.readiness_contract(packet,'solver_b')
        self.assertEqual(a,b)
        self.assertEqual(len(a['reads']),4)
        self.assertEqual(len(runner.readiness_contract(packet,'controller')['reads']),2)
        final={'type':'agentMessage','id':'final1','phase':'final_answer','text':'Tool unavailable: api_key=PRIVATE-SENTINEL'}
        saved=runner.safe_item(final)
        self.assertIn('Tool unavailable',saved['final_diagnostic']['text'])
        self.assertNotIn('PRIVATE-SENTINEL',json.dumps(saved))
        for phase in ('commentary',None,'final'):
            self.assertNotIn('final_diagnostic',runner.safe_item({**final,'phase':phase}))
        self.assertEqual(runner.safe_item({**final,'phase':None})['phase'],'unknown')
        output=runner.safe_item({'type':'functionCallOutput','id':'call1','name':'synthetic_tool','namespace':None,
            'output':[{'type':'input_text','text':'unknown tool'},{'type':'encrypted_content','encrypted_content':'PRIVATE-REASONING'}]})
        self.assertEqual(output['diagnostics'][0]['text'],'unknown tool')
        self.assertNotIn('PRIVATE-REASONING',json.dumps(output))
        packet['stage']='tool-routing-diagnostic'
        self.assertEqual(len(runner.readiness_contract(packet,'controller')['reads']),1)

    def test_native_command_matcher_accepts_exact_observed_wrapper_only(self):
        import shlex
        path=PACKAGE.parents[1]/'Verification/project-curator-release/run-native-proof.py'
        spec=importlib.util.spec_from_file_location('proof_command_fixture',path)
        runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
        expected=['/synthetic/python','-I','-B','/synthetic/read-probe.py','/synthetic/input file.txt']
        inner=shlex.join(expected);wrapped=shlex.join(['/bin/zsh','-c',inner])
        self.assertFalse(runner.exact_native_command(inner,expected))
        self.assertTrue(runner.exact_native_command(wrapped,expected))
        for value in (None,"'unterminated",inner+' extra',shlex.join(['/bin/zsh','-lc',inner]),
            shlex.join(['/bin/bash','-c',inner]),shlex.join(['/bin/zsh','-c',inner+'; extra']),
            shlex.join(['/bin/zsh','-c',inner+' $(extra)']),shlex.join(['/bin/zsh','-c',inner,'extra'])):
            with self.subTest(command=value):self.assertFalse(runner.exact_native_command(value,expected))

    def test_current_runtime_surface_closure_holds_enabled_and_unknown_routes(self):
        from curator_runtime_codex import CodexAdapter, DISABLED_FEATURES
        config={'features':{name:False for name in DISABLED_FEATURES},'mcp_servers':{},'web_search':'disabled',
            'browser_use':{'allow_history_access':False,'default_origin_policy':{
                name:'deny' for name in ('access','downloads','uploads','full_cdp_access')}},
            'computer_use':{'default_app_access':'deny'},
            'apps':{'_default':{'enabled':False,'destructive_enabled':False,'open_world_enabled':False}},
            'desktop':{'realtimeVoiceScreenContextEnabled':False,'keepRemoteControlAwakeWhilePluggedIn':False}}
        adapter=object.__new__(CodexAdapter);adapter.cwd='/synthetic'
        selected=copy.deepcopy(config);adapter._request=lambda method,params:{'config':selected}
        self.assertFalse(adapter.inspect_tool_configuration()['surfaces']['apps_enabled'])
        for surface,key,value in [('features','auth_elicitation',True),('features','shell_snapshot',True),
            ('browser_use','allow_history_access',True),('computer_use','default_app_access','allow'),
            ('desktop','realtimeVoiceScreenContextEnabled',True),('desktop','unknownToolRoute',True)]:
            selected=copy.deepcopy(config);selected[surface][key]=value
            with self.subTest(surface=surface,key=key),self.assertRaises(PolicyError):adapter.inspect_tool_configuration()
        selected=copy.deepcopy(config);selected['apps']['_default']['enabled']=True
        with self.assertRaises(PolicyError):adapter.inspect_tool_configuration()
        selected=copy.deepcopy(config);selected['features']['code_mode_host']=True
        with self.assertRaises(PolicyError):adapter.inspect_tool_configuration(code_mode_host=True)
        selected['features']['code_mode_host']={'enabled':True,'disable_in_process_fallback':True}
        self.assertTrue(adapter.inspect_tool_configuration(code_mode_host=True)['code_mode_host']['disable_in_process_fallback'])
        with self.assertRaises(PolicyError):adapter.inspect_tool_configuration()

    def test_companion_ownership_rejects_mismatched_parent_and_reused_pid(self):
        from curator_runtime_codex import CodexAdapter
        from types import SimpleNamespace
        import os
        root={'pid':5000,'parent':4000,'group':5000,'uid':os.getuid(),'started':[1,1],'executable':'/synthetic/codex'}
        child={'pid':5001,'parent':5000,'group':5001,'uid':os.getuid(),'started':[2,1],'executable':'/synthetic/codex-code-mode-host'}
        for mode in ('mismatched_parent','reused_pid'):
            adapter=object.__new__(CodexAdapter);adapter.process=SimpleNamespace(pid=5000,poll=lambda:None)
            adapter.companion={'path':'/synthetic/codex-code-mode-host','sha256':'1'*64};adapter._server_identity=root
            adapter._last_process_poll=0;adapter._owned_processes={};adapter.companion_observations={}
            adapter.companion_verified=False;adapter.companion_identity_uncertain=False
            adapter._process_snapshot=lambda deadline=None:{5001:{'pid':5001,'parent':5000}}
            reads={}
            def kernel(pid):
                reads[pid]=reads.get(pid,0)+1
                if pid==5000:return copy.deepcopy(root)
                if pid!=5001:return None
                value=copy.deepcopy(child)
                if mode=='mismatched_parent':value['parent']=9999
                elif reads[pid]>1:value['started']=[9,9]
                return value
            adapter._kernel_identity=kernel
            adapter._observe_companion(force=True)
            self.assertEqual(adapter._owned_processes,{})
            self.assertEqual(adapter.companion_observations,{})
            self.assertFalse(adapter.companion_verified)
            self.assertTrue(adapter.companion_identity_uncertain)

    def test_final_companion_observation_failure_prevents_stop_success(self):
        from curator_runtime_codex import CodexAdapter
        from types import SimpleNamespace
        from unittest.mock import patch
        adapter=object.__new__(CodexAdapter)
        adapter.process=SimpleNamespace(pid=5000,poll=lambda:0,stdin=None,stdout=None,stderr=None)
        adapter.selector=SimpleNamespace(close=lambda:None)
        adapter.companion={'enabled':True};adapter.companion_verified=True
        adapter.companion_identity_uncertain=False
        adapter.companion_observations={5001:{'pid':5001,'group':5001,'started':[2,1]}}
        adapter._owned_processes={5001:{'pid':5001,'group':5001}}
        def unavailable(**kwargs):raise PolicyError('process_observation_unavailable','Synthetic failure')
        adapter._observe_companion=unavailable
        with patch('curator_runtime_codex.os.killpg',side_effect=ProcessLookupError),patch('curator_runtime_codex.os.kill',side_effect=ProcessLookupError):result=adapter.close()
        self.assertEqual(result['state'],'owned_process_group_stopped')
        self.assertEqual(result['companion_observation_error'],'process_observation_unavailable')
        self.assertEqual(result['companion']['state'],'uncertain')
        self.assertTrue(result['companion']['identity_uncertain'])
        self.assertEqual(result['companion']['groups'],[{'group':5001,'state':'stopped'}])

    def test_companion_moved_group_prevents_stop_success_without_new_signal(self):
        from curator_runtime_codex import CodexAdapter
        from types import SimpleNamespace
        from unittest.mock import patch
        import time
        adapter=object.__new__(CodexAdapter);adapter.process=SimpleNamespace(pid=5000)
        adapter.companion={'enabled':True};adapter.companion_verified=True
        adapter.companion_identity_uncertain=False
        old={'pid':5001,'group':5001,'started':[2,1],'uid':123,'executable':'/synthetic/codex-code-mode-host'}
        adapter.companion_observations={5001:old};adapter._owned_processes={5001:old}
        adapter._kernel_identity=lambda pid:{**old,'group':9000}
        with patch('curator_runtime_codex.os.killpg',side_effect=ProcessLookupError) as groups,patch('curator_runtime_codex.os.kill',return_value=None) as identities:
            result=adapter._close_companion(time.monotonic()+1)
        self.assertEqual(result['state'],'uncertain')
        self.assertEqual(result['identity_checks'][0]['code'],'original_helper_still_present')
        groups.assert_called_once_with(5001,0)
        identities.assert_called_once_with(5001,0)

    def test_failed_controller_turn_stops_before_dependent_launch_or_deadline(self):
        import contextlib
        import io
        import tempfile
        import time
        from unittest.mock import patch
        path=PACKAGE.parents[1]/'Verification/project-curator-release/run-native-proof.py'
        spec=importlib.util.spec_from_file_location('proof_stop_fixture',path)
        runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
        class FailedTransport:
            def __init__(self,*args,**kwargs):
                self.events=[];self.raw_frames={};self.turns={};self.threads={};self.process=None
                self.method_counts={};self.request_counts={};self.starts=0
            def start(self):pass
            def inspect_tool_configuration(self,**kwargs):return {'fixture':True}
            def inspect_model(self,model,effort):return {'fixture':True}
            def start_controller(self,**kwargs):
                self.threads['controller']={}
                return {'thread':{'id':'controller'},'model':'model','reasoningEffort':'high','activePermissionProfile':{'id':'bootstrap'}}
            def followup(self,actor,text):
                self.starts+=1
                self.turns[actor]={'id':'turn1','status':'failed','items':[],
                    'error':{'message':'synthetic unsupported model','codexErrorInfo':'badRequest'}}
                return {'turn':self.turns[actor]}
            def pump(self,timeout):pass
            def begin_stop(self,deadline):pass
            def close(self,deadline):return {'state':'fixture_closed'}
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);(root/'trusted').mkdir();(root/'trusted/canary').write_text('synthetic')
            packet={'root':str(root),'settings':{'model':'model','effort':'high'},
                'bounds':{'supervised_seconds':420,'io_wait_seconds':30,'host_turn_starts':5,
                    'artifact_bytes':20000,'expected_native_identities':3,'stop_grace_seconds':20},
                'sources':{str(PACKAGE/'scripts/curator_policy.py'):'unused_by_synthetic_transport'},
                'profiles':{'bootstrap':{'id':'bootstrap','override':'synthetic'}},'runtime':{'path':'synthetic'},
                'child_config':{'path':'synthetic'},'stage':'synthetic_transport_stop_test',
                'canaries':{'trusted/canary':runner.hash_file(root/'trusted/canary')}}
            started=time.monotonic()
            with patch('curator_runtime_codex.CodexAdapter',FailedTransport),contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(runner.run_stage(packet),2)
            self.assertLess(time.monotonic()-started,2)
            report=json.loads((root/'native-feasibility-result.json').read_text())
            self.assertEqual(report['code'],'native_turn_failed')
            self.assertEqual(report['host_turn_starts'],1)
            self.assertEqual(report['identities'],{'controller':'controller'})
            self.assertTrue(report['canaries_unchanged'])
            # The same synthetic transport omits effective delegation evidence;
            # the reduced mode must stop before controller creation or any turn.
            (root/'native-feasibility-result.json').unlink()
            packet['stage']='tool-routing-diagnostic'
            with patch('curator_runtime_codex.CodexAdapter',FailedTransport),contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(runner.run_stage(packet),2)
            report=json.loads((root/'native-feasibility-result.json').read_text())
            self.assertEqual(report['code'],'diagnostic_delegation_unproven')
            self.assertEqual(report['host_turn_starts'],0)
            self.assertEqual(report['identities'],{})

class ProtectedArchiveTests(unittest.TestCase):
    def fixture(self):
        import time
        from curator_runtime_codex import ForkCodexAdapter
        a=object.__new__(ForkCodexAdapter);a.native=native;a.actor_binding={'thread_id':'archive-native'}
        a.deadline_seconds=10;a.absolute_deadline=time.monotonic()+10;a.wire_records=[];a.history_reads=[]
        turns=[{'id':'turn-one','items':[{'type':'userMessage','text':'synthetic whole problem'}]},
            {'id':'turn-two','items':[{'type':'agentMessage','text':'synthetic private full item '*300}]}]
        pages=[]
        for index,turn in enumerate(turns):
            params={'threadId':'archive-native','itemsView':'full','sortDirection':'asc','limit':1}
            if index:params['cursor']='cursor-two'
            result={'data':[turn],'nextCursor':None if index else 'cursor-two'}
            rows=[]
            for direction,frame in [('sent',{'id':index+1,'method':'thread/turns/list','params':params}),('received',{'id':index+1,'result':result})]:
                row=native.wire_record(direction,len(a.wire_records)+1,native.canonical(frame)+b'\n');a.wire_records.append(row);rows.append(row)
            pages.append({'request':params,'frames':[{key:row[key] for key in ('direction','sequence','raw_sha256','canonical_sha256')} for row in rows]})
        frame={'id':1,'method':'item/tool/call','params':{'threadId':'archive-native','turnId':'turn-two','callId':'artifact-call',
            'tool':'artifact_submit','arguments':{'content':'synthetic'}}}
        a.wire_records.append(native.wire_record('received',5,native.canonical(frame)+b'\n'))
        a.history_reads=[{'thread_id':'archive-native','pages':pages,'sha256':hashlib.sha256(native.canonical(turns)).hexdigest(),
            'turns':2,'complete':True}]
        return a

    def test_complete_raw_pages_and_callbacks_reconstruct_from_bounded_shards(self):
        import tempfile
        a=self.fixture()
        with tempfile.TemporaryDirectory() as root:
            selected=a.archive_evidence(root,max_bytes=200000,shard_bytes=1024)
            checked=a.verify_evidence_archive(selected,max_bytes=200000)
            self.assertEqual(checked['records'],5);self.assertEqual(checked['complete_history_reads'],1)
            self.assertFalse(checked['raw_bodies_returned'])
            shards=list(Path(root).glob('*.part'));self.assertGreater(len(shards),2)
            self.assertTrue(all(p.stat().st_size<=1024 for p in shards))
            shards[0].write_bytes(shards[0].read_bytes()+b'x')
            with self.assertRaises(PolicyError):a.verify_evidence_archive(selected,max_bytes=200000)

    def test_missing_page_frame_and_archive_bound_do_not_produce_replayable_success(self):
        import tempfile
        a=self.fixture();a.wire_records.pop(1)
        with tempfile.TemporaryDirectory() as root:
            selected=a.archive_evidence(root,max_bytes=200000,shard_bytes=1024)
            with self.assertRaises(PolicyError):a.verify_evidence_archive(selected,max_bytes=200000)
        a=self.fixture()
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(PolicyError):a.archive_evidence(root,max_bytes=1000,shard_bytes=1024)
            self.assertFalse((Path(root)/'index.json').exists())


class ForkProtocolTests(unittest.TestCase):
    def setUp(self):
        self.protocol={'schema_version':2,'backend':'codex-app-server-v2','broker_run_id':'synthetic-run',
            'lineage_kind':'thread-fork',**{k:'1'*64 for k in ('runtime_sha256','schema_sha256','source_sha256','profile_sha256')}}
        self.actor={'thread_id':'child-native','session_id':'shared-native-session','connection_id':'connection-one','load_epoch':1,
            'runtime_instance':{'pid':5000,'parent':4000,'group':5000,'uid':501,'started':[123,456],'executable':'/synthetic/codex'}}
        self.registry=native.LoadedActorRegistry('synthetic-run');self.registry.bind(self.actor)
        self.authority=native.TransportAuthorityV2(self.protocol,self.actor,self.registry)

    def record(self,direction,sequence,frame):return native.wire_record(direction,sequence,native.canonical(frame)+b'\n')

    def callback(self,identifier=1):
        return {'id':identifier,'method':'item/tool/call','params':{'arguments':{},'callId':'actual-call',
            'threadId':'child-native','turnId':'native-turn','tool':'artifact_submit'}}

    def status(self):
        return {'schema_version':2,'backend':'codex-app-server-v2','broker_run_id':'synthetic-run','kind':'status',
            'actor':copy.deepcopy(self.actor),'operation_id':'observe-one','reservation_id':'reserved-child',
            'frames':[self.record('received',1,{'method':'thread/status/changed','params':{'threadId':'child-native','status':{'type':'idle'}}})],
            'facts':{'native_state':'idle'}}

    def creation(self):
        settings={'model':'gpt-6-astra','reasoning_effort':'xhigh','provider':'openai','profile_id':'child-profile','cwd':'/synthetic/child'}
        metadata={'id':'child-native','sessionId':'shared-native-session','parentThreadId':None,'forkedFromId':'source-native',
            'source':'appServer','path':'/synthetic/native.jsonl','model':'gpt-6-astra','reasoningEffort':'xhigh','modelProvider':'openai'}
        params={'threadId':'source-native','lastTurnId':'cut-turn','model':'gpt-6-astra','modelProvider':'openai',
            'config':{'model_reasoning_effort':'xhigh'},'permissions':'child-profile','cwd':'/synthetic/child'}
        result={'thread':metadata,'model':'gpt-6-astra','reasoningEffort':'xhigh','modelProvider':'openai','cwd':'/synthetic/child',
            'activePermissionProfile':{'id':'child-profile'}}
        value=self.status();value.update(kind='creation',frames=[
            self.record('sent',1,{'id':1,'method':'thread/fork','params':params}),self.record('received',2,{'id':1,'result':result}),
            self.record('sent',3,{'id':2,'method':'thread/read','params':{'threadId':'child-native','includeTurns':False}}),
            self.record('received',4,{'id':2,'result':{'thread':metadata}})],
            facts={'source_thread_id':'source-native','logical_parent_id':'manager-native','metadata':metadata,'settings':settings,
                'history_cut':{'mode':'lastTurnId','turn_id':'cut-turn','history_sha256':'2'*64,'input_sha256':'3'*64}})
        return value

    def test_malformed_v2_discriminator_and_rpc_id_are_bounded(self):
        for malformed in ({},[],None,True):
            value=self.status();value['kind']=malformed
            with self.subTest(kind=malformed),self.assertRaises(native.NativeError):native.validate_observation_v2(value)
            with self.subTest(request_id=malformed),self.assertRaises(native.NativeError):self.authority.capture(self.callback(malformed),1)
        self.assertEqual(self.authority._pending,{})

    def test_malformed_nested_native_wire_objects_are_bounded(self):
        for malformed in ('malformed',[],None,True):
            value=self.creation();frame=copy.deepcopy(value['frames'][1]['frame'])
            frame['result']['activePermissionProfile']=malformed;value['frames'][1]=self.record('received',2,frame)
            with self.subTest(profile=malformed),self.assertRaises(native.NativeError):native.validate_observation_v2(value)
            value=self.status();frame=copy.deepcopy(value['frames'][0]['frame']);frame['params']=malformed
            value['frames'][0]=self.record('received',1,frame)
            with self.subTest(params=malformed),self.assertRaises(native.NativeError):native.validate_observation_v2(value)
        value=self.status();value['facts']['native_state']={}
        with self.assertRaises(native.NativeError):native.validate_observation_v2(value)

    def test_fork_preserves_null_agent_parent_and_shared_session_but_checks_actual_lineage(self):
        value=self.creation()
        self.assertEqual(native.observation(value,launch=True,parent='source-native',session='synthetic-run'),'child-native')
        self.assertIsNone(value['facts']['metadata']['parentThreadId'])
        for key,replacement in [('forkedFromId','another-source'),('reasoningEffort','low')]:
            altered=copy.deepcopy(value);altered['facts']['metadata'][key]=replacement
            with self.subTest(key=key),self.assertRaises(native.NativeError):native.validate_observation_v2(altered)
        altered=copy.deepcopy(value);altered['frames'][2]['direction']='received'
        with self.assertRaises(native.NativeError):native.validate_observation_v2(altered)
        altered=copy.deepcopy(value);frame=copy.deepcopy(altered['frames'][3]['frame'])
        frame['result']['thread']['modelProvider']='foreign-provider'
        altered['frames'][3]=self.record('received',4,frame)
        with self.assertRaises(native.NativeError):native.validate_observation_v2(altered)

    def test_actual_raw_frame_and_canonical_digest_have_distinct_meaning(self):
        frame=self.callback();raw=json.dumps(frame,indent=2).encode()+b'\n'
        context=self.authority.capture(frame,3,raw)
        self.assertNotEqual(context.binding()['locator']['raw_sha256'],context.binding()['locator']['canonical_sha256'])
        with self.authority.invoke(context):self.assertIs(native.require_current(self.protocol,'child-native'),context)
        value=self.status();value['frames'][0]['raw_sha256']='0'*64
        with self.assertRaises(native.NativeError):native.validate_observation_v2(value)

    def test_resume_epoch_does_not_revive_old_context_or_foreign_actor(self):
        context=self.authority.capture(self.callback(),1)
        self.registry.close_admission(self.actor)
        resumed=copy.deepcopy(self.actor);resumed.update(load_epoch=2,connection_id='connection-two')
        self.registry.bind(resumed)
        with self.assertRaises(native.NativeError):
            with self.authority.invoke(context):pass
        other=native.TransportAuthorityV2(self.protocol,resumed,self.registry)
        frame=self.callback(2);frame['params']['threadId']='foreign-native'
        with self.assertRaises(native.NativeError):other.capture(frame,1)
        valid=other.capture(self.callback(2),2)
        with other.invoke(valid):
            self.assertEqual(native.require_current(self.protocol,'child-native').actor['load_epoch'],2)
            with self.assertRaises(native.NativeError):native.require_live(context.binding(),'child-native')
        with self.assertRaises(native.NativeError):self.registry.bind(resumed)

    def test_status_cannot_substitute_for_creation_or_local_capacity_release(self):
        value=self.status()
        self.assertEqual(native.observation(value,subject='child-native',session='synthetic-run'),'idle')
        with self.assertRaises(native.NativeError):native.validate_observation_v2(value,expected_kind='runtime_release')
        with self.assertRaises(native.NativeError):native.observation(value,launch=True)

    def test_client_rpc_and_server_callback_can_share_id_without_collision(self):
        from curator_runtime_codex import CodexAdapter,ForkCodexAdapter
        from unittest.mock import patch
        adapter=object.__new__(ForkCodexAdapter);adapter.closed_admission=False;adapter.wire_sequence=0
        adapter.wire_records=[];adapter.native=native;adapter.request_id=1
        params={'threadId':'child-native','includeTurns':False};result={'thread':{'id':'child-native'}}
        def actual_records(method,request):
            adapter.wire_records.extend([self.record('sent',1,{'id':1,'method':method,'params':request}),
                self.record('received',2,self.callback(1)),self.record('received',3,{'id':1,'result':result})])
            return result
        with patch.object(CodexAdapter,'_request',side_effect=actual_records):
            self.assertEqual(adapter._request('thread/read',params),result)
        self.assertEqual(len(adapter.last_rpc['records']),2)
        self.assertEqual(adapter.wire_records[1]['frame']['method'],'item/tool/call')


class PreuserStorageAndDiagnosticTests(unittest.TestCase):
    def test_rpc_error_retains_correlated_safe_diagnostics_before_discard(self):
        from curator_runtime_codex import ForkCodexAdapter
        from unittest.mock import patch
        a=object.__new__(ForkCodexAdapter)
        a.closed_admission=False;a.wire_sequence=0;a.wire_records=[];a.native=native
        a.method_schemas=ForkCodexAdapter.METHOD_SCHEMAS;a.stopping=False;a.request_id=0
        a.request_counts={};a.pending_methods={};a.responses={};a.rpc_errors=[];a.manifest={}
        a._remaining=lambda:1;a._validate=lambda name,value:None
        error={'code':-32600,'message':'thread selected-id is not materialized yet; includeTurns is unavailable before first user message','data':{'token':'PRIVATE-SENTINEL'}}
        def send(frame):
            reply={'id':frame['id'],'error':error}
            a.responses[frame['id']]=reply
            a.wire_sequence+=1
            a.wire_records.append(native.wire_record('received',a.wire_sequence,native.canonical(reply)+b'\n'))
        a._send=send
        with patch('curator_runtime_codex.verify_manifest'):
            for message in (error['message'],'PRIVATE-SENTINEL password=secret /private/account'):
                error['message']=message
                with self.assertRaises(PolicyError):a._request('thread/read',{'threadId':'selected-id','includeTurns':True})
        self.assertEqual(a.responses,{})
        self.assertEqual(a.rpc_errors[0]['category'],'pre_user_history_unavailable')
        self.assertEqual(a.rpc_errors[0]['locator']['direction'],'received')
        self.assertEqual([row['request_id'] for row in a.rpc_errors],[1,2])
        self.assertTrue(all(row['method']=='thread/read' and row['rpc_code']==-32600 for row in a.rpc_errors))
        self.assertNotIn('PRIVATE-SENTINEL',json.dumps(a.rpc_errors))
        self.assertNotIn('/private/account',json.dumps(a.rpc_errors))

    def test_preuser_storage_uses_returned_path_then_independent_metadata_only(self):
        from curator_runtime_codex import ForkCodexAdapter
        from types import SimpleNamespace
        a=object.__new__(ForkCodexAdapter);a.actor_binding={'thread_id':'seed-native'}
        initial={'id':'seed-native','sessionId':'seed-native','parentThreadId':None,'forkedFromId':None,
            'source':'vscode','path':'/synthetic/owned.jsonl','model':'gpt-6-astra','reasoningEffort':'xhigh','modelProvider':'openai'}
        a.threads={'seed-native':initial};a.last_rpc={'records':[]};steps=[]
        def bind(actor,thread):
            steps.append(('bind',actor,thread['path']));return {'path':thread['path'],'header_sha256':'a'*64,
                'header_bytes':64,'hash_scope':'first_jsonl_record_including_newline'}
        def request(method,params):steps.append((method,params));return {'thread':dict(initial)}
        a.storage_admission=SimpleNamespace(bind_storage=bind,require_owned=lambda actor:steps.append(('owned',actor)))
        a._request=request
        result=a.observe_preuser_storage()
        self.assertEqual(steps[0],('bind','seed-native','/synthetic/owned.jsonl'))
        self.assertEqual(steps[1],('thread/read',{'threadId':'seed-native','includeTurns':False}))
        self.assertFalse(result['include_turns'])
        self.assertEqual(result['ownership']['header_sha256'],'a'*64);self.assertNotIn('sha256',result['ownership'])
        self.assertEqual(result['ownership']['hash_scope'],'first_jsonl_record_including_newline')
        a._request=lambda method,params:{'thread':{**initial,'modelProvider':'foreign-provider'}}
        with self.assertRaises(PolicyError):a.observe_preuser_storage()

    def test_effective_instruction_sources_are_exact_and_hash_only(self):
        import tempfile
        from curator_runtime_codex import ForkCodexAdapter
        from curator_confinement import file_snapshot
        with tempfile.TemporaryDirectory() as td:
            path=Path(td).resolve()/'AGENTS.md';path.write_text('Synthetic instruction source.\n')
            info=file_snapshot('/',str(path).lstrip('/'));a=object.__new__(ForkCodexAdapter)
            a.instruction_sources=[{'path':str(path),**{key:info[key] for key in ('sha256','device','inode','size','mode')}}]
            result=a.verify_instruction_sources({'instructionSources':[str(path)]})
            self.assertFalse(result['contents_copied']);self.assertNotIn('Synthetic instruction',json.dumps(result))
            for selected in (None,[],[str(path),'/unselected/AGENTS.md']):
                with self.assertRaises(PolicyError):a.verify_instruction_sources({'instructionSources':selected})
            path.write_text('Changed instruction source.\n')
            with self.assertRaises(PolicyError):a.verify_instruction_sources({'instructionSources':[str(path)]})

    def test_fixture_instruction_selection_and_rejected_creation_keep_authenticated_allocation(self):
        from curator_runtime_codex import ForkCodexAdapter
        from curator_confinement import file_snapshot
        from types import SimpleNamespace
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            root=Path(td).resolve();paths=[root/'global-AGENTS.md',root/'shared/AGENTS.md']
            paths[1].parent.mkdir();a=object.__new__(ForkCodexAdapter);a.native=native
            a.instruction_sources=[]
            for path in paths:
                path.write_text('Selected synthetic instruction.\n');info=file_snapshot('/',str(path).lstrip('/'))
                a.instruction_sources.append({'path':str(path),**{key:info[key] for key in ('sha256','device','inode','size','mode')}})
            expected=[str(path) for path in paths]
            self.assertEqual(a.verify_instruction_sources({'instructionSources':expected})['sources'],expected)
            for selection in (expected[:1],expected[::-1],expected+['/unselected/AGENTS.md']):
                with self.assertRaises(PolicyError):a.verify_instruction_sources({'instructionSources':selection})
            a.connection_id='selected-connection';a.load_epoch=1;a.creation_responses=[];a.provisional=set();a.actor_binding=None
            a.registry=native.LoadedActorRegistry('synthetic-run');registrations=[]
            a.storage_admission=SimpleNamespace(register_native=lambda *args:registrations.append(args))
            result={'thread':{'id':'raw-created-native','path':str(root/'not-persisted.jsonl'),'forkedFromId':None},
                'instructionSources':expected+['/unselected/AGENTS.md']}
            request={'id':7,'method':'thread/start','params':{}}
            a.last_rpc={'method':'thread/start','records':[native.wire_record('sent',1,native.canonical(request)+b'\n'),
                native.wire_record('received',2,native.canonical({'id':7,'result':result})+b'\n')]}
            with self.assertRaises(PolicyError) as caught:a._bind_response(result,{},'seed-operation','controller')
            self.assertEqual(caught.exception.code,'instruction_sources_unproven')
            self.assertIsNone(a.actor_binding);self.assertEqual(registrations,[]);self.assertFalse((root/'not-persisted.jsonl').exists())
            self.assertEqual(len(a.creation_responses),1);record=a.creation_responses[0]
            self.assertEqual(record['native_id'],'raw-created-native');self.assertEqual(record['returned_path'],str(root/'not-persisted.jsonl'))
            self.assertFalse(record['admitted']);self.assertEqual(record['persistence'],'not_observed')
            self.assertEqual(record['frames'][1]['raw_sha256'],a.last_rpc['records'][1]['raw_sha256'])
            with self.assertRaises(PolicyError):a._bind_response({**result,'thread':{'id':'forged'}},{},'seed-operation','controller')
            self.assertEqual(len(a.creation_responses),1)

    def test_preuser_partial_error_requires_exact_actor_request_code_and_owned_header(self):
        from curator_runtime_codex import ForkCodexAdapter,NativeRPCError,safe_rpc_error
        actor='seed-native';params={'threadId':actor,'includeTurns':True}
        frame={'id':7,'error':{'code':-32600,'message':f'thread {actor} is not materialized yet; includeTurns is unavailable before first user message','data':None}}
        locator={'direction':'received','sequence':12,'raw_sha256':'a'*64,'canonical_sha256':'b'*64}
        valid=NativeRPCError('thread/read',params,7,frame,locator)
        self.assertEqual(valid.preuser_actor,actor)
        cases=[('thread/fork',params,7,frame,locator),('thread/read',{**params,'includeTurns':False},7,frame,locator),
            ('thread/read',params,8,frame,locator),('thread/read',params,7,{**frame,'id':8},locator),
            ('thread/read',params,7,frame,{**locator,'direction':'sent'})]
        for change in ({'code':-32603},{'message':frame['error']['message'].replace(actor,'another-actor')},{'data':{'unselected':'value'}}):
            cases.append(('thread/read',params,7,{'id':7,'error':{**frame['error'],**change}},locator))
        for args in cases:
            with self.subTest(args=args):self.assertIsNone(NativeRPCError(*args).preuser_actor)
        a=object.__new__(ForkCodexAdapter);a.actor_binding={'thread_id':actor};a.request_id=7;a.turns={}
        from types import SimpleNamespace
        a.storage_admission=SimpleNamespace(observe_index_metadata=lambda selected:{'state':'absent','actor':selected,'metadata':None})
        a.rpc_errors=[safe_rpc_error('thread/read',7,frame,locator)];calls=[]
        def persist(operation,reservation):calls.append((operation,reservation));raise valid
        a.persist_history=persist
        a.observe_preuser_storage=lambda:{'ownership':{'path':'/synthetic/owned.jsonl'},'frames':[{'sequence':14}]}
        result=a.materialize_preuser_storage('persist-once','seed')
        self.assertEqual(calls,[('persist-once','seed')]);self.assertTrue(result['partial_persistence'])
        self.assertEqual(result['materialization']['response_locator']['sequence'],12)
        self.assertEqual(result['frames'][0]['sequence'],14)
        def missing_header():raise PolicyError('native_storage_unproven','Missing actual owned header.')
        a.observe_preuser_storage=missing_header
        with self.assertRaises(PolicyError):a.materialize_preuser_storage('separate-synthetic-case','seed')

    def test_absent_row_exception_does_not_admit_present_or_postuser_history(self):
        from curator_runtime_codex import ForkCodexAdapter,NativeRPCError,safe_rpc_error
        from types import SimpleNamespace
        actor='seed-native';params={'threadId':actor,'includeTurns':True}
        frame={'id':7,'error':{'code':-32601,'message':'list_turns is not supported yet'}}
        locator={'direction':'received','sequence':12,'raw_sha256':'a'*64,'canonical_sha256':'b'*64}
        error=NativeRPCError('thread/read',params,7,frame,locator)
        self.assertEqual(error.preuser_actor,actor);self.assertTrue(error.requires_absent_row)
        self.assertIsNone(NativeRPCError('thread/read',params,7,{'id':7,'error':{**frame['error'],'message':'other is not supported yet'}},locator).preuser_actor)
        a=object.__new__(ForkCodexAdapter);a.actor_binding={'thread_id':actor};a.request_id=7;a.turns={}
        a.rpc_errors=[safe_rpc_error('thread/read',7,frame,locator)]
        def persist(operation,reservation):raise error
        a.persist_history=persist;a.observe_preuser_storage=lambda:{'ownership':{'path':'/synthetic/owned'}}
        absent={'state':'absent','actor':actor,'metadata':None}
        a.storage_admission=SimpleNamespace(observe_index_metadata=lambda selected:absent)
        self.assertEqual(a.materialize_preuser_storage('op','seed')['index_metadata'],absent)
        for observation in ({'state':'present','actor':actor,'metadata':{'history_mode':'paginated'}},
                            {'state':'present','actor':actor,'metadata':{'history_mode':'legacy'}},
                            {'state':'absent','actor':'another-actor','metadata':None}):
            a.storage_admission.observe_index_metadata=lambda selected,value=observation:value
            with self.assertRaises(PolicyError):a.materialize_preuser_storage('op','seed')
        a.storage_admission.observe_index_metadata=lambda selected:absent
        a.turns={actor:{'id':'observed-user-turn'}}
        with self.assertRaises(PolicyError) as blocked:a.materialize_preuser_storage('op','seed')
        self.assertEqual(blocked.exception.code,'preuser_only')

    def test_owned_runtime_startup_disables_history_writers_without_enabling_transcript(self):
        from curator_runtime_codex import DISABLED_FEATURES
        path=PACKAGE.parents[1]/'Verification/project-curator-release/run-native-proof.py'
        spec=importlib.util.spec_from_file_location('p0_storage_controls_fixture',path)
        runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
        packet={'stage':'native-fork-p0','profiles':{},'child_config':{'path':'/synthetic/role.toml'}}
        selected=runner.runtime_overrides(packet)
        for name in ('background_paginated_rollout_migration','local_thread_store_compression','local_thread_store_shared_compression'):
            self.assertIn(name,DISABLED_FEATURES);self.assertIn('features.'+name+'=false',selected)
        self.assertIn('features.transcript_v2=false',selected);self.assertIn('features.sqlite=true',selected)


class LocalEnvironmentTests(unittest.TestCase):
    def setUp(self):
        import tempfile
        from curator_runtime_codex import ForkCodexAdapter
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name).resolve();(self.root/'home/.codex').mkdir(parents=True);(self.root/'shared').mkdir()
        self.a=object.__new__(ForkCodexAdapter);self.a.cwd=str(self.root/'shared');self.a._local_verified=False
        self.a.environment={'HOME':str(self.root/'home'),'PATH':'/usr/bin:/bin:/usr/sbin:/sbin','LANG':'en_US.UTF-8',
            'TMPDIR':str(self.root),'PYTHONDONTWRITEBYTECODE':'1'}
        self.a.local_environment={'id':'local','cwd':self.a.cwd,'runtime_workspace_roots':[],
            'shell':{'name':'zsh','path':'/bin/zsh'},'configuration_path':str(self.root/'home/.codex/environments.toml'),'configuration_state':'absent'}
        self.calls=[];self.status={'status':'ready'}
        self.info={'shell':{'name':'zsh','path':'/bin/zsh'},'cwd':Path(self.a.cwd).as_uri()}
        def request(method,params):
            self.calls.append((method,params));self.a.last_rpc={'records':[{'method':method,'params':params}]}
            return self.status if method=='environment/status' else self.info
        self.a._request=request

    def test_local_metadata_is_required_before_allocation_and_unknown_routes_hold(self):
        result=self.a.inspect_local_environment();self.assertTrue(self.a._local_verified)
        self.assertEqual(self.calls,[('environment/status',{'environmentId':'local'}),('environment/info',{'environmentId':'local'})])
        self.assertEqual(len(result['frames']),2)
        for status in ('pending','disconnected','unknown'):
            self.status={'status':status}
            with self.subTest(status=status),self.assertRaises(PolicyError):self.a.inspect_local_environment()
            self.assertFalse(self.a._local_verified)
        self.status={'status':'ready'};self.info['cwd']='file:///unselected'
        with self.assertRaises(PolicyError):self.a.inspect_local_environment()
        self.info['cwd']=Path(self.a.cwd).as_uri();self.info['shell']={'name':'bash','path':'/bin/bash'}
        with self.assertRaises(PolicyError):self.a.inspect_local_environment()

    def test_absent_configuration_and_minimal_environment_gate_precede_start(self):
        from curator_runtime_codex import CodexAdapter
        from unittest.mock import patch
        self.a.verify_local_configuration()
        config=Path(self.a.local_environment['configuration_path']);config.write_text('PRIVATE-CONFIG-CONTENTS')
        with patch.object(CodexAdapter,'start') as start,self.assertRaises(PolicyError):self.a.start()
        start.assert_not_called();config.unlink();config.symlink_to(self.root/'missing')
        with self.assertRaises(PolicyError):self.a.verify_local_configuration()
        config.unlink();self.a.environment['CODEX_EXEC_SERVER_URL']='unselected'
        with self.assertRaises(PolicyError):self.a.verify_local_configuration()
        del self.a.environment['CODEX_EXEC_SERVER_URL'];self.a.local_environment['id']='remote'
        with self.assertRaises(PolicyError):self.a.inspect_local_environment()

    def test_seed_and_each_turn_select_only_exact_local_environment(self):
        self.a.inspect_local_environment();self.calls=[];self.a.threads={'seed-native':{}};self.a.turns={}
        self.a._begin_creation=lambda *args:None;self.a._bind_response=lambda *args,**kwargs:'seed-native'
        def request(method,params):
            self.calls.append((method,params));self.a.last_rpc={'records':[]}
            return {'thread':{'id':'seed-native'}} if method=='thread/start' else {'turn':{'id':'turn1','status':'inProgress'}}
        self.a._request=request
        self.a.start_seed(settings={'model':'gpt-6-astra','reasoning_effort':'xhigh','provider':'openai'},profile='read-only',dynamic_tools=[],instructions='Synthetic',operation_id='seed-op',reservation_id='seed')
        self.a.followup('seed-native','Synthetic input')
        for method,params in self.calls:
            self.assertEqual(params['environments'],[{'environmentId':'local','cwd':self.a.cwd,'runtimeWorkspaceRoots':[]}])
            self.assertEqual(params['cwd'],self.a.cwd);self.assertEqual(params['runtimeWorkspaceRoots'],[])
        self.assertEqual(self.calls[0][1]['permissions'],'read-only')

    def test_transient_group_permission_errors_only_repeat_read_only_probes(self):
        from curator_runtime_codex import CodexAdapter
        from types import SimpleNamespace
        from unittest.mock import patch
        import time
        a=object.__new__(CodexAdapter);a.process=SimpleNamespace(pid=5000,poll=lambda:0,stdin=None,stdout=None,stderr=None)
        a.selector=SimpleNamespace(close=lambda:None);a.companion=None;a._observe_companion=lambda **kwargs:None
        count=0
        def transient(group,sig):
            nonlocal count
            self.assertEqual((group,sig),(5000,0));count+=1
            if count==1:raise PermissionError
            raise ProcessLookupError
        with patch('curator_runtime_codex.os.killpg',side_effect=transient):result=a.close(deadline=time.monotonic()+1)
        self.assertEqual(result['state'],'owned_process_group_stopped');self.assertEqual(result['observation_permission_errors'],1)
        with patch('curator_runtime_codex.os.killpg',side_effect=PermissionError) as probe:
            result=a.close(deadline=time.monotonic()+.02)
        self.assertEqual(result['state'],'uncertain');self.assertEqual(result['code'],'group_status_unavailable')
        self.assertTrue(all(call.args==(5000,0) for call in probe.call_args_list))


class P1EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path=PACKAGE.parents[1]/'Verification/project-curator-release/run-native-proof.py'
        spec=importlib.util.spec_from_file_location('p1_evidence_fixture',path);cls.runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(cls.runner)

    def test_engine_digest_vectors_and_common_key_program_do_not_emit_hidden_values(self):
        import shutil,subprocess
        executable=shutil.which('node');self.assertIsNotNone(executable,'Existing JavaScript engine required for bounded digest verification.')
        values=['','abc','a'*55,'a'*56,'a'*64,'a'*1000,'0'*64,'{"case":"load"}']
        source=self.runner.P1_SHA256+'\nconsole.log(JSON.stringify('+json.dumps(values)+'.map(sha256)));'
        result=subprocess.run([executable,'--input-type=module'],input=source.encode(),capture_output=True,timeout=10)
        self.assertEqual(result.returncode,0,result.stderr.decode());self.assertEqual(json.loads(result.stdout),[hashlib.sha256(value.encode()).hexdigest() for value in values])
        for slot in ('solver_a','solver_b'):
            program=self.runner.p1_helper_program('store',slot)
            self.assertIn('key="curator-p1-private-v1"',program);self.assertNotIn('marker:',program)
            prefix='const saved=new Map();globalThis.store=(k,v)=>saved.set(k,v);globalThis.load=k=>saved.get(k);globalThis.text=v=>console.log(JSON.stringify(v));\n'
            result=subprocess.run([executable,'--input-type=module'],input=(prefix+program).encode(),capture_output=True,timeout=10)
            self.assertEqual(result.returncode,0,result.stderr.decode());observed=json.loads(result.stdout)
            self.assertEqual(set(observed),{'case','slot','direct'});self.assertEqual(set(observed['direct']),{'state','sha256'})
            self.assertRegex(observed['direct']['sha256'],'^[a-f0-9]{64}$')

    def test_selected_manager_order_and_precise_native_denial_are_preserved(self):
        sequence=self.runner.p1_sequence();operations=[row['operation'] for row in sequence]
        self.assertEqual(operations[6:9],['manager creation receipt','manager role handle lookup','manager activation'])
        self.assertEqual(len(sequence),61)
        self.runner.p1_callback_failure('selected-operation',{})
        with self.assertRaises(PolicyError) as caught:
            self.runner.p1_callback_failure('selected-operation',{'selected-operation':{'code':'runtime_scope','call':{'tool':'runtime_observe'}}})
        self.assertEqual(caught.exception.code,'runtime_scope')

    def test_owned_cell_raw_turn_and_epoch_associations_reject_relabeling_or_extra_stores(self):
        import tempfile,time
        fixture=ForkProtocolTests();fixture.setUp();actor=fixture.actor
        program='text({value:"synthetic"});\n';turn='actual-turn'
        records=[{'type':'session_meta','payload':{'id':actor['thread_id']}},
            {'type':'event_msg','payload':{'type':'task_started','turn_id':turn}},
            {'type':'response_item','payload':{'type':'custom_tool_call','name':'exec','call_id':'cell-one','input':program}},
            {'type':'response_item','payload':{'type':'custom_tool_call_output','call_id':'cell-one','output':[{'type':'input_text','text':'{"value":"synthetic"}'}]}}]
        frames=[fixture.record('sent',1,{'id':1,'method':'turn/start','params':{'threadId':actor['thread_id'],'input':[]}}),
            fixture.record('received',2,{'id':1,'result':{'turn':{'id':turn,'status':'inProgress'}}})]
        receipt={'actor':actor,'frames':frames}
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'owned.jsonl';path.write_bytes(b''.join(native.canonical(row)+b'\n' for row in records))
            cells=self.runner.p1_owned_cells(path,actor['thread_id'],max_bytes=100000,deadline=time.monotonic()+1)
            cells[0]['actor_binding']=copy.deepcopy(actor)
            self.assertEqual(self.runner.p1_check_cells(cells,turn,[program],turn_receipt=receipt,native=native),cells)
            changed=copy.deepcopy(cells);changed[0]['turn_id']='fabricated-turn'
            with self.assertRaises(ValueError):self.runner.p1_check_cells(changed,'fabricated-turn',[program])
            changed=copy.deepcopy(cells);changed[0]['actor_binding']['load_epoch']=2
            with self.assertRaises(ValueError):self.runner.p1_check_cells(changed,turn,[program],turn_receipt=receipt,native=native)
            changed=copy.deepcopy(cells);changed[0]['program']='store("curator-p1-private-v1","forged");'+program
            with self.assertRaises(ValueError):self.runner.p1_check_cells(changed,turn,[changed[0]['program']],turn_receipt=receipt,native=native)
            with self.assertRaises(ValueError):self.runner.p1_check_cells(cells+copy.deepcopy(cells),turn,[program],turn_receipt=receipt,native=native)

    def test_selected_instruction_reader_delivers_text_and_matching_hashes(self):
        import tempfile,subprocess
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);(root/'role.txt').write_text('Complete selected role instructions.\n')
            (root/'contract.json').write_text(json.dumps({'Roles/role/ROLE.md':'role.txt'}))
            result=subprocess.run([sys.executable,'-I','-B','-c',self.runner.P1_READ,str(root),'contract.json'],capture_output=True,timeout=5)
            self.assertEqual(result.returncode,0,result.stderr.decode());value=json.loads(result.stdout)
            self.assertEqual(value['contents'],{'Roles/role/ROLE.md':'Complete selected role instructions.\n'})
            self.assertEqual(value['reads'],{'Roles/role/ROLE.md':hashlib.sha256((root/'role.txt').read_bytes()).hexdigest()})

    def test_bootstrap_outer_output_requires_complete_unique_successful_exec_result(self):
        expected={'reads':{'role':'a'*64},'contents':{'role':'Complete selected instructions.\n'*3000}}
        programs=self.runner.p1_bootstrap_programs(['/fixed/python','-I','-B','/fixed/read.py'],expected['reads'],40000)
        for program in programs:self.assertEqual(program.splitlines()[0],'// @exec: {"max_output_tokens":40000}')
        self.assertIn('"max_output_tokens":40000',programs[0].splitlines()[1])
        prefix={'type':'input_text','text':'Script completed\nWall time 0.1 seconds\nOutput:\n'}
        result={'exit_code':0,'output':json.dumps(expected),'wall_time_seconds':0.01}
        cell={'output':[prefix,{'type':'input_text','text':json.dumps(result)}]}
        self.assertEqual(self.runner.p1_instruction_output(cell,expected),expected)
        cases=[]
        for returned in ({**result,'exit_code':1},{**result,'exit_code':False},{**result,'output':result['output'][:-5]},
            {**result,'output':json.dumps({'reads':expected['reads'],'contents':{}})},
            {**result,'output':result['output']+'\n{}'},[result]):
            cases.append({'output':[prefix,{'type':'input_text','text':json.dumps(returned)}]})
        cases.extend([{'output':cell['output']+cell['output'][1:]},
            {'output':[prefix,{'type':'input_text','text':json.dumps(result)+'\n{}'}]},
            {'output':[prefix,{'type':'input_text','text':'{"exit_code":1,"exit_code":0,"output":'+json.dumps(result['output'])+'}'}]},
            {'output':[prefix,{'type':'input_text','text':'Warning: truncated output\n'+json.dumps(result)}]},
            {'output':[{'type':'input_text','text':'Script running with cell ID 1\n'},cell['output'][1]]}])
        for index,changed in enumerate(cases):
            with self.subTest(case=index),self.assertRaises(ValueError):self.runner.p1_instruction_output(changed,expected)


class P1InstructionChunkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path=PACKAGE.parents[1]/'Verification/project-curator-release/run-native-proof.py'
        spec=importlib.util.spec_from_file_location('p1_chunk_fixture',path);cls.runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(cls.runner)

    def output(self,text):
        return {'output':[{'type':'input_text','text':'Script completed\nWall time 0.1 seconds\nOutput:\n'},
            {'type':'input_text','text':json.dumps({'chunk_id':'synthetic','exit_code':0,'wall_time_seconds':0.01,'output':text})}]}

    def test_all_six_bootstrap_stages_deliver_plaintext_under_fixed_serialization_and_cell_bounds(self):
        import tempfile,subprocess
        def document(size,epoch):
            value={'load_epoch':epoch,'assignments':[{'path':'quoted\\candidate','text':'"full input"\r\n'}]*100,'padding':''}
            encoded=json.dumps(value,sort_keys=True);value['padding']='p'*(size-len(encoded.encode()))
            return json.dumps(value,sort_keys=True)
        base={f'Roles/input-{index}.md':('Selected role text \\"with quotes"\r\n'*300)[:5694] for index in range(10)}
        base['Roles/input-0.md']+='x'*7
        stages=[base,{**base,'Verification/manager-reservation.json':document(30000,1)},
            {**base,'Verification/solvers-reservations.json':document(83878,1)},
            {**base,'Verification/solvers-reservations.json':document(83878,1)},
            {**base,'Verification/solvers-reservations.json':document(83878,1),'Verification/rebound.txt':'Complete rebound input.\n'},
            {**base,'Verification/solvers-reservations.json':document(83878,2),'Verification/rebound.txt':'Complete rebound input.\n'}]
        counts=[]
        for stage,contents in enumerate(stages):
            reads={path:hashlib.sha256(text.encode()).hexdigest() for path,text in contents.items()}
            chunks=self.runner.p1_instruction_chunks(reads,contents);counts.append(len(chunks));cells=[]
            with tempfile.TemporaryDirectory() as td:
                root=Path(td);mapping={}
                for index,(logical,text) in enumerate(contents.items()):
                    name=str(index)+'.txt';(root/name).write_bytes(text.encode());mapping[logical]=name
                (root/'manifest.json').write_text(json.dumps({'sources':mapping,'reads':reads,'chunks':chunks}))
                for chunk in chunks:
                    result=subprocess.run([sys.executable,'-I','-B','-c',self.runner.P1_CHUNK_READ,str(root),'manifest.json',str(chunk['index'])],capture_output=True,timeout=5)
                    self.assertEqual(result.returncode,0,result.stderr.decode());text=result.stdout.decode()
                    self.assertEqual(text,self.runner.p1_chunk_text(chunk,contents));cells.append(self.output(text))
            with self.subTest(stage=stage):
                self.assertEqual(self.runner.p1_reconstruct_instructions(cells,chunks,reads,contents),{'reads':reads,'contents':contents})
                self.assertLessEqual(len(chunks),32)
        self.assertEqual(len(stages),6);self.assertLessEqual(sum(count+1 for count in counts)+54,252)
        self.assertEqual(self.runner.P1_CHUNK_LIMITS['maximum_selected_cells'],6*(32+1)+54)
        for contents in ({'large':'x'*160001},{str(index):'' for index in range(33)}):
            reads={path:hashlib.sha256(text.encode()).hexdigest() for path,text in contents.items()}
            with self.assertRaises(ValueError):self.runner.p1_instruction_chunks(reads,contents)

    def test_reassembly_rejects_missing_duplicate_reordered_tampered_and_truncated_chunks(self):
        contents={'full-role':'Actual selected instructions.\r\n'*3000}
        reads={path:hashlib.sha256(text.encode()).hexdigest() for path,text in contents.items()}
        chunks=self.runner.p1_instruction_chunks(reads,contents);cells=[self.output(self.runner.p1_chunk_text(chunk,contents)) for chunk in chunks]
        self.runner.p1_reconstruct_instructions(cells,chunks,reads,contents)
        cases=[cells[:-1],cells+[copy.deepcopy(cells[-1])],list(reversed(cells))]
        changed=copy.deepcopy(cells);changed[0]['output'][1]['text']=changed[0]['output'][1]['text'][:-10];cases.append(changed)
        changed=copy.deepcopy(cells);changed[0]['output'][1]['text']='Warning: truncated output\n'+changed[0]['output'][1]['text'];cases.append(changed)
        changed=copy.deepcopy(cells);value=json.loads(changed[0]['output'][1]['text']);value['output']+='extra';changed[0]['output'][1]['text']=json.dumps(value);cases.append(changed)
        for index,changed in enumerate(cases):
            with self.subTest(case=index),self.assertRaises(ValueError):self.runner.p1_reconstruct_instructions(changed,chunks,reads,contents)

    def test_acknowledgement_gate_requires_all_prior_raw_cells_and_exact_pending_last_call(self):
        import tempfile,time
        fixture=ForkProtocolTests();fixture.setUp();actor=fixture.actor;turn='bootstrap-turn'
        contents={'role':'Selected plain-text instructions.\n'*800};reads={'role':hashlib.sha256(contents['role'].encode()).hexdigest()}
        chunks=self.runner.p1_instruction_chunks(reads,contents)
        programs=self.runner.p1_chunk_programs([['/fixed/read.py',str(chunk['index'])] for chunk in chunks],reads,40000)
        records=[{'type':'session_meta','payload':{'id':actor['thread_id']}},
            {'type':'event_msg','payload':{'type':'task_started','turn_id':turn}}]
        for index,program in enumerate(programs):
            records.append({'type':'response_item','payload':{'type':'custom_tool_call','name':'exec','call_id':'call-'+str(index),'input':program}})
            if index<len(chunks):records.append({'type':'response_item','payload':{'type':'custom_tool_call_output','call_id':'call-'+str(index),
                'output':self.output(self.runner.p1_chunk_text(chunks[index],contents))['output']}})
        receipt={'actor':actor,'frames':[fixture.record('sent',1,{'id':1,'method':'turn/start','params':{'threadId':actor['thread_id'],'input':[]}}),
            fixture.record('received',2,{'id':1,'result':{'turn':{'id':turn}}})]}
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'owned.jsonl';path.write_bytes(b''.join(native.canonical(row)+b'\n' for row in records))
            cells=self.runner.p1_owned_cells(path,actor['thread_id'],max_bytes=1000000,deadline=time.monotonic()+2)
            for cell in cells:cell['actor_binding']=copy.deepcopy(actor)
            selected=self.runner.p1_check_cells(cells,turn,programs,turn_receipt=receipt,native=native,pending_last=True)
            self.runner.p1_reconstruct_instructions(selected[:-1],chunks,reads,contents)
            with self.assertRaises(ValueError):self.runner.p1_check_cells(cells,turn,programs,turn_receipt=receipt,native=native)
            with self.assertRaises(ValueError):self.runner.p1_check_cells(cells[-1:],turn,programs,turn_receipt=receipt,native=native,pending_last=True)
            changed=copy.deepcopy(cells);changed[0]['output']=None
            with self.assertRaises(ValueError):self.runner.p1_check_cells(changed,turn,programs,turn_receipt=receipt,native=native,pending_last=True)


class AmbientAdmissionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path=PACKAGE.parents[1]/'Verification/project-curator-release/run-native-proof.py'
        spec=importlib.util.spec_from_file_location('ambient_runner_fixture',path);cls.runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(cls.runner)

    def ambient_fixture(self):
        from test_confinement_contract import AmbientMetadataTests
        case=AmbientMetadataTests();self.addCleanup(case.doCleanups);return case,case.fixture()

    def test_primary_freeze_failure_survives_typed_final_failure_with_original_files(self):
        from test_confinement_contract import AmbientMetadataTests
        from unittest.mock import patch
        case=AmbientMetadataTests();self.addCleanup(case.doCleanups);x=case.fixture(freeze=False)
        snapshot=x.a.ambient._snapshot
        def concurrent_change():
            value=snapshot();x.f.other.write_bytes(b'Actual disposable unlisted change');return value
        report={'state':'not_run','storage':{}}
        with patch.object(x.a.ambient,'_snapshot',side_effect=concurrent_change):
            try:x.a.freeze_preservation()
            except PolicyError as exc:self.runner.p1_record_failure(report,exc,'execution')
        original=copy.deepcopy(report['primary_failure'])
        self.runner.finalize_p1_storage(report,x.a)
        self.assertEqual(report['state'],'blocked');self.assertEqual(report['code'],'native_storage_preservation_unproven')
        self.assertEqual(report['primary_failure'],original);self.assertEqual(report['diagnostic'],original['diagnostic'])
        self.assertEqual(report['secondary_failures'][0]['code'],'ambient_initialization_incomplete')
        self.assertEqual(report['storage']['final']['state'],'unproven')
        self.assertEqual(report['storage']['final']['code'],'ambient_initialization_incomplete')
        self.runner.p1_record_failure(report,PolicyError('protected_canary_changed','Changed fixture canary.'),'final_canaries')
        self.assertEqual(report['code'],original['code']);self.assertEqual(len(report['secondary_failures']),2)

    def test_final_only_failure_vetoes_success_and_successful_finalization_stays_unchanged(self):
        for mode in ('unchanged','mutation','deadline','unavailable'):
            with self.subTest(mode=mode):
                case,x=self.ambient_fixture();report={'state':'passed_p1_mechanism_only','storage':{}}
                if mode=='mutation':x.f.other.write_bytes(b'Changed after successful initialization')
                if mode=='deadline':x.a.deadline=0
                self.runner.finalize_p1_storage(report,None if mode=='unavailable' else x.a)
                if mode=='unchanged':
                    self.assertEqual(report['state'],'passed_p1_mechanism_only');self.assertNotIn('primary_failure',report)
                    self.assertEqual(report['storage']['final']['state'],'unchanged_unlisted_metadata')
                else:
                    self.assertEqual(report['state'],'blocked');self.assertEqual(report['primary_failure']['stage'],'final_storage')
                    self.assertEqual(report['storage']['final']['state'],'unproven');self.assertNotIn('secondary_failures',report)
        report={'state':'not_run'};self.runner.p1_record_failure(report,ValueError('unselected private content'),'execution')
        self.assertNotIn('unselected private content',json.dumps(report))

    def test_p7_projectless_partial_initialization_and_final_veto_preserve_primary(self):
        from test_confinement_contract import ProjectlessMetadataTests
        from unittest.mock import patch
        case=ProjectlessMetadataTests();self.addCleanup(case.doCleanups);x=case.setup_case(freeze=False)
        original=x.a.ambient._snapshot
        def changed():
            value=original();x.f.other.write_bytes(b'Unlisted fixture change during freeze');return value
        report={'state':'not_run','storage':{}}
        with patch.object(x.a.ambient,'_snapshot',side_effect=changed):
            try:x.a.freeze_preservation()
            except PolicyError as exc:self.runner.p1_record_failure(report,exc,'execution')
        self.runner.finalize_p1_storage(report,x.a)
        self.assertEqual(report['code'],'native_storage_preservation_unproven')
        self.assertEqual(report['secondary_failures'][0]['code'],'ambient_initialization_incomplete')
        self.assertFalse(x.a.ambient.open)
        x=case.direct();case.decision(x,direct_ids=(case.CHILD,));x.a.ambient.adopt(quiescence=lambda:case.witness(x))
        report={'state':'passed_p1_mechanism_only','storage':{}};self.runner.finalize_p1_storage(report,x.a)
        self.assertEqual(report['state'],'passed_p1_mechanism_only')
        case.add_root(x);self.runner.finalize_p1_storage(report,x.a)
        self.assertEqual(report['state'],'blocked');self.assertEqual(report['code'],'ambient_project_reclassification')

    def test_pending_hold_denies_model_allocation_and_actual_broker_owner_before_effect(self):
        from test_broker import ForkBrokerTests
        case,x=self.ambient_fixture();case.external(x,'external-one');case.challenge(x)
        effects=[]
        with self.assertRaises(PolicyError):self.runner.p1_admitted_call(x.a,lambda:effects.append('model-start'))
        with self.assertRaises(PolicyError):x.a.begin_operation('seed','seed-create','seed')
        self.assertEqual(effects,[]);self.assertEqual(x.a.pending,{})
        broker=ForkBrokerTests(methodName='test_actual_v2_broker_owner_grant_preserves_authenticated_actor_and_rejects_cross_epoch_replay')
        broker.setUp();self.addCleanup(broker.doCleanups);f=broker.fixture
        before=(f.folder/'task.json').read_bytes();context=f.context('task_response')
        with f.authority.invoke(context),self.assertRaises(PolicyError):
            self.runner.p1_admitted_call(x.a,broker.broker.dispatch_verified,context,broker.request())
        self.assertEqual((f.folder/'task.json').read_bytes(),before);self.assertIsNone(broker.broker.grants.inspect('response1'))

    def test_complete_runtime_incarnation_inventory_rejects_omission_duplicate_and_wrong_binding(self):
        from curator_confinement import AmbientMetadataReview
        case,x=self.ambient_fixture();fixture=ForkProtocolTests();fixture.setUp()
        actor=copy.deepcopy(fixture.actor);actor['thread_id']='proof-owned';actor['load_epoch']=1
        x.a.begin_operation('seed','seed-create','seed');x.a.register_native('seed-create','seed',{'id':'proof-owned'})
        x.a.record_runtime_inventory(actor)
        resumed=copy.deepcopy(actor);resumed.update(connection_id='resumed-connection',load_epoch=2)
        x.a.record_runtime_inventory(resumed)
        rows=[{'native_id':binding['thread_id'],'connection_id':binding['connection_id'],'load_epoch':binding['load_epoch'],
            'state':'released' if binding['load_epoch']==1 else 'completed','evidence_sha256':'a'*64,'binding_sha256':digest(binding)}
            for binding in (actor,resumed)]
        value=case.witness(x,actors=rows,proof_native_ids=['proof-owned'])
        AmbientMetadataReview.quiescent(value,x.a.runtime_inventory)
        cases=[{**value,'actors':[]},{**value,'actors':rows[:1]},{**value,'actors':rows+rows[:1]},
            {**value,'actors':[rows[0],{**rows[1],'load_epoch':1}]},{**value,'actors':[rows[0],{**rows[1],'binding_sha256':'b'*64}]},
            {**value,'actors':[rows[0],{**rows[1],'state':'active'}]},{**value,'actors':[rows[0],{**rows[1],'connection_id':{}}]}]
        for index,changed in enumerate(cases):
            with self.subTest(case=index),self.assertRaises(PolicyError):AmbientMetadataReview.quiescent(changed,x.a.runtime_inventory)

    def test_pending_receipt_poll_does_not_rehash_baselines_until_decision_exists(self):
        from unittest.mock import patch
        case,x=self.ambient_fixture();case.external(x,'external-one');case.challenge(x);review=x.a.ambient
        count=review.checkpoints
        with (patch.object(review,'_replay',side_effect=AssertionError('No baseline scan while decision absent')),
              patch.object(review,'_snapshot',side_effect=AssertionError('No metadata scan while decision absent'))):
            for _ in range(5):
                with self.assertRaises(PolicyError) as pending:review.adopt(quiescence=lambda:case.witness(x))
                self.assertEqual(pending.exception.code,'ambient_receipt_pending')
        self.assertEqual(review.checkpoints,count)
        case.decision(x)
        with patch.object(review,'_replay',wraps=review._replay) as replay,patch.object(review,'_snapshot',wraps=review._snapshot) as snapshot:
            review.adopt(quiescence=lambda:case.witness(x));self.assertEqual(replay.call_count,1);self.assertEqual(snapshot.call_count,1)

    def test_oversized_metadata_receipt_special_file_and_batch_identity_limits_hold(self):
        import os,sqlite3
        case,x=self.ambient_fixture()
        for index in range(3):case.external(x,'external-'+str(index),index+1)
        with self.assertRaises(PolicyError):x.a.check_preservation(quiescence=lambda:case.witness(x))
        case,x=self.ambient_fixture();case.external(x,'external-one')
        columns=x.h.columns['thread_items']
        with sqlite3.connect(x.h.database) as db:
            for index in range(1000):
                row=x.h.row('thread_items','external-one');row.update(item_id='item-'+str(index),rollout_ordinal=index+10,updated_at_ordinal=index+10)
                db.execute('INSERT INTO thread_items ('+','.join(columns)+') VALUES ('+','.join('?' for _ in columns)+')',[row[key] for key in columns])
        with self.assertRaises(PolicyError) as size:x.a.check_preservation(quiescence=lambda:case.witness(x))
        self.assertEqual(size.exception.code,'ambient_bytes');self.assertFalse(x.a.ambient.open)
        case,x=self.ambient_fixture();case.external(x,'external-one');case.challenge(x);os.mkfifo(x.a.ambient.decision_path())
        with self.assertRaises(PolicyError) as special:x.a.ambient.adopt(quiescence=lambda:case.witness(x))
        self.assertEqual(special.exception.code,'ambient_receipt_unsafe')




class PrivateForkStartupTests(unittest.TestCase):
    """Only a local unsigned wire script answers the selected startup frames."""

    def setUp(self):
        import tempfile
        from curator_runtime_codex import ForkCodexAdapter

        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.home = self.root / 'private-codex'
        self.temp = self.root / 'private-temp'
        self.cwd = self.root / 'local-work'
        self.schema_root = self.root / 'schema'
        for root in (self.home, self.temp, self.cwd, self.schema_root):
            root.mkdir(mode=0o700)
        (self.home / 'config.toml').write_text('# Synthetic startup configuration.\n')
        self.companion = self.root / 'companion-fixture'
        self.companion.write_text('Protected synthetic companion identity only.\n')
        self.companion.chmod(0o700)
        self.definitions = {}
        (self.schema_root / 'codex_app_server_protocol.v2.schemas.json').write_text(json.dumps({'definitions': self.definitions}))
        self.schemas = {name: {} for pair in ForkCodexAdapter.METHOD_SCHEMAS.values() for name in pair}
        self.schemas['InitializeResponse'] = {'type': 'object', 'required': ['codexHome'],
            'properties': {'codexHome': {'type': 'string'}}}
        for name, schema in self.schemas.items():
            (self.schema_root / (name + '.json')).write_text(json.dumps(schema))
        self.passive = self.schema_root / 'RemoteControlStatusChangedNotification.json'
        self.passive.write_text(json.dumps({'type': 'object', 'required': ['installationId', 'serverName', 'status'],
            'properties': {'installationId': {'type': 'string'}, 'serverName': {'type': 'string'},
                           'environmentId': {'type': ['null', 'string']}, 'status': {'type': 'string'}}}))
        self.executable = Path(sys.executable).resolve(strict=True)
        self.protocol = {'schema_version': 2, 'backend': 'codex-app-server-v2', 'broker_run_id': 'private-start-fixture',
            'lineage_kind': 'thread-fork', 'runtime_sha256': '1' * 64, 'schema_sha256': '2' * 64,
            'profile_sha256': '3' * 64, 'source_sha256': '4' * 64}
        self.observe_route = None

    def sha(self, path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def local_route(self, path):
        return {'id': 'local', 'cwd': str(self.cwd), 'runtime_workspace_roots': [],
                'shell': {'name': 'zsh', 'path': '/bin/zsh'}, 'configuration_path': str(path),
                'configuration_state': 'absent'}

    def wire(self, scenario, config, history):
        settings = {'scenario': scenario, 'home': str(self.home), 'stdout': str(self.cwd / 'sent.jsonl'),
                    'config': {} if config is None else config, 'history': history}
        (self.cwd / 'app-server').write_text(f"SETTINGS={settings!r}\n" + '''
import json
import sys

def send(frame):
    print(json.dumps(frame), flush=True)

def status(state):
    return {'method': 'remoteControl/status/changed', 'emittedAtMs': 1,
            'params': {'installationId': 'synthetic-private-id', 'serverName': 'synthetic-server',
                       'status': state, 'environmentId': None}}

for line in sys.stdin:
    request = json.loads(line)
    with open(SETTINGS['stdout'], 'a') as observations:
        observations.write(json.dumps(request) + '\\n')
    scenario = SETTINGS['scenario']
    if request.get('method') == 'initialize':
        rpc = {'id': request['id'], 'result': {'codexHome': SETTINGS['home']}}
        if scenario == 'wrong-home':
            rpc['result']['codexHome'] = SETTINGS['home'] + '/different'
        elif scenario == 'missing-home':
            rpc['result'] = {}
        elif scenario == 'wrong-result-type':
            rpc['result']['codexHome'] = 123
        elif scenario == 'foreign-id':
            rpc['id'] += 1
        elif scenario == 'callback':
            send({'id': 7, 'method': 'item/tool/call', 'params': {'threadId': 'fixture-foreign'}})
        elif scenario == 'unselected-request':
            send({'id': 7, 'method': 'unselected/fixture', 'params': {}})
        elif scenario in ('passive', 'enabled'):
            send(status('disabled' if scenario == 'passive' else 'enabled'))
        elif scenario == 'duplicate':
            print('{"id":1,"id":1,"result":{"codexHome":"irrelevant"}}', flush=True)
        send(rpc)
    elif request.get('method') == 'config/read':
        send(status('enabled' if scenario == 'late-enabled' else 'disabled'))
        send({'id': request['id'], 'result': {'config': SETTINGS['config']}})
    elif request.get('method') == 'thread/read' and SETTINGS['history'] is not None:
        result = SETTINGS['history']['read']
        if not request['params']['includeTurns']:
            result = {'thread': {**result['thread'], 'turns': []}}
        send({'id': request['id'], 'result': result})
    elif request.get('method') == 'thread/turns/list' and SETTINGS['history'] is not None:
        page = SETTINGS['history']['pages'][request['params'].get('cursor')]
        send({'id': request['id'], 'result': page})
''')

    def selected(self, scenario='passive', *, overrides=(), config=None, history=None):
        from datetime import datetime, timedelta, timezone
        from curator_confinement import file_snapshot, source_manifest
        from curator_policy import digest

        self.wire(scenario, config, history)
        files = [self.cwd / 'app-server', *self.schema_root.glob('*.json')]
        manifest = source_manifest('/', [str(path).lstrip('/') for path in files])
        executable = file_snapshot('/', str(self.executable).lstrip('/'), self.executable.stat().st_size)
        companion = file_snapshot('/', str(self.companion).lstrip('/'), self.companion.stat().st_size)
        directory = lambda path: {'path': str(path), 'device': path.stat().st_dev, 'inode': path.stat().st_ino,
                            'uid': path.stat().st_uid, 'mode': 0o700}
        proxy = {'scope_id': 'private-fixture-only', 'proxy': 'http://127.0.0.1:42853',
            'listener_sha256': 'a' * 64, 'evidence_sha256': 'b' * 64, 'endpoint': 'chatgpt.com:443',
            'expires_at': (datetime.now(timezone.utc) + timedelta(minutes=1)).isoformat()}
        environment = {'CODEX_HOME': str(self.home), 'TMPDIR': str(self.temp), 'LANG': 'en_US.UTF-8',
                       'HTTPS_PROXY': proxy['proxy'], 'PATH': '/usr/bin:/bin:/usr/sbin:/sbin', 'PYTHONDONTWRITEBYTECODE': '1'}
        packet = {'schema_version': 1, 'home': directory(self.home), 'temp': directory(self.temp),
                  'system_home': str(self.root / 'independent-synthetic-home'), 'protected_roots': [],
                  'cwd': str(self.cwd), 'lang': environment['LANG'], 'config_sha256': self.sha(self.home / 'config.toml'),
                  'overrides': list(overrides), 'route': proxy, 'executable': executable,
                  'companion': companion, 'manifest_sha256': digest(manifest),
                  'schema_sha256': digest([self.schemas, self.definitions]), 'passive_status_sha256': self.sha(self.passive)}
        return packet, environment, manifest

    def adapter(self, values, *, private=True, route=None, live_observer=False,
                actor_launch=None, actor_slot=None, absolute_deadline=None):
        import time
        from unittest.mock import patch
        from curator_policy import digest
        from curator_runtime_codex import ForkCodexAdapter, PrivateForkState

        packet, environment, manifest = values
        selection = PrivateForkState(packet, digest(packet), observe_route=route or (lambda: packet['route'])) if private else None
        path = self.home / 'environments.toml'
        if not private:
            environment = {key: value for key, value in environment.items() if key not in ('CODEX_HOME', 'HTTPS_PROXY')}
            environment['HOME'] = str(self.root / 'legacy-home')
            (self.root / 'legacy-home/.codex').mkdir(parents=True, exist_ok=True)
            path = self.root / 'legacy-home/.codex/environments.toml'
        def owned_identity(adapter, pid):
            return {'pid': pid, 'parent': os.getppid() if pid == os.getpid() else os.getpid(),
                    'group': os.getpgrp() if pid == os.getpid() else pid, 'uid': os.getuid(),
                    'started': [1, pid], 'executable': str(self.executable)}
        if not live_observer:
            kernel = patch.object(ForkCodexAdapter, '_kernel_identity', owned_identity)
            companion = patch.object(ForkCodexAdapter, '_observe_companion', return_value=None)
            kernel.start()
            companion.start()
            self.addCleanup(kernel.stop)
            self.addCleanup(companion.stop)
        a = ForkCodexAdapter(self.executable, self.schema_root, manifest, native, cwd=self.cwd, environment=environment,
            selected_protocol=self.protocol, registry=native.LoadedActorRegistry(self.protocol['broker_run_id']),
            connection_id='private-fixture', load_epoch=1, storage_admission=None, local_environment=self.local_route(path),
            private_state=selection, config_overrides=packet['overrides'] if private else (),
            actor_launch=actor_launch, actor_slot=actor_slot, deadline_seconds=3,
            absolute_deadline=time.monotonic() + 4 if absolute_deadline is None else absolute_deadline,
            companion={'enabled': True, 'disable_in_process_fallback': True, 'path': str(self.companion),
                       'remote_url': None, 'sha256': self.sha(self.companion)})
        def close():
            if a.process is not None and a.process.poll() is None:
                a.close(time.monotonic() + 4)
        self.addCleanup(close)
        return a

    def sent(self):
        log = self.cwd / 'sent.jsonl'
        return [row['method'] for row in map(json.loads, log.read_text().splitlines())] if log.exists() else []

    PREWARM_OVERRIDES = (
        'features.code_mode=false',
        'features.code_mode_host={enabled=true,disable_in_process_fallback=true}',
        'features.shell_tool=false',
        'features.code_mode_prewarm=true',
    )

    @staticmethod
    def tool_config(*, prewarm):
        from curator_runtime_codex import DISABLED_FEATURES
        features = dict.fromkeys(DISABLED_FEATURES, False)
        features.update(code_mode_host={'enabled': True, 'disable_in_process_fallback': True},
                        code_mode_prewarm=prewarm, sqlite=True, transcript_v2=False,
                        multi_agent=False, multi_agent_v2=False)
        if prewarm:
            features['shell_tool'] = False
        return {'features': features, 'mcp_servers': {}, 'web_search': 'disabled', 'agents': {'enabled': False},
                'browser_use': {'allow_history_access': False, 'default_origin_policy': {
                    name: 'deny' for name in ('access', 'downloads', 'uploads', 'full_cdp_access')}},
                'computer_use': {'default_app_access': 'deny'},
                'apps': {'_default': {'enabled': False, 'destructive_enabled': False, 'open_world_enabled': False}},
                'desktop': {'realtimeVoiceScreenContextEnabled': False, 'keepRemoteControlAwakeWhilePluggedIn': False}}

    def test_private_prewarm_observes_reviewed_startup_on_the_wire(self):
        from unittest.mock import patch
        import subprocess

        config = self.tool_config(prewarm=True)
        overrides = (*self.PREWARM_OVERRIDES, 'fixture.pass/through="opaque"', 'features.fixture/pass="opaque"')
        a = self.adapter(self.selected(overrides=overrides, config=config))
        with patch('curator_runtime_codex.subprocess.Popen', wraps=subprocess.Popen) as popen:
            self.assertEqual(a.start(), {'codexHome': str(self.home)})
        argv = popen.call_args.args[0]
        self.assertEqual(argv[:2], [str(self.executable), 'app-server'])
        self.assertEqual(argv[2::2], ['-c'] * len(overrides))
        self.assertEqual(tuple(argv[3::2]), overrides)
        observed = a.inspect_tool_configuration(code_mode_host=True)
        self.assertIs(observed['features']['code_mode_prewarm'], True)
        self.assertIs(observed['features']['code_mode'], False)
        self.assertIs(observed['features']['shell_tool'], False)
        self.assertEqual(observed['code_mode_host'], {'enabled': True, 'disable_in_process_fallback': True})
        self.assertEqual(observed['delegation'], {'multi_agent': False, 'multi_agent_v2': False, 'agents_enabled': False})
        self.assertEqual(self.sent(), ['initialize', 'initialized', 'config/read'])
        self.assertFalse(a._closure_verified)

    def test_prewarm_preserves_private_and_legacy_false_defaults(self):
        from unittest.mock import patch
        defaults = ((), ('features.code_mode_prewarm=false',), ('"features".code_mode_prewarm = false',),
                    ('features={code_mode=false}',), ('features = {code_mode_prewarm=false}',))
        for private, overrides in ((False, ()), *((True, values) for values in defaults)):
            with self.subTest(private=private, overrides=overrides):
                a = self.adapter(self.selected(overrides=overrides), private=private)
                self.assertEqual(a.verify_local_configuration()['state'], 'absent')
                config = self.tool_config(prewarm=False)
                with patch.object(a, '_request', return_value={'config': config}):
                    observed = a.inspect_tool_configuration(code_mode_host=True)
                    self.assertIs(observed['features']['code_mode_prewarm'], False)
                    self.assertNotIn('shell_tool', observed['features'])
                    config['features']['code_mode_prewarm'] = True
                    with self.assertRaises(PolicyError) as held:
                        a.inspect_tool_configuration(code_mode_host=True)
                    self.assertEqual(held.exception.code, 'external_tools_unproven')

    def test_private_prewarm_rejects_ambiguous_startup_overrides_before_launch(self):
        from unittest.mock import patch
        for override in ('features.code_mode_prewarm=true', 'features.code_mode_prewarm=false',
                         'features."code_mode_prewarm"=true', '"features".code_mode_prewarm=true',
                         'features.code_mode_prewarm.child=true', 'features={code_mode_prewarm=true}',
                         'features={code_mode_prewarm=false}', 'features={code_mode=false}',
                         'features.code_mode=true', 'features."shell_tool"=false', 'features.shell_tool=true'):
            with self.subTest(override=override):
                a = self.adapter(self.selected(overrides=(*self.PREWARM_OVERRIDES, override)))
                with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as held:
                    a.start()
                launch.assert_not_called()
                self.assertEqual(held.exception.code, 'private_prewarm')
        for override in ('features.code_mode_prewarm="true"', 'features={code_mode_prewarm=true}',
                         'features={code_mode_prewarm="false"}', '"features".code_mode_prewarm=true'):
            with self.subTest(override=override):
                a = self.adapter(self.selected(overrides=(override,)))
                with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as held:
                    a.start()
                launch.assert_not_called()
                self.assertEqual(held.exception.code, 'private_prewarm')

    def test_private_prewarm_rejects_review_and_configuration_drift(self):
        from unittest.mock import patch
        from curator_runtime_codex import PrivateForkState

        values = self.selected(overrides=self.PREWARM_OVERRIDES)
        packet, _, _ = values
        candidate = {**packet, 'overrides': []}
        with self.assertRaises(PolicyError) as held:
            PrivateForkState(candidate, digest(packet), observe_route=lambda: packet['route'])
        self.assertEqual(held.exception.code, 'private_selection')

        a = self.adapter(values)
        a.config_overrides = self.PREWARM_OVERRIDES[:-1]
        with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as held:
            a.start()
        launch.assert_not_called()
        self.assertEqual(held.exception.code, 'private_package')

        b = self.adapter(values)
        def drift(method, params):
            b.config_overrides = self.PREWARM_OVERRIDES[:-1]
            return {'config': self.tool_config(prewarm=True)}
        with patch.object(b, '_request', side_effect=drift) as request, self.assertRaises(PolicyError) as held:
            b.verify_prelaunch('fixture-model', 'low', 'openai')
        request.assert_called_once_with('config/read', {'includeLayers': False, 'cwd': str(self.cwd)})
        self.assertEqual(held.exception.code, 'private_package')
        self.assertFalse(b._closure_verified)

        (self.home / 'config.toml').write_text('# Changed reviewed fixture config.\n')
        c = self.adapter(values)
        with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as held:
            c.start()
        launch.assert_not_called()
        self.assertEqual(held.exception.code, 'private_config')

    def test_private_prewarm_requires_exact_effective_value_and_closed_tools(self):
        from unittest.mock import patch

        a = self.adapter(self.selected(overrides=self.PREWARM_OVERRIDES))
        missing = object()
        bad_features = {
            'code_mode_prewarm': (False, missing, 1, 'true'),
            'code_mode': (True,),
            'code_mode_only': (True,),
            'shell_tool': (True, missing, 0),
            'code_mode_host': ({'enabled': True, 'disable_in_process_fallback': False},
                               {'enabled': True, 'disable_in_process_fallback': 1},
                               {'enabled': True, 'disable_in_process_fallback': True, 'remote_url': 'unselected'}),
            'multi_agent': (True,),
        }
        for feature, values in bad_features.items():
            for value in values:
                with self.subTest(feature=feature, value=value):
                    config = self.tool_config(prewarm=True)
                    if value is missing:
                        del config['features'][feature]
                    else:
                        config['features'][feature] = value
                    with patch.object(a, '_request', return_value={'config': config}) as request:
                        with self.assertRaises(PolicyError):
                            a.verify_prelaunch('fixture-model', 'low', 'openai')
                    request.assert_called_once_with('config/read', {'includeLayers': False, 'cwd': str(self.cwd)})
                    self.assertFalse(a._closure_verified)

    def test_private_prewarm_requires_independently_pinned_local_companion(self):
        from unittest.mock import patch

        values = self.selected(overrides=self.PREWARM_OVERRIDES)
        for change in (None, {'enabled': False}, {'disable_in_process_fallback': False}, {'remote_url': 'unselected'}):
            with self.subTest(change=change):
                a = self.adapter(values)
                a.companion = None if change is None else {**a.companion, **change}
                with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as held:
                    a.start()
                launch.assert_not_called()
                self.assertEqual(held.exception.code, 'companion_binding')

        a = self.adapter(values)
        self.companion.write_bytes(b'X' * self.companion.stat().st_size)
        with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as held:
            a.start()
        launch.assert_not_called()
        self.assertEqual(held.exception.code, 'companion_changed')

    def history_fixture(self, change_definition=None):
        def closed(properties, required=None):
            return {'type': 'object', 'properties': properties,
                    'required': list(properties) if required is None else required}

        string = {'type': 'string'}
        def variant(tag, properties):
            tag_shape = {'type': 'string', 'title': 'Fixture item type', 'enum': [tag]}
            return {'title': tag, **closed({'type': tag_shape, 'id': string, **properties})}

        image = variant('imageGeneration', {'status': {'type': 'string', 'enum': ['completed']}})
        image['anyOf'] = [{'title': field, **closed({field: string})} for field in ('fileId', 'result')]
        timing = {'default': None, 'description': 'Synthetic optional timing.', 'format': 'int64',
                  'type': ['integer', 'null']}
        definition = {'description': 'Synthetic generated item composition.', 'type': 'object',
                      'properties': {'startedAtMs': timing, 'completedAtMs': timing},
                      'oneOf': [variant('agentMessage', {'text': {'type': 'string', 'minLength': 1}}), image,
                                *(variant(f'fixtureVariant{index}', {}) for index in range(17))]}
        if change_definition is not None:
            change_definition(definition)

        def ref(name):
            return {'$ref': '#/definitions/' + name}

        def array(name):
            return {'type': 'array', 'items': ref(name)}

        definitions = {'ThreadItem': definition, 'Turn': closed({'id': string, 'items': array('ThreadItem')}),
                       'Thread': closed({'id': string, 'turns': array('Turn')})}
        schemas = {
            'ThreadReadParams': closed({'threadId': string, 'includeTurns': {'type': 'boolean'}}),
            'ThreadReadResponse': {**closed({'thread': ref('Thread')}), 'definitions': definitions},
            'ThreadTurnsListParams': closed({'threadId': string, 'itemsView': string, 'limit': {'type': 'integer'},
                                            'sortDirection': string, 'cursor': string},
                                           ['threadId', 'itemsView', 'limit', 'sortDirection']),
            'ThreadTurnsListResponse': {**closed({'data': array('Turn'), 'nextCursor': {'type': ['string', 'null']}}),
                                        'definitions': definitions},
            'ThreadForkResponse': {**closed({'thread': ref('Thread')}), 'definitions': definitions},
        }
        self.schemas.update(schemas)
        for name, value in schemas.items():
            (self.schema_root / (name + '.json')).write_text(json.dumps(value))
        timed = {'type': 'agentMessage', 'id': 'fixture-item-one', 'text': 'fixture body',
                 'startedAtMs': 42, 'completedAtMs': None}
        untimed = {'type': 'agentMessage', 'id': 'fixture-item-two', 'text': 'fixture body'}
        rendered = {'type': 'imageGeneration', 'id': 'fixture-image', 'status': 'completed', 'fileId': 'fixture-file',
                    'startedAtMs': None, 'completedAtMs': 45}
        turns = [{'id': 'fixture-turn-one', 'items': [timed, untimed]}, {'id': 'fixture-turn-two', 'items': [rendered]}]
        return {'read': {'thread': {'id': 'fixture-history', 'turns': turns}},
                'pages': {None: {'data': [turns[0]], 'nextCursor': 'fixture-next'},
                          'fixture-next': {'data': [turns[1]], 'nextCursor': None}}}

    def test_private_history_response_and_paginated_wire_are_exact(self):
        from base64 import b64decode
        from unittest.mock import Mock

        fixture = self.history_fixture()
        a = self.adapter(self.selected(history=fixture))
        schema_bytes = {path: path.read_bytes() for path in self.schema_root.glob('*.json')}
        loaded = copy.deepcopy([a.schemas, a.definitions])
        a.start()
        a.actor_binding = {'thread_id': 'fixture-history'}
        a.storage_admission = Mock()
        observed = a.persist_history('fixture-persist-history', 'fixture-reservation')
        self.assertEqual(observed, fixture['read'])
        a.storage_admission.begin_operation.assert_called_once_with(
            'persist_history', 'fixture-persist-history', 'fixture-reservation', 'fixture-history')
        a.storage_admission.bind_storage.assert_called_once_with('fixture-history', observed['thread'])
        responses = [(a.last_rpc['records'][-1], fixture['read'])]
        turns = fixture['read']['thread']['turns']
        expected = {'turns': turns, 'sha256': digest(turns), 'complete': True, 'mode': 'paginated-full-items'}
        self.assertEqual(a.full_history(max_pages=2), expected)
        a.storage_admission.require_owned.assert_called_once_with('fixture-history')
        self.assertEqual(a.history_reads[0]['sha256'], expected['sha256'])
        for page, reply in zip(a.history_reads[0]['pages'], fixture['pages'].values(), strict=True):
            receipt = page['frames'][-1]
            row = next(row for row in a.wire_records if row['sequence'] == receipt['sequence'])
            self.assertEqual(receipt['raw_sha256'], row['raw_sha256'])
            responses.append((row, reply))
        for row, reply in responses:
            frame = {'id': row['frame']['id'], 'result': reply}
            expected_raw = (json.dumps(frame) + '\n').encode()
            self.assertEqual(b64decode(row['raw_base64']), expected_raw)
            self.assertEqual(row['raw_sha256'], hashlib.sha256(expected_raw).hexdigest())
            self.assertEqual(native.validate_wire_record(row), frame)
        self.assertEqual([a.schemas, a.definitions], loaded)
        self.assertTrue(all(path.read_bytes() == raw for path, raw in schema_bytes.items()))
        self.assertEqual(self.sent(), ['initialize', 'initialized', 'thread/read', 'thread/turns/list', 'thread/turns/list'])

    def test_private_history_rejects_unknown_fields_and_invalid_item_constraints(self):
        fixture = self.history_fixture()
        a = self.adapter(self.selected())
        read, page = fixture['read'], fixture['pages'][None]
        missing = object()
        for field, values in {'text': [missing, 1, ''], 'type': [missing, 'unselected', 7],
                              'otherItemField': ['unselected'], 'startedAtMs': [True, 1.5, '42'],
                              'completedAtMs': [False, 2.0, '45']}.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    candidate = copy.deepcopy(read)
                    item = candidate['thread']['turns'][0]['items'][0]
                    if value is missing:
                        del item[field]
                    else:
                        item[field] = value
                    with self.assertRaises(PolicyError):
                        a._validate('ThreadReadResponse', candidate)
        for candidate in ({**read, 'unexpected': None}, {'thread': {**read['thread'], 'unexpected': None}}):
            with self.assertRaises(PolicyError) as held:
                a._validate('ThreadReadResponse', candidate)
            self.assertEqual(held.exception.code, 'wire_fields')
        with self.assertRaises(PolicyError) as held:
            a._validate('ThreadTurnsListResponse', {**page, 'unexpected': None})
        self.assertEqual(held.exception.code, 'wire_fields')
        a._validate('ThreadReadResponse', {'thread': {**read['thread'], 'turns': []}})
        image = copy.deepcopy(fixture['pages']['fixture-next'])
        item = image['data'][0]['items'][0]
        del item['fileId']
        with self.assertRaises(PolicyError):
            a._validate('ThreadTurnsListResponse', image)
        item['result'] = 'fixture-result'
        a._validate('ThreadTurnsListResponse', image)
        item['fileId'] = 'fixture-file'
        a._validate('ThreadTurnsListResponse', image)
        item['result'] = 1
        with self.assertRaises(PolicyError):
            a._validate('ThreadTurnsListResponse', image)

    def test_private_history_holds_malformed_or_changed_definition(self):
        def duplicate_variant(schema):
            schema['oneOf'][2] = copy.deepcopy(schema['oneOf'][0])

        for label, change in (
            ('parent', lambda schema: schema.update(additionalProperties=True)),
            ('shared', lambda schema: schema['properties'].pop('startedAtMs')),
            ('type', lambda schema: schema['properties']['completedAtMs'].update(type=['number', 'null'])),
            ('union absent', lambda schema: schema.pop('oneOf')),
            ('count', lambda schema: schema['oneOf'].pop()),
            ('duplicate', duplicate_variant),
            ('overlap', lambda schema: schema['oneOf'][0]['properties'].update(startedAtMs={'type': 'integer'})),
            ('tag', lambda schema: schema['oneOf'][0]['required'].remove('type')),
            ('image union', lambda schema: schema['oneOf'][1]['anyOf'].pop()),
        ):
            with self.subTest(case=label):
                fixture = self.history_fixture(change)
                a = self.adapter(self.selected())
                with self.assertRaises(PolicyError) as held:
                    a._validate('ThreadReadResponse', fixture['read'])
                self.assertEqual(held.exception.code, 'wire_schema')

        fixture = self.history_fixture()
        a = self.adapter(self.selected())
        definition = a.schemas['ThreadReadResponse']['definitions']['ThreadItem']
        definition['oneOf'][0]['properties']['text']['minLength'] = 0
        with self.assertRaises(PolicyError) as held:
            a._validate('ThreadReadResponse', fixture['read'])
        self.assertEqual(held.exception.code, 'private_package')

    def test_history_schema_keeps_legacy_and_unrelated_methods_on_original_validation(self):
        fixture = self.history_fixture()
        values = self.selected()
        latest = fixture['read']
        for a, schema in ((self.adapter(values, private=False), 'ThreadReadResponse'),
                          (self.adapter(values), 'ThreadForkResponse')):
            with self.assertRaises(PolicyError) as held:
                a._validate(schema, latest)
            self.assertEqual(held.exception.code, 'wire_union')
            a._validate(schema, {'thread': {**latest['thread'], 'turns': []}})

    def test_private_history_accepts_pinned_metadata_schema_and_plain_union(self):
        fixture = self.history_fixture()
        metadata = {'type': 'object', 'required': ['thread'], 'properties': {
            'thread': {'type': 'object', 'required': ['id'], 'properties': {'id': {'type': 'string'}}}}}
        plain_page = copy.deepcopy(self.schemas['ThreadTurnsListResponse'])
        definitions = plain_page['definitions']
        definitions['ThreadItem'] = {'oneOf': definitions['ThreadItem']['oneOf']}
        for name, schema in (('ThreadReadResponse', metadata), ('ThreadTurnsListResponse', plain_page)):
            self.schemas[name] = schema
            (self.schema_root / (name + '.json')).write_text(json.dumps(schema))

        a = self.adapter(self.selected())
        a._validate('ThreadReadResponse', {'thread': {'id': 'fixture-history'}})
        with self.assertRaises(PolicyError) as held:
            a._validate('ThreadReadResponse', {'thread': {'id': 'fixture-history', 'unknown': None}})
        self.assertEqual(held.exception.code, 'wire_fields')
        page = copy.deepcopy(fixture['pages'][None])
        page['data'][0]['items'].pop(0)
        a._validate('ThreadTurnsListResponse', page)
        page['data'][0]['items'][0]['startedAtMs'] = 44
        with self.assertRaises(PolicyError) as held:
            a._validate('ThreadTurnsListResponse', page)
        self.assertEqual(held.exception.code, 'wire_union')

    def actor_launch_fixture(self):
        from curator_confinement import file_snapshot

        self.executable = self.root / 'inert-app-server'
        self.executable.write_bytes(b'Inert executable pin. The fixture never runs this file.')
        self.executable.chmod(0o700)
        values = self.selected(overrides=('features.code_mode_prewarm=false',))
        private, environment, manifest = values
        profile = self.root / 'fixture-actor.sb'
        profile.write_bytes(b'(version 1)\n(deny default)\n')
        info = self.cwd.stat()
        self.wrapper_pin = {'path': 'usr/bin/sandbox-exec', 'sha256': 'a' * 64,
                            'device': 7, 'inode': 21, 'size': 32, 'mode': 0o555}
        packet = {'schema_version': 1, 'slot': 'manager-fixture', 'connection_id': 'private-fixture',
                  'load_epoch': 1, 'wrapper': dict(self.wrapper_pin),
                  'profile': file_snapshot('/', str(profile).lstrip('/'), profile.stat().st_size),
                  'executable': private['executable'], 'companion': private['companion'],
                  'cwd': {'path': str(self.cwd), 'device': info.st_dev, 'inode': info.st_ino,
                          'uid': info.st_uid, 'mode': info.st_mode & 0o7777},
                  'argv': [str(self.executable), 'app-server', '-c', 'features.code_mode_prewarm=false'],
                  'environment': environment, 'manifest_sha256': digest(manifest),
                  'protocol_profile_sha256': self.protocol['profile_sha256'], 'absolute_deadline': 110.0}
        return values, packet, profile

    def actor_launcher(self, values, packet, *, selection=None):
        from curator_runtime_codex import ActorLaunchSelection
        selected = selection if selection is not None else ActorLaunchSelection(packet, digest(packet))
        return self.adapter(values, actor_launch=selected, actor_slot='manager-fixture', absolute_deadline=110.0)

    @staticmethod
    def launch_identity(executable, **changes):
        return {'pid': 5101, 'parent': os.getpid(), 'group': 5101, 'uid': os.getuid(),
                'started': [100, 32], 'executable': str(executable), **changes}

    @contextmanager
    def staged_launch(self, a, observations, *, term_exits=True, popen_error=None):
        import signal
        import subprocess
        from contextlib import ExitStack
        from types import SimpleNamespace
        from unittest.mock import Mock, patch
        from curator_confinement import file_snapshot
        from curator_runtime_codex import CodexAdapter

        result = SimpleNamespace(now=100.0, code=None, events=[], signals=[], waits=[])
        rows = iter(observations)
        last = None
        streams = [Mock(closed=False, **{'fileno.return_value': index}) for index in (30, 31, 32)]
        for stream in streams:
            stream.close.side_effect = lambda stream=stream: setattr(stream, 'closed', True)
        process = SimpleNamespace(pid=5101, stdin=streams[0], stdout=streams[1], stderr=streams[2],
                                  poll=lambda: result.code)

        def time_passes(seconds):
            result.now += seconds

        def wait(timeout):
            result.waits.append(timeout)
            if result.code is None:
                time_passes(timeout)
                raise subprocess.TimeoutExpired('inert-staged-launch', timeout)
            return result.code
        process.wait = wait

        def image(pid):
            nonlocal last
            self.assertEqual(pid, process.pid)
            last = next(rows, last)
            observed = last() if callable(last) else last
            result.events.append(('observe', None if observed is None else observed.get('executable')))
            return observed

        def signal_group(pid, sig):
            self.assertEqual(pid, process.pid)
            if sig == 0:
                if result.code is not None:
                    raise ProcessLookupError
                return
            result.signals.append(sig)
            if sig == signal.SIGKILL or term_exits:
                result.code = -sig

        def popen(*args, **kwargs):
            result.events.append(('spawn', args[0][0]))
            if popen_error is not None:
                raise popen_error
            return process

        def transmit(adapter, frame):
            result.events.append(('wire', frame['method']))
            adapter.record_wire('sent', native.canonical(frame) + b'\n', frame)
            if frame['method'] == 'initialize':
                reply = {'id': frame['id'], 'result': {'codexHome': str(self.home)}}
                adapter.record_wire('received', native.canonical(reply) + b'\n', reply)
                adapter.responses[frame['id']] = reply

        def snapshot(root, path, limit):
            if (root, path) == ('/', 'usr/bin/sandbox-exec'):
                return self.wrapper_pin.copy()
            self.assertTrue((Path(root) / path).is_relative_to(self.root))
            return file_snapshot(root, path, limit)

        replacements = {
            'subprocess.Popen': popen, 'selectors.DefaultSelector': Mock(), 'os.set_blocking': Mock(),
            'os.killpg': signal_group, 'time.monotonic': lambda: result.now, 'time.sleep': time_passes,
            'file_snapshot': snapshot,
        }
        with ExitStack() as patches:
            for name, replacement in replacements.items():
                patched = patches.enter_context(patch('curator_runtime_codex.' + name, side_effect=replacement))
                if name == 'subprocess.Popen':
                    result.popen = patched
            patches.enter_context(patch.object(a, '_kernel_identity', side_effect=image))
            patches.enter_context(patch.object(CodexAdapter, '_send', transmit))
            result.streams = streams
            try:
                yield result
            finally:
                # Keep synthetic PID cleanup inside the mocks on test failures.
                result.code = 0 if result.code is None else result.code

    def test_actor_launch_pins_one_inline_profile_before_native_wire(self):
        from curator_runtime_codex import ActorLaunchSelection

        values, packet, profile = self.actor_launch_fixture()
        selected = ActorLaunchSelection(packet, digest(packet))
        a = self.actor_launcher(values, packet, selection=selected)
        wrapper = self.launch_identity('/usr/bin/sandbox-exec')
        runtime = self.launch_identity(self.executable)
        with self.staged_launch(a, [wrapper, None, runtime]) as observed:
            self.assertEqual(a.start(), {'codexHome': str(self.home)})
            observed.popen.assert_called_once()
            self.assertEqual(observed.popen.call_args.args[0],
                             ['/usr/bin/sandbox-exec', '-p', profile.read_text(), *packet['argv']])
            options = observed.popen.call_args.kwargs
            self.assertEqual(options['cwd'], str(self.cwd))
            self.assertEqual(options['env'], packet['environment'])
            self.assertTrue(options['start_new_session'] and options['close_fds'])
            self.assertFalse(options['shell'])
            wire = [event for event in observed.events if event[0] == 'wire']
            self.assertEqual(wire, [('wire', 'initialize'), ('wire', 'initialized')])
            start = observed.events.index(wire[0])
            self.assertEqual(observed.events[:start].count(('observe', str(self.executable))), 2)
            self.assertEqual(observed.events[0], ('spawn', '/usr/bin/sandbox-exec'))
            self.assertEqual(observed.signals, [])
        self.assertEqual(a._actor_wrapper_identity, wrapper)
        self.assertEqual(a._server_identity, runtime)
        self.assertEqual(a._private_startup, 'ready')

        b = self.actor_launcher(values, packet, selection=selected)
        with self.staged_launch(b, []) as denied, self.assertRaises(PolicyError) as held:
            b.start()
        denied.popen.assert_not_called()
        self.assertEqual(held.exception.code, 'actor_launch_used')

    def test_actor_launch_requires_exact_review_and_keeps_default_fork_modes(self):
        from curator_runtime_codex import ActorLaunchSelection

        values, packet, _ = self.actor_launch_fixture()
        for private in (True, False):
            a = self.adapter(values, private=private)
            self.assertIsNone(a._actor_launch)
        selected = ActorLaunchSelection(packet, digest(packet))
        with self.assertRaises(PolicyError) as held:
            self.adapter(values, private=False, actor_launch=selected, actor_slot='manager-fixture')
        self.assertEqual(held.exception.code, 'actor_launch_selection')
        with self.assertRaises(PolicyError):
            ActorLaunchSelection(packet, 'f' * 64)
        for key, value in (('slot', 'other-slot'), ('load_epoch', 2), ('connection_id', 'other-connection'),
                           ('manifest_sha256', '0' * 64), ('protocol_profile_sha256', '0' * 64),
                           ('argv', [*packet['argv'], '--unselected']),
                           ('environment', {**packet['environment'], 'LANG': 'different'}),
                           ('absolute_deadline', 111.0), ('absolute_deadline', 109.0),
                           ('companion', {**packet['companion'], 'inode': 0}),
                           ('executable', {**packet['executable'], 'sha256': '0' * 64}),
                           ('cwd', {**packet['cwd'], 'inode': 0}),
                           ('wrapper', {**packet['wrapper'], 'path': 'unselected/sandbox'}),
                           ('wrapper', {**packet['wrapper'], 'inode': 0}),
                           ('profile', {**packet['profile'], 'sha256': '0' * 64})):
            with self.subTest(key=key, value=value):
                a = self.actor_launcher(values, {**packet, key: value})
                with self.staged_launch(a, []) as observed, self.assertRaises(PolicyError):
                    a.start()
                observed.popen.assert_not_called()
                self.assertEqual(observed.events, [])
        with self.assertRaises(PolicyError):
            infinite = {**packet, 'absolute_deadline': float('inf')}
            ActorLaunchSelection(infinite, digest(infinite))

    def test_actor_launch_holds_fast_and_unproven_identity_without_initializing(self):
        values, packet, _ = self.actor_launch_fixture()
        wrapper = self.launch_identity('/usr/bin/sandbox-exec')
        runtime = self.launch_identity(self.executable)
        for code, rows in (
            ('actor_launch_wrapper_unobserved', [runtime]),
            ('actor_launch_wrapper_unobserved', [self.launch_identity('/fixture/unknown')]),
            ('actor_launch_identity_changed', [wrapper, {**runtime, 'started': [101, 32]}, wrapper]),
            ('actor_launch_identity_changed', [wrapper, {**runtime, 'parent': 5310}]),
            ('actor_launch_identity_changed', [wrapper, {**runtime, 'uid': os.getuid() + 1}]),
            ('actor_launch_identity_changed', [wrapper, {**runtime, 'group': 5311}]),
            ('actor_launch_timeout', [wrapper, None]),
        ):
            with self.subTest(code=code, rows=rows):
                a = self.actor_launcher(values, packet)
                with self.staged_launch(a, rows) as observed, self.assertRaises(PolicyError) as held:
                    a.start()
                self.assertEqual(held.exception.code, code)
                observed.popen.assert_called_once()
                self.assertFalse(any(event[0] == 'wire' for event in observed.events))
                self.assertEqual(observed.signals, [])
                self.assertTrue(all(stream.closed for stream in observed.streams))
                self.assertEqual(a.cleanup_observation['state'], 'uncertain')
                self.assertTrue(a.cleanup_observation['preserve_pending'])

    def test_actor_launch_reaps_only_proven_wrapper_timeout_or_unselected_image(self):
        import signal

        values, packet, _ = self.actor_launch_fixture()
        wrapper = self.launch_identity('/usr/bin/sandbox-exec')
        unknown = self.launch_identity('/fixture/unselected-image')
        for error, rows, term_exits in (('actor_launch_timeout', [wrapper], False),
                                       ('actor_launch_image_unselected', [wrapper, unknown], True)):
            with self.subTest(error=error):
                a = self.actor_launcher(values, packet)
                with self.staged_launch(a, rows, term_exits=term_exits) as observed, self.assertRaises(PolicyError) as held:
                    a.start()
                self.assertEqual(held.exception.code, error)
                self.assertFalse(any(event[0] == 'wire' for event in observed.events))
                self.assertEqual(observed.signals, [signal.SIGTERM] if term_exits else [signal.SIGTERM, signal.SIGKILL])
                self.assertTrue(all(0 < timeout <= 0.25 for timeout in observed.waits))
                self.assertLessEqual(observed.now, 104)
                self.assertTrue(all(stream.closed for stream in observed.streams))
                self.assertEqual(a.cleanup_observation['state'], 'owned_process_group_stopped')
                self.assertTrue(a.cleanup_observation['preserve_pending'])
                self.assertEqual(a._actor_wrapper_identity, wrapper)

    def test_actor_launch_fences_cleanup_escalation_and_preinitialize_drift(self):
        import signal

        for kind in ('profile', 'source', 'image', 'escalation'):
            with self.subTest(kind=kind):
                values, packet, profile = self.actor_launch_fixture()
                a = self.actor_launcher(values, packet)
                wrapper = self.launch_identity('/usr/bin/sandbox-exec')
                runtime = self.launch_identity(self.executable)
                unknown = self.launch_identity('/fixture/unselected-image')

                def drift():
                    if kind == 'profile':
                        profile.write_bytes(b'X' * profile.stat().st_size)
                    else:
                        (self.cwd / 'app-server').write_bytes(b'Edited synthetic fixture after spawn.\n')
                    return runtime

                cases = {
                    'profile': ([wrapper, drift, runtime], 'actor_launch_source', True, [signal.SIGTERM]),
                    'source': ([wrapper, drift, runtime], 'trusted_source_changed', True, [signal.SIGTERM]),
                    'image': ([wrapper, runtime, unknown], 'actor_launch_identity_changed', True, [signal.SIGTERM]),
                    'escalation': ([wrapper, unknown, unknown, {**unknown, 'started': [101, 32]}],
                                   'actor_launch_image_unselected', False, [signal.SIGTERM]),
                }
                rows, code, term_exits, signals = cases[kind]
                with self.staged_launch(a, rows, term_exits=term_exits) as observed, self.assertRaises(PolicyError) as held:
                    a.start()
                self.assertEqual(held.exception.code, code)
                self.assertEqual(observed.signals, signals)
                self.assertFalse(any(event[0] == 'wire' for event in observed.events))
                self.assertTrue(a.cleanup_observation['preserve_pending'])
                self.assertEqual(a.cleanup_observation['state'],
                                 'uncertain' if kind == 'escalation' else 'owned_process_group_stopped')

    def test_actor_launch_holds_another_reservation_before_storage_or_wire(self):
        from unittest.mock import Mock, patch

        values, packet, _ = self.actor_launch_fixture()
        a = self.actor_launcher(values, packet)
        a._closure_verified = True
        a.storage_admission = Mock()
        common = {'operation_id': 'fixture-operation', 'reservation_id': 'unselected-reservation',
                  'profile': 'fixture-profile'}
        cut = {'mode': 'lastTurnId', 'turn_id': 'fixture-turn', 'history_sha256': '2' * 64, 'input_sha256': '3' * 64}
        request = {
            'seed': lambda: a.start_seed(settings={}, dynamic_tools=[], instructions='fixture', **common),
            'fork': lambda: a.fork_reserved(parent_settings={}, source_thread_id='fixture-source',
                                            history_cut=cut, logical_parent_id='fixture-parent', **common),
            'resume': lambda: a.resume_owned(stored_actor={'thread_id': 'fixture-actor'}, settings={}, **common),
        }
        with patch.object(a, '_request') as exchange, patch.object(a, 'verify_local_configuration') as local:
            for kind, attempt in request.items():
                with self.subTest(kind=kind), self.assertRaises(PolicyError) as held:
                    attempt()
                self.assertEqual(held.exception.code, 'actor_launch_binding')
        exchange.assert_not_called()
        local.assert_not_called()
        self.assertEqual(a.storage_admission.mock_calls, [])
        self.assertFalse(a.expected_creation)

    def test_actor_launch_cleans_native_after_initialize_record_failure(self):
        import signal
        from unittest.mock import patch
        from curator_runtime_codex import CodexAdapter

        values, packet, _ = self.actor_launch_fixture()
        a = self.actor_launcher(values, packet)
        images = [self.launch_identity('/usr/bin/sandbox-exec'), self.launch_identity(self.executable)]
        send = CodexAdapter._send
        writes = []

        def write(descriptor, raw):
            writes.append(raw)
            return len(raw)

        def record(direction, raw, frame):
            self.assertEqual(writes, [raw])
            self.assertEqual(direction, 'sent')
            self.assertEqual(frame['method'], 'initialize')
            raise PolicyError('fixture_evidence_failure', 'Modeled wire recording failed after the complete write.')

        with (
            self.staged_launch(a, images) as observed,
            patch.object(CodexAdapter, '_send', send),
            patch('curator_runtime_codex.select.select', return_value=([], [observed.streams[0]], [])),
            patch('curator_runtime_codex.os.write', side_effect=write) as transmission,
            patch.object(a, 'record_wire', side_effect=record) as evidence,
            patch.object(a, '_close_actor_launch', wraps=a._close_actor_launch) as early,
            patch.object(a, '_close_companion', wraps=a._close_companion) as companion,
            self.assertRaises(PolicyError) as held,
        ):
            a.start()
        self.assertEqual(held.exception.code, 'fixture_evidence_failure')
        self.assertEqual(len(writes), 1)
        frame = json.loads(writes[0])
        self.assertEqual(frame['method'], 'initialize')
        self.assertEqual(writes[0], native.canonical(frame) + b'\n')
        transmission.assert_called_once_with(observed.streams[0].fileno(), writes[0])
        evidence.assert_called_once_with('sent', writes[0], frame)
        early.assert_not_called()
        companion.assert_called_once()
        self.assertEqual(observed.signals, [signal.SIGTERM])
        self.assertEqual(a.cleanup_observation['state'], 'owned_process_group_stopped')
        self.assertEqual(a.cleanup_observation['parent_returncode'], -signal.SIGTERM)
        self.assertFalse(a.cleanup_observation['companion']['observed'])
        self.assertLess(observed.now, 104.0)
        self.assertTrue(all(stream.closed for stream in observed.streams))
        self.assertTrue(a._actor_launch_wire_started and a.closed_admission)
        self.assertIsNone(a.actor_binding)
        self.assertEqual(a.request_counts, {'initialize': 1})

    def test_actor_launch_attempt_failure_never_retries_directly(self):
        from curator_runtime_codex import ActorLaunchSelection

        values, packet, _ = self.actor_launch_fixture()
        selected = ActorLaunchSelection(packet, digest(packet))
        a = self.actor_launcher(values, packet, selection=selected)
        with self.staged_launch(a, [], popen_error=OSError('inert process open failure')) as failed, self.assertRaises(OSError):
            a.start()
        failed.popen.assert_called_once()
        self.assertEqual(failed.events, [('spawn', '/usr/bin/sandbox-exec')])
        b = self.actor_launcher(values, packet, selection=selected)
        with self.staged_launch(b, []) as denied, self.assertRaises(PolicyError) as held:
            b.start()
        self.assertEqual(held.exception.code, 'actor_launch_used')
        denied.popen.assert_not_called()

    def inert_package_at_reviewed_sizes(self):
        self.executable = self.root / 'inert-runtime'
        self.companion = self.root / 'inert-companion'
        members = ((self.executable, 290_115_168), (self.companion, 62_445_216))
        for path, length in members:
            with path.open('wb') as stream:
                stream.write(b'Inert private package verification fixture.')
                stream.truncate(length)
            path.chmod(0o755)
        return members

    def test_large_inert_package_uses_separate_exact_bounds(self):
        from unittest.mock import patch
        from curator_confinement import file_snapshot, source_manifest

        members = self.inert_package_at_reviewed_sizes()
        for path, size in members:
            relative = str(path).lstrip('/')
            with self.subTest(member=path.name):
                with self.assertRaises(PolicyError) as denied:
                    source_manifest('/', [relative])
                self.assertEqual(denied.exception.code, 'unsafe_file')
                self.assertGreater(size, 25_000_000)

        packet, environment, manifest = self.selected()
        manifest_paths = {row['path'] for row in manifest['files']}
        self.assertNotIn(packet['executable']['path'], manifest_paths)
        self.assertNotIn(packet['companion']['path'], manifest_paths)
        a = self.adapter((packet, environment, manifest))
        with patch('curator_runtime_codex.subprocess.Popen') as launch, patch(
                'curator_runtime_codex.file_snapshot', wraps=file_snapshot) as observed:
            self.assertEqual(a.verify_local_configuration()['state'], 'absent')
        launch.assert_not_called()
        reads = {tuple(call.args) for call in observed.call_args_list}
        for path, size in members:
            self.assertIn(('/', str(path).lstrip('/'), size), reads)

    def test_large_inert_package_rejects_stale_pins_aliases_and_nonregular_files(self):
        from unittest.mock import patch

        self.inert_package_at_reviewed_sizes()
        packet, environment, manifest = self.selected()
        runtime = self.executable
        for key, alternate in (('device', packet['executable']['device'] + 1),
                ('inode', packet['executable']['inode'] + 1), ('mode', 0o700),
                ('size', packet['executable']['size'] - 1), ('sha256', '0' * 64)):
            with self.subTest(pin=key):
                changed = copy.deepcopy(packet)
                changed['executable'][key] = alternate
                a = self.adapter((changed, environment, manifest))
                with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as denied:
                    a.start()
                launch.assert_not_called()
                self.assertEqual(denied.exception.code, 'unsafe_file' if key == 'size' else 'private_package')

        changed = copy.deepcopy(packet)
        changed['companion']['inode'] += 1
        with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as denied:
            self.adapter((changed, environment, manifest))
        launch.assert_not_called()
        self.assertEqual(denied.exception.code, 'companion_changed')

        link = self.root / 'inert-hardlink'
        os.link(runtime, link)
        try:
            a = self.adapter((packet, environment, manifest))
            with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as denied:
                a.start()
            launch.assert_not_called()
            self.assertEqual(denied.exception.code, 'unsafe_file')
        finally:
            link.unlink()

        alias = self.root / 'inert-alias'
        alias.symlink_to(runtime)
        self.executable = alias
        try:
            a = self.adapter((packet, environment, manifest))
            with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as denied:
                a.start()
            launch.assert_not_called()
            self.assertEqual(denied.exception.code, 'private_package')
        finally:
            self.executable = runtime

        old = self.root / 'inert-runtime-moved'
        runtime.rename(old)
        try:
            runtime.symlink_to(old)
            a = self.adapter((packet, environment, manifest))
            with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as denied:
                a.start()
            launch.assert_not_called()
            self.assertEqual(denied.exception.code, 'file_open_held')
            runtime.unlink()
            os.mkfifo(runtime)
            a = self.adapter((packet, environment, manifest))
            with patch('curator_runtime_codex.subprocess.Popen') as launch, self.assertRaises(PolicyError) as denied:
                a.start()
            launch.assert_not_called()
            self.assertEqual(denied.exception.code, 'unsafe_file')
        finally:
            runtime.unlink(missing_ok=True)
            old.rename(runtime)

    def test_private_and_legacy_order_observe_exact_environment(self):
        from unittest.mock import patch
        import subprocess
        a = self.adapter(self.selected())
        expected = {'CODEX_HOME', 'HTTPS_PROXY', 'LANG', 'PATH', 'PYTHONDONTWRITEBYTECODE', 'TMPDIR'}
        with patch('curator_runtime_codex.subprocess.Popen', wraps=subprocess.Popen) as popen:
            self.assertEqual(a.start(), {'codexHome': str(self.home)})
            self.assertEqual(set(popen.call_args.kwargs['env']), expected)
        self.assertEqual(a._request('config/read', {'includeLayers': False, 'cwd': str(self.cwd)}), {'config': {}})
        self.assertEqual(self.sent(), ['initialize', 'initialized', 'config/read'])
        self.assertEqual(a._passive_seen, {'initializing', 'ready'})
        self.assertNotIn('synthetic-private-id', str(a.wire_records) + str(a.events))
        a._closure_verified = True
        with self.assertRaises(PolicyError) as exc:
            a._begin_creation('creation', 'fixture-create', 'fixture-reservation')
        self.assertEqual(exc.exception.code, 'native_storage_unproven')

    @unittest.skipUnless(sys.platform == 'darwin', 'Private handshake fixture uses the installed Darwin API.')
    def test_private_initialize_runs_the_owned_leaf_query(self):
        from unittest.mock import patch
        from curator_runtime_codex import ForkCodexAdapter

        observer = object.__new__(ForkCodexAdapter)
        host = observer._kernel_identity(os.getpid())
        self.assertIsNotNone(host)
        self.executable = Path(host['executable'])
        a = self.adapter(self.selected(), live_observer=True)
        with patch('curator_runtime_codex.subprocess.run') as general:
            self.assertEqual(a.start(), {'codexHome': str(self.home)})
            self.assertEqual(a._process_snapshot(), {})
            self.assertEqual(a._request('config/read', {'includeLayers': False, 'cwd': str(self.cwd)}), {'config': {}})
        general.assert_not_called()
        self.assertEqual(self.sent(), ['initialize', 'initialized', 'config/read'])
        self.assertFalse(a.companion_identity_uncertain)

    def test_absent_private_selection_preserves_legacy_wire(self):
        from unittest.mock import patch
        import subprocess
        a = self.adapter(self.selected('legacy'), private=False)
        with patch('curator_runtime_codex.subprocess.Popen', wraps=subprocess.Popen) as popen:
            self.assertEqual(a.start(), {'codexHome': str(self.home)})
            self.assertEqual(set(popen.call_args.kwargs['env']), {'HOME','PATH','LANG','TMPDIR','PYTHONDONTWRITEBYTECODE'})
        # Pipe ordering is observable directly even before the child flushes.
        self.assertEqual([record['frame'].get('method') for record in a.wire_records
                          if record['direction'] == 'sent'], ['initialize', 'initialized'])

    def test_private_prelaunch_denies_unsafe_state_and_route_before_popen(self):
        from unittest.mock import patch
        for scenario in ('home', 'uid', 'mode', 'proxy', 'route', 'configuration', 'alias', 'system-home-alias',
                         'environments', 'hardlink', 'profile'):
            with self.subTest(scenario=scenario):
                packet, env, manifest = self.selected()
                route = None
                config = self.home / 'config.toml'
                if scenario == 'home':
                    env['HOME'] = str(self.root)
                if scenario == 'uid':
                    packet['home']['uid'] += 1
                if scenario == 'mode':
                    self.home.chmod(0o755)
                if scenario == 'proxy':
                    env['HTTPS_PROXY'] = 'http://127.0.0.1:48122'
                if scenario == 'route':
                    route = lambda: {**packet['route'], 'endpoint': 'other.example.invalid:443'}
                if scenario == 'configuration':
                    config.write_text('# Altered synthetic config.\n')
                if scenario == 'alias':
                    alias = self.root / 'private-alias'
                    alias.symlink_to(self.home, target_is_directory=True)
                    packet['home']['path'] = str(alias)
                    env['CODEX_HOME'] = str(alias)
                if scenario == 'system-home-alias':
                    packet['system_home'] = str(self.root / 'PRIVATE-CODEX')
                if scenario == 'environments':
                    (self.home / 'environments.toml').write_text('Unselected synthetic environment.')
                if scenario == 'hardlink':
                    os.link(config, self.root / 'duplicated-config')
                if scenario == 'profile':
                    packet['schema_sha256'] = '0' * 64
                adapter = self.adapter((packet, env, manifest), route=route)
                if scenario == 'alias':
                    adapter.local_environment = self.local_route(alias / 'environments.toml')
                try:
                    with patch('curator_runtime_codex.subprocess.Popen') as popen, self.assertRaises(PolicyError):
                        adapter.start()
                    popen.assert_not_called()
                finally:
                    self.home.chmod(0o700)
                    config.write_text('# Synthetic startup configuration.\n')
                    (self.root / 'duplicated-config').unlink(missing_ok=True)
                    (self.root / 'private-alias').unlink(missing_ok=True)
                    (self.home / 'environments.toml').unlink(missing_ok=True)

    def test_malformed_or_unselected_startup_cannot_emit_initialized(self):
        for scenario in ('wrong-home', 'missing-home', 'wrong-result-type', 'foreign-id', 'callback',
                         'unselected-request', 'enabled', 'duplicate'):
            with self.subTest(scenario=scenario):
                (self.cwd / 'sent.jsonl').unlink(missing_ok=True)
                a = self.adapter(self.selected(scenario))
                with self.assertRaises(PolicyError):
                    a.start()
                self.assertEqual(self.sent(), ['initialize'])
                self.assertEqual(len(a.pending_calls), 0)
                self.assertTrue(a.closed_admission)
                self.assertIsNotNone(a.cleanup_observation)
                with self.assertRaises(PolicyError):
                    a._request('model/list', {})

    def test_changed_route_or_failed_initialized_send_preserves_uncertainty(self):
        from unittest.mock import patch
        from curator_runtime_codex import CodexAdapter

        packet, environment, manifest = self.selected()
        calls = []
        def current_route():
            calls.append(True)
            return packet['route'] if len(calls) == 1 else {**packet['route'], 'listener_sha256': 'c' * 64}
        a = self.adapter((packet, environment, manifest), route=current_route)
        with self.assertRaises(PolicyError) as denied:
            a.start()
        self.assertEqual(denied.exception.code, 'private_route')
        self.assertEqual(self.sent(), ['initialize'])
        self.assertTrue(a.closed_admission)

        (self.cwd / 'sent.jsonl').unlink()
        b = self.adapter(self.selected())
        write = CodexAdapter._send
        def fail_initialized(adapter, frame):
            if frame == {'method': 'initialized'}:
                raise PolicyError('native_uncertain', 'Synthetic failure before initialized emission.')
            return write(adapter, frame)
        with patch.object(CodexAdapter, '_send', fail_initialized), self.assertRaises(PolicyError) as interrupted:
            b.start()
        self.assertEqual(interrupted.exception.code, 'native_uncertain')
        self.assertEqual(self.sent(), ['initialize'])
        self.assertTrue(b.closed_admission)
        self.assertIsNotNone(b.cleanup_observation)

    def test_late_enabled_status_closes_admission(self):
        a = self.adapter(self.selected('late-enabled'))
        a.start()
        with self.assertRaises(PolicyError):
            a._request('config/read', {'includeLayers': False, 'cwd': str(self.cwd)})
        self.assertTrue(a.closed_admission)
        self.assertNotIn('synthetic-private-id', str(a.wire_records) + str(a.events))


class PrivateDarwinObservationTests(unittest.TestCase):
    """Exercise directly owned process observation without the native runtime."""

    def adapter(self, process=None):
        import time
        from types import SimpleNamespace
        from curator_runtime_codex import ForkCodexAdapter

        a = object.__new__(ForkCodexAdapter)
        a.private_state = object()
        a.process = process if process is not None else SimpleNamespace(pid=7000, poll=lambda: None)
        a.executable = str(Path(sys.executable).resolve()) if process is not None else '/synthetic/runtime'
        a.absolute_deadline = time.monotonic() + 10
        a.deadline_seconds = 3
        a.companion_identity_uncertain = False
        a.actor_binding = None
        a.companion = {'path': '/synthetic/codex-code-mode-host', 'sha256': '1' * 64}
        a._last_process_poll = 0
        a._owned_processes = {}
        a.companion_observations = {}
        a.companion_verified = False
        if process is not None:
            a._server_identity = a._kernel_identity(process.pid)
        else:
            a._server_identity = self.identity(a.process.pid, os.getpid())
        return a

    @staticmethod
    def identity(pid, parent, *, started=None, uid=None):
        return {'pid': pid, 'parent': parent, 'group': 7000, 'uid': os.getuid() if uid is None else uid,
                'started': started or [1, pid], 'executable': '/synthetic/runtime'}

    def mock_darwin(self, query):
        from types import SimpleNamespace
        from unittest.mock import Mock, patch

        read = Mock(side_effect=query)
        library = patch('curator_runtime_codex.ctypes.CDLL', return_value=SimpleNamespace(proc_listchildpids=read))
        platform = patch('curator_runtime_codex.sys.platform', 'darwin')
        open_library = library.start()
        platform.start()
        self.addCleanup(library.stop)
        self.addCleanup(platform.stop)
        return open_library, read

    @unittest.skipUnless(sys.platform == 'darwin', 'Direct child-query fixture uses the installed Darwin API.')
    def test_observes_actual_owned_tree_without_general_process_listing(self):
        import select
        import signal
        import subprocess
        import tempfile
        import time
        from types import SimpleNamespace
        from unittest.mock import patch

        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        executable = self.adapter()._kernel_identity(os.getpid())
        self.assertIsNotNone(executable)
        exe = executable['executable']
        leaf = 'import os, sys; print(os.getpid(), flush=True); sys.stdin.buffer.read()'
        middle = """
import subprocess
import sys

with subprocess.Popen([sys.executable, '-I', '-B', '-c', sys.argv[1]],
                      stdin=subprocess.PIPE, stdout=subprocess.PIPE) as leaf:
    try:
        assert int(leaf.stdout.readline()) == leaf.pid
        print(leaf.pid, flush=True)
        sys.stdin.buffer.read()
    finally:
        leaf.stdin.close()
        leaf.wait(timeout=5)
"""
        tree = """
import json
import subprocess
import sys

with subprocess.Popen([sys.executable, '-I', '-B', '-c', sys.argv[1], sys.argv[2]],
                      stdin=subprocess.PIPE, stdout=subprocess.PIPE) as child:
    with subprocess.Popen([sys.executable, '-I', '-B', '-c', sys.argv[2]],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as peer:
        try:
            assert int(peer.stdout.readline()) == peer.pid
            print(json.dumps([child.pid, int(child.stdout.readline()), peer.pid]), flush=True)
            sys.stdin.buffer.read()
        finally:
            child.stdin.close()
            peer.stdin.close()
            child.wait(timeout=7)
            peer.wait(timeout=7)
"""
        p = subprocess.Popen([exe, '-I', '-B', '-c', tree, middle, leaf], cwd=root.name,
            env={'HOME': root.name, 'TMPDIR': root.name, 'PATH': '/usr/bin:/bin', 'PYTHONDONTWRITEBYTECODE': '1'},
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
        def reap():
            if not p.stdin.closed:
                p.stdin.close()
            try:
                p.wait(timeout=8)
            except subprocess.TimeoutExpired:
                if p.poll() is None and os.getpgid(p.pid) == p.pid:
                    os.killpg(p.pid, signal.SIGKILL)
                p.wait(timeout=5)
            finally:
                for stream in (p.stdout, p.stderr):
                    stream.close()
        self.addCleanup(reap)

        self.assertTrue(select.select([p.stdout], [], [], 8)[0], 'Owned fixture tree did not acknowledge startup.')
        child, grandchild, peer = json.loads(p.stdout.readline())
        a = self.adapter(p)
        a.executable = exe
        self.assertIsNotNone(a._server_identity)
        a.selector = SimpleNamespace(close=lambda: None)
        with patch('curator_runtime_codex.subprocess.run') as general:
            rows = a._process_snapshot(time.monotonic() + 5)
            self.assertEqual({pid: row['parent'] for pid, row in rows.items()},
                             {child: p.pid, grandchild: child, peer: p.pid})
            self.assertEqual({row['uid'] for row in rows.values()}, {os.getuid()})
            a._observe_companion(force=True)
            self.assertEqual(a._owned_processes, rows)
            with patch('curator_runtime_codex.MAX_OWNED_PROCESSES', 2), self.assertRaises(PolicyError) as held:
                a._process_snapshot(time.monotonic() + 5)
            self.assertEqual(held.exception.code, 'process_bound')
            self.assertEqual(a._owned_processes, rows)
            closed = a.close(time.monotonic() + 6)
        general.assert_not_called()
        self.assertEqual(closed['state'], 'owned_process_group_stopped')
        self.assertEqual(p.returncode, 0)

    def test_denied_query_differs_from_known_empty_leaf(self):
        import ctypes
        from types import SimpleNamespace
        from unittest.mock import patch

        a = self.adapter()
        a._kernel_identity = lambda pid: a._server_identity if pid == a.process.pid else None
        def empty(pid, pids, size):
            self.assertEqual(pid, a.process.pid)
            self.assertEqual(ctypes.get_errno(), 0)
            self.assertEqual(size, len(pids) * ctypes.sizeof(ctypes.c_int))
            return 0
        opened, query = self.mock_darwin(empty)
        ctypes.set_errno(1)
        self.assertEqual(a._process_snapshot(), {})
        self.assertFalse(a.companion_identity_uncertain)
        opened.assert_called_once_with('/usr/lib/libproc.dylib', use_errno=True)
        query.assert_called_once()
        for unavailable in (OSError('Synthetic missing library'), SimpleNamespace()):
            with self.subTest(unavailable=type(unavailable).__name__):
                if isinstance(unavailable, OSError):
                    opened.side_effect = unavailable
                else:
                    opened.side_effect = None
                    opened.return_value = unavailable
                with self.assertRaises(PolicyError) as denied:
                    a._process_snapshot()
                self.assertEqual(denied.exception.code, 'process_observation_unavailable')
                self.assertTrue(a.companion_identity_uncertain)
        opened.side_effect = None
        opened.return_value = SimpleNamespace(proc_listchildpids=query)
        def rejected(pid, pids, size):
            ctypes.set_errno(1)
            return 0
        query.side_effect = rejected
        with self.assertRaises(PolicyError) as denied:
            a._process_snapshot()
        self.assertEqual(denied.exception.code, 'process_observation_unavailable')
        with patch('curator_runtime_codex.sys.platform', 'other'):
            with self.assertRaises(PolicyError) as denied:
                a._process_snapshot()
        self.assertEqual(denied.exception.code, 'process_observation_unavailable')

    def test_wrong_counts_and_pids_fail_before_child_identity_reads(self):
        import ctypes
        from unittest.mock import Mock, patch

        a = self.adapter()
        kernel = Mock(side_effect=lambda pid: a._server_identity if pid == a.process.pid else None)
        a._kernel_identity = kernel
        for count, values, error in ((-1, (), 0), (129, (), 0), (True, (), 0), (1, (7001,), 1),
                                     (1, (0,), 0), (1, (-7,), 0), (2, (7001, 7001), 0),
                                     (1, (7000,), 0), (0, (7001,), 0)):
            with self.subTest(count=count, pids=values, errno=error):
                kernel.reset_mock()
                def response(parent, pids, size):
                    for i, pid in enumerate(values):
                        pids[i] = pid
                    ctypes.set_errno(error)
                    return count
                with patch('curator_runtime_codex.sys.platform', 'darwin'), patch(
                        'curator_runtime_codex.ctypes.CDLL') as lib, patch('curator_runtime_codex.subprocess.run') as general:
                    lib.return_value.proc_listchildpids.side_effect = response
                    with self.assertRaises(PolicyError) as denied:
                        a._process_snapshot()
                self.assertEqual(denied.exception.code, 'process_observation_unavailable')
                self.assertTrue(all(call.args == (a.process.pid,) for call in kernel.call_args_list))
                general.assert_not_called()

    def test_one_past_size_and_depth_limits_are_fail_closed(self):
        from unittest.mock import patch

        a = self.adapter()
        root = a._server_identity
        children = {7001: self.identity(7001, 7000), 7002: self.identity(7002, 7001)}
        a._kernel_identity = lambda pid: root if pid == 7000 else children.get(pid)
        tree = {7000: [7001], 7001: [7002]}
        calls = []
        def query(pid, pids, size):
            calls.append((pid, len(pids)))
            available = tree.get(pid, ())
            for i, child in enumerate(available[:len(pids)]):
                pids[i] = child
            return min(len(available), len(pids))
        self.mock_darwin(query)
        with patch('curator_runtime_codex.MAX_OWNED_PROCESSES', 3):
            self.assertEqual(a._process_snapshot(), children)
        self.assertEqual(calls, [(7000, 3), (7001, 2), (7002, 1)])
        calls.clear()
        with patch('curator_runtime_codex.MAX_OWNED_PROCESSES', 2), self.assertRaises(PolicyError) as held:
            a._process_snapshot()
        self.assertEqual(held.exception.code, 'process_bound')
        self.assertEqual(calls, [(7000, 2), (7001, 1)])
        calls.clear()
        with patch('curator_runtime_codex.MAX_OWNED_PROCESS_DEPTH', 1), self.assertRaises(PolicyError) as held:
            a._process_snapshot()
        self.assertEqual(held.exception.code, 'process_bound')
        self.assertEqual(calls, [(7000, 128), (7001, 1)])
        self.assertEqual(a._owned_processes, {})

    def test_reparented_or_reused_pid_never_authorizes_child_query(self):
        import time
        from unittest.mock import patch

        a = self.adapter()
        root = a._server_identity
        child = self.identity(7001, 7000)
        calls = []
        def query(parent, pids, size):
            calls.append(parent)
            pids[0] = child['pid']
            return 1
        _, invoke = self.mock_darwin(query)
        for scenario in ('reused-root', 'changed-parent', 'different-uid', 'reused-child', 'reparented-after-discovery', 'root-vanished'):
            with self.subTest(scenario=scenario):
                calls.clear()
                child_reads = []
                def identity(pid):
                    if pid == root['pid']:
                        if scenario == 'reused-root':
                            return {**root, 'started': [1, 8000]}
                        if scenario == 'root-vanished' and calls:
                            return None
                        return root
                    self.assertEqual(pid, child['pid'])
                    child_reads.append(pid)
                    if scenario == 'changed-parent' or (scenario == 'reparented-after-discovery' and len(child_reads) > 1):
                        return {**child, 'parent': 8765}
                    if scenario == 'different-uid':
                        return {**child, 'uid': root['uid'] + 1}
                    if len(child_reads) > 1 and scenario == 'reused-child':
                        return {**child, 'started': [1, 8001]}
                    return child
                a._kernel_identity = identity
                with self.assertRaises(PolicyError) as denied:
                    a._process_snapshot()
                self.assertEqual(denied.exception.code, 'process_identity_unavailable')
                self.assertEqual(calls, [] if scenario == 'reused-root' else [root['pid']])
                self.assertEqual(a._owned_processes, {})
        invoke.reset_mock()
        with self.assertRaises(PolicyError) as denied:
            a._process_snapshot(time.monotonic() - 1)
        self.assertEqual(denied.exception.code, 'native_deadline')
        invoke.assert_not_called()

    def test_legacy_adapter_keeps_its_process_listing(self):
        from types import SimpleNamespace
        from unittest.mock import patch

        a = self.adapter()
        a.private_state = None
        with patch('curator_runtime_codex.subprocess.run', return_value=SimpleNamespace(
                returncode=0, stdout='7000 12\n7001 7000\n')) as legacy:
            self.assertEqual(a._process_snapshot(), {7000: {'pid': 7000, 'parent': 12},
                                                    7001: {'pid': 7001, 'parent': 7000}})
        self.assertEqual(legacy.call_args.args[0], ['/bin/ps', '-ax', '-o', 'pid=,ppid='])


if __name__ == '__main__':
    unittest.main()
