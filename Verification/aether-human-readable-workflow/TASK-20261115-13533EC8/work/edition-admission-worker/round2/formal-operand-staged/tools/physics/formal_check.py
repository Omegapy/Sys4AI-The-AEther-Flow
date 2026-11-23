"""Versioned native formal evidence. Read APIs are pure and never run a compiler.

Producer functions below use the existing admitted native execution owner. Stored
statements, logical checking and attributable scientific/model reviews are separate.
Candidate stdout is diagnostic data; structural exports come from the frozen tool.
"""
from __future__ import annotations
import hashlib
import copy
from collections.abc import Mapping
from contextlib import contextmanager
import json
import os
import re
import stat
from contextvars import ContextVar
from pathlib import Path
from types import FunctionType
from source_records import (ROOT, RecordError, require, reference, load_json, sha,
                            local_path, admitted_scope, retained_scope)
import records_v2 as records
from retained_evidence import PRE_CLEANUP_RUNNER, PREVIOUS_FORMAL_READER, retained_source

SCHEMA_PATH='tools/physics/schema/formal-runtime-v1.json'
SCHEMA_SHA256='8822fc501eccbd7db18b3cd09f0431c1ac7e9dec414d7a86d403b2e778bf5b1e'
EXPORTER_PATH='aether-flow-ontology/lean/Tools/Export.lean'
ALLOWED_AXIOMS={'propext','Classical.choice','Quot.sound'}
OBJECT_VIEW_BYTES=128 << 20
RAW_LINE_BYTES=8 << 20
RAW_DECLARATIONS=50000
_execution_stack=ContextVar('formal_execution_stack',default=())
_retained_proof=ContextVar('retained_formal_proof',default=None)
_retained_transition_profile=ContextVar('retained_formal_transition_profile',default=None)
_FORMAL_SOURCE_SHA256=sha(__file__)

# The actual transition is released as a verified artifact of the selected
# technical qualification. The scientific packages and old sources are fixed.
RETAINED_TASK='Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
RETAINED_EXECUTION='EXEC-LEAN-TYPST-20261010'
RETAINED_TECHNICAL='NATIVE-CUTOVER-QUALIFICATION'
RETAINED_ASSIGNMENT='G6-NATIVE-CUTOVER-QUALIFICATION-WORKER'
RETAINED_RESULT='G6-RESULT-NATIVE-CUTOVER-QUALIFICATION-R2'
RETAINED_ARTIFACT='G6-NATIVE-CUTOVER-FORMAL-TRANSITION-R2'
_RETAINED_ARTIFACT_SHA256='e3a31a3033447e289e9893482a8880824b6d57d8809f41641e4c66696c732010'
RETAINED_EVIDENCE='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/retired-tex-source-qualification/'
RETAINED_INVENTORY={'path': RETAINED_EVIDENCE+'final-foundations-retained-formal-inventory.json',
                    'sha256':'cb3b7699a44353a6a14d7b3a352601b77094934d978acef23cb4ebb5f0bb3562'}
_RETAINED_SOURCE_RECORDS = {
    'path': 'tools/physics/source_records.py',
    'sha256': 'd89722e132af19cd60dd78d1c8aa8bb83d5f664635a2d5cdeffedebd3704c538',
}
_RETAINED_ROOT = Path('/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow')
_POLICY_HEADER = '(version 1)(deny default)(deny file-link file-clone)(allow sysctl-read)'
_POLICY_STRING = re.compile(r'"(?:\\.|[^"\\])*"')


def _live_code():
    from run_confined import native_ref,_RUNNER_SOURCE_SHA256
    paths=('tools/physics/run_confined.py','tools/physics/formal_check.py')
    versions=[native_ref(ROOT/path) for path in paths]
    require([r['sha256'] for r in versions]==[_RUNNER_SOURCE_SHA256,_FORMAL_SOURCE_SHA256],
            'formal_retained_edition')
    return versions


def _retained_task():
    from source_records import task_provider
    provider=task_provider()
    folder=(ROOT/RETAINED_TASK).parent
    state, raw=provider.read_task_json(folder)
    require(not provider.validate_state_shape(state,folder,raw),'formal_retained_task')
    o=state['orchestration']
    require(state['task_id']=='TASK-20261010-66C3AADA' and o['execution_id']==RETAINED_EXECUTION
            and o['version']==1 and o['generation']==6 and o['writer']=='/root/migration_manager_g6',
            'formal_retained_task')
    return provider,state,folder


def _transition_identity(snapshot=None):
    provider,state,folder=_retained_task() if snapshot is None else snapshot
    leaf,result,verification=_mechanism_result(provider,state,folder,RETAINED_TECHNICAL,
        RETAINED_RESULT,RETAINED_ASSIGNMENT,RETAINED_ARTIFACT)
    require(leaf['sha256']==_RETAINED_ARTIFACT_SHA256,'formal_retained_owner')
    return leaf,records.identity((result,verification))


