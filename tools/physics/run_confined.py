#!/usr/bin/env python3
"""Deny-default Darwin execution with sampled RSS and fixed, size-bounded outputs.

The trusted supervisor reports RSS overshoot; polling is no kernel hard RSS cap.
Forking is denied. Output slots cannot be created, renamed or removed by the child.
The production gate remains closed until the actual qualification report passes.
"""
from __future__ import annotations

import ctypes
import hashlib
import json
import os
from pathlib import Path
import resource
import re
import selectors
import signal
import stat
import subprocess
import sys
import time

# Pin the adjacent source-record owner independently of imports and the working directory.
_SOURCE_RECORDS = Path(__file__).resolve().with_name('source_records.py')
_SOURCE_RECORDS_SHA256 = '5b1583bd9c866d6be3572018e534e4c8569883bb1e243691c0d431b9817453b9'
if hashlib.sha256(_SOURCE_RECORDS.read_bytes()).hexdigest() != _SOURCE_RECORDS_SHA256:
    raise RuntimeError('source_records_version_changed')
if 'source_records' in sys.modules and Path(sys.modules['source_records'].__file__).resolve() != _SOURCE_RECORDS:
    raise RuntimeError('source_records_origin_changed')
sys.path.insert(0, str(_SOURCE_RECORDS.parent))
from source_records import ROOT, local_path, admitted_scope, retained_scope, task_record


class ConfinementError(ValueError):
    pass

def rss_bytes(pid):
    library = ctypes.CDLL('/usr/lib/libproc.dylib', use_errno=True)
    data = ctypes.create_string_buffer(96)
    count = library.proc_pidinfo(pid, 4, 0, data, len(data))
    return int.from_bytes(data.raw[8:16], sys.byteorder) if count == len(data) else None

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


_RUNNER_SOURCE_SHA256 = digest(__file__)
_RETAINED_SOURCE_RECORDS = {
    'path': 'tools/physics/source_records.py',
    'sha256': 'd89722e132af19cd60dd78d1c8aa8bb83d5f664635a2d5cdeffedebd3704c538',
}
_RETAINED_FORMAL_RUNNER = {
    'path': 'tools/physics/run_confined.py',
    'sha256': 'd34c8670dda179182f788e5e7eb747dab363ed71e37850da03976939234b9e19',
}
_RETAINED_FORMAL_ARCHIVE = (
    'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/'
    'retired-tex-source-qualification/run_confined.py.original-bytes'
)


def scratch_usage(path, *, entry_limit=128):
    """Bounded descriptor-relative no-follow inventory of live temporary files."""
    root = local_path(path)
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    pending = [os.open(root, flags)]; entries = size = 0
    try:
        while pending:
            descriptor = pending.pop()
            try:
                with os.scandir(descriptor) as listing:
                    for item in listing:
                        try:
                            info = os.stat(item.name, dir_fd=descriptor, follow_symlinks=False)
                        except FileNotFoundError:
                            continue  # A native child may remove its own temporary file.
                        entries += 1
                        if entries > entry_limit:
                            raise ConfinementError('scratch_entry_limit')
                        if stat.S_ISLNK(info.st_mode):
                            raise ConfinementError('scratch_alias')
                        if stat.S_ISDIR(info.st_mode):
                            try:
                                pending.append(os.open(item.name, flags, dir_fd=descriptor))
                            except FileNotFoundError:
                                continue
                        elif stat.S_ISREG(info.st_mode) and info.st_nlink == 1:
                            size += info.st_size
                        else:
                            raise ConfinementError('scratch_nonregular_or_alias')
            finally:
                os.close(descriptor)
    finally:
        for descriptor in pending:
            os.close(descriptor)
    return {'entries': entries, 'bytes': size}


def clear_scratch(path):
    """Called only after the exact owned process has been reaped."""
    root = local_path(path)
    scratch_usage(root)
    def remove(directory):
        with os.scandir(directory) as listing:
            for item in listing:
                info = item.stat(follow_symlinks=False)
                if stat.S_ISDIR(info.st_mode):
                    remove(local_path(item.path))
                elif stat.S_ISREG(info.st_mode) and info.st_nlink == 1:
                    local_path(item.path, regular=True).unlink()
                else:
                    raise ConfinementError('scratch_cleanup_alias')
        directory.rmdir()
    remove(root)


# Historical TeX profiles and executable source preimages are retained as data.
# Profile -> qualification -> run is acyclic. Calibration publishes new leaves.
NATIVE_SELECTION = {'path': 'control_records/physics/runtime-selection-four-module-r7.json',
                    'sha256': 'b0cfa830185c29ed8dc1d610b144b0793acde29faea17a556075d7966e5e4bd3'}
NATIVE_CLEANUP_SECONDS = 60
NATIVE_DEFAULTS = {'total_seconds': 300, 'observed_rss_bytes': 4 << 30,
                 'staging_output_bytes': 128 << 20, 'diagnostic_bytes': 65536,
                 'observed_processes': 16, 'staging_entries': 4096}
