"""Synthetic stdio and real disposable Task owner checks for the protected wake."""

from collections import deque
from contextlib import contextmanager, redirect_stdout
from copy import deepcopy
from dataclasses import replace
from datetime import datetime, timedelta, timezone
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import plistlib
import selectors
import shutil
import subprocess
import sys
import time
from types import SimpleNamespace
import unittest

from test_broker import (NativeOrchestrationFixture, memory_publish, memory_recovery,
                         ontology_publication, policy_fixture)
import test_orchestration_state as orchestration_fixture

import curator_wake as wake
from curator_broker import Broker, Owners
from curator_confinement import CHANNELS, VerificationAdmission, file_snapshot, source_manifest
from curator_host_macos import HostOwner, MacOSExecutor, assets
from curator_policy import PolicyError, canonical, digest, load_policy
from curator_runtime import ForkLease, ForkRuntimePool
from curator_runtime_codex import ForkCodexAdapter


def byte_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reference(root, path):
    return {'path': str(path), 'sha256': byte_hash(root / path)}


def write_document(path, value):
    path.write_bytes(canonical(value) + b'\n')
    return reference(path.parent, path.name)


def clock():
    return datetime.now(timezone.utc)


class WakeTask(NativeOrchestrationFixture):
    """Reuse the installed Task fixture's native frames and actual transactions."""

    def __init__(self, *, bootstrap):
        self.driver = orchestration_fixture.OrchestrationTests(methodName='test_legacy_and_v2_read_only_and_strict_keys')
        self.driver.setUp()
        self.root = self.driver.root
        self.historical_path = self.driver.folder / 'task.json'
        self.historical_bytes = self.historical_path.read_bytes()
        shutil.copytree(orchestration_fixture.SKILL_ROOT, self.root / '.agents/skills/agent-task',
                        ignore=shutil.ignore_patterns('__pycache__'))
        self.helper = self.task_module(self.root)
        self.native = self.helper.orch.native
        self.protocol_version = 2
        self.protocol = {'schema_version': 2, 'backend': 'codex-app-server-v2',
            'broker_run_id': 'trusted-wake-fixture', 'lineage_kind': 'thread-fork', 'runtime_sha256': '1' * 64,
            'schema_sha256': '2' * 64, 'profile_sha256': '3' * 64, 'source_sha256': '4' * 64}
        self.registry = self.native.LoadedActorRegistry(self.protocol['broker_run_id'])
        self.actor, self.execution, self.seq = 'controller-native', 'wake-fixture', 0
        self.actors, self.authorities = {}, {}
        self.bind_actor(self.actor)
        self.project = self.git_project()
        helper = policy_fixture.PolicyTests()
        helper.setUp()
        policy, self.entitlement, self.operation, self.owner_observation = helper.selected('governance')
        project = {'id': 'fixture', 'repository_id': self.project['repository_id'], 'coordination_root': str(self.root)}
        charter = write_document(self.root / 'CURATOR.md', {'fixture': 'protected charter'})
        policy.update(project=project, branches=[self.project['branch']], autonomous_write=True,
                      tools=[wake.TOOL], controller={'kind': 'curator', 'charter': charter})
        policy['schedule'].update(enabled=True, debounce_seconds=1, catch_up_seconds=1, dependency_cadence_seconds=1)
        policy['bounds'].update(model_calls=5, concurrent_agents=3)
        self.policy_pin = {'reference': write_document(self.root / 'curator.yaml', policy), 'sha256': digest(policy)}
        self.entitlement.update(project_id='fixture', repository_id=project['repository_id'], coordination_root=str(self.root),
                                branches=[self.project['branch']], paths=['Tasks'], tools=[wake.TOOL])
        self.operation.update(project_id='fixture', repository_id=project['repository_id'], coordination_root=str(self.root),
                              branch=self.project['branch'], tools=[wake.TOOL], automatic=True,
                              cost={'model_calls': 2, 'work_seconds': 5, 'candidate_bytes': 100, 'concurrent_agents': 1})
        self.owner_observation.update(policy_sha256=digest(policy), supported_bounds=policy['bounds'])
        self.origin = {'kind': 'curator', 'charter': charter, 'policy': self.policy_pin['reference'],
                       'project_id': 'fixture', 'repository_id': project['repository_id'], 'coordination_root': str(self.root)}
        made = self.helper.command_new(self.root, self.root / 'Tasks', {'name': 'Trusted Wake Fixture',
            'description': 'Exercise exactly one synthetic Task response.', 'definition_of_done': ['Response reopened.'],
            'orchestration_enabled': True, 'orchestration_version': 2, 'controller_origin': self.origin,
            'native_protocol': self.protocol})
        self.folder = Path(made['task_folder'])
        self.state = json.loads((self.folder / 'task.json').read_bytes())
        if not bootstrap:
            self.reserve()
            self.activate()

    @staticmethod
    def task_module(root):
        path = root / '.agents/skills/agent-task/scripts/task_state.py'
        spec = importlib.util.spec_from_file_location('_trusted_wake_fixture_task_' + digest(str(root)), path)
        owner = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(owner)
        return owner

    def typed(self, kind, assignment_id, actor, frames, facts):
        value = super().typed(kind, assignment_id, actor, frames, facts)
        return {**value, 'broker_run_id': self.protocol['broker_run_id']}

    def git_project(self):
        home = self.root / 'synthetic-git-home'
        home.mkdir()
        env = {'PATH': '/usr/bin:/bin:/usr/sbin:/sbin', 'HOME': str(home), 'GIT_CONFIG_NOSYSTEM': '1',
               'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_TERMINAL_PROMPT': '0', 'LC_ALL': 'C'}
        git = shutil.which('git', path=env['PATH'])
        for arguments in (('init', '-b', 'wake-fixture'), ('-c', 'user.name=Fixture', '-c',
                'user.email=fixture@example.invalid', 'commit', '--allow-empty', '--no-gpg-sign', '-m', 'Fixture')):
            subprocess.run([git, *arguments], cwd=self.root, env=env, check=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=8)
        common = self.root / '.git'
        root_pair = [self.root.stat().st_dev, self.root.stat().st_ino]
        common_pair = [common.stat().st_dev, common.stat().st_ino]
        return {'root': str(self.root), 'device': root_pair[0], 'inode': root_pair[1], 'git_common_dir': str(common),
                'git_common_device': common_pair[0], 'git_common_inode': common_pair[1],
                'repository_id': 'git-' + digest([str(self.root), root_pair, str(common), common_pair]),
                'branch': 'refs/heads/wake-fixture', 'head': (common / 'refs/heads/wake-fixture').read_text().strip(),
                'head_files': [reference(self.root, path) for path in ('.git/HEAD', '.git/refs/heads/wake-fixture')]}

    def reserve(self):
        data = self.driver.manager_data('native-manager')
        data['runtime']['tools'] = ['thread/fork','thread/read','turn/start','turn/steer',
                                   'turn/interrupt','thread/resume','owned-runtime-release']
        data['bootstrap_receipt'] = self.roster(self.actor)
        data['fit']['writes'] = [str(self.folder.relative_to(self.root))]
        self.event('manager.reserve', data)

    def activate(self):
        receipt = self.launch(self.actor, 'manager-native')
        self.event('manager.receipt', {'assignment_id': 'native-manager', 'receipt': receipt})
        self.event('manager.activate', {'assignment_id': 'native-manager',
                   'role_reads': self.role_acknowledgement('native-manager')})
        self.actor = 'manager-native'


