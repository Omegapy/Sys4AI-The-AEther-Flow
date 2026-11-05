"""Exact current SEN read gate; no public scientific validation or Task mutation."""
from team import *
import datetime

W=TASKDIR/'artifacts/orchestration/work/G5-CORPUS-SEN'
O=W/'round5'
T=TASKDIR/'task.json'
def load(p):return json.loads((ROOT/p).read_bytes())
def two(v):return {k:v[k] for k in ('path','sha256')}
seen={}
def check(v):
    if isinstance(v,dict):
        if {'path','sha256'}<=set(v):
            r=two(v);assert ref(r['path'])==r,r
            if 'bytes' in v:assert (ROOT/r['path']).stat().st_size==v['bytes'],r
            seen[r['path']]=r
        for x in v.values():check(x)
    elif isinstance(v,list):
        for x in v:check(x)
def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();tr=ref(T);assert s['revision']==1575
a=s['orchestration']['assignments']['G5-CORPUS-SEN'];assert a['state']=='active' and a['round']==5
ack=load(O/'read-acknowledgement.json');term=load(O/'read-acknowledgement-terminal.json')
assert ref(O/'read-acknowledgement.json')['sha256']=='73aa74978a5bc0a5d417cfacb80b6ae1c351130d1d04a412e58e04852bcfabd2'
assert ref(O/'read-acknowledgement-terminal.json')['sha256']=='e1b17ff8763388601d7320d3345bef060d58149a57f8b5b5564d914235db305e'
check(ack)
c=load(ack['contract']['path']);prepared=load(ack['prepared_manifest']['path']);prior=load(W/'round4/read-acknowledgement.json')
assert ack['current_assignment_observation']['revision']==1575 and two(ack['current_assignment_observation']['task'])==tr
projection=ack['current_assignment_observation']['selected_own_fields']
assert projection=={k:a[k] for k in projection}
assert a['context']==prepared['context']
assert ack['native_id']==a['native_id'] and c['role']==a['role']
assert two(ack['baseline'])==c['baseline'] and two(ack['common_packet']) in c['inputs']
assert ack['scope_understood']['criteria']==c['criteria']
assert ack['scope_understood']['writes']==c['writes']
assert ack['actual_settings']['model']=='gpt-6-astra' and ack['actual_settings']['effort']=='xhigh' and not ack['actual_settings']['overrides']
assert ack['mismatches']==[] and ack['task_before_after_equal']
assert len(ack['current_hash_checks'])==ack['current_hash_check_count']==248
assert len(ack['prior_own_preservation'])==ack['prior_own_file_count']==417
assert ack['retained_exact_full_reads']==prior['retained_exact_full_reads']
assert ack['incident_acknowledgement']==prior['incident_acknowledgement']
assert ack['writing_sequence']==prior['writing_sequence']
fresh_paths={r['path'] for r in ack['fresh_complete_text_reads']}
historical={r['path']:r for r in prior['retained_historical_reads']+prior['fresh_complete_text_reads']}
for r in ack['retained_historical_reads']:
    if r['path'] in historical:assert r==historical[r['path']]
    else:assert r['path'] in {str((W/'round4'/n).relative_to(ROOT)) for n in ['synthesis.json','material-dispositions.json','semantic-assessment.json']}
paths=fresh_paths|{r['path'] for r in ack['retained_exact_full_reads']+ack['retained_historical_reads']}
paths|={r['reference']['path'] for r in ack['fresh_field_composed_reads']+ack['fresh_exact_embedded_reads']}
# The selected canonical prior synthesis is the exact owned, personally authored artifact.
canonical=artifact_ref('G5-CORPUS-SEN-R4-SYNTHESIS')
assert (ROOT/canonical['path']).read_bytes()==(W/'round4/synthesis.json').read_bytes()
paths.add(canonical['path'])
assert set(c['required_reads'])<=paths
assert {r['path'] for r in a['context']}<=paths
for row in ack['fresh_field_composed_reads']:
    old=load(row['reference']['path']);new=load(row['same_fields_source']['path'])
    same=row['exact_identical_top_level_fields'];different=row['fresh_complete_differing_fields']
    assert set(same).isdisjoint(different) and set(same)|set(different)==set(old)
    for k in same:assert old[k]==new[k]
for row in ack['fresh_exact_embedded_reads']:
    assert row['equality'] and load(row['source']['path'])[row['field'][1:]]==(ROOT/row['reference']['path']).read_text()