_MECHANISM_INVENTORIES = {'655819c008e06274dd3b13b06ff5cbd895d6a7f6b66a52629f4b3b0561b56fc4': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/foundations-decomposition-target-adoption-r1809/native-mechanisms.json', 'sha256': '42014e47f26dc647c413696a0348efb3ce7831270189d32a25254d2650a15f02'}, 'a342f1bb20b9cdd561b0bb635dac9c1c935af770e53e4fa1aa8b2335271a38ab': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/foundations-logic-target-adoption-r1726-v2/native-mechanisms.json', 'sha256': '1f4660218f41f62b0ebb46c4667673721ac003fe001344c674a3d3596987cc03'}, 'df771d7f6614bc88d04597ad68816d77043353f07938c3073db6d9f1426164bc': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/foundations-logic-target-adoption-r1726-v2/native-mechanisms.json', 'sha256': '1f4660218f41f62b0ebb46c4667673721ac003fe001344c674a3d3596987cc03'}, 'cd1e9e52a0b6f8d185e19162d8ee6e29bd5924fc67c353933d46bc759bee6b26': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/foundations-ordered-projector-target-adoption-r1772/native-mechanisms.json', 'sha256': '5e61b89654637a51851f8e7d82476955e3bf95c9ad67cd6845f6fe8385584bd1'}}
_MECHANISM_PREVIOUS_ADAPTER = {'path': 'tools/physics/formal_check.py', 'sha256': 'd58fa19222a1586b09fc0dea915c07f5ed1f37f90aaf2f1d1cfbcc2de8abf43e'}
_MECHANISM_ADAPTER_ARCHIVE = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/formal-mechanism-reader-v2/formal_check.reader-r2.original-bytes', 'sha256': 'd58fa19222a1586b09fc0dea915c07f5ed1f37f90aaf2f1d1cfbcc2de8abf43e'}
_MECHANISM_PREVIOUS_RECORDS = {'path': 'tools/physics/records_v2.py', 'sha256': 'eb90e173ed8dcf881991ed0339cc86cb9b95b2e061eb2874c1ed0bce25b8541d'}
_MECHANISM_RECORDS_ARCHIVE = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/native-delivery-reader-edition-v3/records_v2.py.original-bytes', 'sha256': 'eb90e173ed8dcf881991ed0339cc86cb9b95b2e061eb2874c1ed0bce25b8541d'}
_MECHANISM_CURRENT_RECORDS = {'path': 'tools/physics/records_v2.py', 'sha256': '9213be07fedadc5df3eac42e0400689200ee6cf2f7696d07bfd393e542ddaf59'}
_MECHANISM_DELIVERY_ARTIFACT = {'path': 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/G6-DELIVERY-READER-EDITION.json', 'sha256': '1ab9c21f18fb2babcb8a0dc503b7b285f058c8cfa7f538e3a6c4e2ac8c519e26'}
_MECHANISM_READ_SUBTASK = 'FORMAL-MECHANISM-READER'
_MECHANISM_READ_OWNER = 'G6-FORMAL-MECHANISM-READER-WORKER'
_MECHANISM_READ_RESULT = 'G6-RESULT-FORMAL-MECHANISM-READER-R1'
_MECHANISM_READ_ARTIFACT = 'G6-FORMAL-MECHANISM-READER'
_MECHANISM_READ_SHA256 = '9dfa477c2c2e1135cf5a47028fee3f9e33b7fb92ca8a8297cacd1a634da8a9ab'
_TECHNICAL_EVENTS = {
    RETAINED_TECHNICAL: (
        '323fb226327f5cc9a5495408ce5c7aaa3d97e7e4d06d2c54c1e5ad317eaa07e2',
        'd319dc338b1873d67afce55e2829cb29142b4eb156777c9d3a50252861de0eb2',
    ),
    'DELIVERY-READER-EDITION': (
        '26b01ceaaa6eb306a5b25e78cb461f16273f94919700b8103ce2c53cbf76d66c',
        '0f902c7e3280a4e9e70af66b798013d461eb979eaf325dcbce654b51c776c3ab',
    ),
    _MECHANISM_READ_SUBTASK: (
        '07f679ba3a04242c11ea626a35ef4c1782e540785c53fa6ae6f7cf68926aee8c',
        '186513df2f458f56fc24f97408de19874981a6255553536e63e4d03bb957d152',
    ),
}


def _mechanism_result(provider, state, folder, subtask_id, result_id, producer_id, artifact_id):
    """Reopen the selected technical verification using its original source bytes."""
    o = state['orchestration']
    subtask = provider.orch.current_subtask(o, subtask_id, state, ROOT, folder, dependencies=False)
    result = o['results'].get(result_id)
    producer = provider.orch.producer(o, producer_id, 'worker')
    require(subtask['verified'] and not subtask['baseline']['dependencies'] and result
            and result['assignment_id'] == producer_id
            and producer['subtask_id'] == subtask_id and producer['state'] == 'completed'
            and artifact_id in result['artifact_ids'], 'formal_mechanism_read_owner')
    verification = subtask['verified'][-1]
    require(verification['result_id'] == result_id and artifact_id in verification['artifacts']
            and result['baseline'] == verification['baseline'] == subtask['digest']
            and result['round'] == verification['round'] == subtask['round']
            and result['acceptance_id'] is None and verification['acceptance_id'] is None,
            'formal_mechanism_read_owner')
    current = [row for row in provider.orch.event_records(o, 'result.record', 'result_id', 'results')
               if o['assignments'][row['assignment_id']]['subtask_id'] == subtask_id
               and row['baseline'] == subtask['digest'] and row['round'] == subtask['round']]
    require(current and current[-1] == result, 'formal_retained_technical_result')
    for kind, data, digest in zip(('result.record', 'subtask.verify'), (result, verification),
                                  _TECHNICAL_EVENTS[subtask_id], strict=True):
        require(any(event['kind'] == kind and event['data'] == data and event['sha256'] == digest
                    and event['generation'] == o['generation'] and event['execution_id'] == o['execution_id']
                    for event in o['events']), 'formal_retained_technical_result')
    for item in (*result['changes'], *result['checks'], *verification['inspection']):
        retained_source(item)
    for identifier in set(result['artifact_ids']) | set(verification['artifacts']):
        provider.orch.evidence_current(o, identifier, folder)
    artifact = provider.orch.evidence_current(o, artifact_id, folder)
    require(artifact['assignment_id'] == producer_id and artifact['generation'] == 6
            and artifact['path'] == 'artifacts/orchestration/' + artifact_id + '.json',
            'formal_mechanism_read_owner')
    exact = {'path': (folder / artifact['path']).relative_to(ROOT).as_posix(), 'sha256': artifact['sha256']}
    return exact, result, verification


def _mechanism_edition(snapshot=None):
    provider, state, folder = _retained_task() if snapshot is None else snapshot
    delivery, result, verification = _mechanism_result(provider, state, folder, 'DELIVERY-READER-EDITION',
        'G6-RESULT-DELIVERY-READER-EDITION-R1', 'G6-DELIVERY-READER-EDITION-WORKER', 'G6-DELIVERY-READER-EDITION')
    require(delivery == _MECHANISM_DELIVERY_ARTIFACT and _MECHANISM_CURRENT_RECORDS in result['changes'],
            'formal_mechanism_delivery_owner')
    reader, successor, observed = _mechanism_result(provider, state, folder, _MECHANISM_READ_SUBTASK,
        _MECHANISM_READ_RESULT, _MECHANISM_READ_OWNER, _MECHANISM_READ_ARTIFACT)
    require(reader['sha256'] == _MECHANISM_READ_SHA256, 'formal_mechanism_read_edition')
    value = load_json(reference(reader))
    require(set(value) == {'schema_version', 'kind', 'previous_formal', 'archive', 'installed', 'records_transition'}
            and type(value['schema_version']) is int and value['schema_version'] == 1
            and value['kind'] == 'retained_formal_mechanism_reader'
            and value['previous_formal'] == _MECHANISM_PREVIOUS_ADAPTER
            and value['archive'] == _MECHANISM_ADAPTER_ARCHIVE
            and value['records_transition'] == delivery
            and value['installed'] == PREVIOUS_FORMAL_READER and PREVIOUS_FORMAL_READER in successor['changes']
            and _MECHANISM_ADAPTER_ARCHIVE in successor['checks'], 'formal_mechanism_read_edition')
    reference(_MECHANISM_ADAPTER_ARCHIVE)
    reference(_MECHANISM_RECORDS_ARCHIVE)
    reference(_MECHANISM_CURRENT_RECORDS)
    return records.identity((delivery, result, verification, reader, successor, observed))


def _inventory_mechanism(inventory_ref, inventory, reads):
    """Use a single exact historical source operand in a selected inventory."""
    retained = _retained_proof.get()
    if retained is None or _MECHANISM_INVENTORIES.get(retained[1]['target']['sha256']) != inventory_ref:
        return None
    previous = _MECHANISM_PREVIOUS_RECORDS
    require(isinstance(inventory.get('sources'), list) and inventory['sources'].count(previous) == 1
            and sum(ref == previous for ref in records.refs(inventory)) == 1, 'formal_mechanism_inventory_source')
    require(reads is None or any(previous['path'] == path or previous['path'].startswith(path.rstrip('/') + '/')
                                  for path in reads), 'reference_read_scope')
    reference(_MECHANISM_RECORDS_ARCHIVE)
    reference(_MECHANISM_CURRENT_RECORDS)
    return previous


def _check_mechanism_inventory(inventory_ref, inventory, reads):
    predecessor = _inventory_mechanism(inventory_ref, inventory, reads)
    for item in records.refs(inventory):
        if item != predecessor:
            _formal_reference(item, reads)


def _recorded_path(path):
    """Render a checkout path in the selected archive's coordinate system."""
    value, root = str(path), str(ROOT)
    if value == root or value.startswith(root + '/'):
        return str(_RETAINED_ROOT) + value[len(root):]
    return value


def _using_retained_observation():
    return _retained_proof.get() is not None or _retained_transition_profile.get() is not None


def _observation_path(path):
    if _using_retained_observation():
        return _recorded_path(path)
    return str(path)


def _ancestor_rules(root):
    return ''.join('(allow file-read-metadata (literal ' + json.dumps(str(parent)) + '))'
                   for parent in sorted(root.parents))


def _retained_native_context(profile, tool, arguments, files, staging, paths, cwd):
    from run_confined import native_context

    # The native builder validates the request and reads this checkout, including
    # the Lake configuration. The recorded request arguments are already in the
    # archive's coordinates, including any path lists supplied by Lean callers.
    command, environment, policy = native_context(profile, tool, arguments, files, staging, paths, cwd)
    prefix = _POLICY_HEADER + _ancestor_rules(ROOT)
    require(policy.startswith(prefix), 'formal_retained_policy_shape')
    policy = _POLICY_HEADER + _ancestor_rules(_RETAINED_ROOT) + _POLICY_STRING.sub(
        lambda token: json.dumps(_recorded_path(json.loads(token[0]))), policy[len(prefix):])

    # Typst inserts options immediately after its subcommand. The other tools
    # use the original arguments as an intact suffix.
    request_suffix = len(arguments)
    if tool == 'typst' and arguments[0] != '--version':
        request_suffix -= 1
    generated_end = len(command) - request_suffix
    command[2] = policy
    command[3:generated_end] = [_recorded_path(value) for value in command[3:generated_end]]

    lean_paths = [*paths, *(ROOT / value for value in profile['lean_paths'])]
    require(environment['LEAN_PATH'] == os.pathsep.join(map(str, lean_paths)),
            'formal_retained_path_environment')
    environment = {key: _recorded_path(value) for key, value in environment.items()}
    environment['LEAN_PATH'] = os.pathsep.join(map(_recorded_path, lean_paths))
    return command, environment, policy


def _with_native_reader(validator, **reader):
    # Reuse the installed runner's strict read-side checks with a private
    # dependency binding. The installed runner's globals stay untouched.
    bound = FunctionType(validator.__code__, {**validator.__globals__, **reader},
                         validator.__name__, validator.__defaults__, validator.__closure__)
    bound.__kwdefaults__ = validator.__kwdefaults__
    return bound


def _retained_observation(row, profile, runner, *, reads=None, scope=None):
    from run_confined import _observation_context

    observe = _observation_context
    if ROOT != _RETAINED_ROOT:
        observe = _with_native_reader(observe, native_context=_retained_native_context)
    return observe(row, profile, runner, reads=reads, scope=scope)


def _retained_qualification(qualification, profile, runner):
    from run_confined import _validate_qualification

    validate = _validate_qualification
    if ROOT != _RETAINED_ROOT:
        validate = _with_native_reader(validate, _observation_context=_retained_observation)
    return validate(qualification, profile, runner)


def _transition():
    from run_confined import _validate_profile

    reference(RETAINED_INVENTORY)
    snapshot = _retained_task()
    leaf, identity = _transition_identity(snapshot)
    value=load_json(reference(leaf))
    current_code = _live_code()
    previous_code = [PRE_CLEANUP_RUNNER, _MECHANISM_PREVIOUS_ADAPTER]
    require(set(value)=={'schema_version','kind','inventory','implementation','native_profile','native_qualification','import_qualification'}
            and type(value['schema_version']) is int and value['schema_version']==1
            and value['kind']=='retained_native_formal_transition' and value['inventory']==RETAINED_INVENTORY
            and value['implementation']==previous_code, 'formal_retained_edition')
    mechanism_edition = _mechanism_edition(snapshot)
    profile=_validate_profile(value['native_profile'],PRE_CLEANUP_RUNNER)
    require(profile['limits']['total_seconds']==300 and profile['limits']['observed_rss_bytes']==8<<30,
            'formal_retained_successor_limits')
    qualification=_retained_qualification(value['native_qualification'],value['native_profile'],PRE_CLEANUP_RUNNER)
    require(qualification['owner']['binding']['assignment']==RETAINED_ASSIGNMENT,'formal_retained_qualification_owner')
    token=_retained_transition_profile.set((value['native_profile'],value['native_qualification']))
    try:
        _import_qualification(value['import_qualification'],{'profile':value['native_profile'],
                              'qualification':value['native_qualification'],'toolchain':profile['selection']})
    finally:
        _retained_transition_profile.reset(token)
    require(_live_code()==current_code,'formal_retained_edition')
    return current_code,(leaf,identity),mechanism_edition


@contextmanager
def _retained_read(identity, *, statement=False):
    token=_retained_proof.set(None)
    try:
        proof=None
        path=ROOT/RETAINED_INVENTORY['path']
        if path.is_file():
            inventory=load_json(reference(RETAINED_INVENTORY))
            match=next((row for row in inventory['calls'] if (
                identity in row['exports'] if statement else identity==row['receipt'])),None)
            if match is not None:
                proof=(inventory,match,_transition())
                _retained_proof.set(proof)
        yield
        if proof is not None:
            require(_live_code()==proof[2][0],'formal_retained_edition')
            snapshot=_retained_task()
            require(_transition_identity(snapshot)==proof[2][1],'formal_retained_technical_result')
            require(_mechanism_edition(snapshot)==proof[2][2],'formal_mechanism_read_edition')
            reference(RETAINED_INVENTORY)
            for original in (inventory['operative_runner'],inventory['operative_adapter']):
                _formal_reference(original)
    finally:
        _retained_proof.reset(token)


def _formal_reference(ref, reads=None):
    """Keep the logical path in the trusted closure, including write exclusions."""
    proof=_retained_proof.get()
    if proof is not None and ref == _RETAINED_SOURCE_RECORDS:
        require(reads is None or any(ref['path'] == p or ref['path'].startswith(p.rstrip('/') + '/')
                                     for p in reads), 'reference_read_scope')
        return retained_source(ref)
    if proof is not None and ref in (proof[0]['operative_runner'],proof[0]['operative_adapter']):
        from run_confined import native_ref
        require(reads is None or any(ref['path']==p or ref['path'].startswith(p.rstrip('/')+'/') for p in reads),
                'reference_read_scope')
        current=next(row for row in proof[2][0] if row['path']==ref['path'])
        require(native_ref(ROOT/ref['path'])==current,'formal_retained_edition')
        archived=RETAINED_EVIDENCE+Path(ref['path']).name+'.original-bytes'
        reference({'path':archived,'sha256':ref['sha256']})
        return ROOT/ref['path']
    return reference(ref,reads)


def _profile_runner(profile):
    transition=_retained_transition_profile.get()
    if transition is not None:
        require(profile==transition[0],'formal_retained_profile')
        return PRE_CLEANUP_RUNNER
    proof=_retained_proof.get()
    if proof is not None:
        require(profile in proof[0]['profiles'],'formal_retained_profile')
        _formal_reference(proof[0]['operative_runner'])
        return proof[0]['operative_runner']
    return None


def _profile(profile):
    from run_confined import native_profile,_validate_profile
    runner=_profile_runner(profile)
    return native_profile(profile) if runner is None else _validate_profile(profile,runner)


def _qualification(qualification, profile):
    from run_confined import validate_native_qualification
    proof=_retained_proof.get()
    runner=_profile_runner(profile)
    if runner is None:
        return validate_native_qualification(qualification,profile)
    transition=_retained_transition_profile.get()
    allowed=[transition[1]] if transition is not None else proof[0]['qualifications']
    require(qualification in allowed,'formal_retained_qualification')
    return _retained_qualification(qualification,profile,runner)


def _observation_context(row,profile,*,reads=None,scope=None):
    from run_confined import native_observation_context
    runner=_profile_runner(profile)
    if runner is None:
        return native_observation_context(row,profile,reads=reads,scope=scope)
    return _retained_observation(row,profile,runner,reads=reads,scope=scope)


def _shape(value,kind):
    from validate_research import schema_preflight,check_shape
    schema=load_json(reference({'path':SCHEMA_PATH,'sha256':SCHEMA_SHA256}))
    schema_preflight(schema)
    check_shape(value,schema['$defs'][kind],schema['$defs'])
    return value


def _leaf(ref,kind,reads=None):
    return _shape(load_json(reference(ref,reads)),kind)


def _exact(value,reads=None):
    for ref in records.refs(value): _formal_reference(ref,reads)


def _owned(ref,value):
    assignment=records.owner(value['owner'],writer_paths=[ref['path']])
    scope=retained_scope(value['owner']['binding'],value['owner']['admission'])
    require(reference(ref).is_relative_to(scope),'formal_record_owner_namespace')
    return assignment,scope


def _view_sources(compilations,profile,reads=None):
    """Canonical module-relative object set from authenticated compilations."""
    selected=_profile(profile);runtime=load_json(reference(selected['selection'],reads))
    reserved=[ROOT/runtime['lean']['root']/'lib/lean',*[ROOT/p for p in selected['lean_paths']]]
    names=set();paths=set();entries=[];total=0
    for compiled in compilations:
        require(compiled['phase']=='compile' and compiled['profile']==profile,'formal_view_compilation_context')
        module=compiled['request']['module']
        require(re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z][A-Za-z0-9_]*)*',module),'formal_view_module')
        require(module.casefold() not in names,'formal_view_module_collision');names.add(module.casefold())
        top=module.split('.')[0]
        require(not any((p/top).exists() or (p/(top+'.olean')).exists() for p in reserved),'formal_view_runtime_namespace_collision')
        root=local_path(ROOT/compiled['request']['object_root']);stem='/'.join(module.split('.'))
        for source in compiled['objects']:
            path=reference(source,reads);relative=str(path.relative_to(root))
            require(relative in [stem+s for s in ('.olean','.olean.private','.olean.server')],'formal_view_module_object_mismatch')
            require(relative.casefold() not in paths,'formal_view_path_collision');paths.add(relative.casefold())
            total+=path.stat().st_size
            entries.append({'module':module,'relative':relative,'source':source})
    require(0<len(entries)<=200 and total<=OBJECT_VIEW_BYTES,'formal_view_bound')
    return sorted(entries,key=lambda e:e['relative'])


