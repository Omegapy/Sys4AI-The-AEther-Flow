"""Request preparation around installed Task owner; owns no alternate Task state."""
from operate import *
import copy

def artifact_ref(identity):
 a=state()['orchestration']['artifacts'][identity]
 return {'path':str((TASKDIR/a['path']).relative_to(ROOT)),'sha256':a['sha256']}
def baseline_ref(sid):
 s=state()['orchestration']['subtasks'][sid]
 return ref(str((TASKDIR/('artifacts/orchestration/baseline_'+s['digest']+'.json')).relative_to(ROOT)))
def reserve(sid,aid,slot,role_name,perspective,extra_context=(),instructions='',available_slots=2):
 s=state();st=s['orchestration']['subtasks'][sid];bl=st['baseline']
 cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
 cr=ref(save('catalog-'+aid+'.json',cat));r=next(x for x in cat['valid_roles'] if x['name']==role_name)
 role=dict(name=r['name'],agents_path=r['agents_file'],role_path=r['role_file'],agents_sha256=r['agents_sha256'],role_sha256=r['role_sha256'],catalog=cr)
 function=next(x['function'] for x in bl['slots'] if x['slot']==slot)
 work=str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT)) if function in ('solver','reviewer','senior') else 'Verification/aether-lean-typst-migration/'+TASK+'/work/'+aid
 writes=[work] if function in ('solver','reviewer','senior') else bl['writes']
 raw_reads=list(dict.fromkeys(bl['reads']+[str((TASKDIR/'task.json').relative_to(ROOT)),work,str(BASE.relative_to(ROOT))]+[x['path'] for x in [baseline_ref(sid),*bl['inputs'],*extra_context]]))
 reads=[p for p in raw_reads if not any(p != q and p.startswith(q.rstrip('/')+'/') for q in raw_reads)]
 contract={'task_id':TASK,'execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':aid,'subtask':sid,'slot':slot,'function':function,'role':role,'baseline':baseline_ref(sid),'inputs':bl['inputs'],'additional_context':list(extra_context),'objective':bl['objective'],'perspective':perspective,'reads':reads,'writes':writes,'protected':bl['protected'],'criteria':bl['criteria'],'deliverable':bl['deliverable'],'stop':bl['stop'],'required_reads':['SOUL.md','ROLE.md','SPECS.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],'instructions':instructions,'scope':'No canonical Task/role/index/knowledge writes; no nested agents. Current user full-plan implementation authority applies only to this assignment. Shared-store controls are cooperative; no OS isolation claimed. Complete four collaboration checkpoints. Actual read hashes and canonical receipt precede work. No model or effort override.'}
 cp=save('contract-'+aid+'.json',contract)
 fit={'objective':sid+' '+function+' under exact baseline.','capabilities':['Bounded '+function+' and evidence checks'],'reads':reads,'writes':writes,'deliverable':'Exact '+function+' artifact and criterion evidence.','tools':['exec_command'],'skills':['communication','collaborate'],'authority':'Approved plan within baseline grants.','risk':'Stale sources or unsupported acceptance.','stop':'Exact assigned criteria evidenced or blocker.','rationale':perspective}
 nr=ref(save('native-'+aid+'.json',{'observation':'Current actual collaboration.list_agents observed root/manager running and prior relevant workers completed; '+str(available_slots)+' launch slots available from four total.','inheritance':'Full-history runtime guarantees exact parent model/effort without overrides. '+('No current-subtask sibling initial candidate content has entered this launch history.' if function == 'solver' else 'This function does not assert initial-solver isolation; its actual permitted context is the exact recorded input set.'),'store':str(ROOT)}))
 runtime={'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':available_slots,'evidence':[nr]}
 event('assignment.reserve',dict(assignment_id=aid,subtask_id=sid,slot=slot,role=role,fit=fit,runtime=runtime,settings=s['orchestration']['settings'],context=[baseline_ref(sid),*bl['inputs'],*extra_context,ref(cp)]))
 for memory_ref in bl['inputs']:
  if not memory_ref['path'].endswith('.json'):continue
  candidate=json.loads((ROOT/memory_ref['path']).read_text())
  if isinstance(candidate,dict) and candidate.get('kind')=='sys4ai-memory-context':
   sys.path.insert(0,str(ROOT/'.agents/skills/memory/scripts'))
   import memory_packet
   checked=memory_packet.validate_assignment(ROOT,memory_ref,task_path=str((TASKDIR/'task.json').relative_to(ROOT)),assignment_id=aid)
   save('memory-binding-'+aid+'.json',checked)
 print(json.dumps({'contract':cp,'role':role,'work':work}))
 return contract


def collab(policy_id,command,payload=None,extra=()):
 r=artifact_ref(policy_id)
 args=[PYTHON,'.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',r['path'],'--policy-sha256',r['sha256'],command]
 if payload is not None:
  path=save('collab-'+payload.get('operation_id',command)+'.json',payload)
  args+=['--payload-file',path]
 result=subprocess.run(args+list(extra),capture_output=True,text=True)
 if result.returncode:raise RuntimeError(result.stdout+result.stderr)
 return json.loads(result.stdout)
