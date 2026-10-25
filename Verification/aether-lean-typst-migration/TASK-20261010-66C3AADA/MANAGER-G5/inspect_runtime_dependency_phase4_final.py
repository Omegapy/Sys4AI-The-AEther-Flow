"""Close the observed preparation handoff without replaying its operations."""
from operate import *
from resume_from_r958 import keep
import datetime

v=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-RUNTIME/dependency-runtime-v4'
s=state();o=s['orchestration']
assert s['revision']==1058 and o['writer']=='/root/migration_manager_g5' and o['generation']==5
result=json.loads((v/'result.json').read_bytes());final=json.loads((v/'final-terminal-preservation-receipt.json').read_bytes())
assert ref(v/'result.json')['sha256']=='6a6a07f8e338dd2033725132e428a8d858ab9ec0369a54cb0508c36ffc97cdf6'
assert ref(v/'final-terminal-preservation-receipt.json')['sha256']=='0f87678598114c507d0f6f549cfd2f26f566646c23dc76651d6453a9522e6ed5'
assert [x['criterion'] for x in result['criteria']]==o['subtasks']['RUNTIME']['baseline']['criteria']
assert result['original_runtime_criteria_complete'] is False and result['installed_write_performed'] is False
checked={}
def refs(value):
 if isinstance(value,dict):
  if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):
   p=ROOT/value['path'];raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==value['sha256'],str(p)
   if 'bytes' in value:assert len(raw)==value['bytes'],str(p)
   checked[str(p.relative_to(ROOT))]={'path':str(p.relative_to(ROOT)),'sha256':value['sha256'],'bytes':len(raw)}
  for x in value.values():refs(x)
 elif isinstance(value,list):
  for x in value:refs(x)
for n in ['result.json','result-leaf.json','final-terminal-preservation-receipt.json','preservation.json','actual-terminals.json','fixture-outer-terminal.json','production-inspect-outer-terminal.json']:
 refs(json.loads((v/n).read_bytes()))
rows=(v/'stage-files-before-final-receipt.tsv').read_text().splitlines();total=0
for row in rows:
 h,size,name=row.split('\t');p=v/name;raw=p.read_bytes();assert len(raw)==int(size) and hashlib.sha256(raw).hexdigest()==h,name;total+=len(raw)
assert len(rows)==final['indexed_file_count']==373 and total==final['indexed_file_bytes']==117937299
for n in ['before-revision','final-handoff','final-pending']:
 d=json.loads((v/(n+'-checkpoint.json')).read_bytes());assert d['actual_exit']==0 and d['stderr']=='' and d['communicate_joined'] and not d['timed_out']
 payload=json.loads(d['stdout']);assert payload.get('remaining')==0
 assert payload.get('items',payload.get('requests'))==[]
inspect=json.loads((v/'production-inspect/observation.json').read_bytes())
assert inspect['passed'] and inspect['actual_exit']==0 and inspect['wait_joined'] and not inspect['remaining_process_group'] and not inspect['cleanup_errors']
assert inspect['immutable_inputs_and_task_and_absent_outputs_preserved'] and not inspect['result']['installed_mutation']
assert (v/'production-inspect/stderr.txt').read_bytes()==b''
assert json.loads((v/'production-inspect/stdout.txt').read_bytes())==inspect['result']
pres=json.loads((v/'preservation.json').read_bytes());pids=sorted(set(pres['known_prior_pids']+[2358,2376,1964,1966]))
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,command='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout.strip(),ps.stdout
native=keep('runtime-dependency-r5-phase4-final-native-observation.json',{
 'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tool':'collaboration.list_agents',
 'result':{'agents':[{'agent_name':'/root/migration_manager_g5/runtime_revalidation','agent_status':'completed'}]},
 'basis':'Direct actual native roster after the owner final, not absence or inferred process exit.',
 'actual_final_native_report':{'writer_pid':2376,'terminal_chunk':'b03f81','exit_code':0,'writes_stopped':True},
 'sealing_terminal':{'writer_pid':2358,'terminal_chunk':'3723bc','exit_code':0},
 'process_absence':{'argv':ps.args,'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},
 'receipt':ref(v/'final-terminal-preservation-receipt.json')})
inspection=keep('runtime-dependency-r5-phase4-final-inspection.json',{
 'kind':'manager_phase4_preparation_final_inspection','status':'passed_at_preparation_scope','task':ref(TASKDIR/'task.json'),
 'result':ref(v/'result.json'),'final_receipt':ref(v/'final-terminal-preservation-receipt.json'),'native_observation':native,
 'criteria':result['criteria'],'selected_reference_count':len(checked),'selected_reference_bytes':sum(x['bytes'] for x in checked.values()),'mismatches':[],
 'stage_index_count':len(rows),'stage_index_bytes':total,'stage_index':ref(v/'stage-files-before-final-receipt.tsv'),
 'settled_implementation_fixture_inspection':ref(BASE/'runtime-dependency-r5-phase4-publisher-fixture-inspection.json'),
 'production_inspect':ref(v/'production-inspect/observation.json'),'production_stderr_empty':True,
 'actual_terminals':ref(v/'actual-terminals.json'),'all_final_checkpoints_empty':True,
 'scope':'Exact final preparation and preserved real fixture/read-only inspection evidence. No operation, full inventory traversal, native proof or qualification replay.',
 'remaining':result['remaining_owner_gates'],'installed_adoption_or_runtime_verification':False,
 'read_limits':'Final result, report, leaf and terminal semantics read. Repetitive preservation/reference arrays and own-stage inventory were checked completely by hash/size, not claimed as full prose reads.',
 'inspection_probe_failure':'Read-only 28d628 assumed assignment list; corrected to actual dictionary in 65ee52. No mutation or evidence outcome was inferred from that failed probe.',
 'references':list(checked.values())})
common={'evidence':[inspection['path']+' SHA256 '+inspection['sha256']],
 'current_summary':'Runtime phase 4 finite publisher, all eleven synthetic fixtures and genuine production read-only inspection are complete. Installed adoption and original runtime verification remain pending; all 33 requirements, 34 units and nine papers remain in scope.',
 'next_step':'Commit only the observed stop and preparation artifact, then bind the exact reviewed installed scope and resume the same runtime owner for authorized adoption.'}
keep('runtime-dependency-r5-phase4-stop-request.json',{**common,'label':'phase4-stop-runtime-dependency-r5','kind':'assignment.observe','data':{'assignment_id':'G5-RUNTIME','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/runtime_revalidation','agent_status':'completed'}]}},'changes':[ref(v/'result.json'),ref(v/'final-terminal-preservation-receipt.json')]},'summary':'Reconcile actual completed runtime phase 4 owner with final writer exit 0 and no live owned helpers.'})
keep('runtime-dependency-r5-phase4-register-request.json',{**common,'label':'phase4-register-runtime-dependency-r5','kind':'artifact.register','data':{'artifact_id':'G5-RUNTIME-R5-PHASE4-PREPARATION','assignment_id':'G5-RUNTIME','source_path':str((v/'result.json').relative_to(ROOT))},'summary':'Register exact tested publisher preparation and real read-only inspection; installed adoption and original runtime criteria remain pending.'})
print(json.dumps({'inspection':inspection,'native':native,'references':len(checked),'stage_files':len(rows)}),flush=True)