# Explicit profiles may select the authorized 8 GiB RSS and 2,000,000,000-byte
# staging ceilings. Default limits remain 4 GiB RSS and 128 MiB staging.
NATIVE_MAXIMA = dict(NATIVE_DEFAULTS, observed_rss_bytes=8 << 30,
                     staging_output_bytes=2_000_000_000)
NATIVE_SYSTEM_READS = ['/System/Library', '/usr/lib', '/dev/null', '/dev/random', '/dev/urandom']
NATIVE_RUN_KEYS = 'schema_version kind profile qualification tool argv requested_arguments module_paths environment inputs staging cwd policy policy_sha256 status exit_code elapsed_seconds terminal_reaped descendants_terminal descendant_inventory_unknown observed_processes remaining_processes killed peak_sampled_rss_bytes peak_sampled_processes peak_sampled_staging_bytes stop_reason errors limits stdout stderr'


def native_ref(path):
    from source_records import sha
    path = local_path(path, regular=True)
    return {'path': str(path.relative_to(ROOT)), 'sha256': sha(path)}


def _closed(value, keys, code):
    from source_records import require
    require(isinstance(value, dict) and set(value) == set(keys.split()), code)


def native_profile(reference):
    """Pure validation of a closed, versioned host profile and prepared closure."""
    return _validate_profile(reference, native_ref(__file__))


def _profile_source_records(qualified_runner):
    """Authenticate the source operand for the live runner or an exact retained reader."""
    from source_records import reference, require

    live_runner = native_ref(__file__)
    live_source = native_ref(_SOURCE_RECORDS)
    require(live_runner['sha256'] == _RUNNER_SOURCE_SHA256
            and live_source['sha256'] == _SOURCE_RECORDS_SHA256, 'native_owner_changed')
    if qualified_runner == live_runner:
        return live_source
    from retained_evidence import PRE_CLEANUP_RUNNER, retained_source

    if qualified_runner == PRE_CLEANUP_RUNNER:
        retained_source(qualified_runner)
    else:
        require(qualified_runner == _RETAINED_FORMAL_RUNNER, 'native_owner_changed')
        reference({'path': _RETAINED_FORMAL_ARCHIVE, 'sha256': qualified_runner['sha256']})
    retained_source(_RETAINED_SOURCE_RECORDS)
    return _RETAINED_SOURCE_RECORDS


def _validate_profile(reference, qualified_runner):
    """Apply the exact profile checks to a current or independently bound reader basis."""
    from source_records import reference as reopen, load_json, require
    p = load_json(reopen(reference))
    _closed(p, 'schema_version kind purpose selection host runner source_records tools limits system_reads lean_paths runtime_inventory', 'native_profile_shape')
    require(type(p['schema_version']) is int and p['schema_version'] == 1 and
            p['kind'] == 'physics_native_profile' and p['purpose'] in ('initial_qualification', 'pilot_calibrated'), 'native_profile_version')
    require(p['selection'] == NATIVE_SELECTION, 'native_runtime_selection')
    selected = load_json(reopen(p['selection']))
    require(p['host'] == {'system': os.uname().sysname, 'release': os.uname().release,
                         'machine': os.uname().machine} and sys.platform == 'darwin', 'native_host_changed')
    require(p['runner'] == qualified_runner and p['source_records'] == _profile_source_records(qualified_runner),
            'native_owner_changed')
    require(p['system_reads'] == NATIVE_SYSTEM_READS and p['runtime_inventory'] == selected['prepared_file_inventory'], 'native_runtime_roots')
    _closed(p['limits'], ' '.join(NATIVE_MAXIMA), 'native_limits_shape')
    require(all(type(v) is int and 0 < v <= NATIVE_MAXIMA[k] for k,v in p['limits'].items()), 'native_limit_ceiling')
    require(set(p['tools']) == {'lean','lake','leanchecker','typst','sandbox'}, 'native_tool_set')
    for name, ref in [('lean',selected['lean']['binary']),('lake',selected['lean']['lake']),
                      ('leanchecker',selected['lean']['rechecker']),('typst',selected['typst']['binary'])]:
        require(p['tools'][name] == ref, 'native_tool_selection'); reopen(ref)
    sandbox = p['tools']['sandbox']
    require(set(sandbox) == {'path','sha256'} and sandbox['path'] == '/usr/bin/sandbox-exec'
            and digest(sandbox['path']) == sandbox['sha256'], 'native_sandbox_changed')
    expected = sorted(str(x.relative_to(ROOT)) for x in
                      (ROOT/'aether-flow-ontology/lean/.lake/packages').glob('*/.lake/build/lib/lean') if x.is_dir())
    require(p['lean_paths'] == expected, 'native_package_paths_changed')
    return p


