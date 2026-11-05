"""Inspect actual passed C1/v2 review; retain original rejection and operations."""
from team import *
import datetime
import pymupdf
p=TASKDIR/'artifacts/orchestration/work/G5-CORPUS-RA/round5/correction1';v2=p/'readable-v2'
s=state();task=ref(TASKDIR/'task.json');o=s['orchestration'];st=o['subtasks']['CORPUS-INVENTORY']
assert s['revision']==1571 and task['sha256']=='e48de468c79ca229dadb36a22d893da6a5df4d210faf987203e56b288a035020'
assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and st['round']==5
checked={}
def verify(r):
    rr={k:r[k] for k in ('path','sha256')};path=ROOT/rr['path']
    with path.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
    assert digest==rr['sha256'],rr
    size=path.stat().st_size
    if 'bytes' in r:assert size==r['bytes']
    checked[(rr['path'],rr['sha256'])]=size
    return path.read_bytes()
def refs(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):verify(v)
        for x in v.values():refs(x)
    elif isinstance(v,list):
        for x in v:refs(x)
def read(path):return json.loads(verify(ref(path)))
r=read(p/'review-result.json');refs(r)
assert ref(p/'review-result.json')['sha256']=='fb1333a33d5920961a07457e1ce2af77507459313583a1e5e9c068483de8bd2b'
assert r['assignment_id']=='G5-CORPUS-RA' and r['candidate_id']=='G5-CANDIDATE-CORPUS-A-R5-C1'
assert r['verdict']=='pass' and r['mandatory_findings']==r['optional_improvements']==[]
assert [c['criterion'] for c in r['criteria']]==st['baseline']['criteria'] and [c['verdict'] for c in r['criteria']]==['pass']*3
assert len(r['finding_dispositions'])==1 and r['finding_dispositions'][0]['id']=='RA-R5-01'
assert r['finding_dispositions'][0]['status']=='resolved_in_exact_current_candidate'
idx=json.loads(verify(r['finding_dispositions'][0]['current_index']));assert idx['remaining']==r['finding_dispositions'][0]['current_text']
old=read(p.parent/'review-result.json');olddata=read(p.parent/'review-data.json');data=read(p/'review-data.json');refs(data)
assert old['verdict']=='revision_required' and r['original_rejection_preserved']
assert r['original_finding_dispositions']==old['original_finding_dispositions']==data['original_finding_dispositions']
for key in ['current_source_coverage','retained_full_source_analysis','retained_scientific_analysis','current_packet_summary','sixteen_consumer_duties','historical_exposure']:assert data[key]==olddata[key],key
assert data['criteria']==r['criteria'] and data['finding_dispositions']==r['finding_dispositions']
assert data['mandatory_findings']==[] and data['verdict']=='pass' and data['current_changed_scientific_leaf_count']==0
check=read(p/'affected-correction-check.json');refs(check)
assert check['errors']==[] and check['reference_check_count']==len(check['reference_checks'])==459
assert len(check['unchanged_scientific_leaves'])==42 and len(check['unchanged_sources'])==12
app=check['common_observation_applicability']
assert app==data['current_common_applicability'] and app['current_opaque_identity_count']==1796 and app['current_opaque_bytes']==4873118991
assert app['new_v2_invocations']==app['new_legacy_reader_invocations']==0
assert check['all9document_updates_exact'] and check['all13substitutions_reconciled']
sourcefix=read(v2/'source-correction.json');refs(sourcefix)
before=verify(sourcefix['prior_source']).decode();after=verify(sourcefix['current_source']).decode()
assert before.count(sourcefix['before'])==1 and before.replace(sourcefix['before'],sourcefix['after'])==after
assert r['readable_exposition']==sourcefix['current_source']==data['readable_source']
assert r['first_assessment']==sourcefix['preserved_first_assessment']
assert r['first_assessment']['sha256']=='22b3ee51db89b8f3f53de1f38bfe6094beb07c723c3093c3e1f6ce46ecfd05a2'
term=read(p/'final-writer-terminal.json');actual=term['actual_return']
assert actual['exit_code']==0 and actual['chunk_id']=='bb6a16' and not actual.get('session_id')
out=json.loads(actual['output']);assert out['review']==ref(p/'review-result.json') and out['writer_pid']==6948
assert term['remaining_owned_handles']==out['remaining_owned_handles']==[] and term['actual_writer_absence']['exit_code']==1
preserve=read(p/'terminal-and-final-bindings.json')
assert preserve['mismatches']==[] and preserve['checked_reference_count']==len(preserve['checks'])==519
for rr in preserve['checks']:verify(rr)
assert preserve['task_identity_metadata_only']['sha256']==task['sha256'] and preserve['remaining_native_or_helper_handles']==[]
execution=read(p/'execution-terminals.json');projections={}
for key,value in execution['actual'].items():
    rows=value if isinstance(value,list) else [value];last=rows[-1]
    assert last.get('exit_code')==(1 if key=='r5c1CheckReturns' else 0),key
    assert 'session_id' not in last,key
    projections[key]=[{k:x.get(k) for k in ('chunk_id','session_id','exit_code')} for x in rows]
for rr in r['collaboration_checkpoints']:
    cp=json.loads(verify(rr));assert cp['exit_code']==0 and cp['stderr']==''
    body=json.loads(cp['stdout']);assert body['remaining']==0 and body.get('items',body.get('requests'))==[]
for key in ['build','promotion']:
    val=json.loads(verify(r['delivery'][key]));assert val['exit_code']==0 and val['stderr']=='' and val['process_terminal']
    assert json.loads(val['stdout'])==val['result']