old_preserved={r['path']:r for r in prior['prior_own_preservation']['references']}
for r in ack['prior_own_preservation']:
    if r['path'] in old_preserved:assert r==old_preserved[r['path']]
rt=load(ack['actual_read_tool_metadata']['path'])
assert all(r['exit_code']==0 and r['session_id'] is None for r in rt['observations'])
success=term['successful_writer'];assert success['exit_code']==0 and success['chunk_id']=='3ddfb2' and not success.get('session_id')
actual=json.loads(success['output']);assert two(actual['acknowledgement'])==ref(O/'read-acknowledgement.json') and actual['writer_pid']==8535 and actual['task_equal']
assert term['original_failed_writer']['exit_code']==1 and term['original_failed_writer']['chunk_id']=='2db7da'
ps=subprocess.run(['ps','-p','8535','-o','pid=,ppid=,stat=,args='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout.strip()
for p in [O/'read-acknowledgement.json',O/'read-acknowledgement-terminal.json',W/'round4/read-acknowledgement.json']:
    seen[str(p.relative_to(ROOT))]=ref(p)
assert ref(T)==tr
inspection=keep('corpus-SEN-reader-round5-read-inspection.json',{
 'status':'passed_required_read_gate_only','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'task':tr,'task_revision':1575,'assignment':'G5-CORPUS-SEN','acknowledgement':ref(O/'read-acknowledgement.json'),
 'writer_terminal':ref(O/'read-acknowledgement-terminal.json'),'contract':two(ack['contract']),
 'required_paths':len(c['required_reads']),'context_refs':len(a['context']),
 'fresh_full':26,'field_composed':2,'embedded':1,'retained_guidance':17,'retained_history':64,
 'current_identity_rows':248,'prior_own_files':417,'checked_references':list(seen.values()),
 'reference_count':len(seen),'bytes_checked':sum((ROOT/p).stat().st_size for p in seen),'mismatches':[],
 'retained_provenance':'Exact previous ACK rows, current field equality, owned/canonical prior synthesis bytes and all three prior incident chains checked. No historical currentness or old missing-terminal upgrade.',
 'manager_reads':['d734f1 full current operative fields/limits and actual terminal','818201 full26/2/1/17 lists; subsequent metadata display expression failed on integer len before any mutation;790eee recovered exact metadata ref and all64 historical paths','53c837 complete actual ACK writer;d234d0 complete28 read terminal metadata'],
 'writer_pid_observation':{'argv':ps.args,'exit_code':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},
 'limits':ack['opaque_or_deferred_before_use'],'current_material_acknowledgement':ack['current_material_acknowledgement'],
 'scope':'Required reading only. Current public admission/start/interface/pending, NEW substantive release and all substantive data/source/common applicability/page/synthesis obligations remain.'})
ev='Exact same-SEN R5 ACK '+ref(O/'read-acknowledgement.json')['sha256']+' and manager inspection '+inspection['path']+' SHA256 '+inspection['sha256']+'. All11required/15context refs;26fresh,2composed,1embedded,17retainedguidance/64history;248current and417prior own refs preserved. Actual3ddfb2exit0/PID8535 absent. Explicit before-use limits retained; no substantive approval.'
spec=keep('corpus-SEN-reader-round5-reads-spec.json',{
 'label':'corpus-SEN-reader-r5-reads','kind':'assignment.reads',
 'data':{'assignment_id':'G5-CORPUS-SEN','role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],'evidence':ev}},
 'summary':'Record same Corpus senior R5 exact required-read acknowledgement.',
 'evidence':[ref(O/'read-acknowledgement.json')['path']+' SHA256 '+ref(O/'read-acknowledgement.json')['sha256'],inspection['path']+' SHA256 '+inspection['sha256']],
 'current_summary':'Current corrected A-R5-C1 and B-R5 mapped passes feed same Corpus senior. All33requirements/34units/ninepapers remain; original015 active. No synthesis acceptance or implementation yet.',
 'next_step':'Current same-owner public admission/start/shared-interface/pending, manager inspection and NEW substantive SEN release; preserve all explicit deferred before-use duties.'})
assert ref(T)==tr
print(json.dumps({'inspection':inspection,'spec':spec,'references':len(seen),'bytes':sum((ROOT/p).stat().st_size for p in seen)}),flush=True)
