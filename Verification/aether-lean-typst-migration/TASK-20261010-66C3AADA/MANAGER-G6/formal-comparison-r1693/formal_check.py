"""Versioned native formal evidence. Read APIs are pure and never run a compiler.

Producer functions below use the existing admitted native execution owner. Stored
statements, logical checking and attributable scientific/model reviews are separate.
Candidate stdout is diagnostic data; structural exports come from the frozen tool.
"""
from __future__ import annotations
import hashlib
import copy
from collections.abc import Mapping
import json
import re
import stat
from contextvars import ContextVar
from pathlib import Path
from source_records import (ROOT, RecordError, require, reference, load_json, sha,
                            local_path, admitted_scope, retained_scope)
import records_v2 as records

SCHEMA_PATH='tools/physics/schema/formal-runtime-v1.json'
SCHEMA_SHA256='8822fc501eccbd7db18b3cd09f0431c1ac7e9dec414d7a86d403b2e778bf5b1e'
EXPORTER_PATH='aether-flow-ontology/lean/Tools/Export.lean'
ALLOWED_AXIOMS={'propext','Classical.choice','Quot.sound'}
OBJECT_VIEW_BYTES=128 << 20
RAW_LINE_BYTES=8 << 20
RAW_DECLARATIONS=50000
_execution_stack=ContextVar('formal_execution_stack',default=())


def _shape(value,kind):
    from validate_research import schema_preflight,check_shape
    schema=load_json(reference({'path':SCHEMA_PATH,'sha256':SCHEMA_SHA256}))
    schema_preflight(schema)
    check_shape(value,schema['$defs'][kind],schema['$defs'])
    return value


def _leaf(ref,kind,reads=None):
    return _shape(load_json(reference(ref,reads)),kind)


def _exact(value,reads=None):
    for ref in records.refs(value): reference(ref,reads)


def _owned(ref,value):
    assignment=records.owner(value['owner'],writer_paths=[ref['path']])
    scope=retained_scope(value['owner']['binding'],value['owner']['admission'])
    require(reference(ref).is_relative_to(scope),'formal_record_owner_namespace')
    return assignment,scope


def _view_sources(compilations,profile,reads=None):
    """Canonical module-relative object set from authenticated compilations."""
    from run_confined import native_profile
    selected=native_profile(profile);runtime=load_json(reference(selected['selection'],reads))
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


def _object_view(ref,compilation_refs,compilations,profile,owner,staging,reads=None):
    """Pure mapping and byte validation; never creates or repairs a view."""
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
        require(not stat.S_IMODE(path.stat().st_mode)&0o222,'formal_view_not_readonly')
        if path.is_dir():actual_directories.add(path)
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
        path=reference(ref,reads);seen[name]=ref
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
            pending.extend((child,depth+1,follow) for child,follow in edges(value))
    return list(seen.values())


def _exclude_trusted_writes(assignment,protected):
    for ref in protected:
        require(not any(ref['path']==w or ref['path'].startswith(w.rstrip('/')+'/')
                        for w in assignment['fit']['writes']),'formal_trusted_write_overlap')