accepted_ref=r['delivery']['record'];accepted=json.loads(verify(accepted_ref));refs(accepted)
attempt=json.loads(verify(accepted['candidate']))
assert attempt['state']=='pending_review' and accepted['state']=='accepted'
assert {k:v for k,v in accepted.items() if k not in ('candidate','layout_review','state')}=={k:v for k,v in attempt.items() if k not in ('candidate','layout_review','state')}
assert accepted['layout_review']==r['delivery']['layout_review']
manifest=json.loads(verify(r['delivery']['manifest']));refs(manifest)
assert accepted['manifest']==r['delivery']['manifest']
pointer=json.loads(verify(r['delivery']['current_pointer']));assert pointer['record']==accepted_ref and pointer['state']=='current'
fresh=json.loads(verify(r['delivery']['freshness']))['result'];assert fresh['record']==accepted_ref and fresh['status']=='current' and fresh['checkpoint']=='final_delivery'
assert len(accepted['documents'])==1;doc=accepted['documents'][0];assert doc['page_count']==len(doc['page_previews'])==3
detail=json.loads(verify(doc['detail']));refs(detail);assert detail['document_contract']==manifest['documents'][0]
page_meta=json.loads(verify(detail['inspection']));assert page_meta['metadata']['author']=='' and page_meta['page_count']==3
jobs=[]
for key in ['compile_run','query_run','pdf_run']:
    j=json.loads(verify(detail[key]));assert j['status']=='passed' and j['exit_code']==0 and j['terminal_reaped'] and j['descendants_terminal']
    assert not j['remaining_processes'] and not j['errors'] and not j['descendant_inventory_unknown'];verify(j['profile']);verify(j['qualification']);jobs.append(detail[key])
source_path=manifest['documents'][0]['dependencies'][0]['source'];assert verify(source_path)==verify(r['readable_exposition'])
pdf=pymupdf.open(ROOT/r['delivery']['pdf']['path']);footer=[]
for n,pr in enumerate(doc['page_previews'],1):
    pix=pymupdf.Pixmap(ROOT/pr['path']);w,h,nc=pix.width,pix.height,pix.n;buf=pix.samples
    chunk=b''.join(buf[(y*w+90)*nc:(y*w+800)*nc] for y in range(h-115,h-55))
    assert 'Alexander Samuel Ricciardi' in pdf[n-1].get_text() and 'AngryOwl' in pdf[n-1].get_text()
    footer.append(hashlib.sha256(chunk).hexdigest())
assert len(set(footer))==1
pids=preserve['known_owned_pids']+[6948]
ps=subprocess.run(['ps','-p',','.join(map(str,pids)),'-o','pid=,stat=,args='],capture_output=True,text=True)
assert ps.returncode==1 and ps.stdout==''
ntref=ref(BASE/'corpus-RA-reader-round5-correction1-terminal-observation.json');nt=read(BASE/'corpus-RA-reader-round5-correction1-terminal-observation.json')
assert nt['receipt']['result']['agents']==[{'agent_name':r['native_id'],'agent_status':'completed'}]
assert ref(TASKDIR/'task.json')==task
value={'assignment_id':'G5-CORPUS-RA','candidate_id':r['candidate_id'],'source':ref(p/'review-result.json'),'outcome':'passed','worker_verdict':'pass','criteria_count':3,'final_writer_terminal_confirmed':True,'owned_processes_stopped':True,'terminal_observation':ntref,'final_writer_terminal':ref(p/'final-writer-terminal.json'),'preservation':ref(p/'terminal-and-final-bindings.json'),'first_assessment':r['first_assessment'],'current_native_jobs':jobs,'accepted_draft':accepted_ref,'all_pages_directly_viewed_by_manager':doc['page_previews'],'manager_read_scope':'All current criterion/finding bodies af2e4e; overlong historical/terminal displays af2e4e/e7ef25 recovered through bounded28e9ba, full equality to retained prior scientific/consumer/history fields and explicit actual terminal projection. Full corrected source81afdb/e565ed and all3final readable-v2 pages directly inspected.','page_observation':'All3final pages legible, exact corrected access-boundary sentence visible on page1, unchanged mathematical/individual-duty limits and failure history retained. Credit visible on1 and decoded footer/native text corroborates all3; author metadata blank.','footer_region_sha256s':footer,'actual_terminal_projection':projections,'selected_reference_count':len(checked),'selected_reference_bytes':sum(checked.values()),'references':[dict(path=k[0],sha256=k[1],bytes=n) for k,n in checked.items()],'task_revision':1571,'task':task,'baseline':st['digest'],'mandatory_findings':[],'criterion_disposition':'All3criteria passed for exact A-R5-C1; original rejected A-R5 is not retrospectively approved. RA-R5-01 resolved by its actual current owner re-review; manager chronology note separately resolved in exact own readable-v2 with earlier editions preserved.','limits':'No new scientific/native/common validation or full manuscript reread by G5. Actual owner calls, retained exact observations and historical exposure remain separately attributable. Senior, acceptance, separate implementation and whole later scope remain.','process_absence':{'argv':ps.args,'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr}}
outp=BASE/'corpus-manager-review-RA-reader-round5-correction1.json'
with outp.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
assert outp.stat().st_size<=250000
print(json.dumps({'inspection':ref(outp),'references':len(checked),'bytes':sum(checked.values()),'outcome':'passed','canonical_mutations':0}),flush=True)