def _object_view(ref,compilation_refs,compilations,profile,owner,staging,reads=None,*,retained=False):
    """Pure mapping and byte validation; never creates or repairs a view."""
    checkout = retained and ROOT != _RETAINED_ROOT
    value=_leaf(ref,'object_view',reads);_exact(value,reads);_,scope=_owned(ref,value)
    require(value['owner']==owner and value['compilations']==list(compilation_refs),'formal_view_owner_or_compilations')
    require(len({records.identity(r) for r in compilation_refs})==len(compilation_refs),'formal_view_compilation_collision')
    root=local_path(ROOT/value['root']);staging=local_path(staging)
    require(root==reference(ref).parent/'objects' and root.is_relative_to(scope) and root!=scope
            and root.is_dir(),'formal_view_root')
    require(not root.is_relative_to(staging) and not staging.is_relative_to(root),'formal_view_write_overlap')
    expected=[]
    for entry in _view_sources(compilations,profile,reads):
        source=reference(entry['source'],reads)
        require(not source.is_relative_to(root) and not source.is_relative_to(staging),'formal_view_source_overlap')
        copy={'path':str((root/entry['relative']).relative_to(ROOT)),'sha256':entry['source']['sha256']}
        expected.append({'module':entry['module'],'source':entry['source'],'copy':copy})
    require(value['entries']==expected,'formal_view_mapping_changed')
    copies=[reference(e['copy'],reads) for e in expected]
    directories={root,*[p for file in copies for p in file.parents if p.is_relative_to(root)]}
    actual_files=set();actual_directories={root}
    for path in [root,*root.rglob('*')]:
        path=local_path(path)
        st_mode = path.stat().st_mode
        directory = stat.S_ISDIR(st_mode)
        mode = stat.S_IMODE(st_mode)
        checkout_mode = 0o755 if directory else 0o644
        # Git can restore the owner write bit on an otherwise exact view.
        require(not mode & 0o222 or (checkout and not mode & ~checkout_mode),
                'formal_view_not_readonly')
        if directory:actual_directories.add(path)
        else:
            require(path in copies,'formal_view_extra_file');actual_files.add(path)
    require(actual_files==set(copies) and actual_directories==directories,'formal_view_incomplete_or_extra_directory')
    return value,[e['copy'] for e in expected]


def _make_object_view(folder,owner,compilation_refs,compilations,profile,staging):
    """Explicit producer: independent byte copies outside native writable staging."""
    require(len({records.identity(r) for r in compilation_refs})==len(compilation_refs),'formal_view_compilation_collision')
    entries=_view_sources(compilations,profile);root=local_path(folder/'objects')
    require(not root.is_relative_to(staging) and not staging.is_relative_to(root),'formal_view_write_overlap')
    root.mkdir();mapped=[]
    for entry in entries:
        source=reference(entry['source']);destination=local_path(root/entry['relative'])
        destination.parent.mkdir(parents=True,exist_ok=True)
        data=source.read_bytes();require(hashlib.sha256(data).hexdigest()==entry['source']['sha256'],'formal_view_source_changed')
        with destination.open('xb') as stream:stream.write(data)
        destination.chmod(0o444)
        mapped.append({'module':entry['module'],'source':entry['source'],
                       'copy':{'path':str(destination.relative_to(ROOT)),'sha256':entry['source']['sha256']}})
    for directory in sorted([root,*[p for p in root.rglob('*') if p.is_dir()]],key=lambda p:len(p.parts),reverse=True):
        directory.chmod(0o555)
    value={'schema_version':1,'kind':'formal_object_view','owner':owner,'root':str(root.relative_to(ROOT)),
           'compilations':list(compilation_refs),'entries':mapped}
    _shape(value,'object_view');ref=_write_once(folder/'object-view.json',value)
    _,copies=_object_view(ref,compilation_refs,compilations,profile,owner,staging)
    return ref,copies,[root]


