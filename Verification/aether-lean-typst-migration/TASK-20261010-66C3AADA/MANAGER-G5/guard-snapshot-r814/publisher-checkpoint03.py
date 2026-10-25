"""One exact exceptional native recovery; not the installed guard-repair CLI.

No default apply, environment override, worker launch or Task write. Production
publication requires the root's exact final-byte review and fresh native grant.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, stat, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path('/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow')
STAGE_REL='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/guard-snapshot-r814'
OP='ONTGUARD-AETHER-SNAPSHOT-R814-G5'
CORE_SHA='df6aaa5e1c7934e064a2862b1891892ab1eb12fe0545f44248881c18be204aa4'
ACTOR='/root/migration_manager_g5'
TASK='Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
TASK_SHA='7c37bccae44c9506d5c44c456b160a86b11c78dc45719e794356b3ce54cde4f3'
TASK_IDENTITY={'task_id':'TASK-20261010-66C3AADA','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':'MANAGER-G5'}
ENGINE='.agents/skills/ontology/scripts/ontology_guards.py'
BOOT='control_records/ontology/guard-bootstrap/'+OP+'-bootstrap.json'
CONFIG='ontology-advanced.yaml'
DESTINATIONS=[ENGINE,BOOT,CONFIG]
INTENT='control_records/ontology/guard-bootstrap/'+OP+'-recovery-intent.json'
RECEIPT='control_records/ontology/guard-bootstrap/'+OP+'-recovery-receipt.json'
MAXIMUM=8*1024*1024
PUBLISH_ORDER=[BOOT,ENGINE,CONFIG]
LOCK='control_records/ontology/publication.lock'

class RecoveryError(ValueError):
    def __init__(self,code,details=None):
        self.code,self.details=code,details
        super().__init__(code if details is None else json.dumps({'code':code,'details':details},sort_keys=True))

def need(ok,code):
    if not ok:raise RecoveryError(code)

def exact(value,keys):need(isinstance(value,dict) and set(value)==set(keys.split()),'closed_shape')

def encoded(value):return (json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()

def sha(raw):return hashlib.sha256(raw).hexdigest()

def local(root,name,*,absent=False):
    need(isinstance(name,str) and name and not Path(name).is_absolute() and '..' not in Path(name).parts,'relative_path')
    p=root/name
    need(root.is_absolute() and root.resolve()==root,'root_alias')
    for q in [p,*p.parents]:need(not q.is_symlink(),'symlink')
    if p.exists():
        st=p.stat();need(stat.S_ISREG(st.st_mode) and st.st_nlink==1,'regular_unaliased_file')
    else:need(absent,'missing_file')
    return p

def read(root,name):
    p=local(root,name)
    parent=p.parent
    from ontology_core import directory_fd
    fd=directory_fd(parent)
    try:
        f=os.open(p.name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
        with os.fdopen(f,'rb') as stream:
            before=os.fstat(stream.fileno());need(stat.S_ISREG(before.st_mode) and before.st_nlink==1 and before.st_size<=MAXIMUM,'file_bound')
            raw=stream.read(MAXIMUM+1);after=os.fstat(stream.fileno())
        current=os.stat(p.name,dir_fd=fd,follow_symlinks=False)
        identity=lambda s:(s.st_dev,s.st_ino,s.st_mode,s.st_size,s.st_mtime_ns,s.st_ctime_ns,s.st_nlink)
        need(identity(before)==identity(after)==identity(current) and len(raw)<=MAXIMUM,'file_changed')
        local(root,name);need((os.fstat(fd).st_dev,os.fstat(fd).st_ino)==(parent.stat().st_dev,parent.stat().st_ino),'parent_changed')
        return raw
    finally:os.close(fd)

def decode(raw):
    def pairs(items):
        out={}
        for k,v in items:need(k not in out,'duplicate_key');out[k]=v
        return out
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(RecoveryError('nonfinite')))

def bound(root,ref):
    exact(ref,'path sha256');raw=read(root,ref['path']);need(sha(raw)==ref['sha256'],'reference_changed');return raw

def own_imports(root):
    sys.path.insert(0,str(root/'.agents/skills/ontology/scripts'))

def standards_selection(root,context):
    import ontology_standards as standards
    need(Path(standards.__file__).absolute().parent==root/'.agents/skills/ontology/scripts','standards_module_owner')
    profile={'path':'.agents/skills/ontology/profiles/standards-v1.json','sha256':context['standards_profile_sha256']}
    need(set(context['contracts'])=={'rules/finite-profile-v1.json','shapes/ontology-v1.ttl'},'standards_contract_set')
    contracts={}
    for name,value in context['contracts'].items():
        selected=standards.contract_asset(name).absolute()
        need(selected.is_relative_to(root),'standards_contract_escape')
        reference={'path':selected.relative_to(root).as_posix(),'sha256':value}
        bound(root,reference);contracts[name]=reference
    bound(root,profile)
    return {'profile':profile,'contracts':contracts}

def manifest(root,path):
    need(root==ROOT and root.resolve()==ROOT,'wrong_project_root');own_imports(root)
    need(path==STAGE_REL+'/installation-manifest.json','manifest_path')
    raw=read(root,path);m=decode(raw)
    exact(m,'schema_version kind operation_id project_root project_id core task plan checkpoint preconditions closure changes verification publisher validator request standards_selection')
    need(m['schema_version']==1 and m['kind']=='stopped_manager_guard_recovery' and m['operation_id']==OP and m['project_root']==str(root),'manifest_identity')
    need(m['core']=={'path':STAGE_REL+'/manifest.json','sha256':CORE_SHA},'core_manifest_binding')
    core=decode(bound(root,m['core']))
    need(m['task']==core['task_boundary'] and m['task']=={'path':TASK,'sha256':TASK_SHA},'task_boundary')
    need(m['plan']==core['plan_boundary'] and m['checkpoint']==core['checkpoint'] and m['verification']==core['verification'],'core_boundary')
    need(m['publisher']=={'path':STAGE_REL+'/publish_recovery.py','sha256':sha(Path(__file__).read_bytes())},'publisher_changed')
    need(m['validator']['path']==STAGE_REL+'/validate_installation.py' and m['request']['path']==STAGE_REL+'/resume-request.json','selected_code_paths')
    for key in ['validator','request','verification','task','plan','checkpoint']:bound(root,m[key])
    need(isinstance(m['preconditions'],list) and 1<=len(m['preconditions'])<=200 and len({r['path'] for r in m['preconditions']})==len(m['preconditions']),'precondition_set')
    need(isinstance(m['closure'],list) and 1<=len(m['closure'])<=100 and len({r['path'] for r in m['closure']})==len(m['closure']),'closure_set')
    need(isinstance(m['changes'],list) and m['changes']==core['changes'] and [r['path'] for r in m['changes']]==DESTINATIONS,'destination_set')
    contents={}
    for row in m['changes']:
        exact(row,'path expected_sha256 sha256 candidate')
        need(row['candidate']['path'].startswith(STAGE_REL+'/candidates/') and row['candidate']['sha256']==row['sha256'],'candidate_scope')
        contents[row['path']]=bound(root,row['candidate'])
    need(m['changes'][1]['expected_sha256'] is None and sum(map(len,contents.values()))<=MAXIMUM,'bundle_bound')
    verification=decode(bound(root,m['verification']))
    need(verification.get('status')=='passed_staged_scope' and verification.get('candidate')==m['changes'][0]['candidate'],'verification_binding')
    expected={r['path']:r['expected_sha256'] for r in m['changes']}
    old_config=decode(bound(root,{'path':STAGE_REL+'/preimages/ontology-advanced.yaml','sha256':expected[CONFIG]}))
    new_config=decode(contents[CONFIG]);old_selection=old_config['profiles']['guards'];new_selection=new_config['profiles']['guards']
    need(new_selection=={**old_selection,'bootstrap':{'path':BOOT,'sha256':sha(contents[BOOT])}} and new_selection['enabled'] is True,'companion_delta')
    check=decode(encoded(new_config));check['profiles']['guards']=old_selection;need(check==old_config,'unrelated_companion_change')
    old_bootstrap=decode(bound(root,old_selection['bootstrap']));new_bootstrap=decode(contents[BOOT])
    exact(new_bootstrap,'schema_version status operation_id contract repair adapters verification engine setup')
    need(new_bootstrap=={**{k:old_bootstrap[k] for k in ['schema_version','status','contract','repair','adapters','setup']},'operation_id':OP,'verification':m['verification'],'engine':{'path':ENGINE,'sha256':sha(contents[ENGINE])}},'bootstrap_delta')
    # Verify the already reviewed normal preview's exact payload without using apply.
    preview=decode(bound(root,core['preview']));content=dict(preview);ph=content.pop('preview_sha256')
    from ontology_guards import digest as guard_digest
    need(ph==core['preview_sha256']==guard_digest(content),'preview_binding')
    need(preview['payload']['changes']==[{'path':p,'expected_sha256':expected[p],'sha256':sha(contents[p]),'content':contents[p].decode()} for p in DESTINATIONS],'preview_changes')
    from ontology_guard_setup import _validate_bundle,_validate_changes
    repair=decode(bound(root,old_bootstrap['repair']));_validate_changes(root,preview['payload'],repair);_validate_bundle(root,preview)
    required={}
    def require_ref(reference):
        exact(reference,'path sha256')
        need(reference['path'] not in required or required[reference['path']]==reference['sha256'],'dependency_ambiguity')
        required[reference['path']]=reference['sha256']
    for reference in [*preview['inputs'].values(),*preview['governance']]:require_ref(reference)
    context=preview['backend_context']
    for name,value in context['inputs'].items():
        need(isinstance(value,str) and len(value)==64,'backend_input_unavailable');require_ref({'path':name,'sha256':value})
    for name,value in context['helpers'].items():require_ref({'path':'.agents/skills/ontology/scripts/'+name,'sha256':value})
    adapters=decode(bound(root,old_selection['adapters']))
    for family in adapters['families'].values():
        for adapter in family:require_ref({k:adapter[k] for k in ('path','sha256')})
    selected=standards_selection(root,context);need(m['standards_selection']==selected,'standards_selection_changed')
    for reference in [selected['profile'],*selected['contracts'].values()]:require_ref(reference)
    for name,value in context.get('advanced_inputs',{}).items():require_ref({'path':name,'sha256':value})
    actual={r['path']:r['sha256'] for r in m['preconditions']}
    need(all(actual.get(name)==value for name,value in required.items()),'required_dependency_missing')
    return m,sha(raw),contents,preview,old_selection

def prepost(root,path,m,mhash,contents):
    need(sha(read(root,path))==mhash,'manifest_changed')
    refs=[m[k] for k in ['core','task','plan','checkpoint','verification','publisher','validator','request']]
    refs.extend(row['candidate'] for row in m['changes']);refs.extend(m['closure'])
    seen={};total=0
    for reference in refs:
        exact(reference,'path sha256')
        if reference['path'] in seen:
            need(seen[reference['path']]==reference['sha256'],'reference_ambiguity');continue
        value=bound(root,reference);total+=len(value);need(total<=MAXIMUM,'staged_closure_bound');seen[reference['path']]=reference['sha256']
    core=decode(bound(root,m['core']));preview=decode(bound(root,core['preview']))
    need(standards_selection(root,preview['backend_context'])==m['standards_selection'],'standards_selection_changed')
    pre={r['path']:r['expected_sha256'] for r in m['changes']}
    need(set(pre)-{BOOT}<=set(r['path'] for r in m['preconditions']),'preimage_missing')
    for row in m['changes']:
        p=local(root,row['path'],absent=True);actual=sha(read(root,row['path'])) if p.exists() else None
        need(actual in {row['expected_sha256'],row['sha256']},'unknown_target_bytes')
    for reference in m['preconditions']:
        if reference['path'] in pre:need(reference['sha256']==pre[reference['path']],'precondition_preimage')
        else:bound(root,reference)

def authorize(root,m,mhash,grant):
    exact(grant,'schema_version kind operation_id project_root project_id manifest_sha256 publisher_sha256 actor_id actor_kind observed_at expires_at native_receipt scope task proposal user_approval technical_review')
    need(grant['schema_version']==1 and grant['kind']=='stopped_manager_guard_recovery_authorization' and grant['operation_id']==OP,'grant_kind')
    need(grant['project_root']==str(root) and grant['project_id']==m['project_id'] and grant['manifest_sha256']==mhash and grant['publisher_sha256']==m['publisher']['sha256'],'grant_binding')
    need(grant['actor_id']==ACTOR and grant['actor_kind']=='manager' and grant['scope']==[*DESTINATIONS,INTENT,RECEIPT],'grant_scope')
    for key in ['proposal','user_approval','technical_review']:
        need(grant[key]['path'].startswith(STAGE_REL+'/'),'authority_evidence_scope');bound(root,grant[key])
    approval=decode(bound(root,grant['user_approval']));exact(approval,'schema_version kind decision user_text proposal manifest_sha256 publisher_sha256')
    need(approval['schema_version']==1 and approval['kind']=='explicit_user_exception_approval' and approval['decision']=='approved' and isinstance(approval['user_text'],str) and approval['user_text'].strip(),'explicit_approval_missing')
    need(approval['proposal']==grant['proposal'] and approval['manifest_sha256']==mhash and approval['publisher_sha256']==m['publisher']['sha256'],'approval_binding')
    review=decode(bound(root,grant['technical_review']));exact(review,'schema_version reviewer manifest_sha256 publisher_sha256 validator_sha256 proposal decision')
    need(review=={'schema_version':1,'reviewer':'/root','manifest_sha256':mhash,'publisher_sha256':m['publisher']['sha256'],'validator_sha256':m['validator']['sha256'],'proposal':grant['proposal'],'decision':'accepted'},'technical_review_missing')
    from ontology_authority import validate_native_observation,read_task,within,active_managers
    from ontology_core import load_project
    validate_native_observation(grant)
    # Omitted old completed handles are not represented as fresh terminal observations.
    # Exact canonical observations establish their retained stop; the fresh roster
    # must contain the manager and no running or uncertain descendant.
    for row in grant['native_receipt']['result']['agents']:
        if row['agent_name'].startswith(ACTOR+'/'):
            status=row['agent_status'];need(status=='completed' or isinstance(status,dict) and set(status)=={'completed'},'live_descendant')
    need(grant['task']=={**m['task'],**TASK_IDENTITY},'owner_boundary')
    state,helper=read_task(root,TASK,expected_sha256=TASK_SHA);o=state['orchestration'];a=o['assignments'][TASK_IDENTITY['assignment_id']]
    need(state['status']=='paused' and o['stage']=='stopped' and o['writer']==ACTOR and o['execution_id']==TASK_IDENTITY['execution_id'] and o['generation']==TASK_IDENTITY['generation'] and o['manager_id']==TASK_IDENTITY['assignment_id'],'stopped_owner_changed')
    need(a['state']=='active' and a['function']=='manager' and a['native_id']==ACTOR and a['generation']==o['generation'] and a['role_reads'] and a['settings']==o['settings'],'manager_binding')
    need(helper.orch.receipt(a['native_receipt'],launch=True)==ACTOR,'manager_launch');helper.orch.role(a['role'],root)
    need(not helper.orch.unresolved(o,manager=False),'unresolved_native_owner')
    need(all(any(within(p,w) for w in a['fit']['writes']) for p in grant['scope']),'retained_scope')
    for other_path,_,other in active_managers(root):
        if other_path!=TASK:need(not any(within(p,w) or within(w,p) for p in grant['scope'] for w in other.get('fit',{}).get('writes',[])),'other_manager_overlap')
    project=load_project(root,validate=False);need(project.project_id==m['project_id'],'project_identity')
    catalog=helper.scan_catalog(root/'Tasks');helper.require_valid_catalog(catalog)
    errors,warnings=helper.inspect_transaction_intents(root/'Tasks',catalog['states']);need(not errors and not warnings,'task_transaction_pending')
    bound(root,m['plan']);bound(root,m['checkpoint'])

def backend(root,preview,selection):
    from ontology_guard_setup import _backend
    definitions=decode(bound(root,selection['contract']));return _backend(root,bound(root,definitions['shapes']).decode(),preview['payload'])

def fresh_check(root,path,m):
    command=[sys.executable,'-I','-B',str(root/m['validator']['path']),str(root),path]
    def stream(raw):
        raw=raw or b''
        if isinstance(raw,str):raw=raw.encode()
        return {'bytes':len(raw),'sha256':sha(raw),'text':raw[:250000].decode('utf-8',errors='replace'),'truncated':len(raw)>250000}
    try:
        result=subprocess.run(command,stdin=subprocess.DEVNULL,capture_output=True,timeout=60,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    except subprocess.TimeoutExpired as exc:
        raise RecoveryError('fresh_validation_timeout',{'command':command,'timeout_seconds':60,'stdout':stream(exc.stdout),'stderr':stream(exc.stderr)}) from exc
    outcome={'command':command,'returncode':result.returncode,'stdout':stream(result.stdout),'stderr':stream(result.stderr)}
    if result.returncode!=0 or len(result.stdout)>250000 or result.stderr:
        raise RecoveryError('fresh_validation_failed',outcome)
    try:observed=decode(result.stdout)
    except (ValueError,TypeError) as exc:raise RecoveryError('fresh_validation_unreadable',outcome) from exc
    if not isinstance(observed,dict) or observed.get('status')!='passed' or observed.get('manifest_sha256')!=sha(read(root,path)):
        raise RecoveryError('fresh_validation_binding',outcome)
    return observed

def apply(root,path,grant,*,fail_after=None):
    m,mhash,contents,preview,selection=manifest(root,path)
    prepost(root,path,m,mhash,contents);authorize(root,m,mhash,grant);backend(root,preview,selection)
    from ontology_core import operation_lock,atomic_write
    # The existing lock file is pinned; acquisition must not add an unreviewed path.
    local(root,LOCK)
    def checkpoint(label):
        if fail_after==label:raise RecoveryError('fixture_interruption:'+label)
    with operation_lock(root,LOCK):
        prepost(root,path,m,mhash,contents);authorize(root,m,mhash,grant);backend(root,preview,selection)
        ip=local(root,INTENT,absent=True)
        if ip.exists():
            accepted=decode(read(root,INTENT));exact(accepted,'schema_version kind operation_id manifest manifest_sha256 accepted_grant accepted_grant_sha256 preimages')
            need(accepted['schema_version']==1 and accepted['kind']=='stopped_manager_recovery_intent' and accepted['operation_id']==OP and accepted['manifest']==m and accepted['manifest_sha256']==mhash,'intent_mismatch')
            original=accepted['accepted_grant'];need(sha(encoded(original))==accepted['accepted_grant_sha256'],'intent_authorization_changed')
            # Only a genuinely renewed observation/time may vary on exact recovery.
            need({k:v for k,v in original.items() if k not in ['observed_at','expires_at','native_receipt']}=={k:v for k,v in grant.items() if k not in ['observed_at','expires_at','native_receipt']},'intent_authority_scope_changed')
            need(set(accepted['preimages'])==set(DESTINATIONS),'intent_preimages')
            for row in m['changes']:
                prior=accepted['preimages'][row['path']]
                need(prior is None and row['expected_sha256'] is None or isinstance(prior,str) and sha(prior.encode())==row['expected_sha256'],'intent_preimage_changed')
        else:
            need(not local(root,RECEIPT,absent=True).exists(),'orphan_receipt')
            for row in m['changes']:
                p=local(root,row['path'],absent=True);need((sha(read(root,row['path'])) if p.exists() else None)==row['expected_sha256'],'unaccepted_post_state')
            old={row['path']:(read(root,row['path']).decode() if row['expected_sha256'] is not None else None) for row in m['changes']}
            accepted={'schema_version':1,'kind':'stopped_manager_recovery_intent','operation_id':OP,'manifest':m,'manifest_sha256':mhash,'accepted_grant':grant,'accepted_grant_sha256':sha(encoded(grant)),'preimages':old}
            checkpoint('before_intent');atomic_write(root,INTENT,encoded(accepted),None)
        checkpoint('after_intent')
        setup_refs=[r for r in m['preconditions'] if r['path']=='control_records/project-setup.json'];need(len(setup_refs)==1,'setup_receipt_binding_missing')
        base={'schema_version':1,'kind':'stopped_manager_recovery_receipt','operation_id':OP,'status':'complete','manifest_sha256':mhash,'accepted_grant_sha256':accepted['accepted_grant_sha256'],'files':[{'path':p,'sha256':sha(contents[p])} for p in DESTINATIONS],
              'setup_maintenance':{'preserved_setup_receipt':setup_refs[0],'status':'engine_delta_not_reconciled_by_setup_owner','engine_preimage_sha256':m['changes'][0]['expected_sha256'],'engine_postimage_sha256':sha(contents[ENGINE]),'disposition':'Preserve original setup receipt; existing setup owner must reconcile this exact engine delta in the remaining plan. No setup qualification claimed.'}}
        rp=local(root,RECEIPT,absent=True)
        if rp.exists():
            previous=decode(read(root,RECEIPT));exact(previous,'schema_version kind operation_id status manifest_sha256 accepted_grant_sha256 files setup_maintenance verification')
            need({k:v for k,v in previous.items() if k!='verification'}==base,'receipt_mismatch')
            v=previous['verification'];need(v.get('status')=='passed' and v.get('manifest_sha256')==mhash and v.get('engine_sha256')==sha(contents[ENGINE]) and v.get('validator_sha256')==m['validator']['sha256'],'receipt_verification')
            need(all(sha(read(root,p))==sha(contents[p]) for p in DESTINATIONS),'completed_postimage_changed')
            return previous
        rows={r['path']:r for r in m['changes']}
        for name in PUBLISH_ORDER:
            prepost(root,path,m,mhash,contents);authorize(root,m,mhash,grant)
            row=rows[name];p=local(root,name,absent=True);actual=sha(read(root,name)) if p.exists() else None
            if actual!=row['sha256']:atomic_write(root,name,contents[name],row['expected_sha256'])
            need(sha(read(root,name))==row['sha256'],'postimage_mismatch');checkpoint('after_'+('bootstrap' if name==BOOT else 'engine' if name==ENGINE else 'config'))
        observed=fresh_check(root,path,m)
        need(observed.get('manifest_sha256')==mhash and observed.get('engine_sha256')==sha(contents[ENGINE]) and observed.get('validator_sha256')==m['validator']['sha256'],'fresh_manifest_changed')
        prepost(root,path,m,mhash,contents);authorize(root,m,mhash,grant)
        need(all(sha(read(root,p))==sha(contents[p]) for p in DESTINATIONS),'fresh_postimage_changed');bound(root,setup_refs[0])
        receipt={**base,'verification':observed};checkpoint('before_receipt');atomic_write(root,RECEIPT,encoded(receipt),None);checkpoint('after_receipt')
        return receipt

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['inspect','apply']);p.add_argument('--grant');args=p.parse_args();own_imports(ROOT);path=STAGE_REL+'/installation-manifest.json'
    if args.mode=='apply':
        need(args.grant is not None,'grant_required');result=apply(ROOT,path,decode(read(ROOT,args.grant)))
    else:
        need(args.grant is None,'inspect_has_no_authorization');m,h,c,_,_=manifest(ROOT,path);prepost(ROOT,path,m,h,c);result={'status':'inspected','manifest_sha256':h,'mutated':False,'authorization':'not_assessed'}
    print(json.dumps(result,sort_keys=True))