class FixtureWire:
    """A disposable pipe supplies real raw frames to the installed adapter."""

    def __init__(self, native, protocol, registry, actor, authority, manifest, cwd):
        self.output = []
        self.callbacks = []
        self.read_fd, self.write_fd = os.pipe()
        self.stream = os.fdopen(self.read_fd, 'rb')
        adapter = object.__new__(ForkCodexAdapter)
        self.adapter = adapter
        adapter.process = SimpleNamespace(poll=lambda: None)
        adapter.selector = selectors.DefaultSelector()
        adapter.selector.register(self.stream, selectors.EVENT_READ, 'stdout')
        os.set_blocking(self.read_fd, False)
        adapter.received_bytes = adapter.sequence = adapter.request_id = adapter.wire_sequence = 0
        adapter.max_transport_bytes = 1000000
        adapter.max_frame_bytes = 100000
        adapter.buffer = b''
        adapter.events, adapter.pending_calls = [], deque()
        adapter.raw_frames, adapter.responses, adapter.response_locators = {}, {}, {}
        adapter.wire_records, adapter.observation_handles, adapter.rpc_errors = [], {}, []
        adapter.pending_methods, adapter.method_counts, adapter.request_counts, adapter.turns = {}, {}, {}, {}
        adapter.stopping = adapter.closed_admission = adapter.expected_creation = False
        adapter.quarantine = []
        adapter.deadline_seconds, adapter.absolute_deadline = 4, time.monotonic() + 30
        adapter.native, adapter.selected_protocol, adapter.registry = native, protocol, registry
        adapter.actor_binding, adapter.authority, adapter.load_epoch = actor, authority, actor['load_epoch']
        adapter.cwd = str(cwd)
        adapter.threads = {actor['thread_id']: {}}
        adapter.environment = {'HOME': str(cwd / 'synthetic-home'), 'PATH': '/usr/bin:/bin:/usr/sbin:/sbin',
                               'LANG': 'C', 'TMPDIR': str(cwd), 'PYTHONDONTWRITEBYTECODE': '1'}
        adapter.local_environment = {'id': 'local', 'cwd': str(cwd), 'runtime_workspace_roots': [],
                                     'shell': {'name': 'zsh', 'path': '/bin/zsh'},
                                     'configuration_path': str(cwd / 'synthetic-home/.codex/environments.toml'),
                                     'configuration_state': 'absent'}
        adapter._local_verified = True
        adapter.companion = None
        adapter._observe_companion = lambda *a, **k: None
        adapter.manifest = manifest
        adapter.schemas = {'TurnStartParams': {}, 'TurnStartResponse': {}}
        adapter.definitions = {}
        adapter.method_schemas = adapter.METHOD_SCHEMAS
        adapter.after_response = None
        adapter._send = self.send

    def send(self, frame):
        self.output.append(deepcopy(frame))
        self.adapter.record_wire('sent', canonical(frame) + b'\n', frame)
        if frame.get('method') == 'turn/start':
            frames = [{'id': frame['id'], 'result': {'turn': {'id': 'scheduled-turn', 'status': 'inProgress'}}},
                      *self.callbacks]
            os.write(self.write_fd, b''.join(canonical(row) + b'\n' for row in frames))

    def close(self):
        self.adapter.selector.close()
        self.stream.close()
        os.close(self.write_fd)