def _trusted_references(seeds,reads=None):
    """Bounded exact reference closure, with owner provenance as terminal leaves.

    Callers supply already validated trusted records. JSON reference edges are
    followed conservatively, including nested execution imports; source, object,
    tool and inventory shard bytes are leaves. Admission/baseline references in
    a typed owner prove provenance, not authority to traverse unrelated Task work.
    """
    pending=[(r,0,True) for r in seeds];seen={};expanded=set();parsed=0
    def edges(value):
        if isinstance(value,dict):
            # JSON Schema property definitions have these keys too, but their
            # values are schemas rather than a path and digest. Recurse into
            # that data; scalar/mixed reference candidates remain fail-closed.
            if {'path','sha256'}<=set(value) and not all(isinstance(value[k],dict) for k in ('path','sha256')):
                yield {k:value[k] for k in ('path','sha256')},True
                for k,child in value.items():
                    if k not in ('path','sha256'):yield from edges(child)
            elif set(value)=={'binding','admission','baseline'} and isinstance(value['baseline'],str):
                yield value['admission'],False
            else:
                for child in value.values():yield from edges(child)
        elif isinstance(value,list):
            for child in value:yield from edges(child)
    while pending:
        ref,depth,expand=pending.pop();require(depth<=32,'formal_trusted_closure_depth')
        require(isinstance(ref,dict) and set(ref)=={'path','sha256'},'reference_fields')
        require(isinstance(ref['path'],str),'path_syntax')
        require(isinstance(ref['sha256'],str) and re.fullmatch(r'[0-9a-f]{64}',ref['sha256']),'reference_digest')
        key=records.identity(ref);name=ref['path']
        require(name not in seen or seen[name]==ref,'formal_trusted_closure_version')
        if name.startswith('/'):
            require(name=='/usr/bin/sandbox-exec' and sha(name)==ref['sha256'],'formal_external_trusted_tool')
            seen[name]=ref;continue
        path=_formal_reference(ref,reads);seen[name]=ref
        if ref == _RETAINED_SOURCE_RECORDS and path != ROOT / name:
            archive = {'path': path.relative_to(ROOT).as_posix(), 'sha256': ref['sha256']}
            require(archive['path'] not in seen or seen[archive['path']] == archive,
                    'formal_trusted_closure_version')
            seen[archive['path']] = archive
        require(len(seen)<=10000,'formal_trusted_closure_count')
        if not expand or key in expanded or path.suffix!='.json':continue
        expanded.add(key);parsed+=path.stat().st_size
        require(parsed<=8<<20,'formal_trusted_closure_bytes')
        value=load_json(path)
        from run_confined import NATIVE_SELECTION
        if ref==NATIVE_SELECTION:
            # The pinned selection contains historical provisioning/compatibility
            # reports. They are provenance leaves, not current execution inputs.
            # Its prepared inventory and font inventory are operative closures.
            operative=[value['prepared_file_inventory'],value['typst']['fonts']]
            pending.extend((child,depth+1,child in operative) for child in records.refs(value))
        else:
            prior = _inventory_mechanism(ref, value, reads)
            if prior is not None:
                for source in (prior, _MECHANISM_RECORDS_ARCHIVE):
                    protected_name = source['path']
                    require(protected_name not in seen or seen[protected_name] == source, 'formal_trusted_closure_version')
                    seen[protected_name] = source
                require(depth < 32, 'formal_trusted_closure_depth')
                require(len(seen) <= 10000, 'formal_trusted_closure_count')
            pending.extend((child,depth+1,follow) for child,follow in edges(value) if child != prior)
    return list(seen.values())


def _exclude_trusted_writes(assignment,protected):
    for ref in protected:
        require(not any(ref['path']==w or ref['path'].startswith(w.rstrip('/')+'/')
                        for w in assignment['fit']['writes']),'formal_trusted_write_overlap')


def _native_observation(ref,profile,reads=None):
    row=load_json(reference(ref,reads))
    from run_confined import NATIVE_RUN_KEYS
    expected=NATIVE_RUN_KEYS.split()
    require(isinstance(row,dict) and set(row)==set(expected),'formal_native_run_shape')
    require(type(row['schema_version']) is int and row['schema_version']==1 and row['kind']=='native_run'
            and row['profile']==profile,'formal_native_run_version')
    require(hashlib.sha256(row['policy'].encode()).hexdigest()==row['policy_sha256'],'formal_native_policy_changed')
    require(row['status']=='passed' and row['exit_code']==0 and row['terminal_reaped'] is True
            and row['descendants_terminal'] is True and row['descendant_inventory_unknown'] is False
            and row['remaining_processes']==[] and row['errors']==[] and row['stop_reason'] is None,'formal_run_not_successful')
    require(type(row['elapsed_seconds']) in (float,int) and row['elapsed_seconds']>=0,'formal_elapsed')
    selected=_observation_context(row,profile,reads=reads)
    require(row['elapsed_seconds']<selected['limits']['total_seconds']
            and row['peak_sampled_rss_bytes']<=selected['limits']['observed_rss_bytes']
            and row['peak_sampled_processes']<=selected['limits']['observed_processes']
            and row['peak_sampled_staging_bytes']<=selected['limits']['staging_output_bytes'],'formal_resource_exceeded')
    require(set(row['environment'])=={'PATH','HOME','TMPDIR','LANG','LEAN_SYSROOT','LEAN_PATH','XDG_CACHE_HOME','XDG_DATA_HOME'},'formal_environment_fields')
    require(row['argv'] and row['argv'][0]==_observation_path(ROOT/selected['tools'][row['tool']]['path']),'formal_executable_identity')
    require(len(row['stdout'].encode())<=selected['limits']['diagnostic_bytes'] and
            len(row['stderr'].encode())<=selected['limits']['diagnostic_bytes'],'formal_diagnostic_bound')
    for item in row['inputs']: reference(item,reads)
    return row


def _execution(ref,reads=None,*,qualified=True):
    key=records.identity(ref);stack=_execution_stack.get()
    require(key not in stack and len(stack)<32,'formal_execution_cycle_or_depth')
    token=_execution_stack.set(stack+(key,))
    try:return _execution_body(ref,reads,qualified=qualified)
    finally:_execution_stack.reset(token)


def _execution_body(ref,reads=None,*,qualified=True):
    value=_leaf(ref,'execution',reads);_exact(value,reads);assignment,scope=_owned(ref,value)
    from run_confined import NATIVE_SELECTION
    require(value['toolchain']==NATIVE_SELECTION,'formal_toolchain_selection')
    if qualified:
        require(value['qualification'] is not None,'formal_run_unqualified')
        _qualification(value['qualification'],value['profile'])
    if value['qualification'] is None:
        require('control_records/physics/native-profiles' in assignment['fit']['writes'],'formal_qualification_owner')
    row=_native_observation(value['observation'],value['profile'],reads)
    _observation_context(row,value['profile'],reads=reads,scope=scope)
    require(reference(value['observation']).is_relative_to(scope) and row['qualification']==value['qualification'],'formal_observation_owner_or_qualification')
    request=value['request']; module=request['module']; root=local_path(ROOT/request['object_root'])
    imported=[_execution(r,reads,qualified=qualified)[0] for r in value['imports']]
    require(all(d['phase']=='compile' for d in imported),'formal_import_compilation')
    imported_objects=[r for d in imported for r in d['objects']]
    imported_roots=[d['request']['object_root'] for d in imported]
    require(re.fullmatch(r'[A-Za-z][A-Za-z0-9_.]*',module) is not None,'formal_module_name')
    require(value['objects'] and len(value['objects'])<=200,'formal_object_count')
    objects=[reference(r,reads) for r in value['objects']]
    expected=root.joinpath(*module.split('.')).with_suffix('.olean')
    require(expected in objects and all(p.is_relative_to(root) and '.olean' in p.name for p in objects),'formal_object_association')
    compiled=None
    if value['phase']!='compile':
        require(value['compile'] is not None,'formal_compilation_association_missing')
        prior=_leaf(value['compile'],'execution',reads)
        require(prior['phase']=='compile' and prior['compile'] is None,'formal_compilation_association_cycle')
        compiled,_,_=_execution(value['compile'],reads,qualified=qualified)
        require(compiled['sources']==value['sources'] and compiled['objects']==value['objects']
                and compiled['request']['module']==module and compiled['imports']==value['imports']
                and compiled['profile']==value['profile'] and compiled['qualification']==value['qualification']
                and compiled['request']['source_root']==request['source_root']
                and compiled['request']['object_root']==request['object_root'],'formal_compiled_source_association')
    if value.get('object_view') is not None:
        view_refs=value['imports'] if compiled is None else [value['compile'],*value['imports']]
        view_compilations=imported if compiled is None else [compiled,*imported]
        view,resolved_objects=_object_view(value['object_view'],view_refs,view_compilations,
                                          value['profile'],value['owner'],ROOT/row['staging'],reads,
                                          retained=_using_retained_observation())
        resolved_roots=[view['root']]
    else:
        # Retained pre-view execution leaves preserve their exact original route.
        resolved_objects=imported_objects if compiled is None else value['objects']+imported_objects
        resolved_roots=imported_roots if compiled is None else [request['object_root'],*imported_roots]
    if value['phase']=='compile':
        require('qualification_only' not in request,'formal_compile_probe_mode')
        require(len(value['sources'])>=1 and value['output'] is None and request['selected']==[]
                and request['query'] is None and value['compile'] is None,'formal_compile_shape')
        require(all(r in row['inputs'] for r in value['sources']),'formal_run_source_inputs')
        require(row['module_paths']==request['search_roots'],'formal_compile_module_paths')
        require(request['search_roots']==resolved_roots and row['inputs']==value['sources']+resolved_objects,'formal_compile_declared_closure')
        require(value['code']==load_json(reference(value['toolchain']))['lean']['binary'],'formal_compiler_identity')
        source=reference(value['sources'][0],reads); source_root=local_path(ROOT/request['source_root'])
        require(source==source_root.joinpath(*module.split('.')).with_suffix('.lean'),'formal_module_source_association')
        require(row['tool']=='lean' and row['argv'][1:]==['-R',_observation_path(source_root),'-o',
                _observation_path(expected),_observation_path(source)],'formal_compile_command')
        require(all(p.is_relative_to(ROOT/row['staging']) for p in objects),'formal_compile_output_scope')
    elif value['phase']=='export':
        require(row['tool']=='lean' and value['output'] is not None and request['selected'],'formal_export_run')
        code=reference(value['code'],reads)
        require(str(code.relative_to(ROOT))==EXPORTER_PATH,'formal_exporter_origin')
        require(request['query'] is not None and load_json(reference(request['query'],reads))==request['selected'], 'formal_query_binding')
        qualification_only=request.get('qualification_only',False)
        require(not qualification_only or value['qualification'] is None,'formal_qualified_probe_mode')
        require(row['argv'][1:]==['--run',_observation_path(code),*(['--qualification-only'] if qualification_only else []),
                module,_observation_path(reference(value['output'],reads)),
                ':'.join(_observation_path(ROOT/p) for p in request['search_roots']),
                _observation_path(reference(request['query'],reads))], 'formal_export_command')
        require(request['query'] in row['inputs'],'formal_query_not_declared')
        expected_roots=[*resolved_roots,*_profile(value['profile'])['lean_paths']]
        require(request['search_roots']==expected_roots and row['inputs']==[value['code'],*resolved_objects,request['query']],'formal_export_declared_closure')
        # Candidate object roots are introduced by trusted main after frontend startup.
        require(all(_observation_path(ROOT/p) not in row['environment']['LEAN_PATH'].split(':') for p in resolved_roots),'formal_export_startup_shadow')
        require(row['module_paths']==[],'formal_export_startup_paths')
    else:
        require('qualification_only' not in request,'formal_replay_probe_mode')
        runtime=load_json(reference(value['toolchain']))
        require(value['code']==runtime['lean']['rechecker'] and row['tool']=='leanchecker'
                and row['argv'][1:]==['--fresh',module] and value['output'] is None,'formal_replay_command')
        require(all(_observation_path(ROOT/p) in row['environment']['LEAN_PATH'].split(':') for p in resolved_roots),'formal_replay_search_root')
        require(row['module_paths']==request['search_roots'],'formal_replay_module_paths')
        require(request['search_roots']==resolved_roots and row['inputs']==resolved_objects,'formal_replay_declared_closure')
    return value,row,assignment