def native_inventory(profile):
    """Authenticate every prepared file/link and reject additions in read subtrees."""
    from source_records import reference, load_json, require, sha
    inventory = load_json(reference(profile['runtime_inventory']))
    require(set(inventory) == {'method','roots','seconds'} and len(inventory['roots']) == 4, 'native_inventory_shape')
    results = []
    for group in inventory['roots']:
        root = local_path(ROOT/group['root']); declared = {}; ordered = hashlib.sha256()
        for shard in group['shards']:
            data = reference({'path':shard['path'],'sha256':shard['sha256']}).read_bytes()
            require(len(data) == shard['bytes'] and len(data) <= 250000, 'native_inventory_shard')
            ordered.update(data)
            for line in data.decode().splitlines():
                # Exact prepared-inventory owner order; paths are project-relative.
                hexdigest, size, kind, raw = line.split('\t')
                name = str(Path(raw).relative_to(group['root']))
                require(name not in declared and not Path(name).is_absolute() and '..' not in Path(name).parts, 'native_inventory_alias')
                declared[name] = (hexdigest, int(size), kind)
        require(ordered.hexdigest() == group['ordered_inventory_sha256'] and len(declared) == group['file_count'], 'native_inventory_digest')
        actual = set(); total = 0
        for directory, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = [d for d in dirs if d not in group['excludes']]
            for name in [*files, *[d for d in dirs if (Path(directory)/d).is_symlink()]]:
                path = Path(directory)/name; rel = str(path.relative_to(root)); actual.add(rel)
                require(rel in declared, 'native_runtime_addition')
                expected, size, kind = declared[rel]
                if path.is_symlink():
                    raw = os.readlink(path).encode(); observed = hashlib.sha256(raw).hexdigest()
                    require(kind == 'symlink' and path.resolve().is_relative_to(root), 'native_runtime_link_escape')
                    observed_size = len(raw)
                else:
                    require(kind == 'file' and path.stat().st_nlink == 1, 'native_runtime_alias')
                    observed = sha(path); observed_size = path.stat().st_size
                require(observed == expected and observed_size == size, 'native_runtime_changed')
                total += size
        require(actual == set(declared) and total == group['bytes'], 'native_runtime_closure')
        results.append({'root':group['root'],'files':len(actual),'bytes':total})
    return results


def create_native_profile(path, binding, *, purpose='initial_qualification', limits=None):
    """Explicit admitted preparation only. No dependency resolution or execution."""
    from source_records import load_json, reference, require
    admitted_scope(binding)
    task = task_record(binding)
    writes = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
    path = local_path(path)
    require(path.is_relative_to(ROOT/'control_records/physics/native-profiles') and
            any(str(path.relative_to(ROOT)).startswith(w.rstrip('/')+'/') for w in writes), 'native_profile_write_grant')
    selected = load_json(reference(NATIVE_SELECTION))
    tools = {'lean': selected['lean']['binary'], 'lake': selected['lean']['lake'],
             'leanchecker':selected['lean']['rechecker'], 'typst':selected['typst']['binary'],
             'sandbox':{'path':'/usr/bin/sandbox-exec','sha256':digest('/usr/bin/sandbox-exec')}}
    profile = {'schema_version':1, 'kind':'physics_native_profile', 'purpose':purpose,
               'selection':NATIVE_SELECTION,
               'host':{'system':os.uname().sysname,'release':os.uname().release,'machine':os.uname().machine},
               'runner':native_ref(__file__), 'source_records':native_ref(_SOURCE_RECORDS),
               'tools':tools, 'limits':dict(NATIVE_DEFAULTS, **(limits or {})),
               'system_reads':NATIVE_SYSTEM_READS,
               'lean_paths':sorted(str(p.relative_to(ROOT)) for p in (ROOT/'aether-flow-ontology/lean/.lake/packages').glob('*/.lake/build/lib/lean') if p.is_dir()),
               'runtime_inventory':selected['prepared_file_inventory']}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(profile, stream, sort_keys=True, indent=2); stream.write('\n')
    ref = native_ref(path); native_profile(ref)
    return ref


class _BSDInfo(ctypes.Structure):
    _fields_ = [(name,ctypes.c_uint32) for name in
                ('flags','status','xstatus','pid','ppid','uid','gid','ruid','rgid','svuid','svgid','reserved')]+[
                    ('comm',ctypes.c_char*16),('name',ctypes.c_char*32)]+[
                    (name,ctypes.c_uint32) for name in ('nfiles','pgid','pjobc','e_tdev','e_tpgid','nice')]+[
                    ('start_sec',ctypes.c_uint64),('start_usec',ctypes.c_uint64)]