class WakeFixture:
    def __init__(self, *, bootstrap=False, attach=True):
        self.task = WakeTask(bootstrap=bootstrap)
        self.root = self.task.root
        self.before = (self.task.folder / 'task.json').read_bytes()
        self.task_path = str((self.task.folder / 'task.json').relative_to(self.root))
        self.policy = load_policy(self.root / 'curator.yaml')
        task_binding = self.binding()
        self.transition = {'kind': 'manager-bootstrap' if bootstrap else 'unchanged',
                           'before': write_document(self.root / 'before-task.json', json.loads(self.before)) if bootstrap else None,
                           'event_ids': []}
        if bootstrap:
            (self.root / 'before-task.json').write_bytes(self.before)
            self.transition['before'] = reference(self.root, 'before-task.json')
        self.bootstrap = bootstrap
        self.response = self.task.driver.response_payload(self.task.state)
        self.response.pop('status_after', None)
        self.request = {'operation_id': 'wake-effect', 'payload': self.response, 'payload_sha256': digest(self.response)}
        self.task.operation['payload_sha256'] = self.request['payload_sha256']
        self.obligation = write_document(self.root / 'original-obligation.json', {'job': 'fixture-job', 'revision': 1})
        self.intent = {'schema_version': 1, 'selection_id': 'wake-selection', 'operation_id': 'wake-effect',
            'project_binding': self.task.project, 'policy_binding': self.task.policy_pin, 'owner_mode': wake.MODE,
            'action': wake.ACTION, 'tool': wake.TOOL, 'automatic': True, 'authorized_cost': self.task.operation['cost'],
            'scope': 'trusted-wake-synthetic', 'job': 'fixture-job', 'obligation_digest': self.obligation['sha256'],
            'reservation_id': 'native-manager', 'claim_fence': {'generation': 1, 'token': 'fixture-fence'},
            'owner_journal_ref': self.obligation, 'semantic_payload_sha256': self.request['payload_sha256'],
            'starting_task_binding': task_binding, 'authorized_transition_kind': self.transition['kind']}
        self.original = {key: self.intent[key] for key in wake.ORIGINAL_FIELDS}
        self.phase = 'pending' if bootstrap else 'admitted'
        self.usage = dict.fromkeys(self.policy['bounds'], 0)
        self.observed_at = None
        self.traces = []
        self.guard_active = False
        self.stale_effect = False
        self.effect_edit = lambda effect: effect
        self.change_at_effect = False
        self.current = None
        self.wire = None
        self.owner = None
        self.usage_path = write_document(self.root / 'usage.json', {'fixture': 'observed owner usage'})
        for name in ('pool', 'private', 'candidate'):
            (self.root / name).mkdir()
        (self.root / '.curator-disposable-proof.json').write_text('Unsigned synthetic wake fixture only.\n')
        self.build_host()
        if not bootstrap and attach:
            self.attach()

    def build_host(self, *, preserve_selections=False):
        if not preserve_selections:
            intent = write_document(self.root / 'trusted-intent.json', self.intent)
            self.intent_ref = {**intent, 'path': str(self.root / intent['path'])}
            selector = write_document(self.root / 'selector.json', {'schema_version': 1, 'kind': 'curator-trusted-wake',
                'selection_id': self.intent['selection_id'], 'operation_id': self.intent['operation_id'],
                'operation_sha256': intent['sha256']})
            self.selector = {**selector, 'path': str(self.root / selector['path'])}
        self.owner = Owners(self.root, self.task.helper, memory_publish, memory_recovery, ontology_publication)
        paths = {Path(wake.__file__).resolve(), Path(sys.modules[ForkCodexAdapter.__module__].__file__).resolve()}
        for module in (self.task.helper, memory_publish, memory_recovery, ontology_publication):
            paths.update(Path(module.__file__).resolve().parent.glob('*.py'))
        paths.update(p.resolve() for p in (self.root / '.agents/skills').rglob('*.py'))
        self.manifest = source_manifest('/', sorted(str(path).lstrip('/') for path in paths))
        self.profile = {'schema_version': 1, 'name': 'synthetic-wake', 'read_roots': [],
            'write_roots': [str(self.root / 'candidate')], 'denied_roots': [str(self.root / 'private')],
            'executables': [], 'channels': {key: 'disabled' for key in CHANNELS}, 'network': [], 'config_sha256': '0' * 64}
        info = self.root.stat()
        approval = {'schema_version': 1, 'scope_id': self.intent['scope'], 'root': str(self.root),
            'device': info.st_dev, 'inode': info.st_ino,
            'marker_sha256': byte_hash(self.root / '.curator-disposable-proof.json'),
            'manifest_sha256': digest(self.manifest), 'profile_sha256': digest(self.profile), 'runtime': {},
            'tools': [wake.TOOL], 'expires_at': (clock() + timedelta(minutes=5)).isoformat(), 'synthetic_only': True}
        self.admission = VerificationAdmission(approval, digest(approval))
        self.host = wake.BrokerWakeHost(selector=self.selector, intent=self.intent_ref, project=self.task.project,
            policy=self.task.policy_pin, scope=self.intent['scope'], task_path=self.task_path, task_owner=self.task.helper,
            issuer='fixture-issuer', manifest=self.manifest, profile=self.profile, runtime_binding={},
            enforcement_proof=None, verification_admission=self.admission, deadline=time.monotonic() + 20,
            clock=lambda: clock().isoformat(), observe=self.observe, original=self.read_original,
            admission=self.lock, reserve_original=self.reserve, current_broker=lambda intent: self.current,
            start_original=self.start, continue_original=self.continue_original, authorize_effect=self.authorize, begin_delivery=self.begin_delivery)

    def binding(self):
        path = self.root / self.task_path
        state = json.loads(path.read_bytes())
        ownership = state['orchestration']
        return {'path': self.task_path, 'sha256': byte_hash(path), 'task_id': state['task_id'], 'revision': state['revision'],
                'execution_id': ownership['execution_id'], 'generation': ownership['generation'],
                'assignment_id': ownership['manager_id'], 'writer': ownership['writer'], 'stage': ownership['stage']}

    def read_original(self, intent, binding):
        return {**self.original, 'phase': self.phase} if self.phase else None

    def observe(self, intent, runtime):
        self.traces.append('observe-runtime' if runtime else 'observe-prelaunch')
        return {'policy_sha256': self.task.policy_pin['sha256'], 'branch': self.task.project['branch'],
            'observed_at': self.observed_at or clock().isoformat(), 'pending_since': None, 'last_catch_up': None,
            'last_dependency': None, 'usage': deepcopy(self.usage), 'iterations': 0, 'iteration_limit': 2,
            'runtime_current': runtime, 'evidence': [{**self.usage_path, 'root': str(self.root)}]}

    @contextmanager
    def lock(self, intent):
        if self.guard_active:
            raise AssertionError('Duplicate protected admission')
        self.traces.append('admission')
        self.guard_active = True
        try:
            yield
        finally:
            self.guard_active = False

    def reserve(self, intent, observation):
        if self.phase != 'pending' or not self.guard_active:
            raise AssertionError('Only the first original reservation may be acquired')
        self.traces.append('reserve')
        self.task.reserve()
        self.phase = 'reserved'

    def start(self, intent):
        if self.phase != 'reserved' or self.binding()['stage'] != 'reserved' or not self.guard_active:
            raise AssertionError('Canonical native reservation must precede fixture admission')
        self.traces.append('start')
        self.task.activate()
        self.transition['event_ids'] = [record['event_id'] for record in self.task.state['orchestration']['events']]
        self.phase = 'admitted'
        self.attach()
        return self.current

    def begin_delivery(self, intent, binding, delivery):
        assert self.guard_active and self.phase in ('admitted', 'reserved')
        self.current.pool._journal('wake.fixture_delivery.pending', {
            'operation_id': intent['operation_id'], 'delivery': delivery['operation_id'],
            'reservation': intent['reservation_id'], 'fence': intent['claim_fence']})
        self.phase = 'effect-pending'
        self.traces.append('delivery-reserved')

    def continue_original(self, intent, broker):
        raise AssertionError('No existing fixture reservation may launch a replacement')

    def attach(self):
        f = self.task
        actor = f.actors[f.actor]
        authority = f.authorities[f.actor]
        self.wire = FixtureWire(f.native, f.protocol, f.registry, actor, authority, self.manifest, self.root)
        wire = self.wire
        adapter = wire.adapter
        wire.callbacks = [self.callback()]
        pool = ForkRuntimePool(native=f.native, protocol=f.protocol, registry=f.registry,
            adapter_factory=self.continue_original, directory=self.root / 'pool', capacity=3, generation=1,
            deadline=time.monotonic() + 25, owner_reconciler=lambda *args: None)
        assignment = f.state['orchestration']['assignments']['native-manager']
        lease = ForkLease('native-manager', 1, 'controller-native', 'manager', 'fixture-profile', {},
            None, state='ready', actor=actor, adapter=adapter, epoch=actor['load_epoch'],
            creation=assignment['native_receipt'])
        pool.leases[lease.reservation] = lease
        self.witness_readiness(pool, lease, assignment['role_reads'])
        self.current = Broker(owners=self.owner, adapter=adapter, policy_path=self.root / 'curator.yaml',
            ownership_map={'schema_version': 1, 'entries': []}, manifest=self.manifest, profile=self.profile,
            runtime_binding={}, enforcement_proof=None, private_directory=self.root / 'private',
            issuer=self.host.issuer, accepted_operations={}, verification_admission=self.admission, runtime_pool=pool)
        adapter.dispatch = self.current.dispatch_verified
        adapter.after_response = pool.acknowledge_callback

    @staticmethod
    def witness_readiness(pool, lease, value):
        handle = 'observation-' + digest(value)
        adapter = lease.adapter
        adapter.wire_records.extend(value['frames'])
        adapter.wire_sequence = max(row['sequence'] for row in adapter.wire_records)
        adapter.observation_handles[handle] = value
        lease.reads = deepcopy(value['facts']['reads'])
        lease.readiness = pool._remember(lease, {'handle': handle, 'value': value})

    def callback(self, *, request=None, tool='task_response', identifier=701):
        return {'id': identifier, 'method': 'item/tool/call', 'params': {'threadId': 'manager-native',
                'turnId': 'scheduled-turn', 'callId': 'fixture-call-' + str(identifier), 'tool': tool,
                'arguments': deepcopy(self.request if request is None else request)}}

    def authorize(self, intent, binding, actor):
        self.traces.append('authorize')
        accepted = {'tool': wake.TOOL, 'actor': binding['writer'], 'payload_sha256': self.request['payload_sha256'],
            'operation': self.task.operation, 'automatic': True, 'observation': self.task.owner_observation,
            'entitlement': self.task.entitlement, 'task': {key: binding[key] for key in wake.TASK_FIELDS},
            'targets': [], 'sources': [], 'owner': 'task', 'owner_state': {'schema_version': 1, 'inputs': [],
                'journal': None}, 'post_paths': [self.task_path], 'bootstrap_actor': 'controller-native'}
        accepted['operation']['paths'] = [self.task_path]
        grant = {'issuer': self.host.issuer, 'issued_at': clock().isoformat(),
                 'expires_at': (clock() + timedelta(seconds=15)).isoformat(), 'policy_sha256': self.task.policy_pin['sha256'],
                 'entitlement_sha256': digest(self.task.entitlement)}
        delivery = {'operation_id': 'wake-delivery', 'text': 'Synthetic input ' + self.obligation['sha256'],
                    'artifact_sha256s': [self.obligation['sha256']]}
        effect = {'schema_version': 1, 'intent_sha256': self.intent_ref['sha256'],
            **{key: intent[key] for key in ('operation_id', 'reservation_id', 'claim_fence', 'job', 'owner_journal_ref',
                                         'action', 'tool', 'automatic')},
            'transition_proof': self.transition, 'current_task_binding': binding, 'actual_writer': binding['writer'],
            'actual_native_binding': actor, 'current_policy_and_grant': grant, 'request': self.request,
            'owner_selection': {'broker': accepted, 'delivery': delivery}}
        effect = deepcopy(effect)
        if self.stale_effect:
            effect['current_task_binding'] = self.intent['starting_task_binding']
        if self.change_at_effect:
            self.usage['model_calls'] = 4
        effect = self.effect_edit(effect)
        return {'effect': effect, 'sha256': digest(effect)}

    def run(self, **overrides):
        return wake.make_broker_wake_provider(replace(self.host, **overrides)).wake(self.selector['path'])

    def close(self):
        if self.wire is not None:
            self.wire.close()
        self.task.close()


