"""Protected entry for one selected Curator operation on a retained Fork v2 host."""

from copy import deepcopy
from dataclasses import dataclass, replace
import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
import sys
import time
from types import ModuleType

from curator import Application
from curator_broker import Broker, WIRE_TO_TOOL
from curator_confinement import file_snapshot, parent_descriptor, proof_gate, verify_manifest
from curator_grants import validate_bindings
from curator_host_macos import MacOSExecutor
from curator_integration import read_exact
from curator_policy import (PolicyError, bounded, canonical, decode, digest, evaluate_operation,
                            exact, inspect_policy, moment, require, sha, validate_policy)
from curator_recovery import RecoveryController
from curator_runtime import ForkRuntimePool
from curator_runtime_codex import ForkCodexAdapter
from curator_scheduler import due, validate_observation


MODE = 'broker-fork-v2'
ACTION = 'update'
TOOL = 'task.response'
SELECTOR_BYTES = 4096
INTENT_FIELDS = ('schema_version', 'selection_id', 'operation_id', 'project_binding', 'policy_binding',
                 'owner_mode', 'action', 'tool', 'automatic', 'authorized_cost', 'scope', 'job',
                 'obligation_digest', 'reservation_id', 'claim_fence', 'owner_journal_ref',
                 'semantic_payload_sha256', 'starting_task_binding', 'authorized_transition_kind')
EFFECT_FIELDS = ('schema_version', 'intent_sha256', 'operation_id', 'job', 'reservation_id',
                 'claim_fence', 'owner_journal_ref', 'transition_proof', 'current_task_binding',
                 'actual_writer', 'actual_native_binding', 'current_policy_and_grant', 'action',
                 'tool', 'automatic', 'request', 'owner_selection')
ORIGINAL_FIELDS = ('operation_id', 'job', 'obligation_digest', 'reservation_id',
                   'claim_fence', 'owner_journal_ref')
TASK_FIELDS = ('path', 'sha256', 'task_id', 'revision', 'execution_id', 'generation', 'assignment_id')
ROOT_FIELDS = ('root', 'device', 'inode', 'repository_id', 'git_common_dir',
               'git_common_device', 'git_common_inode', 'branch', 'head', 'head_files')
RESULT_CODES = {
    'budget_exhausted': 'pending', 'capacity_unavailable': 'pending',
    'effect_authorization_pending': 'pending', 'execution_paused': 'pending',
    'ordinary_writer_unavailable': 'unavailable', 'cold_host_recovery_unavailable': 'unavailable',
    'runtime_unavailable': 'unavailable', 'root_unavailable': 'unavailable',
    'admission_unavailable': 'unavailable', 'protected_provider_required': 'unavailable',
    'effect_pending': 'pending', 'owner_recovery_pending': 'pending',
    'runtime_uncertain': 'pending', 'native_deadline': 'pending', 'native_uncertain': 'pending',
}


def _outcome(state, code, intent=None, result=None):
    return {'schema_version': 1, 'state': state, 'code': code,
            'operation_id': intent['operation_id'] if intent else None,
            'reservation_id': intent['reservation_id'] if intent else None,
            'preserve_pending': state != 'completed', 'result': result}


def _path(value):
    require(type(value) is str and value.startswith('/') and not value.startswith('//')
            and value != '/' and str(Path(value)) == value and '..' not in Path(value).parts,
            'wake_path', 'Select a normalized absolute path.')
    return Path(value)


def _identifier(value):
    require(type(value) is str and re.fullmatch(r'[A-Za-z0-9_-]{1,96}', value) is not None,
            'wake_identity', 'Select a bounded operation identity.')


def _reference_bytes(root, ref, maximum=250000):
    exact(ref, ('path', 'sha256'))
    sha(ref['sha256'])
    with parent_descriptor(root, ref['path']) as (parent, name):
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(fd, 'rb') as source:
            before = os.fstat(source.fileno())
            require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_size <= maximum,
                    'wake_source', 'Select one bounded unlinked regular file.')
            raw = source.read(maximum + 1)
            after = os.fstat(source.fileno())
            current = os.stat(name, dir_fd=parent, follow_symlinks=False)
            stamp = lambda info: (info.st_dev, info.st_ino, info.st_mode, info.st_nlink, info.st_size,
                                  info.st_mtime_ns, info.st_ctime_ns)
            require(len(raw) <= maximum and stamp(before) == stamp(after) == stamp(current)
                    and hashlib.sha256(raw).hexdigest() == ref['sha256'],
                    'wake_source_changed', 'The exact selected file changed.')
    return raw


def _descriptor_bytes(ref, maximum):
    path = _path(ref['path'])
    return _reference_bytes('/', {**ref, 'path': str(path).lstrip('/')}, maximum)


def _strict_json(raw):
    try:
        return decode(raw.decode('utf-8', errors='strict'))
    except UnicodeError as exc:
        raise PolicyError('wake_encoding', 'Select bounded UTF-8 JSON.') from exc


@dataclass(frozen=True)
class BrokerWakeHost:
    """Capabilities selected by a pinned host before it accepts a selector.

    The owner functions are fixed protected deployment code. They use the
    original owner records and serialization, with no timer-owned journal.
    """

    selector: dict
    intent: dict
    project: dict
    policy: dict
    scope: str
    task_path: str
    task_owner: ModuleType
    issuer: str
    manifest: dict
    profile: dict
    runtime_binding: dict
    enforcement_proof: dict | None
    verification_admission: object
    deadline: float
    clock: object
    observe: object
    original: object
    admission: object
    reserve_original: object
    current_broker: object
    start_original: object
    continue_original: object
    authorize_effect: object
    begin_delivery: object
    authorize_recovery: object = None


