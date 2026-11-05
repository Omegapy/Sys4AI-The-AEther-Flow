from team import *
from collections import Counter
W=BASE.parent/'work/G5-DELIVERY-CHECK/reader-r7'
seen={}
def check(r):
 b=(ROOT/r['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r['path'];seen[r['path']]={'path':r['path'],'sha256':r['sha256'],'bytes':len(b)};return b
def read(r):return json.loads(check(r))
s=state();assert s['revision']==1461 and s['status']=='open';a=s['orchestration']['assignments']['G5-DELIVERY-CHECK'];assert a['state']=='active' and a['round']==7
ar=ref(W/'read-acknowledgement.json');assert ar['sha256']=='b75e5459c461d9758d46702ffb74104fd37a2b12d4782172e55cc16680789c6b';ack=read(ar)
p=read(ack['packet']);assert a['context']==p['context']==[x['reference'] for x in ack['context']] and len(a['context'])==79
prior=read(ack['retained_read_provenance']);read(ack['retained_read_terminal']);hist=read(ref(BASE/'consumer-reader-r7-history.json'))
assert ack['role']==a['role'] and ack['baseline']==p['baseline'] and ack['contract']==p['contract']
for row in ack['context']:
 check(row['reference']);assert row['complete_bytes_hashed'] is True
 if row['coverage']=='retained_exact_prior_scope':
  old=prior['context'][row['prior_context_index']];assert row['prior_coverage']==old['coverage']
  if row['reference']!=old['reference']:
   assert old['reference']==hist['replacement']['historical_live_reference'] and row['reference']==hist['replacement']['immutable_same_byte_preimage'] and old['reference']['sha256']==row['reference']['sha256']
for row in ack['guidance']:
 check(row['reference'])
 if row['provenance'] is not None:
  assert row['provenance']==ack['retained_read_provenance'];old=next(x for x in prior['guidance'] if x['reference']==row['reference']);assert 'complete' in old['coverage']
termref=ref(W/'read-acknowledgement-terminal.json');term=read(termref);assert term['acknowledgement']==ar and term['observed_terminal'] and term['exit_code']==0 and term['terminal_chunk_id']=='2ad3b2' and term['writer_pid']==6661 and term['pending_handles']==[]
assert ack['scope']['current_domain_operations']==ack['scope']['new_native_operations']==ack['scope']['source_profile_scientific_task_plan_git_changes']==0
assert ack['settings']['model']=='gpt-6-astra' and ack['settings']['reasoning_effort']=='xhigh' and ack['settings']['no_override']
settings=read(ref(BASE/'consumer-reader-r7-post-followup-settings.json'));assert settings['bounded_current_turn']['model']=='gpt-6-astra' and settings['bounded_current_turn']['effort']=='xhigh'
tr=ref(TASKDIR/'task.json');snap=BASE/'consumer-reader-r7-read-task-r1461.json'
with snap.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
i={'status':'passed','task_revision':1461,'task_snapshot':ref(snap),'acknowledgement':ar,'terminal':termref,'actual_writer':{'pid':6661,'terminal_chunk':'2ad3b2','exit_code':0},'receipt_writer':{'pid':6688,'terminal_chunk':'cff5f7','exit_code':0,'attribution':'Actual same-owner tool result reported separately.'},'context_count':79,'unique_digests':78,'read_scope_counts':dict(Counter(x['coverage'] for x in ack['context'])),'retained_read_provenance':ack['retained_read_provenance'],'deferred_before_use':ack['deferred_before_use'],'references':list(seen.values()),'reference_count':len(seen),'reference_bytes':sum(x['bytes'] for x in seen.values()),'manager_inspection':'Full non-context metadata and all14 changed rows recovered56a671 after overlong3f1b44 display;65 exact prior scope/index bindings and11 guidance references checked here, with immutable same-byte old adapter substitution explicitly identified3ac4ed. Four new bounded reports remain bounded; no full307-reference or scientific-body read attributed to this worker. Current reader diff coverage is stated separately from unchanged retained module scope.','native_settings':ref(BASE/'consumer-reader-r7-post-followup-settings.json'),'next':'Commit actual reads, then current admission/nonoverlap/checkpoints; NEW substantive release remains.'}
ip=save('consumer-reader-r7-read-inspection.json',i)
request={'label':'consumer-reader-r7-reads','kind':'assignment.reads','data':{'assignment_id':'G5-DELIVERY-CHECK','role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],'evidence':'Exact acknowledgement '+ar['path']+' SHA256 '+ar['sha256']+';actual writer2ad3b2 exit0. Manager inspection '+ip+' SHA256 '+ref(ip)['sha256']+' verifies79context/11guidance refs,65 retained exact scopes and14 changed rows; bounded scope and deferred-before-use gates explicit. No public/native operation. Current admission/nonoverlap/checkpoints and NEW release remain.'}},'summary':'Commit same distinct consumer honest current/retained required reads.','evidence':[ar['path']+' SHA256 '+ar['sha256'],ip+' SHA256 '+ref(ip)['sha256']],'current_summary':'Consumer R7 reads complete under exact original role/settings/inputs; current admission and genuinely affected public freshness remain. Original015/full33/34/ninepapers continue.','next_step':'Actual reads terminal, then same live owner current admission/nonoverlap/start/shared checkpoints before NEW substantive release.'}
rp=save('consumer-reader-r7-reads-request.json',request);assert ref(TASKDIR/'task.json')==tr
print(json.dumps({'inspection':ref(ip),'request':ref(rp),'refs':len(seen),'bytes':i['reference_bytes']}),flush=True)
