"""Serial actual owner events for the completed current publication source handoff."""
from team import *
import time
s=state();assert s['revision']==1079
w=BASE.parent/'work/G5-PUBLICATION-INPUTS/round6';r=json.loads((w/'result.json').read_bytes());inspection=ref(BASE/'publication-runtime-r6-final-manager-inspection.json');assert inspection['sha256']=='f2939b7ffd5ff2d0e7ad315ec8be50f0205a2ed49d76b66513256d9a2e97fc89'
i=json.loads((ROOT/inspection['path']).read_bytes());assert i['status']=='passed' and not i['mismatches'];assert ref(w/'result.json')==i['result'] and ref(w/'result-leaf.json')==i['leaf'];native=json.loads((ROOT/i['native_observation']['path']).read_bytes())
assert native['receipt']['result']['agents']==[{'agent_name':r['native_id'],'agent_status':'completed'}]
assert [x['criterion'] for x in r['criteria']]==s['orchestration']['subtasks']['PUBLICATION-INPUTS']['baseline']['criteria']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
d=collab('G5-POLICY-PUBLICATION-INPUTS','digest');dr=keep('publication-runtime-r6-final-manager-digest.json',d);assert d['returned']==5 and d['remaining']==0
for x in d['items']:assert ref(x['source']['path'])==x['source'] and json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-PUBLICATION-INPUTS','snapshot',{'operation_id':'publication_runtime_r6_final','selected_ids':[x['message']['message_id'] for x in d['items']]});keep('publication-runtime-r6-final-snapshot-receipt.json',snap)
sp=BASE/'boards/PUBLICATION-INPUTS/collaboration/snapshots/publication_runtime_r6_final.json';assert ref(sp)==snap
baseline=s['orchestration']['subtasks']['PUBLICATION-INPUTS']['digest']
events=[('stop','assignment.observe',{'assignment_id':'G5-PUBLICATION-INPUTS','receipt':native['receipt'],'changes':[ref(w/'result-leaf.json')]}),('artifact','artifact.register',{'artifact_id':'G5-PUBLICATION-INPUTS-R6-RESULT','assignment_id':'G5-PUBLICATION-INPUTS','source_path':ref(w/'result-leaf.json')['path']}),('snapshot','artifact.register',{'artifact_id':'G5-PUBLICATION-INPUTS-R6-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':ref(sp)['path']}),('result','result.record',{'result_id':'G5-RESULT-PUBLICATION-INPUTS-R6','assignment_id':'G5-PUBLICATION-INPUTS','baseline':baseline,'round':6,'acceptance_id':None,'artifact_ids':['G5-PUBLICATION-INPUTS-R6-RESULT'],'changes':r['changes'],'checks':[inspection,ref(w/'final-terminal-receipt.json'),*r['checks']],'limitations':r['nonclaims']+r['remaining_owners']}),('verify','subtask.verify',{'subtask_id':'PUBLICATION-INPUTS','baseline':baseline,'round':6,'result_id':'G5-RESULT-PUBLICATION-INPUTS-R6','acceptance_id':None,'artifacts':['G5-PUBLICATION-INPUTS-R6-RESULT','G5-PUBLICATION-INPUTS-R6-SNAPSHOT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']} for x in r['criteria']],'inspection':[inspection]})]
for label,kind,data in events:
 before=state()['revision'];spec={'label':'publication-runtime-r6-'+label,'kind':kind,'data':data,'summary':'Record current publication R6 '+label+' after exact source and actual terminal inspection.','evidence':[inspection['path']+' SHA256 '+inspection['sha256'],ref(w/'final-terminal-receipt.json')['path']+' SHA256 '+ref(w/'final-terminal-receipt.json')['sha256']],'current_summary':'Original 010 source applicability is current at the exact runtime successor; all 33 requirements, 34 units and nine papers remain. PDF/consumer/scientific gates are separate.','next_step':'Finish serial current-owner verification and attributable board disposition, then original 010 completion to 011 and same affected owners.'}
 spec_ref=keep('publication-runtime-r6-'+label+'-request.json',spec);argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),spec_ref['path']];t=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
 rr=keep('publication-runtime-r6-'+label+'-outer-return.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-t,stdout=p.stdout,stderr=p.stderr));print(json.dumps({'operation':label,'returncode':p.returncode,'return':rr,'task_revision':state()['revision']}),flush=True)
 assert p.returncode==0 and state()['revision']==before+1
reason={
'native_publication_inputs_v1':'Original editable input notice remains attributable history. Exact unchanged paper/notation and R5 bibliography successors retain its source duties; current R6 changes only runtime metadata.',
'apa_probe_round3':'The preserved partial surname/date finding was resolved through attributable R4/R5 source corrections and genuine historical page evidence; current R6 preserves those bytes and grants no new render pass.',
'apa_probe_round4':'The preserved case/order finding was resolved by exact source-backed R5 wrappers/name normalization and historical page inspection. Those fields are unchanged in R6.',
'publication_inputs_round5':'R5 bibliography, README and observed pages remain preserved history. Only its old pins runtime reference has the explicitly inspected R6 successor and immutable preimages.',
'runtime_selection_round6':'Exact two-field runtime reference adopted and all three current source criteria verified. Current PDF/combined qualification and scientific consumption remain later distinct owners.'}
rows=[]
for x in d['items']:
 mid=x['message']['message_id'];why=reason[mid.split('.')[-1]]
 for target in x['message']['targets'] or [None]:rows.append({'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'PUBLICATION-INPUTS','evidence':[inspection],'reason':why})
assessment=collab('G5-POLICY-PUBLICATION-INPUTS','assess',{'subtask':'PUBLICATION-INPUTS','assessments':rows});ar=keep('publication-runtime-r6-manager-assessment.json',assessment);assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'task_revision':state()['revision'],'inspection':inspection,'assessment':ar,'target_dispositions':len(rows),'plan_tracking':'separate after actual wrapper terminal'}),flush=True)
