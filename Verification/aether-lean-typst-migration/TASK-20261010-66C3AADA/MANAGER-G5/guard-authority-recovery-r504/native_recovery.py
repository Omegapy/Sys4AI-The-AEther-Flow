"""One exact exceptional native recovery; not the installed guard-repair CLI.

No default apply, environment override, worker launch or Task write. Production
publication requires the root's exact final-byte review and fresh native grant.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, stat, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path('/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow')
STAGE_REL='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/guard-authority-recovery-r504'
OP='ONTGUARD-AETHER-TASK-AUTHORITY-G5'
PROPOSAL='dd257dedb8a0f32087f1ee36ac0f06aff377a1a0c9b162e6c68ba631a454a43c'
ACTOR='/root/migration_manager_g5'
TASK='Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
TASK_SHA='36d6fd4644560ee26be5d9397c1eea9e6dc846ba04bc26630274aa6f95740562'
TASK_IDENTITY={'task_id':'TASK-20261010-66C3AADA','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':'MANAGER-G5'}
ENGINE='.agents/skills/ontology/scripts/ontology_guards.py'
BOOT='control_records/ontology/guard-bootstrap/'+OP+'-bootstrap.json'
CONFIG='ontology-advanced.yaml'
DESTINATIONS=[ENGINE,BOOT,CONFIG]
INTENT='control_records/ontology/guard-bootstrap/'+OP+'-native-recovery-intent.json'
RECEIPT='control_records/ontology/guard-bootstrap/'+OP+'-native-recovery-receipt.json'
MAXIMUM=8*1024*1024

class RecoveryError(ValueError):pass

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

def manifest(root,path):
    need(root==ROOT and root.resolve()==ROOT,'wrong_project_root');own_imports(root)
    raw=read(root,path);m=decode(raw)
    exact(m,'schema_version kind operation_id project_root project_id proposal task plan preconditions changes verification publisher validator')
    need(m['schema_version']==1 and m['kind']=='exceptional_native_guard_recovery' and m['operation_id']==OP and m['project_root']==str(root),'manifest_identity')
    need(m['proposal']['sha256']==PROPOSAL,'proposal_identity');bound(root,m['proposal'])
    need(m['task']['path']==TASK and m['task']['sha256']==TASK_SHA,'task_boundary');bound(root,m['task']);bound(root,m['plan'])
    need(m['publisher']=={'path':str(Path(__file__).relative_to(root)),'sha256':sha(Path(__file__).read_bytes())},'publisher_changed')
    need(m['validator']['path']==STAGE_REL+'/validate_installation.py','validator_path');bound(root,m['validator'])
    v=decode(bound(root,m['verification']));need(v.get('status')=='passed' and v.get('engine_sha256')==m['changes'][0]['content']['sha256'],'verification_binding')
    need(isinstance(m['preconditions'],list) and 1<=len(m['preconditions'])<=100 and len({r['path'] for r in m['preconditions']})==len(m['preconditions']),'precondition_set')
    need(isinstance(m['changes'],list) and [r['path'] for r in m['changes']]==DESTINATIONS,'destination_set')
    contents={}
    for row in m['changes']:
        exact(row,'path expected_sha256 content')
        need(row['content']['path'].startswith(STAGE_REL+'/candidates/'),'candidate_scope')
        contents[row['path']]=bound(root,row['content'])
    need(m['changes'][1]['expected_sha256'] is None,'new_bootstrap_required')
    need(sum(map(len,contents.values()))<=MAXIMUM,'bundle_bound')
    expected={r['path']:r['expected_sha256'] for r in m['changes']}
    for r in m['preconditions']:
        if r['path'] in expected:need(r['sha256']==expected[r['path']],'preimage_binding')
        else:bound(root,r)
    need(set(expected)-{BOOT}<=set(r['path'] for r in m['preconditions']),'preimage_missing')
    old_config=decode(bound(root,{'path':STAGE_REL+'/preimages/ontology-advanced.yaml','sha256':expected[CONFIG]}))
    new_config=decode(contents[CONFIG]);old_selection=old_config['profiles']['guards'];new_selection=new_config['profiles']['guards']
    need(new_selection=={**old_selection,'bootstrap':{'path':BOOT,'sha256':sha(contents[BOOT])}} and new_selection['enabled'] is True,'companion_delta')
    check=decode(encoded(new_config));check['profiles']['guards']=old_selection;need(check==old_config,'unrelated_companion_change')
    old_bootstrap=decode(bound(root,old_selection['bootstrap']));new_bootstrap=decode(contents[BOOT])
    exact(new_bootstrap,'schema_version status operation_id contract repair adapters verification engine setup')
    need(new_bootstrap=={**{k:old_bootstrap[k] for k in ['schema_version','status','contract','repair','adapters','setup']},'operation_id':OP,'verification':m['verification'],'engine':{'path':ENGINE,'sha256':sha(contents[ENGINE])}},'bootstrap_delta')
    from ontology_guard_setup import _validate_bundle,_validate_changes
    preview={'payload':{'schema_version':1,'operation_id':OP,'operation':'guard-repair','changes':[{'path':p,'expected_sha256':expected[p],'sha256':sha(contents[p]),'content':contents[p].decode()} for p in DESTINATIONS],'reason':'Human-approved exact exceptional recovery.'}}
    repair=decode(bound(root,old_bootstrap['repair']))
    _validate_changes(root,preview['payload'],repair);_validate_bundle(root,preview)
    return m,sha(raw),contents,preview,old_selection

def prepost(root,path,m,mhash,contents):
    need(sha(read(root,path))==mhash,'manifest_changed')
    refs=[m[k] for k in ['proposal','task','plan','verification','publisher','validator']]
    refs.extend(row['content'] for row in m['changes'])
    verification=decode(bound(root,m['verification']))
    need(isinstance(verification.get('references'),list) and len(verification['references'])<=100,'verification_reference_set')
    refs.extend(verification['references'])
    seen={};total=0
    for ref in refs:
        exact(ref,'path sha256')
        if ref['path'] in seen:
            need(seen[ref['path']]==ref['sha256'],'reference_ambiguity')
            continue
        value=bound(root,ref);total+=len(value);need(total<=MAXIMUM,'staged_closure_bound')
        seen[ref['path']]=ref['sha256']
    for row in m['changes']:
        p=local(root,row['path'],absent=True);actual=sha(read(root,row['path'])) if p.exists() else None
        need(actual in {row['expected_sha256'],sha(contents[row['path']])},'unknown_target_bytes')
    for ref in m['preconditions']:
        if ref['path'] not in DESTINATIONS:bound(root,ref)

def authorize(root,m,mhash,grant):
    exact(grant,'schema_version kind operation_id project_root project_id proposal_sha256 manifest_sha256 publisher_sha256 actor_id actor_kind observed_at expires_at native_receipt scope task technical_review')
    need(grant['schema_version']==1 and grant['kind']=='exceptional_native_guard_recovery_authorization' and grant['operation_id']==OP,'grant_kind')
    need(grant['project_root']==str(root) and grant['project_id']==m['project_id'] and grant['proposal_sha256']==PROPOSAL and grant['manifest_sha256']==mhash and grant['publisher_sha256']==m['publisher']['sha256'],'grant_binding')
    need(grant['actor_id']==ACTOR and grant['actor_kind']=='manager' and grant['scope']==[*DESTINATIONS,INTENT,RECEIPT],'grant_scope')
    from ontology_authority import validate_native_observation,validate_manager_binding,read_task
    from ontology_core import load_project
    validate_native_observation(grant)
    actors={r['agent_name']:r['agent_status'] for r in grant['native_receipt']['result']['agents']}
    for name in ['/root/migration_manager_g5/projector_a','/root/migration_manager_g5/projector_b']:
        status=actors.get(name);need(status=='completed' or isinstance(status,dict) and set(status)=={'completed'},'workers_not_terminal')
    review=decode(bound(root,grant['technical_review']));exact(review,'schema_version reviewer manifest_sha256 publisher_sha256 decision')
    need(review=={'schema_version':1,'reviewer':'/root','manifest_sha256':mhash,'publisher_sha256':m['publisher']['sha256'],'decision':'accepted'},'technical_review_missing')
    need(grant['task']=={**m['task'],**TASK_IDENTITY},'owner_boundary')
    project=load_project(root,validate=False);need(project.project_id==m['project_id'],'project_identity')
    validate_manager_binding(project,ACTOR,grant['task'],grant['scope'])
    bound(root,m['plan'])
    _,helper=read_task(root,m['task']['path'])
    catalog=helper.scan_catalog(root/'Tasks');helper.require_valid_catalog(catalog)
    errors,warnings=helper.inspect_transaction_intents(root/'Tasks',catalog['states'])
    need(not errors and not warnings,'task_transaction_pending')

def backend(root,preview,old_selection):
    from ontology_guard_setup import _backend
    definitions=decode(bound(root,old_selection['contract']));shapes=bound(root,definitions['shapes']).decode()
    return _backend(root,shapes,preview['payload'])

def fresh_check(root,path,m):
    command=[sys.executable,'-B',str(root/m['validator']['path']),str(root),path]
    result=subprocess.run(command,stdin=subprocess.DEVNULL,capture_output=True,timeout=60,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    need(result.returncode==0 and len(result.stdout)<=250000 and not result.stderr,'fresh_validation_failed')
    observed=decode(result.stdout);need(observed.get('status')=='passed' and observed.get('manifest_sha256')==sha(read(root,path)),'fresh_validation_binding')
    return observed

def apply(root,path,grant,*,fail_after=None):
    m,mhash,contents,preview,selection=manifest(root,path)
    prepost(root,path,m,mhash,contents);authorize(root,m,mhash,grant);backend(root,preview,selection)
    from ontology_core import operation_lock,atomic_write
    def checkpoint(label):
        if fail_after==label:raise RecoveryError('fixture_interruption:'+label)
    with operation_lock(root,'control_records/ontology/publication.lock'):
        prepost(root,path,m,mhash,contents);authorize(root,m,mhash,grant);backend(root,preview,selection)
        intent_path=local(root,INTENT,absent=True)
        if intent_path.exists():
            accepted=decode(read(root,INTENT));exact(accepted,'schema_version kind operation_id manifest manifest_sha256 accepted_grant accepted_grant_sha256 preimages')
            need(accepted['schema_version']==1 and accepted['kind']=='exceptional_native_recovery_intent' and accepted['operation_id']==OP and accepted['manifest']==m and accepted['manifest_sha256']==mhash,'intent_mismatch')
            need(sha(encoded(accepted['accepted_grant']))==accepted['accepted_grant_sha256'],'intent_authorization_changed')
            original=accepted['accepted_grant']
            need(all(original[k]==grant[k] for k in ['schema_version','kind','operation_id','project_root','project_id','proposal_sha256','manifest_sha256','publisher_sha256','actor_id','actor_kind','scope','task','technical_review']),'intent_authority_scope_changed')
            need(set(accepted['preimages'])==set(DESTINATIONS),'intent_preimages')
            for row in m['changes']:
                prior=accepted['preimages'][row['path']]
                need((prior is None and row['expected_sha256'] is None) or isinstance(prior,str) and sha(prior.encode())==row['expected_sha256'],'intent_preimage_changed')
        else:
            need(not local(root,RECEIPT,absent=True).exists(),'orphan_receipt')
            for row in m['changes']:
                p=local(root,row['path'],absent=True);actual=sha(read(root,row['path'])) if p.exists() else None
                need(actual==row['expected_sha256'],'unaccepted_post_state')
            old={row['path']:(read(root,row['path']).decode() if row['expected_sha256'] is not None else None) for row in m['changes']}
            accepted={'schema_version':1,'kind':'exceptional_native_recovery_intent','operation_id':OP,'manifest':m,'manifest_sha256':mhash,'accepted_grant':grant,'accepted_grant_sha256':sha(encoded(grant)),'preimages':old}
            checkpoint('before_intent');atomic_write(root,INTENT,encoded(accepted),None)
        checkpoint('after_intent')
        for index,row in enumerate(m['changes']):
            prepost(root,path,m,mhash,contents);authorize(root,m,mhash,grant)
            p=local(root,row['path'],absent=True);actual=sha(read(root,row['path'])) if p.exists() else None
            target=sha(contents[row['path']])
            if actual!=target:atomic_write(root,row['path'],contents[row['path']],row['expected_sha256'])
            need(sha(read(root,row['path']))==target,'postimage_mismatch');checkpoint('after_'+str(index+1))
        observed=fresh_check(root,path,m)
        need(observed.get('manifest_sha256')==mhash,'fresh_manifest_changed')
        prepost(root,path,m,mhash,contents);authorize(root,m,mhash,grant)
        need(all(sha(read(root,p))==sha(contents[p]) for p in DESTINATIONS),'fresh_postimage_changed')
        setup_refs=[r for r in m['preconditions'] if r['path']=='control_records/project-setup.json']
        need(len(setup_refs)==1,'setup_receipt_binding_missing');bound(root,setup_refs[0])
        maintenance={'preserved_setup_receipt':setup_refs[0],'status':'engine_delta_not_reconciled_by_setup_owner',
                     'engine_preimage_sha256':m['changes'][0]['expected_sha256'],'engine_postimage_sha256':sha(contents[ENGINE]),
                     'disposition':'Preserve original setup ownership/history; route this exact maintenance receipt to its existing owner during planned integration and qualification. No new setup qualification claimed.'}
        receipt={'schema_version':1,'kind':'exceptional_native_recovery_receipt','operation_id':OP,'status':'complete','manifest_sha256':mhash,'accepted_grant_sha256':accepted['accepted_grant_sha256'],'files':[{'path':p,'sha256':sha(contents[p])} for p in DESTINATIONS],'verification':observed,'setup_maintenance':maintenance}
        checkpoint('before_receipt')
        p=local(root,RECEIPT,absent=True)
        if p.exists():
            previous=decode(read(root,RECEIPT));need(previous==receipt,'receipt_mismatch')
            return previous
        atomic_write(root,RECEIPT,encoded(receipt),None)
        return receipt

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('mode',choices=['inspect','apply']);parser.add_argument('manifest');parser.add_argument('--grant')
    args=parser.parse_args();own_imports(ROOT)
    if args.mode=='apply':
        need(args.grant is not None,'grant_required');result=apply(ROOT,args.manifest,decode(read(ROOT,args.grant)))
    else:
        need(args.grant is None,'inspect_has_no_authorization');m,h,c,p,s=manifest(ROOT,args.manifest);prepost(ROOT,args.manifest,m,h,c)
        result={'status':'inspected','manifest_sha256':h,'mutated':False,'authorization':'not_assessed'}
    print(json.dumps(result,sort_keys=True))