class BrokerWakeProvider:
    def __init__(self, host):
        require(type(host) is BrokerWakeHost, 'protected_provider_required',
                'Select the closed trusted Broker wake host.')
        self.host = replace(host, **{name: deepcopy(getattr(host, name)) for name in (
            'selector', 'intent', 'project', 'policy', 'manifest', 'profile', 'runtime_binding', 'enforcement_proof')})

    def _intent(self, filename):
        host = self.host
        require(_path(filename) == _path(host.selector['path']), 'wake_selector',
                'Select the exact file pinned by the protected host.')
        selector = _strict_json(_descriptor_bytes(host.selector, SELECTOR_BYTES))
        exact(selector, ('schema_version', 'kind', 'selection_id', 'operation_id', 'operation_sha256'))
        require(type(selector['schema_version']) is int and selector['schema_version'] == 1
                and selector['kind'] == 'curator-trusted-wake'
                and selector['operation_sha256'] == host.intent['sha256'],
                'wake_selector', 'This selection does not identify the reviewed wake intent.')
        for key in ('selection_id', 'operation_id'):
            _identifier(selector[key])
        intent = _strict_json(_descriptor_bytes(host.intent, 250000))
        exact(intent, INTENT_FIELDS)
        require(type(intent['schema_version']) is int and intent['schema_version'] == 1
                and all(intent[key] == selector[key] for key in ('selection_id', 'operation_id'))
                and intent['project_binding'] == host.project and intent['policy_binding'] == host.policy
                and intent['scope'] == host.scope,
                'wake_intent', 'Reviewed intent does not match current protected selection.')
        for key in ('reservation_id', 'job'):
            _identifier(intent[key])
        for key in ('obligation_digest', 'semantic_payload_sha256'):
            sha(intent[key])
        require(intent['owner_mode'] in (MODE, 'ordinary-v1') and intent['action'] == ACTION
                and intent['tool'] == TOOL and intent['automatic'] is True
                and intent['authorized_transition_kind'] in ('unchanged', 'manager-bootstrap', 'manager-reconnect'),
                'wake_route', 'Select the fixed automatic Task response route.')
        require(type(intent['claim_fence']) is dict and intent['claim_fence']
                and type(intent['owner_journal_ref']) is dict, 'wake_fence',
                'Select the original claim fence and exact owner journal reference.')
        exact(intent['owner_journal_ref'], ('path', 'sha256'))
        sha(intent['owner_journal_ref']['sha256'])
        return intent

    def _deadline(self):
        bound = self.host.deadline
        require(type(bound) in (int, float) and math.isfinite(bound) and time.monotonic() < bound,
                'native_deadline', 'The protected wake deadline is unavailable or expired.')

    def _root(self):
        selected = self.host.project
        exact(selected, ROOT_FIELDS)
        root = _path(selected['root'])
        git = _path(selected['git_common_dir'])
        executor = MacOSExecutor(home=root.parent)
        try:
            identity = executor.identity(root)
        except FileNotFoundError as exc:
            raise PolicyError('root_unavailable', 'The exact selected volume is unavailable.') from exc
        except OSError as exc:
            raise PolicyError('root_identity', 'The selected volume is an unsafe alias.') from exc
        require(identity == [selected['device'], selected['inode']] and git == root / '.git',
                'root_identity', 'Selected checkout or Git common directory differs.')
        try:
            require(executor.identity(git) == [selected['git_common_device'], selected['git_common_inode']],
                    'root_identity', 'Selected Git common directory identity changed.')
        except OSError as exc:
            raise PolicyError('root_identity', 'The selected Git common directory is unavailable.') from exc
        repository_id = 'git-' + digest([str(root), identity, str(git),
                                          [selected['git_common_device'], selected['git_common_inode']]])
        require(repository_id == selected['repository_id'], 'root_identity', 'Repository identity differs.')
        require(type(selected['branch']) is str and selected['branch'].startswith('refs/heads/')
                and type(selected['head_files']) is list and len(selected['head_files']) == 2
                and selected['head_files'][0]['path'] == '.git/HEAD',
                'wake_branch', 'Select one reviewed local symbolic branch.')
        head = _reference_bytes(root, selected['head_files'][0], 4096)
        require(head == f"ref: {selected['branch']}\n".encode(), 'wake_branch', 'The selected branch changed.')
        require(type(selected['head']) is str and re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', selected['head'])
                and selected['head_files'][1]['path'] == '.git/' + selected['branch'],
                'wake_branch', 'Select the exact committed local branch for this mode.')
        require(_reference_bytes(root, selected['head_files'][1], 4096) == (selected['head'] + '\n').encode(),
                'wake_branch', 'The selected Git head changed.')
        return root

    def _policy(self, root):
        selected = self.host.policy
        exact(selected, ('reference', 'sha256'))
        policy = validate_policy(_strict_json(_reference_bytes(root, selected['reference'])))
        require(digest(policy) == selected['sha256'], 'policy_changed', 'The active policy selection changed.')
        project = self.host.project
        require(policy['project']['coordination_root'] == str(root)
                and policy['project']['repository_id'] == project['repository_id']
                and project['branch'] in policy['branches'],
                'policy_changed', 'The active policy is bound to another checkout or branch.')
        return policy

    def _task(self, root, *, recovery=False):
        host = self.host
        owner = host.task_owner
        require(isinstance(owner, ModuleType) and callable(getattr(owner, 'validate_task_folder', None)),
                'task_owner_unavailable', 'The installed Task owner is unavailable.')
        parts = Path(host.task_path).parts
        require(len(parts) == 3 and parts[0] == 'Tasks' and parts[-1] == 'task.json',
                'task_changed', 'Select the exact canonical Task path.')
        snapshot = file_snapshot(root, host.task_path, 2000000)
        controller = RecoveryController(owner, (root / host.task_path).parent)
        if recovery:
            # The exact schema-2 transaction owner handles a temporarily
            # orphaned response. Validate the canonical bytes independently
            # before passing it the original transaction revision.
            raw = _reference_bytes(root, {'path': host.task_path, 'sha256': snapshot['sha256']}, 2000000)
            state = json.loads(raw)
            require(not owner.validate_state_shape(state, controller.folder, raw.decode('utf-8'))
                    and state['status'] == 'open', 'task_changed', 'The current recovery Task is invalid or paused.')
        else:
            gate = controller.read()
            require(not gate['paused'] and gate['status'] == 'open',
                    'execution_paused', 'The selected Task has paused or ended.')
            state = controller._state()
        require(file_snapshot(root, host.task_path, 2000000) == snapshot,
                'task_changed', 'Canonical Task changed during owner validation.')
        scope = state.get('orchestration') or {}
        require(scope.get('version') == 2, 'ordinary_writer_unavailable',
                'This noninteractive host does not observe an ordinary native collaboration writer.')
        require(state['schema_version'] == 2 and scope['native_protocol']['schema_version'] == 2
                and scope['controller_origin']['kind'] == 'curator',
                'wake_protocol', 'This route requires the selected retained Curator Fork protocol.')
        origin = scope['controller_origin']
        require(origin['coordination_root'] == str(root) and origin['repository_id'] == host.project['repository_id']
                and origin['policy'] == host.policy['reference'],
                'wake_protocol', 'The retained Task controller origin belongs to another project or policy.')
        info = {'path': host.task_path, 'sha256': snapshot['sha256'], 'task_id': state['task_id'],
                'revision': state['revision'], 'execution_id': scope['execution_id'], 'generation': scope['generation'],
                'assignment_id': scope['manager_id'], 'writer': scope['writer'], 'stage': scope['stage']}
        return info, state

    def _observe(self, intent, policy, *, runtime):
        observation = self.host.observe(deepcopy(intent), runtime)
        now = self.host.clock()
        require(type(observation) is dict and observation.get('runtime_current') is runtime
                and observation.get('branch') == self.host.project['branch'],
                'schedule_observation', 'Select current owner timing, branch and runtime evidence.')
        require(type(observation.get('evidence')) is list and all(
            type(ref) is dict and ref.get('root') == self.host.project['root'] for ref in observation['evidence']),
            'schedule_observation', 'Owner observations must belong to the exact reviewed root.')
        validate_observation(observation, policy=policy, now=now, cost=intent['authorized_cost'])
        fields = ('branch', 'pending_since', 'last_catch_up', 'last_dependency', 'usage',
                  'iterations', 'iteration_limit', 'runtime_current')
        return now, observation, due(policy, now=now, **{k: observation[k] for k in fields})

    def _original(self, intent, binding):
        readback = self.host.original(deepcopy(intent), deepcopy(binding))
        if readback is None:
            return None
        exact(readback, (*ORIGINAL_FIELDS, 'phase'))
        require(all(readback[k] == intent[k] for k in ORIGINAL_FIELDS)
                and readback['phase'] in ('pending', 'reserved', 'released', 'admitted', 'effect-pending', 'consumed'),
                'wake_fence', 'Original job, reservation, fence or journal is unavailable.')
        return readback

    def _verify_host(self, root, broker=None):
        host = self.host
        verify_manifest(host.manifest)
        sources = {str(Path(host.manifest['root']) / ref['path']) for ref in host.manifest['files']}
        required = {str(Path(__file__).resolve()), str(Path(host.task_owner.__file__).resolve()),
                    str(Path(__file__).with_name('curator_runtime_codex.py').resolve())}
        require(required <= sources, 'wake_source_unpinned', 'Trusted wake and Task closure are incomplete.')
        proof = host.verification_admission
        if proof is None:
            proof_gate(host.profile, host.manifest, host.runtime_binding, host.enforcement_proof)
        else:
            from curator_confinement import VerificationAdmission
            require(type(proof) is VerificationAdmission and proof.packet['scope_id'] == host.scope,
                    'verification_scope', 'This host lacks the independently reviewed synthetic scope.')
            proof.check(root, host.profile, host.manifest, host.runtime_binding, TOOL)
        if broker is not None:
            require(type(broker) is Broker and broker.owners.root == root and broker.owners.task is host.task_owner
                    and broker.policy_path == root / host.policy['reference']['path']
                    and broker.grants.issuer == host.issuer and broker.manifest == host.manifest
                    and broker.profile == host.profile and broker.runtime_binding == host.runtime_binding
                    and broker.enforcement_proof == host.enforcement_proof and broker.verification_admission is proof
                    and type(broker.pool) is ForkRuntimePool,
                    'wake_owner_changed', 'The current Broker differs from the exact selected host and Task owners.')

    def _active_lease(self, broker, intent, binding, state):
        scope = state['orchestration']
        pool = broker.pool
        require(scope['stage'] == 'active' and binding['assignment_id'] == intent['reservation_id']
                and pool.generation == binding['generation'] and pool.protocol == scope['native_protocol'],
                'effect_authorization_pending', 'The exact manager and writer are not currently active.')
        assignment = scope['assignments'][binding['assignment_id']]
        loaded = broker.native.loaded_actor(assignment)
        lease = pool._loaded(binding['assignment_id'])
        adapter = lease.adapter
        require(assignment['state'] == 'active' and assignment['function'] == 'manager'
                and assignment['native_id'] == binding['writer'] and assignment['settings'] == scope['settings']
                and assignment['role_reads'] and not loaded['released'] and loaded['actor'] == lease.actor
                and type(adapter) is ForkCodexAdapter and adapter.registry is pool.registry and adapter.native is broker.native
                and adapter.authority.registry is pool.registry and adapter.actor_binding == lease.actor
                and adapter.selected_protocol == pool.protocol and lease.generation == pool.generation
                and lease.creation == assignment['native_receipt'] and lease.readiness is not None
                and not adapter.closed_admission,
                'effect_authorization_pending', 'Current role, settings, runtime or input acknowledgement is unproved.')
        acknowledged = pool.resolve(lease.readiness['handle'], ('role_acknowledgement',),
            reservation=lease.reservation, actor=binding['writer'], epoch=lease.epoch,
            operation_id=assignment['role_reads']['operation_id'])
        require(acknowledged == assignment['role_reads'] and acknowledged['facts']['reads'] == lease.reads,
                'effect_authorization_pending', 'The current pool role receipt must match the canonical Task and inputs.')
        role = assignment['role']
        origin = scope['controller_origin']
        refs = [*assignment['context'], origin['charter'], origin['policy'],
                {'path': role['agents_path'], 'sha256': role['agents_sha256']},
                {'path': role['role_path'], 'sha256': role['role_sha256']}]
        for ref in refs:
            # Native Task references can carry owner-specific labels.
            _reference_bytes(broker.owners.root, {k: ref[k] for k in ('path', 'sha256')})
        return lease

    def _transition(self, intent, proof, binding, state, root):
        exact(proof, ('kind', 'before', 'event_ids'))
        start = intent['starting_task_binding']
        exact(start, (*TASK_FIELDS, 'writer', 'stage'))
        kind = intent['authorized_transition_kind']
        require(proof['kind'] == kind, 'wake_transition', 'The owner transition is outside the launch intent.')
        if kind == 'unchanged':
            require(start == binding and proof['before'] is None and proof['event_ids'] == [],
                    'wake_transition', 'Original unchanged writer and Task binding no longer match.')
            return
        require(start['path'] == binding['path'] and start['task_id'] == binding['task_id']
                and type(proof['before']) is dict and proof['before'].get('sha256') == start['sha256'],
                'wake_transition', 'Pre-transition Task bytes are unavailable.')
        before = json.loads(_reference_bytes(root, proof['before'], 2000000))
        prior = before['orchestration']
        current = state['orchestration']
        require(before['task_id'] == start['task_id'] and before['revision'] == start['revision']
                and all(prior[k] == start[m] for k, m in (('stage', 'stage'), ('writer', 'writer'),
                    ('execution_id', 'execution_id'), ('generation', 'generation'), ('manager_id', 'assignment_id')))
                and prior['version'] == current['version'] and prior['native_protocol'] == current['native_protocol']
                and prior['controller_origin'] == current['controller_origin']
                and all(before[key] == state[key] for key in ('description', 'definition_of_done'))
                and self.host.task_owner.orch.task_digest(state) == current['task_digest'],
                'wake_transition', 'Predecessor Task or protected intent changed.')
        events = current['events'][len(prior['events']):]
        require(current['events'][:len(prior['events'])] == prior['events']
                and [row['event_id'] for row in events] == proof['event_ids']
                and [row['revision'] for row in events] == list(range(start['revision'] + 1, binding['revision'] + 1))
                and all(row['data']['assignment_id'] == binding['assignment_id'] for row in events),
                'wake_transition', 'Canonical owner events do not show this exact handoff.')
        kinds = [row['kind'] for row in events]
        if kind == 'manager-bootstrap':
            require(start['stage'] == 'unassigned' and start['generation'] == 0 and binding['generation'] == 1
                    and kinds == ['manager.reserve', 'manager.receipt', 'manager.activate']
                    and len({row['actor'] for row in events}) == 1 and events[0]['actor'] != binding['writer'],
                    'wake_transition', 'Complete original bootstrap, receipt and activation are required.')
        else:
            require(start['stage'] == 'active' and all(start[k] == binding[k] for k in
                    ('execution_id', 'generation', 'assignment_id', 'writer'))
                    and kinds == ['manager.reconnect'] and events[0]['actor'] == binding['writer']
                    and events[0]['data']['receipt']['kind'] == 'resume'
                    and events[0]['data']['release_receipt'] is not None,
                    'wake_transition', 'An exact old release and same-ID manager reconnect are required.')

    def _effect(self, intent, root, policy, broker, binding, state, lease, selection):
        require(selection is not None, 'effect_authorization_pending', 'Current writer and issuer must authorize this effect.')
        exact(selection, ('effect', 'sha256'))
        effect = deepcopy(selection['effect'])
        bounded(effect)
        exact(effect, EFFECT_FIELDS)
        require(type(effect['schema_version']) is int and effect['schema_version'] == 1
                and digest(effect) == selection['sha256'] and effect['intent_sha256'] == self.host.intent['sha256']
                and all(effect[k] == intent[k] for k in (*ORIGINAL_FIELDS[:2], *ORIGINAL_FIELDS[3:],
                    'action', 'tool', 'automatic'))
                and effect['current_task_binding'] == binding and effect['actual_writer'] == binding['writer']
                and effect['actual_native_binding'] == lease.actor,
                'effect_authorization_pending', 'Effect authorization does not match the original operation and current owner.')
        self._transition(intent, effect['transition_proof'], binding, state, root)
        grant = effect['current_policy_and_grant']
        exact(grant, ('issuer', 'issued_at', 'expires_at', 'policy_sha256', 'entitlement_sha256'))
        now = moment(self.host.clock())
        issued = moment(grant['issued_at'])
        require(grant['issuer'] == self.host.issuer and grant['policy_sha256'] == digest(policy)
                and 0 <= (now - issued).total_seconds() <= 60 and now < moment(grant['expires_at']),
                'effect_authorization_pending', 'The exact current issuer selection is stale.')
        request = effect['request']
        exact(request, ('operation_id', 'payload_sha256', 'payload'))
        require(request['operation_id'] == intent['operation_id']
                and request['payload_sha256'] == digest(request['payload']) == intent['semantic_payload_sha256']
                and type(request['payload']) is dict
                and not set(request['payload']) & {'actor', 'execution_id', 'generation', 'status_after'},
                'wake_request', 'The selected nonterminal Task response payload or transport-owned fields differ.')
        selected = effect['owner_selection']
        exact(selected, ('broker', 'delivery'))
        accepted = selected['broker']
        exact(accepted, ('tool', 'actor', 'payload_sha256', 'operation', 'automatic', 'observation',
                         'entitlement', 'task', 'targets', 'sources', 'owner', 'owner_state',
                         'post_paths', 'bootstrap_actor'))
        operation = accepted['operation']
        require(accepted['actor'] == binding['writer'] and accepted['task'] == {k: binding[k] for k in TASK_FIELDS}
                and accepted['payload_sha256'] == request['payload_sha256'] == operation.get('payload_sha256')
                and accepted['tool'] == TOOL and accepted['automatic'] is True and accepted['owner'] == 'task'
                and operation.get('automatic') is True and operation.get('cost') == intent['authorized_cost']
                and operation.get('class') == 'governance' and operation.get('tools') == [TOOL]
                and operation.get('network') == [] and operation.get('branch') == self.host.project['branch']
                and operation.get('paths') == [binding['path']] and accepted['targets'] == []
                and accepted['post_paths'] in ([], [binding['path']])
                and accepted['owner_state'].get('journal') in (None, intent['owner_journal_ref'])
                and digest(accepted['entitlement']) == grant['entitlement_sha256'],
                'wake_scope', 'The exact Task owner, cost and local effect scope must match the reviewed intent.')
        observation = accepted['observation']
        require(type(observation) is dict and observation.get('policy_sha256') == digest(policy),
                'policy_changed', 'Selected owner proof does not bind the current policy.')
        evaluated = evaluate_operation(policy, accepted['entitlement'], operation,
            {**observation, 'now': now.isoformat()}, verification=broker.verification_admission is not None)
        require(evaluated['allowed'], evaluated['code'], 'The protected owner effect did not pass current policy.')
        return effect

    def _receipt(self, broker, intent, record, root, lease):
        require(record is not None and record['state'] == 'consumed', 'owner_recovery_pending',
                'The exact durable owner effect is not yet confirmed.')
        grant = record['grant']
        validate_bindings(grant)
        raw = record['receipt']
        task = raw['task']
        require(raw['state'] == 'owner_completed' and raw['operation_id'] == intent['operation_id']
                and raw['owner'] == grant['owner'] == 'task' and grant['issuer'] == self.host.issuer
                and grant['scope']['project_id'] == self._policy(root)['project']['id']
                and grant['scope']['repository_id'] == self.host.project['repository_id']
                and grant['scope']['branch'] == self.host.project['branch']
                and grant['policy_sha256'] == self.host.policy['sha256']
                and grant['trusted_manifest_sha256'] == digest(self.host.manifest)
                and grant['profile_sha256'] == digest(self.host.profile)
                and grant['call'].get('actor') == lease.actor
                and grant['payload_sha256'] == intent['semantic_payload_sha256']
                and grant['scope']['cost'] == intent['authorized_cost'] and grant['operation'] == TOOL
                and task['path'] == self.host.task_path == grant['task']['path']
                and task['revision'] == grant['task']['revision'] + 1 and task['task_id'] == grant['task']['task_id']
                and grant['task']['assignment_id'] == intent['reservation_id'],
                'owner_recovery_pending', 'Durable result belongs to another owner operation.')
        owner_path = intent['operation_id'] + '-owner-' + grant['nonce'] + '.json'
        actual = _strict_json(read_exact(broker.grants.directory, owner_path))
        owner_result = broker.owners.outcome(TOOL, actual) == 'completed'
        reconciled = actual.get('status') == 'transaction_reconciled' and actual.get('mutated') is True
        require(digest(actual) == raw['result_sha256'] and (owner_result or reconciled)
                and actual['task_id'] == task['task_id'] and actual['revision_after'] == task['revision']
                and actual['revision_before'] == grant['task']['revision'],
                'owner_recovery_pending', 'Actual owner result does not match the original receipt.')
        post = record['post_state']
        require(task['path'] in post and Path(actual['response_path']).relative_to(root).as_posix() in post
                and post == broker._post_state(post),
                'owner_state_changed', 'The observed owner post-state changed. Preserve current files.')
        return {'operation_id': raw['operation_id'], 'owner': 'task', 'state': raw['state'],
                'result_sha256': raw['result_sha256'], 'task': {'task_id': task['task_id'], 'revision': task['revision']}}

    def _run(self, intent):
        self._deadline()
        host = self.host
        root = self._root()
        policy = self._policy(root)
        if not policy['schedule']['enabled']:
            return _outcome('idle', 'schedule_disabled', intent)
        require(not inspect_policy(policy)['missing'] and policy['autonomous_write'] and TOOL in policy['tools']
                and moment(host.clock()) < moment(policy['accepted_policy']['expires_at']),
                'wake_policy_unavailable', 'The exact active policy must select this automatic owner route.')
        require(intent['owner_mode'] == MODE, 'ordinary_writer_unavailable',
                'The noninteractive provider does not observe the ordinary writer.')
        binding, state = self._task(root)
        exact(intent['starting_task_binding'], (*TASK_FIELDS, 'writer', 'stage'))
        require(intent['starting_task_binding']['path'] == binding['path']
                and intent['starting_task_binding']['task_id'] == binding['task_id'],
                'task_changed', 'Original work belongs to another Task.')
        original = self._original(intent, binding)
        if original is None:
            return _outcome('idle', 'no_pending_work', intent)
        _reference_bytes(root, intent['owner_journal_ref'])
        self._verify_host(root)
        if original['phase'] == 'pending':
            require(binding == intent['starting_task_binding'], 'task_changed',
                    'A new load requires the exact reviewed initial Task binding.')
        if original['phase'] in ('effect-pending', 'consumed'):
            broker = host.current_broker(deepcopy(intent))
            require(broker is not None, 'cold_host_recovery_unavailable', 'Reopen the original protected runtime and lease.')
            self._verify_host(root, broker)
            record = broker.grants.inspect(intent['operation_id'])
            if record is not None and record['state'] == 'consumed':
                original_lease = broker.pool.leases.get(intent['reservation_id'])
                require(original_lease is not None and original_lease.actor is not None
                        and broker.pool.registry.current.get(binding['writer']) == original_lease.actor,
                        'cold_host_recovery_unavailable', 'The exact original lease is unavailable for receipt recovery.')
                lease = self._active_lease(broker, intent, binding, state)
                return _outcome('completed', 'owner_completed', intent, self._receipt(broker, intent, record, root, lease))
            raise PolicyError('owner_recovery_pending', 'Reconcile the original owner journal before another callback.')
        _, _, decision = self._observe(intent, policy, runtime=False)
        if decision['state'] != 'unavailable':
            return _outcome('idle' if decision['state'] == 'idle' else 'pending',
                            next(iter(decision['reasons']), 'nothing_due'), intent)
        require(callable(host.admission), 'admission_unavailable', 'The exact protected admission guard is unavailable.')
        with host.admission(deepcopy(intent)):
            self._deadline()
            require(self._root() == root and self._policy(root) == policy, 'policy_changed', 'Project or policy changed before launch.')
            guarded_binding, _ = self._task(root)
            require(guarded_binding == binding and self._original(intent, binding) == original,
                    'task_changed', 'Current Task or original reservation changed before launch.')
            _, observed, decision = self._observe(intent, policy, runtime=False)
            require(decision['state'] == 'unavailable', 'schedule_changed', 'The original wake is no longer due.')
            fresh = original['phase'] == 'pending'
            resumable = original['phase'] == 'released'
            broker = host.current_broker(deepcopy(intent))
            require(fresh or broker is not None, 'cold_host_recovery_unavailable',
                    'The exact prior reservation has no current protected registry.')
            if broker is not None:
                self._verify_host(root, broker)
                existing = broker.grants.inspect(intent['operation_id'])
                require(existing is None, 'owner_recovery_pending', 'The original effect already has a durable grant.')
                lease = broker.pool.leases.get(intent['reservation_id'])
                require(fresh or lease is not None, 'cold_host_recovery_unavailable', 'The original lease is missing.')
                if fresh:
                    require(lease is None, 'wake_fence', 'The claimed fresh runtime already has an original lease.')
                if resumable:
                    require(lease.state == 'released' and lease.creation is not None
                            and lease.actor['thread_id'] not in broker.pool.registry.current,
                            'cold_host_recovery_unavailable', 'The prior native load is not authoritatively released.')
            if fresh or resumable:
                capacity = policy['bounds']['concurrent_agents']
                requested = intent['authorized_cost']['concurrent_agents']
                require(requested >= 1 and observed['usage']['concurrent_agents'] + requested <= capacity,
                        'capacity_unavailable', 'A new load needs current cost and capacity.')
                require(callable(host.reserve_original), 'admission_unavailable', 'The original slot owner is unavailable.')
                host.reserve_original(deepcopy(intent), deepcopy(observed))
                admitted_binding, _ = self._task(root)
                reserved = self._original(intent, admitted_binding)
                require(reserved is not None and reserved['phase'] == 'reserved',
                        'admission_unavailable', 'The owner has not observed the original durable reservation.')
                _, _, due_again = self._observe(intent, policy, runtime=False)
                require(due_again['state'] == 'unavailable', 'schedule_changed',
                        'The cost or cadence changed before the original load.')
                self._verify_host(root, broker)
                if broker is None:
                    require(fresh and callable(host.start_original), 'admission_unavailable', 'Fresh protected runtime owner is unavailable.')
                    broker = host.start_original(deepcopy(intent))
                else:
                    require(callable(host.continue_original), 'admission_unavailable', 'Same-owner runtime continuation is unavailable.')
                    host.continue_original(deepcopy(intent), broker)
            require(broker is not None, 'runtime_unavailable', 'The protected runtime owner is unavailable.')
            self._verify_host(root, broker)
            current, state = self._task(root)
            lease = self._active_lease(broker, intent, current, state)
            live_claim = self._original(intent, current)
            require(live_claim is not None and live_claim['phase'] in ('reserved', 'admitted'),
                    'wake_fence', 'The original live claim changed before effect authorization.')
            _, _, live_due = self._observe(intent, policy, runtime=True)
            require(live_due['dispatch'], 'schedule_changed', 'Current cadence and usage hold the original wake.')
            selection = host.authorize_effect(deepcopy(intent), deepcopy(current), deepcopy(lease.actor))
            effect = self._effect(intent, root, policy, broker, current, state, lease, selection)
            return self._drive(intent, root, policy, broker, lease, effect)

    def _recover_effect(self, intent, root, policy, broker, lease, context, error):
        """Reopen the same owner transaction from its original live callback."""
        host = self.host
        op = intent['operation_id']
        if not error.recovery_required or not callable(host.authorize_recovery):
            raise PolicyError('owner_recovery_pending', 'The current owner must reconcile the original transaction.') from error
        transaction = error.details.get('operation_id')
        require(type(transaction) is str and re.fullmatch(r'TXN-[0-9a-f]{32}', transaction) is not None,
                'owner_recovery_pending', 'The original Task transaction identity is unavailable.')
        self._deadline()
        require(self._root() == root and self._policy(root) == policy,
                'policy_changed', 'The exact owner policy changed before recovery.')
        binding, state = self._task(root, recovery=True)
        require(self._active_lease(broker, intent, binding, state) is lease
                and broker.native.require_current(broker.pool.protocol, binding['writer'], context.binding()) is context,
                'owner_recovery_pending', 'Recovery requires the same still-live verified callback and writer.')
        original = self._original(intent, binding)
        require(original is not None, 'wake_fence', 'Original operation scope was lost.')
        with broker._lock:
            record = broker.grants.inspect(op)
            require(record is not None and record['state'] in ('dispatching', 'owner-partial'),
                    'owner_recovery_pending', 'No original Task grant is eligible for repair.')
            grant = record['grant']
            validate_bindings(grant)
            require(grant['call'] == context.binding() and grant['actor'] == binding['writer']
                    and grant['task']['task_id'] == binding['task_id']
                    and grant['task']['generation'] == binding['generation']
                    and grant['task']['execution_id'] == binding['execution_id']
                    and grant['operation'] == TOOL and grant['issuer'] == host.issuer
                    and grant['payload_sha256'] == intent['semantic_payload_sha256'],
                    'owner_recovery_pending', 'Recovery cannot change the original grant, writer or scope.')
            chosen = host.authorize_recovery(deepcopy(intent), transaction, deepcopy(binding))
            require(chosen is not None, 'owner_recovery_pending', 'Fresh protected recovery authority is unavailable.')
            exact(chosen, ('selection', 'sha256'))
            selected = chosen['selection']
            exact(selected, ('issuer', 'expires_at', 'operation_id', 'intent_sha256', 'current_task_binding',
                             'original_grant_sha256', 'journal'))
            require(digest(selected) == chosen['sha256'] and selected['issuer'] == host.issuer
                    and selected['operation_id'] == op and selected['intent_sha256'] == host.intent['sha256']
                    and selected['current_task_binding'] == binding and selected['original_grant_sha256'] == digest(grant)
                    and moment(host.clock()) < moment(selected['expires_at'])
                    and selected['journal'].get('path') == f'Tasks/.tmp/{transaction}.json',
                    'owner_recovery_pending', 'Exact original journal and current recovery authority do not match.')
            raw = _reference_bytes(root, selected['journal'], 2000000)
            pending = json.loads(raw)
            before = grant['task']['revision']
            require(pending['schema_version'] == 2 and pending['kind'] == 'response_transaction'
                    and pending['command'] == 'record-response' and pending['operation_id'] == transaction
                    and pending['task_id'] == binding['task_id'] and pending['expected_revision'] == before
                    and pending['planned_state']['revision'] == before + 1
                    and pending['pre_state_sha256'] == grant['task']['sha256']
                    and pending['actor'] == binding['writer'] and pending['generation'] == binding['generation']
                    and pending['execution_id'] == binding['execution_id']
                    and binding['sha256'] in (pending['pre_state_sha256'], pending['post_state_sha256']),
                    'owner_recovery_pending', 'The exact transaction pre/post state or original revision changed.')
            recovery_payload = {'repair_type': 'transaction', 'operation_id': transaction, 'actor': binding['writer'],
                                'generation': binding['generation'], 'execution_id': binding['execution_id']}
            try:
                result = host.task_owner.command_reconcile(root, root / 'Tasks', binding['task_id'], before, recovery_payload)
            except host.task_owner.TaskError as exc:
                raise PolicyError('owner_recovery_pending', 'The original Task owner has not confirmed its transaction.') from exc
            require(result['status'] == 'transaction_reconciled' and result['mutated'] is True
                    and result['revision_before'] == before and result['revision_after'] == before + 1,
                    'owner_recovery_pending', 'The original Task owner did not observe a completed effect.')
            reopened, _ = self._task(root)
            task_path = Path(binding['path'])
            response = (task_path.parent / pending['response_path']).as_posix()
            receipt_path = Path(result['reconciliation_receipt']).relative_to(root).as_posix()
            post = broker._post_state([reopened['path'], response, receipt_path])
            require(post[response] == pending['response_sha256'] and post[receipt_path] is not None
                    and reopened['sha256'] == pending['post_state_sha256'],
                    'owner_recovery_pending', 'Reopened Task, response or reconciliation receipt changed.')
            owner_result = {**result, 'response_path': str(root / response)}
            owner_name = op + '-owner-' + grant['nonce'] + '.json'
            with parent_descriptor(broker.grants.directory, owner_name) as (parent, name):
                fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=parent)
                with os.fdopen(fd, 'wb') as stream:
                    stream.write(canonical(owner_result))
                    stream.flush()
                    os.fsync(stream.fileno())
                os.fsync(parent)
            receipt = {'operation_id': op, 'owner': 'task', 'result_sha256': digest(owner_result), 'state': 'owner_completed',
                       'task': {'task_id': reopened['task_id'], 'path': reopened['path'], 'revision': reopened['revision']}}
            broker.grants.reconciled(op, grant, receipt, post)
            return receipt

    def _drive(self, intent, root, policy, broker, lease, effect):
        op = intent['operation_id']
        selected = effect['owner_selection']
        delivery = selected['delivery']
        exact(delivery, ('operation_id', 'text', 'artifact_sha256s'))
        _identifier(delivery['operation_id'])
        require(delivery['operation_id'] != op and type(delivery['text']) is str
                and 0 < len(delivery['text']) <= 20000 and type(delivery['artifact_sha256s']) is list
                and 0 < len(delivery['artifact_sha256s']) <= 100,
                'wake_delivery', 'Select one bounded original input delivery separate from the effect.')
        for artifact in delivery['artifact_sha256s']:
            sha(artifact)
            require(artifact in delivery['text'], 'wake_delivery',
                    'The bounded scheduled input omits an exact selected artifact digest.')

        def apply(context, arguments):
            self._deadline()
            require(self._root() == root and self._policy(root) == policy, 'policy_changed',
                    'Exact root or policy changed before owner dispatch.')
            current, state = self._task(root)
            require(self._active_lease(broker, intent, current, state) is lease,
                    'effect_authorization_pending', 'Current actor lease changed before owner dispatch.')
            original = self._original(intent, current)
            require(original is not None and original['phase'] == 'effect-pending',
                    'wake_fence', 'The original pending effect and delivery intent must precede the callback.')
            self._effect(intent, root, policy, broker, current, state, lease, {'effect': effect, 'sha256': digest(effect)})
            now, observation, decision = self._observe(intent, policy, runtime=True)
            require(decision['dispatch'], 'schedule_changed', 'Current protected budget or cadence holds dispatch.')
            app = Application(broker, policy_path=broker.policy_path, accepted_operations={op: selected['broker']},
                              task_owner=broker.owners.task, task_folder=(root / self.host.task_path).parent)
            try:
                return app.tick(ACTION, arguments, context=context, observation=observation, now=now)
            except self.host.task_owner.TaskError as error:
                receipt = self._recover_effect(intent, root, policy, broker, lease, context, error)
                return {'schedule': decision, 'outcome': receipt}

        adapter = lease.adapter
        with broker._lock:
            require(op not in broker.accepted and broker.grants.inspect(op) is None,
                    'owner_recovery_pending', 'An original accepted operation already needs owner reconciliation.')
            previous = adapter.dispatch
            require(previous == broker.dispatch_verified, 'wake_callback',
                    'The prior stock dispatcher must deny an operation after its accepted entry is removed.')
            dispatch = bind_broker_dispatch(adapter, previous, effect, apply, deadline=self.host.deadline)
            adapter.dispatch = dispatch
            owned_selection = deepcopy(selected['broker'])
            broker.accepted[op] = owned_selection
        try:
            self._deadline()
            _, _, live_due = self._observe(intent, policy, runtime=True)
            require(live_due['dispatch'], 'schedule_changed', 'Current cadence and usage hold the original delivery.')
            require(callable(self.host.begin_delivery), 'admission_unavailable',
                    'Original effect and delivery intent must be durable before the turn.')
            self.host.begin_delivery(deepcopy(intent), deepcopy(effect['current_task_binding']), deepcopy(delivery))
            current = self._original(intent, effect['current_task_binding'])
            require(current is not None and current['phase'] == 'effect-pending',
                    'admission_unavailable', 'The existing owner has not recorded the original pending effect.')
            permitted = broker.pool.deliver(lease.reservation, delivery['operation_id'],
                                           delivery['text'], delivery['artifact_sha256s'])
            verified = broker.pool.resolve(permitted['handle'], ('input_delivery',), reservation=lease.reservation,
                                           actor=lease.actor['thread_id'], epoch=lease.epoch,
                                           operation_id=delivery['operation_id'])
            require(verified['facts']['artifact_sha256s'] == delivery['artifact_sha256s'],
                    'wake_delivery', 'Observed native delivery does not match the exact input selection.')
            dispatch.turn_id = verified['facts']['turn_id']
            while not dispatch.attempted:
                self._deadline()
                adapter.pump(max(0, min(0.2, self.host.deadline - time.monotonic())))
        finally:
            dispatch.active = False
            with broker._lock:
                if broker.accepted.get(op) is owned_selection:
                    del broker.accepted[op]
                if adapter.dispatch is dispatch:
                    adapter.dispatch = previous
        record = broker.grants.inspect(op)
        if dispatch.result is not None and record is not None and record['state'] == 'consumed':
            result = self._receipt(broker, intent, record, root, lease)
            require(dispatch.result['outcome']['result_sha256'] == result['result_sha256'],
                    'owner_recovery_pending', 'Current callback differs from the reopened durable receipt.')
            return _outcome('completed', 'owner_completed', intent, result)
        raise PolicyError(dispatch.error or 'effect_pending', 'The original effect has no verified completion.')

    def wake(self, selector):
        intent = None
        try:
            intent = self._intent(selector)
            return self._run(intent)
        except PolicyError as exc:
            code = exc.code
            if type(code) is not str or re.fullmatch(r'[a-z][a-z0-9_]{0,63}', code) is None:
                code = 'wake_held'
            return _outcome(RESULT_CODES.get(code, 'blocked'), code, intent)
        except OSError:
            return _outcome('unavailable', 'owner_input_unavailable', intent)
        except (TypeError, KeyError, ValueError, AttributeError, RecursionError):
            return _outcome('blocked', 'wake_input_invalid', intent)
        except Exception:
            # The protected entry may report owner failure, never its raw
            # diagnostics or a replacement reservation.
            return _outcome('pending', 'wake_owner_failed', intent)