def _tree(value,*,budget=None,depth=0):
    """Closed structural syntax; no arbitrary dictionaries, free vars or metas."""
    if budget is None: budget=[1000000]
    budget[0]-=1;require(budget[0]>=0 and depth<=4096,'formal_expression_bound')
    require(isinstance(value,list) and value and isinstance(value[0],str),'formal_expression_shape')
    tag=value[0]
    arities={'anonymous':1,'str':3,'num':3,'zero':1,'succ':2,'max':3,'imax':3,'param':2,
             'bvar':2,'sort':2,'const':3,'app':3,'lam':5,'forallE':5,'letE':6,'nat':2,'string':2,'proj':4}
    require(tag in arities and len(value)==arities[tag],'formal_expression_tag')
    def child(x):_tree(x,budget=budget,depth=depth+1)
    def natural(x):require(type(x) is int and x>=0,'formal_natural')
    if tag in ('anonymous','zero'):return
    if tag in ('str','num'):
        child(value[1]);require(isinstance(value[2],str),'formal_name') if tag=='str' else natural(value[2])
    elif tag in ('bvar','nat'):natural(value[1])
    elif tag=='string':require(isinstance(value[1],str),'formal_string_literal')
    elif tag in ('succ','param','sort'):child(value[1])
    elif tag in ('max','imax','app'):child(value[1]);child(value[2])
    elif tag=='const':
        child(value[1]);require(isinstance(value[2],list),'formal_universes')
        for x in value[2]:child(x)
    elif tag in ('lam','forallE'):
        for x in value[1:4]:child(x)
        require(value[4] in ('default','implicit','strictImplicit','instImplicit'),'formal_binder')
    elif tag=='letE':
        for x in value[1:5]:child(x)
        require(type(value[5]) is bool,'formal_let_flag')
    else:child(value[1]);natural(value[2]);child(value[3])


def _name_key(tree):
    """Canonical Name-only identity; never a pretty-printer/parser round trip."""
    parts=[];depth=0
    while tree!=['anonymous']:
        depth+=1
        require(depth<=4096 and isinstance(tree,list) and len(tree)==3
                and tree[0] in ('str','num'),'formal_name_structure')
        tag,parent,value=tree
        if tag=='num':
            require(type(value) is int and value>=0,'formal_name_natural')
            parts.append('#'+str(value))
        else:
            require(isinstance(value,str),'formal_name_string')
            parts.append(value.replace('%','%25').replace('.','%2E').replace('#','%23')
                         .replace('@','%40').replace('?','%3F') if value else '%')
        tree=parent
    return '.'.join(reversed(parts)) if parts else '@'


def _name_from_key(key):
    require(isinstance(key,str) and key,'formal_name_key')
    if key=='@':return ['anonymous']
    tree=['anonymous']
    parts=key.split('.')
    require(len(parts)<=4096,'formal_name_structure')
    for part in parts:
        require(part,'formal_name_empty_component')
        if part.startswith('#'):
            require(re.fullmatch(r'#[0-9]+',part),'formal_name_natural')
            tree=['num',tree,int(part[1:])]
        else:
            value='' if part=='%' else (part.replace('%2E','.').replace('%23','#')
                 .replace('%40','@').replace('%3F','?').replace('%25','%'))
            tree=['str',tree,value]
    require(_name_key(tree)==key,'formal_name_noncanonical')
    return tree


def _selected_names(selected):
    require(isinstance(selected,list) and 0<len(selected)<=RAW_DECLARATIONS,'formal_export_request')
    names=set()
    for request in selected:
        require(isinstance(request,str) and request,'formal_name_request')
        key=request[1:] if request.startswith('?') else request
        _name_from_key(key)
        require(key not in names,'formal_duplicate_requested_name');names.add(key)


def _declaration(row):
    keys={'name','name_structure','kind','universes','universe_names','type','body','origin','unsafe','partial','extra','dependencies'}
    require(isinstance(row,dict) and set(row)==keys,'formal_declaration_shape')
    require(row['kind'] in ('axiom','definition','theorem','opaque','quotient','inductive','constructor','recursor')
            and all(isinstance(row[k],str) and row[k] for k in ('name','origin')),'formal_declaration_identity')
    require(type(row['unsafe']) is bool and type(row['partial']) is bool,'formal_declaration_safety')
    require(_name_key(row['name_structure'])==row['name'],'formal_name_identity_mismatch');_tree(row['type'])
    if row['body'] is not None:_tree(row['body'])
    for u in row['universes']:_name_key(u)
    require(isinstance(row['universe_names'],list) and len(row['universe_names'])==len(row['universes'])
            and row['universe_names']==[_name_key(u) for u in row['universes']],'formal_universe_parameters')
    require(isinstance(row['dependencies'],list) and row['dependencies']==sorted(set(row['dependencies']))
            and all(isinstance(n,str) and n for n in row['dependencies']),'formal_dependency_names')
    for name in row['dependencies']:_name_from_key(name)
    extras={'definition':{'all','safety','hints'},'theorem':{'all'},'opaque':{'all'},
            'inductive':{'all','ctors','numParams','numIndices','numNested','isRec','isReflexive'},
            'constructor':{'induct','cidx','numParams','numFields'},
            'recursor':{'all','numParams','numIndices','numMotives','numMinors','rules','k'}}
    if row['kind'] in extras:
        require(isinstance(row['extra'],dict) and set(row['extra'])==extras[row['kind']],'formal_declaration_extra')
    elif row['kind']=='axiom':require(row['extra'] is None and row['body'] is None,'formal_axiom_body')
    else:require(row['extra'] in ('type','ctor','lift','ind'),'formal_quotient_kind')
    if row['kind'] in extras:
        extra=row['extra']
        for key in ('all','ctors'):
            if key in extra:
                require(isinstance(extra[key],list),'formal_declaration_names')
                for name in extra[key]:_name_from_key(name)
        for key in ('numParams','numIndices','numNested','cidx','numFields','numMotives','numMinors'):
            if key in extra:require(type(extra[key]) is int and extra[key]>=0,'formal_declaration_count')
        for key in ('isRec','isReflexive','k'):
            if key in extra:require(type(extra[key]) is bool,'formal_declaration_flag')
        if 'induct' in extra:_name_from_key(extra['induct'])
        if row['kind']=='definition':
            require(extra['safety'] in ('Lean.DefinitionSafety.safe','Lean.DefinitionSafety.unsafe','Lean.DefinitionSafety.partial'),'formal_definition_safety')
            h=extra['hints'];require(h in (['opaque'],['abbrev']) or (isinstance(h,list) and len(h)==2 and h[0]=='regular' and type(h[1]) is int and h[1]>=0),'formal_reducibility_hints')
        if row['kind']=='recursor':
            require(isinstance(extra['rules'],list),'formal_recursor_rules')
            for r in extra['rules']:
                require(isinstance(r,dict) and set(r)=={'ctor','nfields','rhs'} and isinstance(r['ctor'],str)
                        and r['ctor'] and type(r['nfields']) is int and r['nfields']>=0,'formal_recursor_rule');_name_from_key(r['ctor']);_tree(r['rhs'])
    return row


class _RowMap(Mapping):
    """Fully validated original row bytes; each access returns an isolated value."""
    def __init__(self):
        self._lines={}

    def __getitem__(self,name):
        return json.loads(self._lines[name])

    def __iter__(self):
        return iter(self._lines)

    def __len__(self):
        return len(self._lines)

    def __contains__(self,name):
        return name in self._lines


