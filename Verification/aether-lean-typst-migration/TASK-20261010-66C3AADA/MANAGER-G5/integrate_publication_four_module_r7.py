"""Serial actual owner events for the completed current publication source handoff."""
from team import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();assert s['revision']==1246
w=BASE.parent/'work/G5-PUBLICATION-INPUTS/round7';r=json.loads((w/'result.json').read_bytes());inspection=ref(BASE/'publication-four-module-r7-final-manager-inspection.json');assert inspection['sha256']=='6f844399149aee52af04e3cc603f6078c7adceb87654e79e76339507d7087f0b'
i=json.loads((ROOT/inspection['path']).read_bytes());assert i['status']=='passed' and not i['mismatches'];assert ref(w/'result.json')==i['result'] and ref(w/'result-leaf.json')==i['leaf'];native=json.loads((ROOT/i['native_observation']['path']).read_bytes())
assert native['receipt']['result']['agents']==[{'agent_name':r['native_id'],'agent_status':'completed'}]
assert [x['criterion'] for x in r['criteria']]==s['orchestration']['subtasks']['PUBLICATION-INPUTS']['baseline']['criteria']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
first=json.loads((BASE/'publication-four-module-r7-final-manager-digest.json').read_bytes())
assert first['returned']==5 and first['remaining']==1 and first['total']==6
pages=[first];page_refs=[ref(BASE/'publication-four-module-r7-final-manager-digest.json')];offset=first['returned']
while pages[-1]['remaining']:
 page=collab('G5-POLICY-PUBLICATION-INPUTS','digest',extra=('--offset',str(offset),'--items','20'))
 assert page['total']==6 and page['returned']>0 and page['offset']==offset
 page_refs.append(keep('publication-four-module-r7-final-manager-digest-offset'+str(offset)+'.json',page));pages.append(page);offset+=page['returned']
items=[x for page in pages for x in page['items']]
assert len(items)==6 and len({x['message']['message_id'] for x in items})==6
d=dict(kind='manager_aggregate_of_actual_digest_pages',items=items,returned=len(items),remaining=pages[-1]['remaining'],actual_pages=page_refs)
dr=keep('publication-four-module-r7-final-manager-digest-complete.json',d)
assert d['returned']==6 and d['remaining']==0
for x in d['items']:assert ref(x['source']['path'])==x['source'] and json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-PUBLICATION-INPUTS','snapshot',{'operation_id':'publication_runtime_r7_final','selected_ids':[x['message']['message_id'] for x in d['items']]});keep('publication-four-module-r7-final-snapshot-receipt.json',snap)
sp=BASE/'boards/PUBLICATION-INPUTS/collaboration/snapshots/publication_runtime_r7_final.json';assert ref(sp)==snap
baseline=s['orchestration']['subtasks']['PUBLICATION-INPUTS']['digest']
events=[('stop','assignment.observe',{'assignment_id':'G5-PUBLICATION-INPUTS','receipt':native['receipt'],'changes':[ref(w/'result-leaf.json'),*r['changes']]}),('artifact','artifact.register',{'artifact_id':'G5-PUBLICATION-INPUTS-R7-RESULT','assignment_id':'G5-PUBLICATION-INPUTS','source_path':ref(w/'result-leaf.json')['path']}),('snapshot','artifact.register',{'artifact_id':'G5-PUBLICATION-INPUTS-R7-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':ref(sp)['path']}),('result','result.record',{'result_id':'G5-RESULT-PUBLICATION-INPUTS-R7','assignment_id':'G5-PUBLICATION-INPUTS','baseline':baseline,'round':7,'acceptance_id':None,'artifact_ids':['G5-PUBLICATION-INPUTS-R7-RESULT'],'changes':r['changes'],'checks':[inspection,ref(w/'final-terminal-receipt.json'),*r['checks']],'limitations':r['nonclaims']+r['remaining']}),('verify','subtask.verify',{'subtask_id':'PUBLICATION-INPUTS','baseline':baseline,'round':7,'result_id':'G5-RESULT-PUBLICATION-INPUTS-R7','acceptance_id':None,'artifacts':['G5-PUBLICATION-INPUTS-R7-RESULT','G5-PUBLICATION-INPUTS-R7-SNAPSHOT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']} for x in r['criteria']],'inspection':[inspection]})]
for _,kind,data in events:owner.validate_event_data(kind,data)
for entry in r['changes']+r['checks']:
 assert set(entry)=={'path','sha256'} and ref(entry['path'])==entry
