"""Conditional R6 current board disposition and original012 renewal registration; no lifecycle replay."""
from team import *
import time
b=json.loads((BASE/'pilot-stage012-registration-bindings-reader-round6.json').read_bytes())
def exact(r):
 assert ref(r['path'])==r,r
 return json.loads((ROOT/r['path']).read_bytes())
inspection=exact(b['inspection']);h=exact(b['handoff']);terminal=exact(b['writer_observation'])
s=state();a=s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert s['revision']==b['expected_task_revision'] and a['state']=='active' and a['round']==6
assert a['native_id']==h['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert inspection['handoff']==b['handoff'] and inspection['round']==6 and inspection['original_unit']=='TASK-012'
assert all(x['outcome']=='passed within original012' for x in inspection['criteria']) and len(inspection['criteria'])==3
assert h['stage']=='012' and not h['original013_released'] and not h['all_six_criteria_complete']
assert terminal['actual_terminal']['exit_code']==0 and 'session_id' not in terminal['actual_terminal']
assert terminal['handoff']==b['handoff'] and terminal['writes_stopped'] and terminal['active_handles']==[]
assert terminal['native_status']=='running_waiting_for_stage013_release'
assert [x['criterion'] for x in h['criteria']]==s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
def discussion(command,payload=None):
 policy=artifact_ref('G5-POLICY-PILOT-DELIVERY')
 prefix=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],command]
 if payload is not None:
  request=keep('pilot-stage012-manager-'+command+'-request-reader-round6.json',payload);prefix+=['--payload-file',request['path']]
 offset=0;items=[];pages=[]
 while True:
  argv=prefix+(['--items','20','--offset',str(offset)] if command=='digest' else [])
  started=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True)
  process=keep('pilot-stage012-manager-'+command+'-execution-reader-round6-page'+str(offset)+'.json',{'argv':argv,'returncode':r.returncode,'seconds':time.monotonic()-started,'stdout':r.stdout,'stderr':r.stderr})
  assert r.returncode==0 and not r.stderr
  value=json.loads(r.stdout)
  page=keep('pilot-stage012-manager-'+command+'-reader-round6-page'+str(offset)+'.json',value);pages.append({'page':page,'process':process})
  if command!='digest':break
  items+=value['items']
  if value['remaining']==0:break
  assert value['returned']>0;offset+=value['returned']
 if command=='digest':
  assert len(items)==value['total'];value=dict(value,items=items,offset=0,returned=len(items),remaining=0,pages=pages)
 keep('pilot-stage012-manager-'+command+'-reader-round6.json',value);return value
# Non-unread current digest is intentional: an empty unread view is not absence of history.
digest=discussion('digest');assert digest['remaining']==0 and len(digest['items'])==1
item=digest['items'][0];assert item['source']['sha256']=='da00dd9c8dc3633657dc3e21fd17b9eb6957bfc6b2011e5aac971cc0760cc374'
assert item['message']['message_id']=='G5-PILOT-DELIVERY.apa_particle_pilot01' and item['message']['version']==1
assert item['message']['targets']==[{'path':'aether-flow-ontology/publication/shared/bibliography.yml','sha256':'bdb99b1c200dd9528ce75f660ef7beeada746fe053d34ac885819a506bb15560'}]
rows=[{'decision_id':'PUBLICATION-INPUTS','decision_kind':'verification','disposition':'addressed','owner':'MANAGER-G5','message_id':item['message']['message_id'],'target':item['message']['targets'][0],'evidence':[artifact_ref('G5-PUBLICATION-INPUTS-R7-RESULT'),b['inspection'],ref(BASE/'pilot-stage012-manager-page-observations-reader-round6.json')],'reason':'Current genuinely verified PublicationR7 preserves the corrected exact bibliography. Actual round6 pilot pages visibly preserve van Elst citation/reference with source-faithful scope, all-page inspection and genuine draft promotion. Original failed draft and uncertain sender transport remain history. This disposition grants no original013 scientific acceptance.'}]
assessment=discussion('assess',{'subtask':'PILOT-DELIVERY','assessments':rows});assert assessment['eligible'] and not assessment['pending']
snapshot=discussion('snapshot',{'operation_id':'pilot_stage012_r6_manager','selected_ids':[item['message']['message_id']],'assessments':rows})
assert set(snapshot)=={'path','sha256'} and ref(snapshot['path'])==snapshot
for label,identity,assignment,source in [('pilot-stage012-r6-snapshot','G5-PILOT-DELIVERY-STAGE012-R6-SNAPSHOT','MANAGER-G5',snapshot),('pilot-stage012-r6-artifact','G5-PILOT-DELIVERY-STAGE012-R6','G5-PILOT-DELIVERY',b['handoff'])]:
 assert ref(source['path'])==source
 before=state()['revision']
 request=keep(label+'-request.json',{'label':label,'kind':'artifact.register','data':{'artifact_id':identity,'assignment_id':assignment,'source_path':source['path']},'summary':'Register exact inspected current original012 round6 evidence with current attributable board disposition.','evidence':[b['inspection']['path']+' SHA256 '+b['inspection']['sha256'],b['writer_observation']['path']+' SHA256 '+b['writer_observation']['sha256']],'current_summary':'Original012 source/correspondence/draft handoff inspected; same pilot live waiting, scientific013 separately gated. Full33/34/ninepaper scope retained.','next_step':'After this registration wrapper terminal, append current original012 renewal evidence while preserving completed012/013 and active015, then NEW same-owner stage013 release.'})
 r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/request['path'])],cwd=ROOT)
 assert r.returncode==0 and state()['revision']==before+1
 registered=artifact_ref(identity);assert registered['sha256']==source['sha256'] and (ROOT/registered['path']).read_bytes()==(ROOT/source['path']).read_bytes()
print(json.dumps({'revision':state()['revision'],'handoff':b['handoff'],'assessment':ref(BASE/'pilot-stage012-manager-assess-reader-round6.json'),'snapshot':snapshot,'next':'Observe actual outer terminal before plan tracking.'}),flush=True)