def _raw_export(run_ref,reads=None,*,qualified=True,exports=None):
    run,observation,_=_execution(run_ref,reads,qualified=qualified)
    require(run['phase']=='export','formal_export_phase')
    require(not run['request'].get('qualification_only',False),'formal_probe_export_not_proof')
    raw_limit=_profile(run['profile'])['limits']['staging_output_bytes']
    path=reference(run['output'],reads);require(0<path.stat().st_size<=raw_limit,'formal_raw_bound')
    # Revalidate execution, current bytes, read scope and bounds on every access.
    # Only the completed structural parse is reused, within one public call.
    parse_key=None
    if exports is not None:
        parse_key=(records.identity(run_ref),records.identity(run['profile']),
             records.identity(run['output']),str(path),raw_limit,qualified,
             run['request']['module'],tuple(run['request']['selected']))
        if parse_key in exports:
            header,rows=exports[parse_key]
            return run,copy.deepcopy(header),rows
    def parse(line):
        require(len(line)<=RAW_LINE_BYTES,'formal_raw_line_bound')
        def pairs(items):
            d={}
            for k,v in items:require(k not in d,'formal_raw_duplicate_key');d[k]=v
            return d
        return json.loads(line,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(RecordError('formal_raw_nonfinite')))
    with path.open('rb') as stream:
        header=parse(stream.readline(RAW_LINE_BYTES+1));require(set(header)=={'kind','version','module','selected','initializers','extensions','plugins','trustLevel','modules','owned_declarations','missing','scope','name_encoding'},'formal_export_header')
        require(header['scope']=='complete-module','formal_probe_export_not_proof')
        require(header['name_encoding']=='lean-name-key-v1','formal_name_encoding')
        _selected_names(header['selected'])
        require(type(header['version']) is int and header['version']==1 and header['kind']=='lean_structural_export'
                and header['module']==run['request']['module'] and header['selected']==run['request']['selected']
                and header['initializers'] is False and header['extensions'] is False and header['plugins']==[]
                and type(header['trustLevel']) is int and header['trustLevel']==0,'formal_import_load_mode')
        rows=_RowMap();owned=set();dependencies=set();origins=set()
        while line:=stream.readline(RAW_LINE_BYTES+1):
            require(len(rows)<RAW_DECLARATIONS,'formal_declaration_count')
            row=_declaration(parse(line));require(row['name'] not in rows,'formal_duplicate_declaration')
            rows._lines[row['name']]=line
            if row['origin']==header['module']:owned.add(row['name'])
            dependencies.update(row['dependencies']);origins.add(row['origin'])
            del row
    for field in ('missing','owned_declarations'):
        require(isinstance(header[field],list) and header[field]==sorted(set(header[field])),'formal_name_inventory')
        for key in header[field]:_name_from_key(key)
    require(all((n[1:] in rows or n[1:] in header['missing']) if n.startswith('?') else n in rows for n in header['selected']), 'formal_selected_declaration_missing')
    require(set(header['missing'])<=set(n[1:] for n in header['selected'] if n.startswith('?')) and
            not set(header['missing'])&set(rows),'formal_missing_declaration_report')
    require(set(header['owned_declarations'])==owned,'formal_module_coverage')
    require(dependencies<=set(rows),'formal_dependency_closure_incomplete')
    require(all(origin in header['modules'] for origin in origins),'formal_declaration_origin_missing')
    if exports is not None:
        # Retain at most the candidate/trusted pair; eviction changes no verdict.
        if len(exports)>=2:exports.pop(next(iter(exports)))
        exports[parse_key]=(copy.deepcopy(header),rows)
    return run,header,rows


def _compare_environment(actual_header,actual,frozen_header,frozen,theorem_targets):
    """Authenticate imports/shared definitions; admit checked local proof helpers."""
    require(actual_header['missing']==[],'formal_candidate_missing_declaration')
    require(actual_header['module']==frozen_header['module'],'formal_candidate_module_changed')
    axioms=[]
    for name,row in actual.items():
        require(not row['unsafe'] and not row['partial'],'formal_unsafe_or_partial_dependency')
        if row['kind']=='axiom':axioms.append(name)
        if name in frozen:
            fields=set(row)-({'body','dependencies'} if name in theorem_targets else set())
            frozen_row=frozen[name]
            require(all(row[k]==frozen_row[k] for k in fields),'formal_dependency_semantics_changed')
        else:
            require(name in actual_header['owned_declarations'] and name not in frozen_header['owned_declarations']
                    and name in frozen_header['missing'] and row['kind'] in ('theorem','definition')
                    and row['body'] is not None,'formal_unauthenticated_dependency')
    require(set(frozen_header['owned_declarations'])<=set(actual_header['owned_declarations']), 'formal_protected_declaration_removed')
    return sorted(axioms)


def _import_qualification(ref,environment,reads=None):
    q=_leaf(ref,'import_qualification',reads);_exact(q,reads);a,scope=_owned(ref,q)
    require(q['profile']==environment['profile'] and q['boundary']==environment['qualification']
            and q['exporter']['path']==EXPORTER_PATH,'formal_import_qualification_binding')
    # These are explicit qualification runs by the boundary owner, not proof runs.
    compilation,_,_=_execution(q['compilation'],reads,qualified=False)
    control_package,control,_=_execution(q['control_run'],reads,qualified=False)
    export_package,exported,_=_execution(q['export_run'],reads,qualified=False)
    replay_package,replayed,_=_execution(q['replay_run'],reads,qualified=False)
    require(compilation['phase']=='compile' and compilation['sources']==[q['source']]
            and control_package['phase']=='compile' and q['compilation'] in control_package['imports']
            and export_package['compile']==replay_package['compile']==q['compilation']
            and export_package['objects']==replay_package['objects']==compilation['objects']
            and export_package['sources']==replay_package['sources']==compilation['sources'], 'formal_import_qualification_object_chain')
    require(export_package['code']==q['exporter'] and replay_package['code']==q['rechecker']
            and all(p['profile']==q['profile'] and p['qualification'] is None
                    and p['owner']['binding']==q['owner']['binding']
                    for p in (compilation,control_package,export_package,replay_package)), 'formal_import_qualification_tools')
    runtime=load_json(reference(environment['toolchain']))
    require(q['rechecker']==runtime['lean']['rechecker'],'formal_import_qualification_rechecker')
    _qualification(q['boundary'],q['profile'])
    require(q['markers']==['CANDIDATE_INITIALIZER_EXECUTED','CANDIDATE_EXTENSION_INITIALIZED','CANDIDATE_EXTENSION_IMPORTED']
            and all(m in control['stdout']+control['stderr'] for m in q['markers']), 'formal_import_control_missing')
    require(all(m not in exported['stdout']+exported['stderr']+replayed['stdout']+replayed['stderr'] for m in q['markers']), 'formal_candidate_code_executed')
    require(exported['tool']=='lean' and exported['argv'][1:3]==['--run',_observation_path(reference(q['exporter']))]
            and replayed['tool']=='leanchecker' and replayed['argv'][1]=='--fresh','formal_import_qualification_route')
    with reference(export_package['output'],reads).open('rb') as stream:
        header=json.loads(stream.readline(RAW_LINE_BYTES+1))
    require(header['name_encoding']=='lean-name-key-v1' and header['kind']=='lean_structural_export' and header['version']==1
            and header['module']==compilation['request']['module'] and header['selected']==export_package['request']['selected']
            and header['scope']==('qualification-selected' if export_package['request'].get('qualification_only',False) else 'complete-module')
            and header['initializers'] is False and header['extensions'] is False and header['plugins']==[] and header['trustLevel']==0,'formal_import_probe_header')
    require(all(reference(q[k]).is_relative_to(scope) for k in ('compilation','control_run','export_run','replay_run','source')),'formal_import_qualification_namespace')
    return q


def _environment(ref,reads=None):
    value=_leaf(ref,'environment',reads);_exact(value,reads)
    from run_confined import NATIVE_SELECTION,native_inventory
    require(value['toolchain']==NATIVE_SELECTION,'formal_environment_toolchain')
    proof=_retained_proof.get()
    adapter={'path':'tools/physics/formal_check.py','sha256':sha(__file__)}
    if proof is not None:
        require(ref==proof[1]['environment'],'formal_retained_environment')
        adapter=proof[0]['operative_adapter']
    require(value['adapter']==adapter,'formal_adapter_changed')
    profile=_profile(value['profile']);_qualification(value['qualification'],value['profile'])
    # Pure byte validation, not compilation, fetching, repair or publication.
    native_inventory(profile)
    _import_qualification(value['import_qualification'],value,reads)
    trusted,_,_=_execution(value['trusted_module'],reads)
    require(trusted['phase']=='compile' and trusted['profile']==value['profile'],'formal_trusted_environment')
    require(trusted['imports']==value['additional_imports'],'formal_trusted_imports_binding')
    for dependency in value['additional_imports']:_execution(dependency,reads)
    serializer=_leaf(value['serializer'],'serializer',reads);_exact(serializer,reads)
    require(serializer['toolchain']==value['toolchain'] and serializer['exporter']['path']==EXPORTER_PATH,'formal_serializer_context')
    return value,trusted,serializer


def _used_export(run_ref,reads,exports,authenticated):
    if authenticated is None or run_ref!=authenticated[0]:
        return _raw_export(run_ref,reads,exports=exports)
    _,run,header,rows=authenticated
    reference(run_ref,reads)
    reference(run['qualification'])
    limit=_profile(run['profile'])['limits']['staging_output_bytes']
    output=reference(run['output'],reads)
    require(0<output.stat().st_size<=limit,'formal_raw_bound')
    return run,header,rows


