from operate import *
s=state();assert s['revision']==870
source='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-CORPUS-IMPL/held-handoff-r1.json';hr=ref(source);assert hr['sha256']=='2a96cbb52f2c9a5d4a9bbf14ba1c27db823223efdc17f8e604f47a31fdc94a38';h=json.loads((ROOT/source).read_text());seen={}
def check(x):
 if isinstance(x,dict):
  if 'path' in x and 'sha256' in x: assert ref(x['path'])['sha256']==x['sha256'];seen[x['path']]=x['sha256']
  for v in x.values():check(v)
 elif isinstance(x,list):
  for v in x:check(v)
check(h);assert ref('Research/lean-migration-map.json')['sha256']=='8c6c33d6983e6f5a3d3eb894fab62b9309fedff3014e6870ea1d88acbe1de901'
ps=subprocess.run(['/bin/ps','-p','95410','-o','pid=,ppid=,command='],capture_output=True,text=True);assert ps.returncode==1 and not ps.stdout
receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/corpus_impl','agent_status':{'completed':'Held implementation handoff2a96cbb5; map unchanged; six D02 dependency status mirrors conflict with canonical requires_specification. All four checkpoints ran, one material notice remains. Three criteria unverified pending correction/readmission. All processes and writes stopped; finalization exit0 and PID95410 observed absent.'}},{'agent_name':'/root/migration_manager_g5/corpus_senior','agent_status':{'completed':'Senior synthesis9579c8b0 complete; actual eight-page draft accepted/current and processes/writes stopped.'}}]}}
p=BASE/'corpus-IMPL-r1-held-terminal-observation.json'
with p.open('x') as f:json.dump({'receipt':receipt,'attribution':'Actual direct list_agents after implementer final; selected current entries and normalized terminal prose, no inference from absence.','held_handoff':hr,'manager_finding':ref(str((BASE/'corpus-SEN-r1-implementation-finding.json').relative_to(ROOT))),'current_board_checkpoint':ref(str((BASE/'corpus-manager-IMPL-r1-held-checkpoint.json').relative_to(ROOT))),'direct_refs_rehashed':len(seen),'mismatches':0,'actual_process_check':{'argv':ps.args,'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},'disposition':'Preserve held evidence and current acceptance history. No map implementation or criterion pass. Same senior finite mirror correction then exact successor acceptance and same implementer rebind required.'},f,indent=2);f.write('\n')
for label,kind,data in [('observe-IMPL-r1-held','assignment.observe',{'assignment_id':'G5-CORPUS-IMPL','receipt':receipt,'changes':[hr,ref(str(p.relative_to(ROOT)))]}),('artifact-IMPL-r1-held','artifact.register',{'artifact_id':'G5-CORPUS-IMPL-R1-HELD','assignment_id':'G5-CORPUS-IMPL','source_path':source})]:
 q=BASE/('corpus-'+label+'-request.json')
 with q.open('x') as f:json.dump({'label':label,'kind':kind,'data':data,'summary':'Reconcile the actually stopped implementer and preserve the bounded six-field synthesis inconsistency before any map write.','evidence':['Exact held handoff and direct references inspected; map preimage unchanged, PID95410 absent and actual native completed.','All452 dependency summaries checked: only six D02 disposition mirrors differ; all source science, owner/home and current candidates/reviews remain unchanged.'],'next_step':'Exact input-before-wake correction to the same senior, current successor acceptance, then same implementer rebind; no new native run or reduced scope.'},f,indent=2);f.write('\n')
 r=subprocess.run([PYTHON,'-B','-u',str(BASE/'corpus_event.py'),str(q.relative_to(ROOT))],capture_output=True,text=True);print(r.stdout,r.stderr,flush=True);assert r.returncode==0
print(json.dumps({'revision':state()['revision'],'IMPL':'completed held','map_unchanged':True}),flush=True)
