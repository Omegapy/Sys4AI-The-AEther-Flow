"""Standard-library public API; optional packages only run inside the worker."""
from pathlib import Path
from ontology_core import (OntologyError, canonical_bytes, decode_json, load_project,
    read_bytes, require, safe_path, sha256)
from ontology_advanced import CONFIG, VERSION, load_advanced, load_extensions
from ontology_limits import limits as resolve_limits


def contract_asset(relative):
    package=Path(__file__).resolve().parents[1]
    candidates=[package.parents[1]/'ONTOLOGY-depo',package.parents[2]/'reference-assets/ONTOLOGY-depo']
    for directory in candidates:
        path=directory/relative
        if path.is_file(): return path
    raise OntologyError('missing_contract','The selected installed standards contract is absent: '+relative)


def _prepare(root,overrides=None):
    overrides=overrides or {}
    for path,data in overrides.items():
        safe_path(root,path,must_exist=False)
        require(isinstance(data,bytes),'invalid_override','Preview overrides must contain exact bytes.')
    cfg=load_advanced(root,required=True,_overrides=overrides)
    require(cfg['profiles'].get('standards',{}).get('enabled',False),'profile_disabled','Standards profile is disabled.')
    project=load_project(root,validate=False,_overrides={k:v for k,v in overrides.items() if k!=CONFIG and not k.startswith('ONTOLOGY/extensions/')})
    extensions,extra,sources=load_extensions(project,cfg,_overrides=overrides)
    allowed=set(project.config['project_files']+project.config['binding_files']+project.config.get('competency_files',[]))|{CONFIG}|set(extra)
    require(set(overrides)<=allowed,'canonical_scope','Preview includes unselected advanced files.')
    context=project.context(); context.pop('snapshot_sha256',None)
    context['advanced_version']=VERSION
    context['advanced_inputs']={CONFIG:sha256(overrides[CONFIG] if CONFIG in overrides else read_bytes(safe_path(root,CONFIG))),**extra}
    context['advanced_sources']=sources
    package=Path(__file__).resolve().parents[1]
    context['standards_profile_sha256']=sha256(package/'profiles/standards-v1.json')
    context['contracts']={relative:sha256(contract_asset(relative)) for relative in ('rules/finite-profile-v1.json','shapes/ontology-v1.ttl')}
    from ontology_reasoning import RULES
    rule_manifest=decode_json(read_bytes(contract_asset('rules/finite-profile-v1.json')))
    require(rule_manifest.get('schema_version')==1 and rule_manifest.get('version')=='1.0.0' and set(rule_manifest.get('rules',{}))==set(RULES),'unsupported_rule_profile','Selected finite rule manifest differs from the supported engine.')
    context['preview']=bool(overrides)
    context['snapshot_sha256']=sha256(canonical_bytes(context))
    shapes=[read_bytes(contract_asset('shapes/ontology-v1.ttl')).decode()]
    for ext in extensions:
        for ref in ext.get('shapes',[]): shapes.append((overrides[ref['path']] if ref['path'] in overrides else read_bytes(safe_path(root,ref['path']))).decode())
    payload={'records':project.records,'sources':project.sources+sources,'extensions':extensions,
             'context':context,'shapes':shapes,'inference_enabled':cfg['profiles'].get('inference',{}).get('enabled',False)}
    return cfg,payload,project


def health(root):
    from ontology_profiles import health as profile_health
    return profile_health(root,'standards')


def _select_export(payload,project,record_ids):
    require(isinstance(record_ids,list) and bool(record_ids) and
            all(isinstance(x,str) and x for x in record_ids) and len(set(record_ids))==len(record_ids),
            'invalid_record_selection','Select a nonempty array of unique exact record IDs.')
    require(not payload['context']['preview'],'invalid_record_selection','Record selection requires current canonical inputs, not preview overrides.')
    require(not any(d['severity']=='error' for d in project.diagnostics),
            'invalid_canonical','Record selection requires valid canonical records.')
    available={r['@id']:r for r in payload['records']}
    sources={canonical_bytes({k:s[k] for k in ('path','sha256','locator')}):s for s in payload['sources']}
    require(set(record_ids)<=set(available),'unselected_record','Selected record ID is not in the current canonical project.')
    records=[available[identifier] for identifier in sorted(record_ids)]
    require(all(r.get('lifecycle')=='approved' and r.get('fact_kind')=='asserted' and r.get('sources') and
                all(sources.get(canonical_bytes(s),{}).get('status')=='current' for s in r['sources']) for r in records),
            'unapproved_record','Selected records must be approved asserted records with current sources.')
    excluded=sorted(set(available)-set(record_ids))
    extension_ids=sorted(s['id'] for e in payload['extensions'] for field in ('axioms','annotations','negative_assertions') for s in e[field])
    selection={'schema_version':1,'record_ids':sorted(record_ids),'selected_records':len(records),
        'excluded_records':{'count':len(excluded),'sha256':sha256(canonical_bytes(excluded))},
        'excluded_extensions':{'count':len(extension_ids),'sha256':sha256(canonical_bytes(extension_ids))},
        'record_sources':{r['@id']:r['sources'] for r in records},
        'scope':'Complete selected asserted records and their source provenance; no implicit endpoint, extension or inference expansion.'}
    keys={canonical_bytes(s) for r in records for s in r['sources']}
    payload['records']=records; payload['sources']=[sources[k] for k in sorted(keys)]; payload['extensions']=[]
    payload['record_selection']=selection
    context=payload['context']; context.pop('snapshot_sha256',None)
    context['export_selection']=selection; context['snapshot_sha256']=sha256(canonical_bytes(context))