def run_fixture_launcher(packet_path, packet_sha256, argv):
    """Pinned launcher runs the selected wire in its own fresh interpreter."""
    raw = packet_path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == packet_sha256
    packet = json.loads(raw)
    f = object.__new__(WakeFixture)
    f.__dict__.update(packet['fixture'])
    f.root = Path(f.intent['project_binding']['root'])
    assert Path.cwd() == f.root and Path(packet_path).parent == f.root
    assert MacOSExecutor(home=f.root.parent).identity(f.root) == [
        f.intent['project_binding']['device'], f.intent['project_binding']['inode']]
    if any(list((f.root / name).iterdir()) for name in ('pool', 'private')):
        print(json.dumps(wake._outcome('unavailable', 'cold_host_recovery_unavailable', f.intent)))
        return 1
    f.policy = load_policy(f.root / 'curator.yaml')
    f.phase, f.observed_at, f.guard_active = 'admitted', None, False
    f.effect_edit = lambda effect: effect
    f.traces, f.current, f.wire = [], None, None
    owner = WakeTask.task_module(f.root)
    state, errors, _ = owner.validate_task_folder((f.root / f.task_path).parent)
    assert not errors and f.binding() == f.intent['starting_task_binding']
    orch = state['orchestration']
    assignment = orch['assignments'][orch['manager_id']]
    actor = owner.orch.native.loaded_actor(assignment)['actor']
    registry = owner.orch.native.LoadedActorRegistry(orch['native_protocol']['broker_run_id'])
    registry.bind(actor)
    authority = owner.orch.native.TransportAuthorityV2(orch['native_protocol'], actor, registry)
    f.task = SimpleNamespace(**packet['task'], helper=owner, state=state, actor=actor['thread_id'],
        native=owner.orch.native, protocol=orch['native_protocol'], registry=registry,
        actors={actor['thread_id']: actor}, authorities={actor['thread_id']: authority})
    f.build_host(preserve_selections=True)
    try:
        f.attach()
        return wake.main(argv, provider=wake.make_broker_wake_provider(f.host))
    finally:
        if f.wire is not None:
            f.wire.close()