def _statement(statement,reads=None,*,environment=None,exports=None,compared=None,authenticated=None):
    records.shape(statement,'locator');require(statement['kind']=='lean_declaration' and statement['export'] is not None,'formal_statement_export_missing')
    target=records.target(statement['target'],reads)
    exported=records.leaf(statement['export'],'declaration_export',reads);_exact(exported,reads)
    require(all(exported[k]==statement[k] for k in ('source','module','declaration','declaration_kind','target')),'formal_statement_identity')
    expected=next((r for r in target['declarations'] if r['module']==statement['module'] and r['declaration']==statement['declaration']),None)
    env=environment or _environment(target['environment_closure'],reads)
    require(exported['environment_closure']==target['environment_closure'] and exported['exporter']==target['exporter']
            and exported['serializer']==env[0]['serializer'],'formal_statement_environment')
    candidate, trusted = (None,None) if authenticated is None else authenticated
    run,actual_header,rows=_used_export(exported['run'],reads,exports,candidate)
    require(run['profile']==env[0]['profile'] and run['qualification']==env[0]['qualification']
            and run['code']==target['exporter'] and run['imports']==env[0]['additional_imports'],'formal_statement_run_context')
    row=rows.get(statement['declaration']);require(row is not None,'formal_declaration_missing')
    require(row['kind']==statement['declaration_kind'] and row['origin']==statement['module']
            and row['universe_names']==exported['universe_parameters'],'formal_declaration_kind_or_origin')
    require(statement['source'] in run['sources'] and run['request']['module']==statement['module'],'formal_source_export_association')
    t=_leaf(exported['elaborated_type'],'elaborated_type',reads)
    require(t['expression']==row['type'] and t['universes']==row['universes'] and t['serializer']==exported['serializer'],'formal_exported_type_changed')
    d=_leaf(exported['declaration_dependencies'],'dependencies',reads)
    require(d['export_run']==exported['run'] and d['declaration']==statement['declaration'],'formal_dependency_binding')
    baseline,frozen_header,frozen=_used_export(d['trusted_export'],reads,exports,trusted)
    require(baseline['objects']==env[1]['objects'] and baseline['sources']==env[1]['sources'],
            'formal_statement_trusted_object_chain')
    require(baseline['compile']==env[0]['trusted_module'] and baseline['code']==target['exporter']
            and baseline['profile']==env[0]['profile'] and baseline['qualification']==env[0]['qualification'],'formal_statement_trusted_context')
    theorem_targets={r['declaration'] for r in target['declarations'] if r['declaration_kind']=='theorem'}
    if (compared is None or rows is not compared[1] or frozen is not compared[3]
            or actual_header!=compared[0] or frozen_header!=compared[2] or theorem_targets!=compared[4]):
        _compare_environment(actual_header,rows,frozen_header,frozen,theorem_targets)
    if expected is not None:
        require(expected['declaration_kind']==row['kind'] and expected['elaborated_type']==exported['elaborated_type']
                and expected['serializer']==exported['serializer'],'formal_frozen_target_changed')
    return target,exported,row,env


def validate_statement(statement,reads=None):
    exports={}
    try:
        with _retained_read(statement,statement=True):
            _statement(statement,reads,exports=exports)
        return {'status':'current','statement':statement,'proof':'unverified','limits':['Actual elaborated statement only; no proof or scientific acceptance.']}
    finally:exports.clear()


def validate_record(reference_value,reads=None):
    exports={}
    try:
        with _retained_read(reference_value):
            return _validate_record(reference_value,reads,exports=exports)
    finally:exports.clear()


def _validate_record(reference_value,reads=None,*,exports):
    value=records.leaf(reference_value,'formal_check',reads)
    for review_key in ('scientific_review','nonvacuity_review'):
        require(value[review_key],'formal_'+review_key+'_missing')
    _exact(value,reads)
    target=records.target(value['target'],reads);env,trusted,serializer=_environment(target['environment_closure'],reads)
    checker=records.owner(value['admission'],writer_paths=[reference_value['path']])
    scope=retained_scope(value['admission']['binding'],value['admission']['admission'])
    require(reference(reference_value).is_relative_to(scope),'formal_check_namespace')
    approval=records.leaf(value['target_approval'],'target_approval',reads);_exact(approval,reads)
    records.manager_owner(approval['owner'],record=value['target_approval'])
    require(approval['target']==value['target'] and approval['decision']=='approved'
            and approval['owner']['binding']!=value['admission']['binding'],'formal_target_approval')
    require(all(value[k]==target[k] for k in ('toolchain','exporter','rechecker','trust_policy')),'formal_target_tools')
    closure=_leaf(value['input_closure'],'input_closure',reads);_exact(closure,reads)
    require(closure['environment']==target['environment_closure'],'formal_input_environment')
    compiled,_,_=_execution(closure['candidate_compile'],reads)
    candidate,actual_header,actual=_raw_export(closure['candidate_export'],reads,exports=exports)
    baseline,frozen_header,frozen=_raw_export(closure['trusted_export'],reads,exports=exports)
    replay,_,_=_execution(closure['replay'],reads)
    require(compiled['objects']==candidate['objects']==replay['objects'] and compiled['sources']==candidate['sources']==replay['sources'], 'formal_candidate_object_chain')
    require(baseline['objects']==trusted['objects'] and baseline['sources']==trusted['sources'],'formal_frozen_environment_object_chain')
    require(compiled['imports']==env['additional_imports'] and baseline['compile']==env['trusted_module'],'formal_approved_import_context')
    require(candidate['profile']==baseline['profile']==replay['profile']==env['profile'],'formal_profile_chain')
    require(candidate['code']==baseline['code']==target['exporter'] and replay['code']==target['rechecker'],'formal_verifier_chain')
    selected={d['declaration']:d for d in target['declarations']}
    require(len(selected)==len(target['declarations']) and set(selected)<=set(actual),'formal_target_names')
    selected_names=set(selected)
    axioms=_compare_environment(actual_header,actual,frozen_header,frozen,selected_names)
    compared=(actual_header,actual,frozen_header,frozen,selected_names)
    for name,target_row in selected.items():
        row=actual[name]
        require(row['kind']=='theorem','formal_target_declaration_changed')
        frozen_row=frozen[name]
        require(all(row[k]==frozen_row[k] for k in row if k not in ('body','dependencies')),'formal_target_declaration_changed')
        expected=_leaf(target_row['elaborated_type'],'elaborated_type',reads)
        require(expected['expression']==row['type'] and expected['universes']==row['universes'],'formal_target_type_changed')
        require(target_row['target_specification_source'] in trusted['sources'],'formal_target_specification_source')
    policy=records.leaf(value['trust_policy'],'axiom_policy',reads);_exact(policy,reads)
    require(policy['native_trust']=='forbidden' and policy['trusted_execution_closure']==target['environment_closure'],'formal_native_trust_or_closure')
    inventory_ref=policy['native_mechanism_inventory']
    inventory=_leaf(inventory_ref,'native_inventory',reads)
    _check_mechanism_inventory(inventory_ref,inventory,reads)
    review=_leaf(policy['review'],'trust_review',reads);_exact(review,reads)
    records.manager_owner(review['owner'],record=policy['review'])
    require(review['decision']=='approved' and review['environment']==target['environment_closure'] and review['native_inventory']==policy['native_mechanism_inventory']
            and all(review[k]==value[k] for k in ('toolchain','exporter','rechecker')) and inventory['toolchain']==value['toolchain']
            and inventory['sources'] and inventory['mechanisms'],'formal_trust_review')
    require(set(axioms)<=set(policy['permitted'])<=ALLOWED_AXIOMS and not set(axioms)&set(policy['forbidden']),'formal_unapproved_axiom')
    for gate,kind in [('target_match','target_match'),('axiom_audit','axiom_audit'),('kernel_recheck','kernel_recheck')]:
        obs=value[gate]
        require(obs['state']=='passed' and obs['applicability']=='current' and len(obs['evidence'])==1,'formal_gate_missing')
        evidence=_leaf(obs['evidence'][0],kind,reads);_exact(evidence,reads)
        require(evidence['target']==value['target'],'formal_gate_target')
        if gate=='kernel_recheck':require(evidence['run']==closure['replay'] and evidence['modules']==[compiled['request']['module']],'formal_replay_scope')
        else:
            require(evidence['candidate_export']==closure['candidate_export'] and evidence['trusted_export']==closure['trusted_export'],'formal_gate_export')
            if gate=='axiom_audit':require(evidence['policy']==value['trust_policy'] and evidence['axioms']==axioms,'formal_axiom_audit_changed')
            else:require(set(evidence['declarations'])==set(selected),'formal_target_match_coverage')
    require(set(records.identity(r) for r in value['runs'])==set(records.identity(closure[k]) for k in ('candidate_compile','candidate_export','trusted_export','replay')),'formal_run_coverage')
    require(len(value['exports'])==len(selected),'formal_exports_coverage')
    authenticated=((closure['candidate_export'],candidate,actual_header,actual),
                   (closure['trusted_export'],baseline,frozen_header,frozen))
    exported_names=set()
    for ref in value['exports']:
        e=records.leaf(ref,'declaration_export',reads)
        locator={k:e[k] for k in ('source','module','declaration','declaration_kind','target')};locator.update(kind='lean_declaration',export=ref)
        _statement(locator,reads,environment=(env,trusted,serializer),exports=exports,
                   compared=compared,authenticated=authenticated)
        exported_names.add(e['declaration'])
        require(e['run']==closure['candidate_export'],'formal_export_wrong_run')
    require(exported_names==set(selected),'formal_exported_names')
    model=_leaf(target['source_model'],'source_model',reads);_exact(model,reads)
    require(model['scientific_domain']==target['scientific_domain'] and model['assumptions']==target['assumptions'] and model['admissibility'],'formal_source_model_binding')
    required_scopes={'scientific_review':{'assumptions','definitions','instances','coercions','origin','domain','noncircularity'},
                     'nonvacuity_review':{'admissible_model','hypotheses_satisfied'}}
    for key,scopes in required_scopes.items():
        require(value[key],'formal_'+key+'_missing')
        for ref in value[key]:
            r=_leaf(ref,key,reads);_exact(r,reads);a,_=_owned(ref,r)
            require(a['function'] in ('reviewer','senior') and r['owner']['binding']!=value['admission']['binding'],'formal_independent_review_owner')
            require(r['decision']=='approved' and r['target']==value['target'] and r['source_model']==target['source_model']
                    and r['exports']==value['exports'] and scopes<=set(r['scope']) and r['evidence'],'formal_review_incomplete')
            require(not r['recovery_claim'] or (target['scientific_domain']=='explicit_reconstruction' and not model['target_in_premises']),'formal_unearned_recovery')
    # Candidate write exclusion covers transitive tools, source/model, target,
    # profiles, qualification inputs and the independently compiled environment.
    protected=_trusted_references([value['target'],value['target_approval'],
                                   policy['review'],policy['native_mechanism_inventory']],reads)
    candidate_owners=[checker,*[records.owner(run['owner']) for run in (compiled,candidate,replay)]]
    for candidate_owner in candidate_owners:
        _exclude_trusted_writes(candidate_owner,protected)
    runtime=load_json(reference(value['toolchain']))
    inventory_roots=load_json(reference(runtime['prepared_file_inventory']))['roots']
    trusted_roots=[group['root'] for group in inventory_roots]
    require(not any(w==r or w.startswith(r+'/') or r.startswith(w.rstrip('/')+'/') for a in candidate_owners for w in a['fit']['writes'] for r in trusted_roots),'formal_runtime_write_overlap')
    for run_ref, checked, _, _ in authenticated:
        current,_,_=_execution(run_ref,reads)
        require(current==checked,'formal_export_run_changed')
        reference(current['output'],reads)
    return {'status':'current','record':reference_value,'axioms':axioms,
            'limits':['Pinned Lean kernel replay, not an independent verifier.','Scientific and model reviews are attributable judgments about exact versions.']}