def native_processes():
    """PID, parent/group, start identity, state and RSS only; no process arguments."""
    lib = ctypes.CDLL('/usr/lib/libproc.dylib', use_errno=True)
    count = lib.proc_listallpids(None,0)
    if count <= 0 or count > 100000:
        raise ConfinementError('process_inventory_unavailable')
    ids = (ctypes.c_int*(count+256))()
    count = lib.proc_listallpids(ids,ctypes.sizeof(ids))
    result = {}
    for pid in ids[:count]:
        info = _BSDInfo()
        if lib.proc_pidinfo(pid,3,0,ctypes.byref(info),ctypes.sizeof(info)) != ctypes.sizeof(info):
            continue
        result[pid] = {'pid':pid,'ppid':info.ppid,'pgid':info.pgid,'start':[info.start_sec,info.start_usec],
                       'state':info.status,'rss':rss_bytes(pid)}
    return result


def native_owned_snapshot(all_processes, known):
    """Only a currently matching PID/start identity can establish ancestry."""
    owned = {pid for pid,row in known.items()
             if pid in all_processes and all_processes[pid]['start'] == row['start']}
    changed = True
    while changed:
        changed = False
        for pid,row in all_processes.items():
            if row['ppid'] in owned and pid not in owned:
                # A reused formerly owned PID is never newly adopted as a child.
                if pid not in known or row['start'] == known[pid]['start']:
                    owned.add(pid); changed = True
    return {pid:all_processes[pid] for pid in owned}


def validate_native_qualification(qualification, profile_ref, *, consumer=None):
    """Retained owner provenance and exact observed cases, never a pass flag alone."""
    return _validate_qualification(qualification, profile_ref, native_ref(__file__), consumer=consumer)


def _validate_qualification(qualification, profile_ref, qualified_runner, *, consumer=None):
    from source_records import reference, load_json, require
    from records_v2 import owner
    require(consumer is None or qualified_runner == native_ref(__file__), 'native_boundary_unqualified')
    qpath=reference(qualification); q=load_json(qpath)
    _closed(q, 'schema_version kind profile runner status checks limits owner', 'native_qualification_shape')
    require(type(q['schema_version']) is int and q['schema_version']==1 and q['kind']=='native_boundary_qualification'
            and q['status']=='passed' and q['profile']==profile_ref and q['runner']==qualified_runner, 'native_boundary_unqualified')
    producer=owner(q['owner'],writer_paths=[qualification['path'],profile_ref['path']])
    scope=retained_scope(q['owner']['binding'],q['owner']['admission'])
    require(qpath.is_relative_to(scope) and 'control_records/physics/native-profiles' in producer['fit']['writes'], 'native_qualification_owner')
    expected={'lean_boundary','lean_cancel','lake_boundary','lake_cancel','typst_read','typst_offline_attempt','typst_cancel','typst_version'}
    require(isinstance(q['checks'],dict) and set(q['checks'])==expected, 'native_qualification_coverage')
    for case,ref in q['checks'].items():
        path=reference(ref); require(path.is_relative_to(scope), 'native_qualification_check_owner')
        row=load_json(path)
        _closed(row,NATIVE_RUN_KEYS,'native_qualification_run_shape')
        _observation_context(row, profile_ref, qualified_runner, scope=scope)
        require(row.get('kind')=='native_run' and type(row.get('schema_version')) is int and row['schema_version']==1
                and row.get('profile')==profile_ref and row.get('qualification') is None
                and row.get('terminal_reaped') is True and row.get('descendants_terminal') is True
                and not row.get('errors') and not row.get('descendant_inventory_unknown'), 'native_qualification_run')
        require(row.get('tool')==case.split('_')[0], 'native_qualification_tool')
        # The actual Lean socket EPERM observation qualifies this shared policy.
        # Typst's generic DNS/download failure is only an attempted offline route.
        policy_tokens=re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^()\s]+',row.get('policy',''))
        bare=[t for t in policy_tokens if not t.startswith('"')]
        require('(deny default)' in row.get('policy','') and '(allow default)' not in row['policy']
                and not any(t.startswith('network') or t in ('import','define') for t in bare), 'native_network_policy')
        if case.endswith('_boundary'):
            require(row.get('status')=='passed' and row.get('exit_code')==0
                    and all(label+':' in row.get('stdout','') for label in ('read','write','network','hardlink'))
                    and 'UNEXPECTED_SUCCESS' not in row['stdout'], 'native_qualification_denial')
            require('network:operation not permitted (error code: 1)' in row['stdout'], 'native_socket_denial_missing')
        elif case.endswith('_cancel'):
            require(row.get('status')=='cancelled' and row.get('exit_code')!=0 and row.get('killed'), 'native_qualification_cancel')
            if case=='lake_cancel':
                require(row.get('peak_sampled_processes',0)>=2 and len(row.get('observed_processes',[]))>=2, 'native_lake_children_unobserved')
        elif case=='typst_version':
            require(row.get('status')=='passed' and row.get('exit_code')==0 and 'typst 0.15.1' in row.get('stdout',''), 'native_typst_version')
        else:
            require(row.get('status')=='tool_failure' and row.get('exit_code')!=0, 'native_typst_denial')
            if case=='typst_read':
                require(any(s in row.get('stderr','').lower() for s in ('permission denied','operation not permitted','access denied')), 'native_typst_read_denial')
            else:
                require('failed to download package' in row.get('stderr','').lower(), 'native_typst_offline_attempt_missing')
        for input_ref in row.get('inputs',[]): reference(input_ref)
    if consumer is not None:
        task=task_record(consumer)
        writes=task['orchestration']['assignments'][consumer['assignment']]['fit']['writes']
        protected=[qualification,profile_ref,q['runner'],q['owner']['admission'],*q['checks'].values()]
        require(not any(any(r['path']==w or r['path'].startswith(w.rstrip('/')+'/') for w in writes) for r in protected), 'native_candidate_qualification_write_overlap')
    return q


