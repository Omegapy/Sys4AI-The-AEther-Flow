"""Inspect actual correction1 ACK with exact fresh and retained provenance."""
from team import *
import datetime
W=TASKDIR/'artifacts/orchestration/work/G5-CORPUS-RA/round5';C=W/'correction1';T=TASKDIR/'task.json'
def load(p):return json.loads((ROOT/p).read_bytes())
def two(v):return {k:v[k] for k in ('path','sha256')}
def contains(v,q):
    if v==q:return True
    if isinstance(v,dict):return any(contains(x,q) for x in v.values())
    if isinstance(v,list):return any(contains(x,q) for x in v)
    return False
seen={}
def check(v):
    if isinstance(v,dict):
        if {'path','sha256'}<=set(v):
            r=two(v);assert ref(r['path'])==r,r;seen[r['path']]=r
        for x in v.values():check(x)
    elif isinstance(v,list):
        for x in v:check(x)
def keep(name,v):
    p=BASE/name
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();tr=ref(T);assert s['revision']==1570
a=s['orchestration']['assignments']['G5-CORPUS-RA'];assert a['state']=='active'
ack=load(C/'read-acknowledgement.json');term=load(C/'read-acknowledgement-terminal.json');prior=load(W/'read-acknowledgement.json');contract=load(ack['contract']['path']);ident=load(ack['read_identity_evidence']['path'])
assert ref(C/'read-acknowledgement.json')['sha256']=='105b77d774f3af430971942d772a12f9c87ea275525a2d45d04f8ce65875d2a7'
for v in [ack,term,ident]:check(v)
assert ack['exact_delivered_context']==a['context']
assert ack['role']==a['role']==contract['role'] and ack['baseline']==contract['baseline'] and ack['inputs']==contract['inputs']
assert ack['assigned_candidate_id']==contract['assigned_candidate_id']=='G5-CANDIDATE-CORPUS-A-R5-C1'
assert ack['native_id']==a['native_id'] and ack['actual_thread_id']=='01a14cbe-4f9f-75c2-9e66-5e771b768639'
assert ack['read_boundary_issues']==ack['integrity_mismatches']==ident['mismatches']==[]
assert len(ident['checks'])==ack['opaque_integrity_count']==112
for row in ident['checks']:assert row['matches'] and row['sha256']==row['expected_sha256']
rows=ack['fresh_complete_content_reads']+ack['complete_embedded_instruction_reads']+ack['retained_complete_guidance_reads']+ack['retained_exact_context_reads']
paths={r['path'] for r in rows}|{v['source']['path'] for v in ack['retained_field_composed_reading'].values()}
assert set(contract['required_reads'])<=paths and {r['path'] for r in a['context']}<=paths
for row in ack['fresh_complete_content_reads']:assert row['exit_code']==0 and row['tool_chunk']
for row in ack['retained_complete_guidance_reads']:assert contains(prior,row['prior_read_entry'])
for row in ack['complete_embedded_instruction_reads']:assert (ROOT/row['path']).read_text().rstrip() in contract['instructions']
for part in ack['retained_field_composed_reading'].values():
    value=load(part['source']['path']);assert {r['pointer'][1:] for r in part['fields']}==set(value)
    for row in part['fields']:
        encoded=json.dumps(value[row['pointer'][1:]],sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
        assert hashlib.sha256(encoded).hexdigest()==row['value_sha256_canonical_json']
assert ack['original_scope']['criteria']==contract['criteria']
assert term['actual_return']['exit_code']==0 and term['actual_return']['chunk_id']=='644127' and term['remaining_owned_handles']==[]
assert json.loads(term['actual_return']['output'])['acknowledgement']['sha256']==ref(C/'read-acknowledgement.json')['sha256']
ps=subprocess.run(['ps','-p','5512','-o','pid=,ppid=,stat=,args='],capture_output=True,text=True)
assert ps.returncode==1 and ps.stdout.strip()==''
for p in [C/'read-acknowledgement.json',C/'read-acknowledgement-terminal.json',C/'read-identity-evidence.json']:seen[str(p.relative_to(ROOT))]=ref(p)
inspection=keep('corpus-RA-reader-round5-correction1-read-inspection.json',{
 'status':'passed_required_read_gate_only','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'task_observation':tr,'task_revision':1570,'assignment':'G5-CORPUS-RA',
 'acknowledgement':ref(C/'read-acknowledgement.json'),'writer_terminal':ref(C/'read-acknowledgement-terminal.json'),
 'evidence':list(seen.values()),'reference_count':len(seen),'bytes_checked':sum((ROOT/p).stat().st_size for p in seen),
 'context_count':len(a['context']),'required_paths':len(contract['required_reads']),'fresh_full_reads':4,
 'retained_guidance':20,'prior_entry_equality_checked':True,
 'source_reading':'Current complete operational/read-scope fields20951b; retained provenance display03ec63 truncated and all20 bounded entries recovered/verified against exact original ACK in d771ba. Exact canonical20-reference context and field-composed hashes checked.',
 'own_history_attribution':'Original R5 first assessment and rejected review are retained own-authored records. The earlier read ACK alone does not establish reading a subsequently authored assessment; actual preserved own final and exact first-assessment identity supply that history.',
 'process_observation':{'argv':ps.args,'exit_code':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},
 'scope':'Required reading only. Actual correction/source/delivery assessment, current public admission/checkpoints, affected first/final verdict and NEW release remain due. No scientific/native replay or RA-R5-01 closure inferred.'})
ackref=ref(C/'read-acknowledgement.json')
evidence='Exact correction1 ACK '+ackref['path']+' SHA256 '+ackref['sha256']+'; manager inspection '+inspection['path']+' SHA256 '+inspection['sha256']+'. All20 current context and'+str(len(contract['required_reads']))+' required paths covered with accurate fresh/retained provenance; actual644127 writer exit0/PID5512 absent. Supporting correction assessment and current admission remain deferred.'
spec=keep('corpus-RA-reader-round5-correction1-reads-spec.json',{
 'label':'corpus-RA-reader-r5-correction1-reads','kind':'assignment.reads',
 'data':{'assignment_id':'G5-CORPUS-RA','role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],'evidence':evidence}},
 'summary':'Record same Corpus RA correction1 exact current required-read acknowledgement.',
 'evidence':[ackref['path']+' SHA256 '+ackref['sha256'],inspection['path']+' SHA256 '+inspection['sha256'],'Original three criteria, mapped role, complete scope and actual deferred-read limits retained.'],
 'current_summary':'Corrected Corpus A R5-C1 awaits same RA current affected-version review; exact B pass remains. All33requirements/34units/ninepapers and active015 retained.',
 'next_step':'Current public admission/start/interface/pending only, then manager inspection and NEW substantive re-review release. No SEN until actual current mapped passes.'})
assert ref(T)==tr
print(json.dumps({'inspection':inspection,'spec':spec,'references':len(seen),'required':len(contract['required_reads']),'context':len(a['context'])}),flush=True)
