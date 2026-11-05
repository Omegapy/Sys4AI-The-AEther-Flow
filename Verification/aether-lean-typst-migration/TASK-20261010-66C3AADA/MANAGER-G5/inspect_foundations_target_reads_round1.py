from operate import *
from collections import Counter
W=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-FOUNDATIONS-TARGETS/round1'
checked={}
def check(r):
 p=ROOT/r['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r;checked[(r['path'],r['sha256'])]=len(b);return b
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):check(v)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
a=ref(W/'read-acknowledgement.json');assert a['sha256']=='e9d23f9da4bd3396b5e43f464fe2ab012d9c28b9da150a385ee54d26b3d1b156'
d=json.loads(check(a));walk(d);s=state();assert s['revision']==1408
asgn=s['orchestration']['assignments']['G5-FOUNDATIONS-TARGETS'];assert asgn['state']=='active' and asgn['native_id']==d['binding']['actor'] and d['assignment_context']==asgn['context']
for k in ('agents_sha256','role_sha256'):assert d['role_reads'][k]==asgn['role'][k]
assert ref(TASKDIR/'task.json')=={k:d['current_task'][k] for k in ('path','sha256')}
ids=json.loads(check(d['initial_input_identities']));walk(ids);assert ids['unique_count']==220 and ids['mismatches']==[]
p=json.loads(check(d['packet']));cov=d['packet_read']['coverage'];assert [r['reference'] for r in cov]==p['selected_inputs']
modes=Counter(r['mode'] for r in cov);assert modes=={'fresh_complete_text':11,'identity_checked_before_use':201}
assert len(d['required_reads'])==31
for r in d['read_only_checks']:
 v=json.loads(check(r));assert v['exit_code']==0 and v['child_joined'] and v['stderr']==''
assert d['concrete_issues']==[] and d['known_live_helpers']==[]
assert all(d[k]==0 for k in ('new_target_sources','native_calls','science_validation_calls','canonical_events','shared_writes'))
dis=json.loads(check(d['administrative_memory_disclosure']));assert dis['truncated'] is False and dis['scientific_use'] is False
out={'kind':'exact_target_owner_required_read_inspection','status':'passed_for_read_commit_only','acknowledgement':a,'ack_writer_terminal':{'chunk_id':'d32fc1','exit_code':0,'pid':5927,'session_id':None,'attribution':'Actual owner report'},'task':ref(TASKDIR/'task.json'),'revision':1408,'required_read_count':31,'selected_modes':dict(modes),'refs':len(checked),'bytes':sum(checked.values()),'actual_manager_reads':['ce7a46 acknowledgement structure/scalars','68712f all31 read rows and scope/disclosure/identity','135373 actual startup/health/awareness bodies'],'disclosure':d['administrative_memory_disclosure'],'disposition':'Exactly one untruncated administrative keyword line, no scientific use or further retrieval. Later integrity capture is not query-time authentication. Current accepted contract already states the scientific duties and numerical protections; no material changed premise, criterion or target input follows. No pristine context claim. Independent operative target ownership is not blind initial candidate review. Preserve separately from prior RB/SEN and other incidents.','remaining':d['remaining_before_substantive_use'],'no_substantive_release':True,'preserved_caller_failure':{'tool':'08406b','exit_code':1,'stage':'Before any evidence/request write or canonical call','reason':'Manager projection expected a different mode spelling; actual identity_checked_before_use now used without changing worker evidence or read credit.'},'checked':[{'path':p,'sha256':h,'bytes':n} for (p,h),n in sorted(checked.items())]}
x=keep('foundations-target-r1-read-inspection.json',out)
spec={'label':'foundations-target-r1-reads','kind':'assignment.reads','data':{'assignment_id':'G5-FOUNDATIONS-TARGETS','role_reads':d['role_reads']},'summary':'Record truthful required reads for the first independent Foundations target owner.','evidence':[a['path']+' SHA256 '+a['sha256'],x['path']+' SHA256 '+x['sha256']],'current_summary':'Original015/full33/34/ninepaper scope remains active; target owner has no substantive release.','next_step':'Genuine current public scope/snapshot/reopen/owner admission and participant checkpoints, then actual manager reading and NEW substantive release.'}
q=keep('foundations-target-r1-reads-request.json',spec)
print(json.dumps({'inspection':x,'request':q,'refs':len(checked),'bytes':sum(checked.values())}),flush=True)