def native_context(profile,tool,arguments,files,staging,paths,cwd):
    """Pure deterministic command, policy and environment for a native request."""
    from source_records import reference, load_json, require
    arguments=list(arguments)
    require(not any(a.startswith(('--plugin','--load-dynlib','--dynlib','--server','--setup','--lake','--print-prefix')) for a in arguments),'native_untrusted_configuration')
    if tool=='lake':
        require(arguments[:2]==['env','lean'] and not any(x in arguments for x in ('update','build','script','exe','--run')),'native_lake_route')
        # Only the pinned one-command spawn/wait route, with inert configuration.
        # A Lean lakefile can execute hooks inside Lake's fork-capable process.
        import tomllib
        config=cwd/'lakefile.toml';manifest=cwd/'lake-manifest.json'
        require(config in files and manifest in files and not cwd.is_relative_to(staging)
                and not any(p==cwd/'lakefile.lean' for p in files),'native_lake_readonly_configuration')
        parsed=tomllib.loads(config.read_text())
        require(set(parsed)=={'name','version'} and isinstance(parsed['name'],str)
                and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',parsed['name'])
                and isinstance(parsed['version'],str) and re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+',parsed['version']),'native_lake_minimal_configuration')
        require(json.loads(manifest.read_text())=={'version':'1.2.0','name':parsed['name'],'lakeDir':'.lake',
                'packagesDir':'.lake/packages','packages':[]},'native_lake_empty_manifest')
    if tool=='leanchecker':
        require(len(arguments)==2 and arguments[0]=='--fresh' and re.fullmatch(r'[A-Za-z][A-Za-z0-9_.]*',arguments[1]),'native_recheck_route')
    exe=str(ROOT/profile['tools'][tool]['path'])
    module_dirs={parent for p in paths for f in files if f.is_relative_to(p)
                 for parent in f.parents if parent.is_relative_to(p)}
    runtime = load_json(reference(profile['selection']))
    runtime_roots = [ROOT/runtime['lean']['root'], ROOT/'aether-flow-ontology/lean/.lake/packages',
                     ROOT/runtime['typst']['font_root']]
    policy = '(version 1)(deny default)(deny file-link file-clone)(allow sysctl-read)'
    parents = {parent for p in [*runtime_roots,*files,staging,cwd,Path(exe)] for parent in p.parents}
    for parent in sorted(parents):
        policy += '(allow file-read-metadata (literal '+json.dumps(str(parent))+'))'
    if tool=='lake':
        lean = str(ROOT/profile['tools']['lean']['path'])
        policy += '(allow process-exec (require-all (literal '+json.dumps(exe)+') (process-path "/usr/bin/sandbox-exec")))'
        policy += '(allow process-fork (process-path '+json.dumps(exe)+'))'
        policy += '(allow process-exec (require-all (literal '+json.dumps(lean)+') (process-path '+json.dumps(exe)+')))'
    else:
        policy += '(allow process-exec (literal '+json.dumps(exe)+'))'
    for path in [*runtime_roots, *[Path(p) for p in profile['system_reads'] if Path(p).is_dir()]]:
        policy += '(allow file-read* (subpath '+json.dumps(str(path))+'))'
    for path in sorted((ROOT/'aether-flow-ontology/lean/.lake/packages').glob('*/.git')):
        policy += '(deny file-read* (subpath '+json.dumps(str(path))+'))'
    for path in [Path('/'), cwd, *sorted(module_dirs), *files, Path(exe), *[Path(p) for p in profile['system_reads'] if not Path(p).is_dir()]]:
        policy += '(allow file-read* (literal '+json.dumps(str(path))+'))'
    policy += '(allow file-read* file-write* (subpath '+json.dumps(str(staging))+'))'
    policy += '(allow file-write-data (literal "/dev/null"))'
    # No inherited HOME, search path, loader options, credentials or package cache.
    empty = staging/'empty'
    env = {'PATH':str(ROOT/runtime['lean']['root']/'bin'), 'HOME':str(empty), 'TMPDIR':str(empty),
           'LANG':'en_US.UTF-8', 'LEAN_SYSROOT':str(ROOT/runtime['lean']['root']),
           'LEAN_PATH':os.pathsep.join(str(p) for p in paths+[ROOT/p for p in profile['lean_paths']]),
           'XDG_CACHE_HOME':str(empty), 'XDG_DATA_HOME':str(empty)}
    if tool=='typst':
        require(arguments and arguments[0] in ('compile','eval','query','fonts','--version'), 'native_typst_route')
        if arguments[0]!='--version':
            arguments=[arguments[0],'--ignore-system-fonts','--ignore-embedded-fonts','--font-path',str(ROOT/runtime['typst']['font_root']),
                       '--package-path',str(empty),'--package-cache-path',str(empty),*arguments[1:]]
    command=['/usr/bin/sandbox-exec','-p',policy,exe,*arguments]
    return command,env,policy


def native_observation_context(row,profile_ref,*,reads=None,scope=None):
    """Recompute stored context; its self-reported policy digest is insufficient."""
    return _observation_context(row, profile_ref, native_ref(__file__), reads=reads, scope=scope)


def _observation_context(row, profile_ref, qualified_runner, *, reads=None, scope=None):
    from source_records import reference,require
    _closed(row,NATIVE_RUN_KEYS,'native_observation_shape')
    profile=_validate_profile(profile_ref, qualified_runner)
    require(row['profile']==profile_ref and row['tool'] in ('lean','lake','leanchecker','typst'),'native_observation_profile')
    require(row['limits']=='Seatbelt file/network/exec and inherited fork rules; per-file RLIMIT_FSIZE; sampled aggregate RSS/process/output bounds, no aggregate kernel quota.','native_observation_limits')
    require(isinstance(row['requested_arguments'],list) and len(row['requested_arguments'])<=64 and
            all(isinstance(a,str) and len(a)<8192 and '\0' not in a for a in row['requested_arguments']),'native_observation_arguments')
    staging=local_path(ROOT/row['staging']);cwd=local_path(ROOT/row['cwd'])
    files=[reference(r,reads) for r in row['inputs']]
    paths=[local_path(ROOT/p) for p in row['module_paths']]
    require(len(files)<=10000 and len(set(files))==len(files) and len(paths)<=32 and len(set(paths))==len(paths),'native_observation_path_bound')
    require(not any(f.is_relative_to(staging) for f in files),'native_observation_input_write_overlap')
    require(all(any(f.is_relative_to(p) for f in files) for p in paths) and
            not any(p.is_relative_to(staging) or staging.is_relative_to(p) for p in paths),'native_observation_module_roots')
    if scope is not None:
        require(staging.is_relative_to(scope) and staging!=scope and cwd.is_relative_to(scope),'native_observation_owner_scope')
    command,env,policy=native_context(profile,row['tool'],row['requested_arguments'],files,staging,paths,cwd)
    require(row['argv']==command[3:] and row['environment']==env and row['policy']==policy
            and row['policy_sha256']==hashlib.sha256(policy.encode()).hexdigest(),'native_observation_context_changed')
    return profile


def _supervise_native(command, environment, *, cwd, staging, limits, timeout,
                      cancel=None, expect_child=False):
    """Internal process mechanics; the caller supplies its admitted pinned context.

    This function grants no execution authority or qualification. NativeSession
    retains its complete owner, profile, input and command gates. Other trusted
    callers require their own exact admission and qualified context before use.
    The launch timestamp lets the caller retain post-input-check elapsed timing.
    """
    def bounds():
        resource.setrlimit(resource.RLIMIT_FSIZE,(limits['staging_output_bytes'],limits['staging_output_bytes']))
        resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    process=subprocess.Popen(command,cwd=cwd,env=environment,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                             start_new_session=True,preexec_fn=bounds)
    launched=time.monotonic(); tracked={}; peak_rss=peak_count=peak_bytes=0; stop=None; errors=[]; killed=[]
    inventory_unknown=False
    selector=selectors.DefaultSelector(); buffers={'stdout':bytearray(),'stderr':bytearray()}; terminal=None
    for stream,name in ((process.stdout,'stdout'),(process.stderr,'stderr')):
        os.set_blocking(stream.fileno(),False); selector.register(stream,selectors.EVENT_READ,name)
    def observe():
        owned=native_owned_snapshot(native_processes(),tracked)
        tracked.update({pid:row for pid,row in owned.items() if pid not in tracked})
        return {pid:row for pid,row in owned.items() if row['state']!=5}
    def kill_child():
        # Popen owns the unreaped direct child. This route needs no inventory.
        # Popen checks its own returncode before signaling; never kill a
        # numeric PID after the original child has already been reaped.
        if process.returncode is None:
            try: process.kill()
            except ProcessLookupError: pass
            except OSError as exc: errors.append({'operation':'kill_direct_child','errno':exc.errno})
    def kill_owned(live):
        for pid,row in live.items():
            if pid==process.pid and process.returncode is not None: continue
            current=native_processes().get(pid)
            if current and current['start']==row['start']:
                try: os.kill(pid,signal.SIGKILL); killed.append({'pid':pid,'start':row['start']})
                except ProcessLookupError: pass
                except OSError as exc: errors.append({'operation':'kill_owned','errno':exc.errno})
    try:
        # Before the first wait/poll, the direct child's PID cannot be reused.
        initial_process=native_processes().get(process.pid)
        if initial_process is None:
            raise ConfinementError('original_process_identity_unavailable')
        tracked[process.pid]=initial_process
        while True:
            live=observe(); process.poll()
            peak_count=max(peak_count,len(live)); current_rss=sum(r['rss'] or 0 for r in live.values()); peak_rss=max(peak_rss,current_rss)
            usage=scratch_usage(staging,entry_limit=limits['staging_entries']); peak_bytes=max(peak_bytes,usage['bytes'])
            elapsed=time.monotonic()-launched
            if cancel is not None and cancel.is_set(): stop=stop or 'cancelled'
            if elapsed>=timeout: stop=stop or 'timeout'
            if peak_count>limits['observed_processes']: stop=stop or 'process_limit'
            if peak_rss>limits['observed_rss_bytes']: stop=stop or 'memory_limit'
            if peak_bytes>limits['staging_output_bytes']: stop=stop or 'staging_limit'
            if any(r['rss'] is None for r in live.values()) and elapsed>0.1: stop=stop or 'rss_unavailable'
            if process.returncode is not None and any(pid!=process.pid for pid in live): stop=stop or 'surviving_descendants'
            if stop:
                kill_owned(live)
                if terminal is None: terminal=time.monotonic()+NATIVE_CLEANUP_SECONDS
            for key,_ in selector.select(0.01):
                chunk=os.read(key.fileobj.fileno(),65536)
                if not chunk: selector.unregister(key.fileobj); continue
                left=limits['diagnostic_bytes']-len(buffers[key.data]);buffers[key.data].extend(chunk[:max(0,left)])
                if len(chunk)>left: stop=stop or 'diagnostic_limit'
            if process.returncode is not None and not live and not selector.get_map(): break
            if terminal is not None and time.monotonic()>=terminal: break
    except BaseException as exc:
        stop=stop or 'supervisor_error';errors.append({'operation':'monitor','type':type(exc).__name__,'message':str(exc)[:500]})
        inventory_unknown=True
        kill_child()
        try: kill_owned(observe()); inventory_unknown=False
        except (OSError,ValueError) as cleanup:
            errors.append({'operation':'descendant_cleanup','type':type(cleanup).__name__,'message':str(cleanup)[:500]})
    finally:
        if process.returncode is None:
            kill_child()
        if terminal is None:
            terminal = time.monotonic() + NATIVE_CLEANUP_SECONDS
        try: process.wait(timeout=max(0, terminal - time.monotonic()))
        except subprocess.TimeoutExpired: errors.append({'operation':'wait','code':'owned_process_blocked'})
        selector.close(); process.stdout.close(); process.stderr.close()
    try: remaining=observe()
    except (OSError,ValueError) as exc:
        inventory_unknown=True; remaining={}
        errors.append({'operation':'final_inventory','type':type(exc).__name__,'message':str(exc)[:500]})
    if expect_child and not any(pid!=process.pid for pid in tracked):
        # Sampling cannot certify a child which exited/reparented before
        # its first identity observation. Never infer emptiness from that.
        inventory_unknown=True
        errors.append({'operation':'lake_child_coverage','code':'child_identity_never_observed'})
    status='blocked_owned_process' if inventory_unknown or remaining or process.returncode is None else (stop or ('passed' if process.returncode==0 else 'tool_failure'))
    return {
        'status': status,
        'exit_code': process.returncode,
        'terminal_reaped': process.returncode is not None,
        'descendants_terminal': not remaining and (not inventory_unknown),
        'descendant_inventory_unknown': inventory_unknown,
        'observed_processes': list(tracked.values()),
        'remaining_processes': list(remaining.values()),
        'killed': killed,
        'peak_sampled_rss_bytes': peak_rss,
        'peak_sampled_processes': peak_count,
        'peak_sampled_staging_bytes': peak_bytes,
        'stop_reason': stop,
        'errors': errors,
        **{key: bytes(value).decode('utf-8', errors='replace') for key, value in buffers.items()}}, launched


class NativeSession:
    """Admitted native execution. RSS, count and aggregate bytes are sampled bounds.

    Seatbelt enforces file/network/exec restrictions and inherited fork policy.
    RLIMIT_FSIZE caps each output file. PID/start observations and group ownership
    bound cleanup; this does not claim a kernel process-tree or aggregate quota.
    """
    def __init__(self, profile, *, binding, qualification=None):
        from source_records import reference, load_json, require
        self.binding = dict(binding); self.scope = admitted_scope(binding)
        self.profile_ref = profile; self.profile = native_profile(profile)
        self.inventory = native_inventory(self.profile)
        self.qualification = qualification
        if qualification is None:
            task = task_record(binding)
            grants = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
            require('control_records/physics/native-profiles' in grants, 'native_qualification_authority')
        else:
            validate_native_qualification(qualification,profile,consumer=binding)
        self.started = time.monotonic()

    def run(self, tool, arguments, *, inputs, staging, module_paths=(), cwd=None, cancel=None, timeout=None):
        from source_records import reference, load_json, require, sha
        require(tool in {'lean','lake','leanchecker','typst'}, 'native_tool_not_selected')
        require(isinstance(arguments,list) and len(arguments)<=64 and all(isinstance(a,str) and len(a)<8192 and '\0' not in a for a in arguments), 'native_arguments')
        scope = admitted_scope(self.binding)
        require(scope == self.scope, 'native_owner_scope_changed')
        require(native_profile(self.profile_ref) == self.profile, 'native_profile_changed')
        staging = local_path(staging)
        require(staging.is_relative_to(scope) and staging.is_dir() and staging != scope, 'native_staging_scope')
        scratch_usage(staging,entry_limit=self.profile['limits']['staging_entries'])
        cwd = staging if cwd is None else local_path(cwd)
        require(cwd.is_relative_to(scope) and cwd.is_dir(), 'native_cwd_scope')
        task = task_record(self.binding)
        reads = task['orchestration']['assignments'][self.binding['assignment']]['fit']['reads']
        files = [reference(r,reads) for r in inputs]
        require(len(files)<=10000 and len(set(files))==len(files), 'native_input_count_or_alias')
        # Never include a mutable candidate subtree as an unbounded read/search grant.
        paths = [local_path(p) for p in module_paths]
        require(len(paths)<=32 and len(set(paths))==len(paths) and
                all(p.is_dir() and any(f.is_relative_to(p) for f in files) for p in paths), 'native_module_path')
        require(not any(p.is_relative_to(staging) or staging.is_relative_to(p) for p in paths), 'native_module_write_overlap')
        initial = {str(p):sha(p) for p in files}
        require(not any(p.is_relative_to(staging) for p in files), 'native_input_write_overlap')
        require(not any(a.startswith(('--plugin','--load-dynlib','--dynlib','--server','--setup','--lake','--print-prefix')) for a in arguments), 'native_untrusted_configuration')
        if tool == 'lake':
            require(arguments[:2]==['env','lean'] and not any(x in arguments for x in ('update','build','script','exe','--run')), 'native_lake_route')
        if tool == 'leanchecker':
            require(len(arguments)==2 and arguments[0]=='--fresh' and re.fullmatch(r'[A-Za-z][A-Za-z0-9_.]*',arguments[1]), 'native_recheck_route')
        profile = self.profile; limits = profile['limits']; exe = str(ROOT/profile['tools'][tool]['path'])
        for row in profile['tools'].values():
            require(sha(row['path'] if row['path'].startswith('/') else ROOT/row['path'])==row['sha256'], 'native_tool_changed')
        maximum = limits['total_seconds'] if timeout is None else timeout
        require(type(maximum) in (int,float) and 0 < maximum <= limits['total_seconds'], 'native_timeout')
        empty=staging/'empty';empty.mkdir(exist_ok=True)
        require(not any(empty.iterdir()),'native_empty_config')
        requested_arguments=list(arguments)
        command,env,policy=native_context(profile,tool,arguments,files,staging,paths,cwd)
        observation, launched = _supervise_native(
            command, env, cwd=cwd, staging=staging, limits=limits,
            timeout=maximum, cancel=cancel, expect_child=tool=='lake')
        post={str(p):sha(local_path(p,regular=True)) for p in files}
        require(initial==post, 'native_input_changed_during_run')
        return {
            'schema_version': 1,
            'kind': 'native_run',
            'profile': self.profile_ref,
            'qualification': self.qualification,
            'tool': tool,
            'argv': command[3:],
            'requested_arguments': requested_arguments,
            'module_paths': [str(p.relative_to(ROOT)) for p in paths],
            'environment': env,
            'inputs': inputs,
            'staging': str(staging.relative_to(ROOT)),
            'cwd': str(cwd.relative_to(ROOT)),
            'policy': policy,
            'policy_sha256': hashlib.sha256(policy.encode()).hexdigest(),
            'elapsed_seconds': time.monotonic() - launched,
            'limits': 'Seatbelt file/network/exec and inherited fork rules; per-file RLIMIT_FSIZE; sampled aggregate RSS/process/output bounds, no aggregate kernel quota.',
            **observation}


if __name__ == "__main__":
    print(json.dumps({"status": "blocked", "code": "historical_tex_execution_retired"}))
    raise SystemExit(78)