def _native_observation(ref,profile,reads=None):
    row=load_json(reference(ref,reads))
    from run_confined import NATIVE_RUN_KEYS,native_observation_context
    expected=NATIVE_RUN_KEYS.split()
    require(isinstance(row,dict) and set(row)==set(expected),'formal_native_run_shape')
    require(type(row['schema_version']) is int and row['schema_version']==1 and row['kind']=='native_run'
            and row['profile']==profile,'formal_native_run_version')
    require(hashlib.sha256(row['policy'].encode()).hexdigest()==row['policy_sha256'],'formal_native_policy_changed')
    require(row['status']=='passed' and row['exit_code']==0 and row['terminal_reaped'] is True
            and row['descendants_terminal'] is True and row['descendant_inventory_unknown'] is False
            and row['remaining_processes']==[] and row['errors']==[] and row['stop_reason'] is None,'formal_run_not_successful')
    require(type(row['elapsed_seconds']) in (float,int) and row['elapsed_seconds']>=0,'formal_elapsed')
    selected=native_observation_context(row,profile,reads=reads)
    require(row['elapsed_seconds']<selected['limits']['total_seconds']
            and row['peak_sampled_rss_bytes']<=selected['limits']['observed_rss_bytes']
            and row['peak_sampled_processes']<=selected['limits']['observed_processes']
            and row['peak_sampled_staging_bytes']<=selected['limits']['staging_output_bytes'],'formal_resource_exceeded')
    require(set(row['environment'])=={'PATH','HOME','TMPDIR','LANG','LEAN_SYSROOT','LEAN_PATH','XDG_CACHE_HOME','XDG_DATA_HOME'},'formal_environment_fields')
    require(row['argv'] and row['argv'][0]==str(ROOT/selected['tools'][row['tool']]['path']),'formal_executable_identity')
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
    from run_confined import NATIVE_SELECTION,validate_native_qualification
    require(value['toolchain']==NATIVE_SELECTION,'formal_toolchain_selection')
    if qualified:
        require(value['qualification'] is not None,'formal_run_unqualified')
        validate_native_qualification(value['qualification'],value['profile'])
    if value['qualification'] is None:
        require('control_records/physics/native-profiles' in assignment['fit']['writes'],'formal_qualification_owner')
    row=_native_observation(value['observation'],value['profile'],reads)
    from run_confined import native_observation_context
    native_observation_context(row,value['profile'],reads=reads,scope=scope)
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
                                          value['profile'],value['owner'],ROOT/row['staging'],reads)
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
        require(row['tool']=='lean' and row['argv'][1:]==['-R',str(source_root),'-o',str(expected),str(source)],'formal_compile_command')
        require(all(p.is_relative_to(ROOT/row['staging']) for p in objects),'formal_compile_output_scope')
    elif value['phase']=='export':
        require(row['tool']=='lean' and value['output'] is not None and request['selected'],'formal_export_run')
        code=reference(value['code'],reads)
        require(str(code.relative_to(ROOT))==EXPORTER_PATH,'formal_exporter_origin')
        require(request['query'] is not None and load_json(reference(request['query'],reads))==request['selected'], 'formal_query_binding')
        qualification_only=request.get('qualification_only',False)
        require(not qualification_only or value['qualification'] is None,'formal_qualified_probe_mode')
        require(row['argv'][1:]==['--run',str(code),*(['--qualification-only'] if qualification_only else []),module,str(reference(value['output'],reads)),
                                  ':'.join(str(ROOT/p) for p in request['search_roots']),str(reference(request['query'],reads))], 'formal_export_command')
        require(request['query'] in row['inputs'],'formal_query_not_declared')
        from run_confined import native_profile
        expected_roots=[*resolved_roots,*native_profile(value['profile'])['lean_paths']]
        require(request['search_roots']==expected_roots and row['inputs']==[value['code'],*resolved_objects,request['query']],'formal_export_declared_closure')
        # Candidate object roots are introduced by trusted main after frontend startup.
        require(all(str(ROOT/p) not in row['environment']['LEAN_PATH'].split(':') for p in resolved_roots),'formal_export_startup_shadow')
        require(row['module_paths']==[],'formal_export_startup_paths')
    else:
        require('qualification_only' not in request,'formal_replay_probe_mode')
        runtime=load_json(reference(value['toolchain']))
        require(value['code']==runtime['lean']['rechecker'] and row['tool']=='leanchecker'
                and row['argv'][1:]==['--fresh',module] and value['output'] is None,'formal_replay_command')
        require(all(str(ROOT/p) in row['environment']['LEAN_PATH'].split(':') for p in resolved_roots),'formal_replay_search_root')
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
    from run_confined import native_profile
    raw_limit=native_profile(run['profile'])['limits']['staging_output_bytes']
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
    for name,row in actual.items():
        require(not row['unsafe'] and not row['partial'],'formal_unsafe_or_partial_dependency')
        if name in frozen:
            fields=set(row)-({'body','dependencies'} if name in theorem_targets else set())
            frozen_row=frozen[name]
            require(all(row[k]==frozen_row[k] for k in fields),'formal_dependency_semantics_changed')
        else:
            require(name in actual_header['owned_declarations'] and name not in frozen_header['owned_declarations']
                    and name in frozen_header['missing'] and row['kind'] in ('theorem','definition')
                    and row['body'] is not None,'formal_unauthenticated_dependency')
    require(set(frozen_header['owned_declarations'])<=set(actual_header['owned_declarations']), 'formal_protected_declaration_removed')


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
    from run_confined import validate_native_qualification
    validate_native_qualification(q['boundary'],q['profile'])
    require(q['markers']==['CANDIDATE_INITIALIZER_EXECUTED','CANDIDATE_EXTENSION_INITIALIZED','CANDIDATE_EXTENSION_IMPORTED']
            and all(m in control['stdout']+control['stderr'] for m in q['markers']), 'formal_import_control_missing')
    require(all(m not in exported['stdout']+exported['stderr']+replayed['stdout']+replayed['stderr'] for m in q['markers']), 'formal_candidate_code_executed')
    require(exported['tool']=='lean' and exported['argv'][1:3]==['--run',str(reference(q['exporter']))]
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
    from run_confined import NATIVE_SELECTION,native_profile,native_inventory,validate_native_qualification
    require(value['toolchain']==NATIVE_SELECTION,'formal_environment_toolchain')
    require(value['adapter']=={'path':'tools/physics/formal_check.py','sha256':sha(__file__)},'formal_adapter_changed')
    profile=native_profile(value['profile']);validate_native_qualification(value['qualification'],value['profile'])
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


def _statement(statement,reads=None,*,environment=None,exports=None,compared_environment=None):
    records.shape(statement,'locator');require(statement['kind']=='lean_declaration' and statement['export'] is not None,'formal_statement_export_missing')
    target=records.target(statement['target'],reads)
    exported=records.leaf(statement['export'],'declaration_export',reads);_exact(exported,reads)
    require(all(exported[k]==statement[k] for k in ('source','module','declaration','declaration_kind','target')),'formal_statement_identity')
    expected=next((r for r in target['declarations'] if r['module']==statement['module'] and r['declaration']==statement['declaration']),None)
    env=environment or _environment(target['environment_closure'],reads)
    require(exported['environment_closure']==target['environment_closure'] and exported['exporter']==target['exporter']
            and exported['serializer']==env[0]['serializer'],'formal_statement_environment')
    run,actual_header,rows=_raw_export(exported['run'],reads,exports=exports)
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
    baseline,frozen_header,frozen=_raw_export(d['trusted_export'],reads,exports=exports)
    require(baseline['objects']==env[1]['objects'] and baseline['sources']==env[1]['sources'],
            'formal_statement_trusted_object_chain')
    require(baseline['compile']==env[0]['trusted_module'] and baseline['code']==target['exporter']
            and baseline['profile']==env[0]['profile'] and baseline['qualification']==env[0]['qualification'],'formal_statement_trusted_context')
    theorem_targets={r['declaration'] for r in target['declarations'] if r['declaration_kind']=='theorem'}
    same_environment=False
    if compared_environment is not None:
        checked_header,checked_rows,checked_frozen_header,checked_frozen,checked_targets=compared_environment
        # Each export was reauthenticated above. Reuse only the comparison
        # of the same validated pair for the same headers and theorem set.
        same_environment=(rows is checked_rows and frozen is checked_frozen
                          and actual_header==checked_header and frozen_header==checked_frozen_header
                          and theorem_targets==checked_targets)
    if not same_environment:
        _compare_environment(actual_header,rows,frozen_header,frozen,theorem_targets)
    if expected is not None:
        require(expected['declaration_kind']==row['kind'] and expected['elaborated_type']==exported['elaborated_type']
                and expected['serializer']==exported['serializer'],'formal_frozen_target_changed')
    return target,exported,row,env


def validate_statement(statement,reads=None):
    exports={}
    try:
        _statement(statement,reads,exports=exports)
        return {'status':'current','statement':statement,'proof':'unverified','limits':['Actual elaborated statement only; no proof or scientific acceptance.']}
    finally:exports.clear()


def validate_record(reference_value,reads=None):
    exports={}
    try:return _validate_record(reference_value,reads,exports=exports)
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
    theorem_targets=frozenset(selected)
    _compare_environment(actual_header,actual,frozen_header,frozen,theorem_targets)
    compared_environment=(actual_header,actual,frozen_header,frozen,theorem_targets)
    for name,row in actual.items():
        require(not row['unsafe'] and not row['partial'],'formal_unsafe_or_partial_dependency')
        if name in selected:
            require(row['kind']=='theorem','formal_target_declaration_changed')
            frozen_row=frozen[name]
            require(all(row[k]==frozen_row[k] for k in row if k not in ('body','dependencies')),'formal_target_declaration_changed')
            expected=_leaf(selected[name]['elaborated_type'],'elaborated_type',reads)
            require(expected['expression']==row['type'] and expected['universes']==row['universes'],'formal_target_type_changed')
            require(selected[name]['target_specification_source'] in trusted['sources'],'formal_target_specification_source')
    policy=records.leaf(value['trust_policy'],'axiom_policy',reads);_exact(policy,reads)
    require(policy['native_trust']=='forbidden' and policy['trusted_execution_closure']==target['environment_closure'],'formal_native_trust_or_closure')
    inventory=_leaf(policy['native_mechanism_inventory'],'native_inventory',reads);_exact(inventory,reads)
    review=_leaf(policy['review'],'trust_review',reads);_exact(review,reads)
    records.manager_owner(review['owner'],record=policy['review'])
    require(review['decision']=='approved' and review['environment']==target['environment_closure'] and review['native_inventory']==policy['native_mechanism_inventory']
            and all(review[k]==value[k] for k in ('toolchain','exporter','rechecker')) and inventory['toolchain']==value['toolchain']
            and inventory['sources'] and inventory['mechanisms'],'formal_trust_review')
    axioms=sorted(name for name,row in actual.items() if row['kind']=='axiom')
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
    exported_names=set()
    for ref in value['exports']:
        e=records.leaf(ref,'declaration_export',reads)
        locator={k:e[k] for k in ('source','module','declaration','declaration_kind','target')};locator.update(kind='lean_declaration',export=ref)
        _statement(locator,reads,environment=(env,trusted,serializer),exports=exports,
                   compared_environment=compared_environment)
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
    validate_record(ref)
    return ref