def _write_once(path,value):
    """One immutable bounded JSON leaf in the admitted producer's namespace."""
    raw=(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
    require(len(raw)<=250000,'formal_leaf_byte_bound')
    path=local_path(path)
    if path.exists():
        require(path.read_bytes()==raw,'formal_immutable_leaf_collision')
        return {'path':str(path.relative_to(ROOT)),'sha256':sha(path)}
    with path.open('xb') as stream:
        stream.write(raw);stream.flush()
        import os
        os.fsync(stream.fileno())
    return {'path':str(path.relative_to(ROOT)),'sha256':sha(path)}


def _producer(binding,tag):
    require(isinstance(tag,str) and re.fullmatch(r'[A-Za-z0-9_-]{1,64}',tag),'formal_operation_tag')
    scope=admitted_scope(binding)
    current=local_path(ROOT/binding['task_path'],regular=True).read_bytes()
    task=json.loads(current);assignment=task['orchestration']['assignments'][binding['assignment']]
    admission=scope/('formal-admission-'+hashlib.sha256(current).hexdigest()+'.json')
    if admission.exists():require(admission.read_bytes()==current,'formal_admission_collision')
    else:
        with admission.open('xb') as stream:stream.write(current)
    folder=local_path(scope/('native-'+tag));folder.mkdir()
    owner={'binding':binding,'admission':{'path':str(admission.relative_to(ROOT)),'sha256':sha(admission)},'baseline':assignment['baseline']}
    return folder,owner


def _finish_execution(folder,owner,profile,qualification,phase,code,request,sources,objects,observation,output,compiled=None,imports=(),object_view=None):
    from run_confined import NATIVE_SELECTION
    observed=_write_once(folder/'run.json',observation)
    value={'schema_version':1,'kind':'formal_execution','phase':phase,'owner':owner,'profile':profile,
           'qualification':qualification,'toolchain':NATIVE_SELECTION,'code':code,'request':request,
           'sources':sources,'objects':objects,'observation':observed,'output':output,'compile':compiled,'imports':list(imports),'object_view':object_view}
    _shape(value,'execution')
    ref=_write_once(folder/'execution.json',value)
    # A failed attempt is retained, never relabeled or silently replaced.
    require(observation['status']=='passed','formal_execution_failed:'+ref['path'])
    return ref


def compile_module(*,binding,profile,qualification,source,module,source_root,tag,imports=(),session=None):
    """Compile a candidate or an independently prepared target template offline.

    Target preparation is a distinct admitted worker. The manager adopts and
    approves exact template/type/environment bytes before solver execution.
    `qualification=None` is reserved to the actual boundary-owner probe grant.
    """
    from run_confined import NativeSession,native_ref
    folder,owner=_producer(binding,tag);stage=folder/'stage';stage.mkdir()
    source_path=reference(source);source_root=local_path(ROOT/source_root)
    require(source_path==source_root.joinpath(*module.split('.')).with_suffix('.lean'),'formal_source_module')
    dependencies=[];roots=[];view=None;compiled_imports=[]
    for ref in imports:
        prior,_,_=_execution(ref,qualified=qualification is not None);compiled_imports.append(prior)
    if imports:view,dependencies,roots=_make_object_view(folder,owner,imports,compiled_imports,profile,stage)
    objects_target=stage.joinpath(*module.split('.')).with_suffix('.olean');objects_target.parent.mkdir(parents=True,exist_ok=True)
    runner=session or NativeSession(profile,binding=binding,qualification=qualification)
    require(runner.binding==binding and runner.profile_ref==profile and runner.qualification==qualification,'formal_session_binding')
    observation=runner.run('lean',['-R',str(source_root),'-o',str(objects_target),str(source_path)],
                           inputs=[source,*dependencies],staging=stage,module_paths=roots)
    _write_once(folder/'run.json',observation)
    # Only the supervisor created this empty configuration directory; remove it
    # after terminal reap so leanchecker's module scan sees declared object paths.
    if observation['terminal_reaped'] and observation['descendants_terminal']:
        empty=stage/'empty'
        if empty.exists():
            require(empty.is_dir() and not any(empty.iterdir()),'formal_unexpected_configuration_output');empty.rmdir()
    objects=[native_ref(p) for p in sorted(stage.rglob('*.olean*')) if p.is_file()]
    require(all(p.is_dir() or '.olean' in p.name for p in stage.rglob('*')),'formal_undeclared_output')
    request={'module':module,'source_root':str(source_root.relative_to(ROOT)),'object_root':str(stage.relative_to(ROOT)),
             'selected':[],'search_roots':[str(p.relative_to(ROOT)) for p in roots],'query':None}
    from run_confined import NATIVE_SELECTION
    compiler=load_json(reference(NATIVE_SELECTION))['lean']['binary']
    return _finish_execution(folder,owner,profile,qualification,'compile',compiler,
                             request,[source],objects,observation,None,imports=imports,object_view=view)


def export_module(*,binding,profile,qualification,compiled,selected,tag,imports=(),session=None,qualification_only=False):
    """Export canonical Name keys, or `?KEY` lookups in an earlier frozen env.

    Keys are returned by exported rows; use _name_key for a structural Name.
    Optional keys only report absence. A candidate export uses strict keys. The
    complete module declarations are exported in either mode, along with their
    transitive dependencies, so unrelated incomplete declarations cannot hide.
    """
    from run_confined import NativeSession,native_ref,native_profile
    _selected_names(list(selected))
    base,_,_=_execution(compiled,qualified=qualification is not None)
    require(base['phase']=='compile','formal_export_request')
    folder,owner=_producer(binding,tag);stage=folder/'stage';stage.mkdir()
    exporter=native_ref(ROOT/EXPORTER_PATH);compiled_imports=[]
    for ref in imports:
        dep,_,_=_execution(ref,qualified=qualification is not None);compiled_imports.append(dep)
    require(list(imports)==base['imports'],'formal_export_imports_binding')
    view,copies,paths=_make_object_view(folder,owner,[compiled,*imports],[base,*compiled_imports],profile,stage)
    inputs=[exporter,*copies];roots=[str(p.relative_to(ROOT)) for p in paths]
    roots += native_profile(profile)['lean_paths']
    require(len(set(roots))==len(roots),'formal_search_root_alias')
    output=stage/'declarations.jsonl'
    query=_write_once(folder/'query.json',list(selected))
    inputs.append(query)
    runner=session or NativeSession(profile,binding=binding,qualification=qualification)
    require(runner.binding==binding and runner.profile_ref==profile and runner.qualification==qualification,'formal_session_binding')
    require(type(qualification_only) is bool and (not qualification_only or qualification is None),'formal_qualified_probe_mode')
    # No candidate module paths in startup LEAN_PATH. Trusted main installs them
    # only after the frozen exporter has loaded and initializer execution is off.
    observation=runner.run('lean',['--run',str(ROOT/EXPORTER_PATH),*(['--qualification-only'] if qualification_only else []),base['request']['module'],str(output),
                                   ':'.join(str(ROOT/p) for p in roots),str(reference(query))],inputs=inputs,staging=stage)
    _write_once(folder/'run.json',observation)
    out_ref=native_ref(output) if output.exists() else None
    request=dict(base['request'],selected=list(selected),search_roots=roots,query=query)
    if qualification_only:request['qualification_only']=True
    return _finish_execution(folder,owner,profile,qualification,'export',exporter,request,
                             base['sources'],base['objects'],observation,out_ref,compiled,imports,view)


def replay_module(*,binding,profile,qualification,compiled,tag,imports=(),session=None):
    from run_confined import NativeSession,native_ref,NATIVE_SELECTION
    base,_,_=_execution(compiled,qualified=qualification is not None)
    folder,owner=_producer(binding,tag);stage=folder/'stage';stage.mkdir()
    compiled_imports=[]
    for ref in imports:
        dep,_,_=_execution(ref,qualified=qualification is not None);compiled_imports.append(dep)
    require(list(imports)==base['imports'],'formal_replay_imports_binding')
    view,inputs,roots=_make_object_view(folder,owner,[compiled,*imports],[base,*compiled_imports],profile,stage)
    runner=session or NativeSession(profile,binding=binding,qualification=qualification)
    require(runner.binding==binding and runner.profile_ref==profile and runner.qualification==qualification,'formal_session_binding')
    observation=runner.run('leanchecker',['--fresh',base['request']['module']],inputs=inputs,staging=stage,module_paths=roots)
    runtime=load_json(reference(NATIVE_SELECTION))
    request=dict(base['request'],search_roots=[str(p.relative_to(ROOT)) for p in roots])
    return _finish_execution(folder,owner,profile,qualification,'replay',runtime['lean']['rechecker'],request,
                             base['sources'],base['objects'],observation,None,compiled,imports,view)


def publish_check(*,binding,payload,tag):
    """Assemble only existing checked leaves and independent owner reviews.

    This produces no approval, changes no Task state and runs no compiler. Failed
    checks retain an immutable rejected-attempt record and raise a bounded error.
    """
    folder,owner=_producer(binding,tag)
    require(payload.get('admission')==owner,'formal_current_record_owner')
    records.shape(payload,'formal_check')
    ref=_write_once(folder/'formal-check.json',payload)
    exports={}
    token=_retained_proof.set(None)
    try:
        _validate_record(ref,exports=exports)
    finally:
        exports.clear();_retained_proof.reset(token)
    return ref