class TrustedWakeTests(unittest.TestCase):
    def fixture(self, **options):
        fixture = WakeFixture(**options)
        self.addCleanup(fixture.close)
        return fixture

    def test_actual_rendered_host_argv_reaches_task_owner(self):
        f = self.fixture(attach=False)
        keys = ('intent', 'intent_ref', 'selector', 'task_path', 'request', 'original', 'transition', 'usage',
                'usage_path', 'obligation', 'stale_effect', 'change_at_effect')
        input_path = f.root / 'protected-fixture-input.json'
        packet = {'fixture': {key: getattr(f, key) for key in keys},
                  'task': {key: getattr(f.task, key) for key in ('project', 'policy_pin', 'operation',
                                                               'entitlement', 'owner_observation')}}
        write_document(input_path, packet)
        launcher = f.root / 'curator-broker-wake-launch.py'
        python = Path(sys.executable).resolve(strict=True)
        sources = {str(python): byte_hash(python), str(Path(__file__).resolve()): byte_hash(Path(__file__))}
        sources.update({str(Path(f.manifest['root']) / row['path']): row['sha256'] for row in f.manifest['files']})
        launcher.write_text(
            "from pathlib import Path\nimport hashlib\nimport sys\n"
            f"assert Path(sys.executable).resolve() == Path({str(python)!r})\n"
            f"pins = {sources!r}\n"
            "for selected, expected in pins.items():\n"
            "    assert hashlib.sha256(Path(selected).read_bytes()).hexdigest() == expected\n"
            f"sys.path.insert(0, {str(Path(__file__).resolve().parent)!r})\n"
            "from test_trusted_wake import run_fixture_launcher\n"
            f"raise SystemExit(run_fixture_launcher(Path({str(input_path)!r}), {byte_hash(input_path)!r}, sys.argv[1:]))\n")
        selection = {'project_id': 'fixture', 'root': str(f.root),
            'root_identity': [f.root.stat().st_dev, f.root.stat().st_ino], 'python': str(python),
            'script': str(launcher), 'selection_path': f.selector['path'],
            'log_directory': str(f.root / 'synthetic-logs'), 'cadence_seconds': 30}
        asset = assets(selection)
        reviewed = {'asset_sha256': asset['sha256'], 'script_sha256': byte_hash(launcher),
                    'selection_sha256': f.selector['sha256']}
        HostOwner(MacOSExecutor(home=f.root.parent))._check(selection, reviewed)
        rendered = plistlib.loads(asset['bytes'])
        self.assertEqual(rendered['ProgramArguments'][2:], ['tick', '--selection', f.selector['path']])
        expected_revision = f.binding()['revision'] + 1
        run = subprocess.run(rendered['ProgramArguments'], cwd=rendered['WorkingDirectory'], capture_output=True,
                             text=True, timeout=20, env={'TMPDIR': str(f.root), 'PYTHONDONTWRITEBYTECODE': '1'})
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        report = json.loads(run.stdout)
        self.assertEqual(report['result']['task']['revision'], expected_revision)
        self.assertEqual(f.binding()['revision'], expected_revision)
        self.assertEqual(json.loads((f.root / 'private/wake-effect.json').read_bytes())['state'], 'consumed')
        repeated = subprocess.run(rendered['ProgramArguments'], cwd=rendered['WorkingDirectory'],
                                  capture_output=True, text=True, timeout=10,
                                  env={'TMPDIR': str(f.root), 'PYTHONDONTWRITEBYTECODE': '1'})
        self.assertNotEqual(repeated.returncode, 0)
        self.assertEqual(f.binding()['revision'], expected_revision)

    def test_protected_selector_requires_host_and_preserves_standalone_preview(self):
        f = self.fixture()
        with redirect_stdout(io.StringIO()) as result:
            self.assertEqual(wake.main(['tick', '--selection', str(f.root / 'unopened.json')]), 1)
        self.assertEqual(json.loads(result.getvalue())['code'], 'protected_provider_required')
        view = f.observe(f.intent, False)
        preview = {'schema_version': 1, 'policy': {'path': str(f.root / 'curator.yaml'), 'sha256': digest(f.policy)},
                   **{key: view[key] for key in ('branch', 'pending_since', 'last_catch_up', 'last_dependency',
                                                 'usage', 'iterations', 'iteration_limit')}}
        path = f.root / 'preview.json'
        write_document(path, preview)
        script = Path(wake.__file__).with_name('curator.py')
        expected = subprocess.run([sys.executable, '-B', str(script), 'tick', '--selection', str(path)],
            cwd=f.root, capture_output=True, text=True, timeout=10)
        self.assertEqual(expected.returncode, 2, expected.stdout + expected.stderr)
        self.assertTrue(json.loads(expected.stdout)['valid'])
        self.assertEqual(json.loads(expected.stdout)['state'], 'unavailable')
        other = subprocess.run([sys.executable, '-B', str(script), 'tick', '--selection', f.selector['path']],
            cwd=f.root, capture_output=True, text=True, timeout=10)
        self.assertNotEqual(other.returncode, 0)
        self.assertEqual(f.run(selector={**f.selector, 'path': str(path)})['code'], 'wake_selector')
        for raw in (b'{"schema_version":true}', b'{"schema_version":1,"schema_version":1}', b'\xff', b' ' * 4097):
            with self.subTest(raw=raw[:40]):
                selected = Path(f.selector['path'])
                selected.write_bytes(raw)
                denied = f.run(selector={**f.selector, 'sha256': byte_hash(selected)})
                self.assertEqual(denied['state'], 'blocked')

    def test_fresh_cost_future_stale_and_capacity_hold_before_readiness(self):
        f = self.fixture(bootstrap=True)
        for usage, when, code in ((4, None, 'budget_exhausted'),
                                  (0, clock() - timedelta(seconds=61), 'schedule_stale'),
                                  (0, clock() + timedelta(seconds=61), 'schedule_stale')):
            f.usage['model_calls'] = usage
            f.observed_at = when.isoformat() if when else None
            self.assertEqual(f.run()['code'], code)
        f.observed_at = None
        f.usage['model_calls'] = 0
        f.usage['concurrent_agents'] = 3
        self.assertEqual(f.run()['code'], 'capacity_unavailable')
        self.assertTrue(set(f.traces) <= {'observe-prelaunch', 'admission'})
        self.assertEqual((f.root / f.task_path).read_bytes(), f.before)
        self.assertEqual(list((f.root / 'pool').iterdir()), [])
        f.usage['concurrent_agents'] = 0
        (f.root / 'usage.json').write_text('fixture observation changed')
        self.assertEqual(f.run()['code'], 'schedule_changed')

    def test_missing_volume_return_and_cold_reservation(self):
        f = self.fixture(bootstrap=True)
        moved = f.root.with_name('detached-synthetic-fixture')
        # Selector and intent are protected host files independent of the volume.
        staging = f.root.parent / 'host'
        staging.mkdir()
        for field in ('selector', 'intent'):
            ref = getattr(f.host, field)
            target = staging / Path(ref['path']).name
            target.write_bytes(Path(ref['path']).read_bytes())
            if field == 'selector':
                f.selector = {**ref, 'path': str(target)}
            else:
                f.intent_ref = {**ref, 'path': str(target)}
        f.host = replace(f.host, selector=f.selector, intent=f.intent_ref)
        f.root.rename(moved)
        try:
            self.assertEqual(f.run()['code'], 'root_unavailable')
            f.root.symlink_to(moved, target_is_directory=True)
            try:
                self.assertEqual(f.run()['code'], 'root_identity')
            finally:
                f.root.unlink()
        finally:
            moved.rename(f.root)
        with f.lock(f.intent):
            f.reserve(f.intent, None)
        original = (f.root / f.task_path).read_bytes()
        held = f.run()
        self.assertEqual(held['code'], 'cold_host_recovery_unavailable')
        self.assertEqual(held['reservation_id'], f.intent['reservation_id'])
        self.assertTrue(held['preserve_pending'])
        self.assertEqual((f.root / f.task_path).read_bytes(), original)
        self.assertEqual(list((f.root / 'pool').iterdir()), [])

    def test_actual_callback_effect_reopens_and_preserves_other_dispatch(self):
        f = self.fixture()
        previous = f.wire.adapter.dispatch
        f.wire.callbacks.insert(0, f.callback(request={}, tool='policy_inspect', identifier=700))
        result = f.run()
        self.assertEqual(result['code'], 'owner_completed', result)
        self.assertEqual(result['result']['task']['revision'], f.intent['starting_task_binding']['revision'] + 1)
        grant = f.current.grants.inspect('wake-effect')
        self.assertEqual(grant['state'], 'consumed')
        self.assertEqual(grant['grant']['call']['actor'], f.task.actors['manager-native'])
        self.assertEqual(grant['grant']['call']['tool'], 'task_response')
        self.assertEqual(f.wire.adapter.dispatch, previous)
        self.assertNotIn('wake-effect', f.current.accepted)
        self.assertEqual([frame['id'] for frame in f.wire.output if 'result' in frame], [700, 701])

    def test_stale_handoff_and_later_cost_hold_original(self):
        stale = self.fixture(bootstrap=True)
        stale.stale_effect = True
        result = stale.run()
        self.assertEqual(result['code'], 'effect_authorization_pending', result)
        self.assertEqual(stale.binding()['writer'], 'manager-native')
        self.assertEqual(stale.traces.count('start'), 1)
        self.assertIsNone(stale.current.grants.inspect('wake-effect'))
        self.assertEqual(stale.wire.output, [])
        fresh = self.fixture(bootstrap=True)
        result = fresh.run()
        self.assertEqual(result['code'], 'owner_completed', result)
        self.assertEqual(fresh.traces.count('start'), 1)
        late = self.fixture(bootstrap=True)
        late.change_at_effect = True
        result = late.run()
        self.assertEqual(result['code'], 'budget_exhausted', result)
        self.assertEqual(late.traces.count('start'), 1)
        self.assertIsNone(late.current.grants.inspect('wake-effect'))
        self.assertEqual(late.binding()['writer'], 'manager-native')

    def test_same_id_reconnect_needs_fresh_epoch_and_authorization(self):
        f = self.fixture()
        original_pool = f.current.pool
        original_wire = f.wire
        old_actor = deepcopy(original_wire.adapter.actor_binding)
        f.intent['authorized_transition_kind'] = 'manager-reconnect'
        pre_path = f.root / 'pre-reconnect.json'
        pre_path.write_bytes(f.before)
        release = f.task.release_receipt('native-manager')
        resume = f.task.resume_receipt('native-manager')
        reads = f.task.role_acknowledgement('native-manager')
        f.task.event('manager.reconnect', {'assignment_id': 'native-manager', 'receipt': resume,
                                          'release_receipt': release, 'role_reads': reads})
        f.transition = {'kind': 'manager-reconnect', 'before': reference(f.root, pre_path.name),
                        'event_ids': [f.task.state['orchestration']['events'][-1]['event_id']]}
        f.build_host()
        f.current.verification_admission = f.admission
        actor = f.task.actors['manager-native']
        selected = FixtureWire(f.task.native, f.task.protocol, f.task.registry, actor,
                               f.task.authorities['manager-native'], f.manifest, f.root)
        f.wire = selected
        self.addCleanup(original_wire.close)
        lease = original_pool.leases['native-manager']
        lease.actor, lease.adapter, lease.epoch = actor, selected.adapter, actor['load_epoch']
        f.witness_readiness(original_pool, lease, reads)
        selected.adapter.dispatch = f.current.dispatch_verified
        selected.adapter.after_response = original_pool.acknowledge_callback
        selected.callbacks = [f.callback()]
        self.assertEqual(actor['thread_id'], old_actor['thread_id'])
        self.assertGreater(actor['load_epoch'], old_actor['load_epoch'])
        self.assertNotEqual(actor['connection_id'], old_actor['connection_id'])
        f.effect_edit = lambda effect: {**effect, 'actual_native_binding': old_actor}
        self.assertEqual(f.run()['code'], 'effect_authorization_pending')
        self.assertEqual(selected.output, [])
        f.effect_edit = lambda effect: effect
        result = f.run()
        self.assertEqual(result['code'], 'owner_completed', result)
        self.assertIs(f.current.pool, original_pool)
        self.assertEqual(f.current.grants.inspect('wake-effect')['grant']['call']['actor'], actor)

    def test_absent_disabled_and_ordinary_writer_do_not_dispatch(self):
        f = self.fixture(bootstrap=True)
        f.phase = None
        self.assertEqual(f.run()['code'], 'no_pending_work')
        f.phase = 'pending'
        f.intent['owner_mode'] = 'ordinary-v1'
        f.build_host()
        self.assertEqual(f.run()['code'], 'ordinary_writer_unavailable')
        f.policy['schedule']['enabled'] = False
        f.task.policy_pin = {'reference': write_document(f.root / 'curator.yaml', f.policy), 'sha256': digest(f.policy)}
        f.intent['policy_binding'] = f.task.policy_pin
        f.build_host()
        self.assertEqual(f.run()['code'], 'schedule_disabled')
        self.assertEqual(f.traces, [])
        self.assertEqual((f.root / f.task_path).read_bytes(), f.before)

    def test_exact_original_transaction_revision_recovers_after_core_publish(self):
        from unittest.mock import patch
        f = self.fixture()

        def interrupt(stage):
            if stage == 'after_state_publish':
                raise OSError('Synthetic original response interrupted after canonical publication')

        observed = []
        def current_recovery(intent, transaction, binding):
            grant = f.current.grants.inspect(intent['operation_id'])['grant']
            self.assertEqual(binding['revision'], grant['task']['revision'] + 1)
            observed.append((grant['task']['revision'], binding['revision']))
            selected = {'issuer': f.host.issuer, 'expires_at': (clock() + timedelta(seconds=15)).isoformat(),
                        'operation_id': intent['operation_id'], 'intent_sha256': f.intent_ref['sha256'],
                        'current_task_binding': binding, 'original_grant_sha256': digest(grant),
                        'journal': reference(f.root, f'Tasks/.tmp/{transaction}.json')}
            return {'selection': selected, 'sha256': digest(selected)}

        with patch.object(f.task.helper, 'inject_fault', side_effect=interrupt):
            result = f.run(authorize_recovery=current_recovery)
        self.assertEqual(result['code'], 'owner_completed', result)
        self.assertEqual(observed, [(4, 5)])
        receipt = f.current.grants.inspect('wake-effect')
        self.assertEqual(receipt['state'], 'consumed')
        self.assertEqual(len(list((f.root / 'Tasks/.tmp').glob('reconciled-TXN-*.json'))), 1)
        self.assertEqual(f.run()['result'], result['result'])

    def test_pause_late_cadence_and_ambiguous_delivery_do_not_start_another_turn(self):
        from unittest.mock import patch
        paused = self.fixture()
        paused.task.event('stop.request', {'action': 'pause', 'reason': 'Synthetic pause before selected wake'})
        self.assertEqual(paused.run()['code'], 'execution_paused')
        self.assertEqual(paused.wire.output, [])

        for when in ('after-reserve', 'after-admission'):
            with self.subTest(when=when):
                f = self.fixture(bootstrap=True)
                original = f.observe
                def observe(intent, runtime):
                    value = original(intent, runtime)
                    if (when == 'after-reserve' and 'reserve' in f.traces) or (when == 'after-admission' and runtime):
                        value.update(last_catch_up=clock().isoformat(), last_dependency=clock().isoformat())
                    return value
                result = f.run(observe=observe)
                self.assertEqual(result['code'], 'schedule_changed', result)
                self.assertEqual(result['reservation_id'], 'native-manager')
                self.assertNotIn('delivery-reserved', f.traces)
                if when == 'after-reserve':
                    self.assertNotIn('start', f.traces)
                else:
                    self.assertNotIn('authorize', f.traces)
                    self.assertEqual(f.wire.output, [])

        interrupted = self.fixture()
        with patch.object(interrupted.wire.adapter, 'delivery_receipt',
                          side_effect=PolicyError('native_uncertain', 'Original delivery lacked a receipt.')):
            self.assertEqual(interrupted.run()['code'], 'native_uncertain')
        self.assertEqual(interrupted.run()['code'], 'owner_recovery_pending')
        self.assertEqual(interrupted.traces.count('delivery-reserved'), 1)
        self.assertEqual(interrupted.wire.output, [])
        self.assertIsNone(interrupted.current.grants.inspect('wake-effect'))

    def test_bad_wire_and_lost_ack_preserve_original(self):
        for wrong_kind in ('tool', 'turn', 'payload'):
            with self.subTest(wrong_kind=wrong_kind):
                wrong = self.fixture()
                frame = wrong.callback()
                if wrong_kind == 'tool':
                    frame['params']['tool'] = 'task_event'
                elif wrong_kind == 'turn':
                    frame['params']['turnId'] = 'another-turn'
                else:
                    frame['params']['arguments']['payload']['current_summary'] = 'Different synthetic payload.'
                wrong.wire.callbacks = [frame]
                result = wrong.run()
                self.assertEqual(result['code'], 'wake_callback', result)
                self.assertEqual((wrong.root / wrong.task_path).read_bytes(), wrong.before)
                self.assertIsNone(wrong.current.grants.inspect('wake-effect'))
        lost = self.fixture()
        def no_ack(context):
            raise PolicyError('native_uncertain', 'Fixture lost acknowledgement after the wire write.')
        lost.wire.adapter.after_response = no_ack
        interrupted = lost.run()
        self.assertEqual(interrupted['code'], 'native_uncertain', interrupted)
        self.assertEqual(lost.current.grants.inspect('wake-effect')['state'], 'consumed')
        saved = (lost.root / lost.task_path).read_bytes()
        lost.phase = 'effect-pending'
        reopened = lost.run()
        self.assertEqual(reopened['code'], 'owner_completed', reopened)
        self.assertEqual((lost.root / lost.task_path).read_bytes(), saved)
        self.assertEqual(sum(frame.get('method') == 'turn/start' for frame in lost.wire.output), 1)
        response_path = next(path for path in lost.current.grants.inspect('wake-effect')['post_state']
                             if '/responses/' in path)
        (lost.root / response_path).write_bytes((lost.root / response_path).read_bytes() + b'\n')
        self.assertNotEqual(lost.run()['state'], 'completed')


if __name__ == '__main__':
    unittest.main()