def call(root,operation,*,overrides=None,limits=None,cancel=None,expected_snapshot=None,**options):
    from ontology_worker import run_worker
    from ontology_profiles import health as profile_health
    try:
        cfg,payload,project=_prepare(root,overrides)
        supplied_shapes=options.pop('shapes',None)
        require(not set(options)&(set(payload)|{'record_selection'}),'invalid_options','Caller options cannot replace prepared project records, sources or context.')
        record_ids=options.pop('record_ids',None)
        if record_ids is not None:
            require(operation=='export','invalid_record_selection','Record selection is supported only for export.')
            require(options.get('selected_graph') in {None,'asserted','urn:sys4ai:ontology:graph:'+project.project_id+':asserted'} and not options.get('include_inferred',False),
                    'invalid_record_selection','Record selection exports asserted semantics with optional JSON-LD provenance, without inference.')
            _select_export(payload,project,record_ids)
        readiness=profile_health(root,'standards')
        require(readiness['status']=='ready','backend_unavailable','Standards profile is not ready: '+readiness['status'])
        if expected_snapshot is not None:
            require(payload['context']['snapshot_sha256']==expected_snapshot,'stale_input','Approved input snapshot changed; the old result cannot be reused.')
        if operation=='infer': require(cfg['profiles'].get('inference',{}).get('enabled',False),'profile_disabled','Inference profile is disabled.')
        bound=resolve_limits(cfg['limits'],limits)
        payload.update(options)
        if supplied_shapes is not None:
            require(isinstance(supplied_shapes,(str,list)),'invalid_shapes','Shapes must be selected Turtle text or a list of texts.')
            payload['shapes'] += [supplied_shapes] if isinstance(supplied_shapes,str) else supplied_shapes
        if operation=='validate' and any(d['severity']=='error' for d in project.diagnostics) and payload.get('triples') is None:
            core_errors=[d for d in project.diagnostics if d['severity']=='error']
        else: core_errors=[]
        result=run_worker(Path(root)/'.venv-ontology-standards/bin/python',operation,payload,bound,cancel=cancel)
        result['context']=payload['context']
        if core_errors and result.get('complete'):
            result.update(status='violation',conforms=False); result.setdefault('diagnostics',[]).extend(core_errors)
        # Reopen exact inputs after execution; preview bytes remain frozen and are
        # never mistaken for canonical state. Queries do not refresh any store.
        _,current,current_project=_prepare(root,overrides)
        if record_ids is not None: _select_export(current,current_project,record_ids)
        now=current['context']['snapshot_sha256']
        if now!=payload['context']['snapshot_sha256']:
            return {'status':'stale_input','complete':False,'trusted':False,'context':payload['context'],
                'diagnostics':[{'code':'stale_input','message':'Selected inputs changed during the worker operation.'}]}
        if len(canonical_bytes(result))>bound['output_bytes']:
            return {'status':'output_limit','complete':False,'context':payload['context'],
                'diagnostics':[{'code':'output_limit','message':'Complete result with provenance exceeds output_bytes.'}]}
        return result
    except OntologyError as exc:
        return {'status':exc.code,'complete':False,'diagnostics':[exc.as_dict()]}


def dataset(root,graphs=None,**kwargs): return call(root,'dataset',graphs=graphs or ['asserted','derived','inferred','external'],**kwargs)
def query(root,text,graphs=None,**kwargs): return call(root,'query',query=text,graphs=graphs or ['asserted'],**kwargs)
def validate(root,graphs=None,shapes=None,triples=None,**kwargs): return call(root,'validate',graphs=graphs or ['asserted','derived','external'],shapes=shapes,triples=triples,**kwargs)
def infer(root,goals=None,premise_ids=None,**kwargs): return call(root,'infer',goals=goals or [],premise_ids=premise_ids,**kwargs)
def infer_diagnostic(root,goals=None,premise_ids=None,**kwargs):
    return call(root,'infer',goals=goals or [],premise_ids=premise_ids,result_mode='diagnostic',**kwargs)
def export(root,format,selected_graph=None,record_ids=None,**kwargs): return call(root,'export',format=format,selected_graph=selected_graph,record_ids=record_ids,**kwargs)
def stage_import(root,data,format,manifest=None,**kwargs): return call(root,'parse',data=data,format=format,manifest=manifest,**kwargs)


def freshness(root,result):
    try:
        _,payload,project=_prepare(root)
        selection=result.get('context',{}).get('export_selection')
        if selection is not None: _select_export(payload,project,selection.get('record_ids'))
        context=payload['context']
        current=context['snapshot_sha256']==result.get('context',{}).get('snapshot_sha256')
        return {'status':'current' if current else 'stale_input','complete':current,'context':context}
    except OntologyError as exc: return {'status':exc.code,'complete':False,'diagnostics':[exc.as_dict()]}