class _WakeDispatch:
    def __init__(self, adapter, previous, effect, apply, deadline):
        self.adapter, self.previous = adapter, previous
        self.request = deepcopy(effect['request'])
        self.actor = deepcopy(effect['actual_native_binding'])
        self.apply, self.deadline = apply, deadline
        self.active, self.attempted = True, False
        self.result = self.error = self.turn_id = None

    def __call__(self, context, arguments):
        if type(arguments) is not dict or arguments.get('operation_id') != self.request['operation_id']:
            return self.previous(context, arguments)
        try:
            require(self.active and not self.attempted and time.monotonic() < self.deadline,
                    'effect_pending', 'The selected scoped callback is not available.')
            self.attempted = True
            native = self.adapter.native
            require(type(context) is native.VerifiedCallContextV2 and context._transport is self.adapter.authority
                    and context.actor == self.actor and self.adapter.actor_binding == self.actor
                    and self.turn_id is not None and context.turn_id == self.turn_id
                    and WIRE_TO_TOOL.get(context.tool) == TOOL,
                    'wake_callback', 'The scheduled operation needs its own observed current callback.')
            require(native.require_current(self.adapter.selected_protocol, self.actor['thread_id'], context.binding()) is context,
                    'wake_callback', 'The original live transport context is unavailable.')
            wire = context.locator['frame']['params']
            require(wire['arguments'] == arguments == self.request and wire['callId'] == context.call_id
                    and wire['tool'] == context.tool and digest(arguments['payload']) == arguments['payload_sha256'],
                    'wake_callback', 'Actual wire arguments differ from the exact authorized payload.')
            self.result = self.apply(context, arguments)
            return self.result
        except (PolicyError, self.adapter.native.NativeError) as exc:
            self.error = getattr(exc, 'code', 'wake_callback')
            raise


def bind_broker_dispatch(adapter, previous_dispatch, pending_effect, apply, *, deadline):
    """Route exactly the pending effect at the verified adapter callback seam."""
    require(type(adapter) is ForkCodexAdapter and callable(previous_dispatch) and callable(apply),
            'wake_callback', 'Use the actual current Fork adapter and existing protected dispatch.')
    return _WakeDispatch(adapter, previous_dispatch, pending_effect, apply, deadline)


def make_broker_wake_provider(host_bundle):
    """Construct the fixed provider without opening selection or runtime state."""
    return BrokerWakeProvider(host_bundle)


def main(argv=None, *, provider=None):
    arguments = sys.argv[1:] if argv is None else argv
    if len(arguments) != 3 or tuple(arguments[:2]) != ('tick', '--selection'):
        result = _outcome('blocked', 'wake_arguments')
    elif type(provider) is not BrokerWakeProvider:
        result = _outcome('unavailable', 'protected_provider_required')
    else:
        result = provider.wake(arguments[2])
    print(json.dumps(result, sort_keys=True, separators=(',', ':')))
    return 0 if result['state'] in ('idle', 'completed') else 1


if __name__ == '__main__':
    raise SystemExit(main())
