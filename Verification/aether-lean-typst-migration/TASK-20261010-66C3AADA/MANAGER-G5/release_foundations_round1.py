from team import *
import datetime,time
TASKPATH=TASKDIR/'task.json';raw=TASKPATH.read_bytes();s=json.loads(raw);assert s['revision']==1032
W=TASKDIR/'artifacts/orchestration/work';A=W/'G5-FOUNDATIONS-A/round1';B=W/'G5-FOUNDATIONS-B/round1'
def load(p):return json.loads(p.read_bytes())
def rr(p):return ref(str(p.relative_to(ROOT)))
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return rr(p)
asum=load(A/'checkpoint-summary.json');aterm=load(A/'checkpoint-terminal-observation.json');bsum=load(B/'checkpoint-summary.json');bterm=load(B/'checkpoint-terminal-v2.json')
assert rr(A/'checkpoint-summary.json')['sha256']=='8286ca155a543ed3f1f9e9004467b96962a697be7cc72ecb0178a7fc0bb3735f'
assert rr(B/'checkpoint-summary.json')['sha256']=='4e8f3bc6854483e6f04a08c3d1df9c7cdb8f77d913813cceb0a0ad348977ab44'
assert (ROOT/asum['public_admission_snapshot']['path']).read_bytes()==raw
assert (ROOT/bsum['admission']['snapshot']['path']).read_bytes()==raw
assert asum['task_unchanged'] and bsum['task_unchanged']
assert aterm['first_attempt']['exit_code']==1 and aterm['corrected_completion']['exit_code']==0 and bterm['actual_exit_code']==0
references={}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):references[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for v in [asum,aterm,bsum,bterm]:walk(v)
for row in asum['checkpoints'].values():
 ex=load(ROOT/row['execution']['path']);assert ex['returncode']==0 and not ex['stderr'];assert json.loads(ex['stdout'])==row['response'];walk(ex)
assert all(not asum['checkpoints'][key]['response']['items'] and asum['checkpoints'][key]['response']['remaining']==0 for key in ['start-digest','shared-interface-digest'])
assert not asum['checkpoints']['pending']['response']['requests']
old=load(A/'pending.json');new=load(A/'pending-corrected.json');assert old['returncode']==2 and json.loads(old['stdout'])=={'error':'COLLAB_PATH'}
assert old['argv'][:-1]==new['argv'][:-1] and pathlib.Path(old['argv'][-1])==ROOT/new['argv'][-1]
walk(load(A/'admission-provider-return.json'));walk(load(A/'snapshot-provider-return.json'));walk(load(A/'later-operational-read-provenance.json'));walk(load(A/'checkpoint-execution.json'))
for index,r in enumerate(bsum['executions']):
 ex=load(ROOT/r['path']);assert ex['returncode']==0 and ex['child_reaped'];walk(ex)
 out=(ROOT/ex['stdout']['path']).read_bytes();err=(ROOT/ex['stderr']['path']).read_bytes();assert not err
 val=json.loads(out)
 assert val==[bsum['admission'],bsum['start_digest'],bsum['shared_interface_digest'],bsum['pending']][index]
assert bsum['start_digest']['items']==bsum['shared_interface_digest']['items']==[] and bsum['pending']['requests']==[]
bold=load(B/'checkpoint-terminal.json')
assert {k:v for k,v in bold.items() if k!='actual_stdout_reference'}=={k:v for k,v in bterm.items() if k not in ['provider_returned_snapshot','actual_terminal_stdout','correction']}
assert bterm['provider_returned_snapshot']==bsum['admission']['snapshot']
assert json.loads(bterm['actual_terminal_stdout'])==rr(B/'checkpoint-summary.json')
pids=aterm['known_processes']+bterm['known_process_observation']['pids'];ps=subprocess.run(['ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat=,command='],capture_output=True,text=True);assert ps.returncode==1 and not ps.stdout.strip()
for name in ['foundations-initial-grant-check-round1.json','foundations-A-read-inspection-round1.json','foundations-B-read-inspection-round1.json']:
 r=rr(BASE/name);references[(r['path'],r['sha256'])]=r
packet=load(BASE/'inputs-G5-FOUNDATIONS-round1.json')
for r in packet['selected_inputs']:assert ref(r['path'])==r
size=0
for r in references.values():
 data=(ROOT/r['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==r['sha256'],r;size+=len(data)
policy=artifact_ref('G5-POLICY-FOUNDATIONS');argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str(TASKPATH.relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'digest','--subtask','FOUNDATIONS','--unread','--items','20']
t=time.monotonic();res=subprocess.run(argv,capture_output=True,text=True);digest=keep('foundations-initial-manager-digest-round1.json',{'argv':argv,'returncode':res.returncode,'seconds':time.monotonic()-t,'stdout':res.stdout,'stderr':res.stderr});assert res.returncode==0;dv=json.loads(res.stdout);assert dv['items']==[] and dv['remaining']==0
assert TASKPATH.read_bytes()==raw
inspection=keep('foundations-initial-admission-inspection-round1.json',{'status':'passed_for_substantive_release','task_revision':1032,'task_sha256':hashlib.sha256(raw).hexdigest(),'A_summary':rr(A/'checkpoint-summary.json'),'A_terminal':rr(A/'checkpoint-terminal-observation.json'),'B_summary':rr(B/'checkpoint-summary.json'),'B_terminal':rr(B/'checkpoint-terminal-v2.json'),'actual_roster_observation':'Direct collaboration.list_agents returned root, same manager and both exact Foundations A/B natives running; no completed state inferred.','manager_digest':digest,'exact_reference_count':len(references),'exact_reference_bytes':size,'references':list(references.values()),'mismatches':[],'known_checkpoint_pids':pids,'manager_ps':{'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},'source_inspection':'Both complete checkpoint drivers, summaries, actual provider return/command outcomes and terminal records inspected. A preserves failed absolute pending path and corrects only missing call; B preserves prior mislabeled snapshot field and exact attribution correction.','before_use_boundary':'Required reads/current public admission/checkpoints are established; deferred scientific/library/interface reads remain mandatory before use. No new mathematical/formal/native execution result is granted by release.','scope':'Same exact full common inputs, original three criteria and six-role team. Both solver write roots are disjoint from all selected inputs and retained205operative references. Future independently owned target and integrated acceptance remain separate.'})
for slot,summary,terminal in [('A',A/'checkpoint-summary.json',A/'checkpoint-terminal-observation.json'),('B',B/'checkpoint-summary.json',B/'checkpoint-terminal-v2.json')]:
 aid='G5-FOUNDATIONS-'+slot;c=load(BASE/('contract-'+aid+'-round1.json'));a=s['orchestration']['assignments'][aid];assert a['state']=='active' and a['role_reads'] and a['fit']['writes']==c['writes']
 release=keep('foundations-release-'+slot+'-round1.json',{'kind':'new_substantive_release','assignment_id':aid,'native_id':a['native_id'],'task_revision':1032,'task_sha256':hashlib.sha256(raw).hexdigest(),'baseline':c['baseline'],'contract':rr(BASE/('contract-'+aid+'-round1.json')),'common_packet':rr(BASE/'inputs-G5-FOUNDATIONS-round1.json'),'read_acknowledgement':rr(W/aid/'round1/read-acknowledgement.json'),'participant_checkpoints':rr(summary),'participant_terminal':rr(terminal),'manager_admission':inspection,'criteria':c['criteria'],'writes':c['writes'],'instructions':'Begin the complete independent Foundations candidate now within the exact unchanged contract/common packet and own namespace. Read every deferred applicable source/qualification/obligation/library/producer interface before use. Make actual bounded attempts at all well-specified mathematics in dependency order, preserve precise unresolved duties and full native source content. Use genuine current qualified confined native routes for new candidate operations; retain actual failure/resources/terminals. Do not repeat unchanged qualifications, pilot proof evidence or the long whole-Research reader merely for owner advancement. No new checked-theorem credit before the genuine independently owned target and final integrated acceptance route. Preserve both remaining before-candidate/final collaboration checkpoints, real native research draft/all-page/freshness and immutable complete handoff with stopped processes/writes. Keep current candidate arguments and pages sealed until the complete current canonical set; operational milestones/path/hash only to manager. No sibling draft, broad recall, shared/canonical mutation, nested agent, Git or external action.','scope':'All63 selected claims,41home-owner duties,21open owner obligations, all3originalcriteria; all33requirements34units9papers retained. Counts are navigation only. No new source laws or blanket deferral.'})
 print(json.dumps({'slot':slot,'release':release,'inspection':inspection}),flush=True)