for label,kind,data in events:
 before=state()['revision'];spec={'label':'publication-four-module-r7-'+label,'kind':kind,'data':data,'summary':'Record current publication R7 '+label+' after exact source and actual terminal inspection.','evidence':[inspection['path']+' SHA256 '+inspection['sha256'],ref(w/'final-terminal-receipt.json')['path']+' SHA256 '+ref(w/'final-terminal-receipt.json')['sha256']],'current_summary':'Original 010 source applicability is current at the exact runtime successor; all 33 requirements, 34 units and nine papers remain. PDF/consumer/scientific gates are separate.','next_step':'Finish serial current-owner verification and attributable board disposition, then original 010 completion to 011 and same affected owners.'}
 spec_ref=keep('publication-four-module-r7-'+label+'-request.json',spec);argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),spec_ref['path']];t=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
 rr=keep('publication-four-module-r7-'+label+'-outer-return.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-t,stdout=p.stdout,stderr=p.stderr));print(json.dumps({'operation':label,'returncode':p.returncode,'return':rr,'task_revision':state()['revision']}),flush=True)
 assert p.returncode==0 and state()['revision']==before+1
reason={
'native_publication_inputs_v1':'Original editable input notice remains attributable history. Exact unchanged paper/notation and R5 bibliography successors retain its source duties; current R7 changes only runtime metadata.',
'apa_probe_round3':'The preserved partial surname/date finding was resolved through attributable R4/R5 source corrections and genuine historical page evidence; current R7 preserves those bytes and grants no new render pass.',
'apa_probe_round4':'The preserved case/order finding was resolved by exact source-backed R5 wrappers/name normalization and historical page inspection. Those fields are unchanged in R7.',
'publication_inputs_round5':'R5 bibliography, README and observed pages remain preserved history. Only its old pins runtime reference has the explicitly inspected R7 successor and immutable preimages.',
'runtime_selection_round6':'The exact prior R6 adoption remains the immutable R7 preimage. R7 changes only that runtime reference, preserves the identical Typst object/source fields, and keeps prior no-render evidence historical.',
'four_module_runtime_round7':'The current exact two-field four-module reference is adopted and all original three source criteria are verified under genuine current admission. Current PDF/combined qualification, independent scientific consumption and original COMPLETE export remain separate.'}
rows=[]
for x in d['items']:
 mid=x['message']['message_id'];why=reason[mid.split('.')[-1]]
 for target in x['message']['targets'] or [None]:rows.append({'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'PUBLICATION-INPUTS','evidence':[inspection],'reason':why})
verified=owner.verified_current(state()['orchestration'],'PUBLICATION-INPUTS',state(),ROOT,TASKDIR)
assert verified['round']==7 and verified['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R7'
payload=keep('publication-four-module-r7-assessment-payload.json',dict(subtask='PUBLICATION-INPUTS',assessments=rows))
assert (ROOT/payload['path']).stat().st_size<32768
policy=artifact_ref('G5-POLICY-PUBLICATION-INPUTS')
argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'assess','--payload-file',payload['path']]
started=time.monotonic();process=subprocess.run(argv,capture_output=True,text=True)
returned=keep('publication-four-module-r7-assessment-execution.json',dict(argv=argv,returncode=process.returncode,seconds=time.monotonic()-started,stdout=process.stdout,stderr=process.stderr))
assert process.returncode==0,returned
assessment=json.loads(process.stdout);assert assessment['eligible'] and not assessment['pending'] and assessment['assessments']==rows and len(rows)==14
ar=keep('publication-four-module-r7-manager-assessment.json',assessment)
print(json.dumps({'task_revision':state()['revision'],'inspection':inspection,'assessment':ar,'target_dispositions':len(rows),'plan_tracking':'separate after actual wrapper terminal'}),flush=True)
