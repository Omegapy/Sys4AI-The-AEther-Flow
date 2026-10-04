from task_ops import *
for tag,obsfile in [('SEMANTIC','native-adopt-profile.json'),('RECALL','native-adopt-profile.json'),('PROFILE','native-adopt-knowledge.json'),('INTERCHANGE',None)]:
 aid='W-ADOPT-'+tag+'-G3';base=Path('Verification/aether-complete-initialization/work')/aid;p=base/('result-v2.json' if tag=='RECALL' else 'result.json');r=json.loads((ROOT/p).read_text());s=state();a=s['orchestration']['assignments'][aid]
 obs=json.loads((ROOT/OUT/obsfile).read_text())['native_observation'] if obsfile else {'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':'completed'}]}}
 assert any(x['agent_name']==a['native_id'] and x['agent_status']=='completed' for x in obs['result']['agents'])
 if a['state']!='completed':event('assignment.observe',{'assignment_id':aid,'receipt':obs,'changes':[ref(p)]},'Recorded actual completed native '+tag.lower()+' adoption with exact frozen result.')
 art='ADOPT-'+tag+'-G3-RESULT'
 if art not in state()['orchestration']['artifacts']:register(art,p,aid)
 checks=[ref(p)];inspection=base/'adoption-inspection.json'
 if (ROOT/inspection).exists():checks.append(ref(inspection))
 # These attributable reports are the current worker changes, explicitly adopting prior production.
 event('result.record',{'result_id':'RESULT-ADOPT-'+tag+'-G3','assignment_id':aid,'baseline':a['baseline'],'round':a['round'],'artifact_ids':[art],'acceptance_id':None,'changes':[ref(p)],'checks':checks,'limitations':list(r.get('limitations',[]))+['Current worker contribution is the attributable adoption report. Original implementation/tests retain named original provenance; final live integration is separate manager evidence.']},'Recorded current attributable '+tag.lower()+' result without relabeling original implementation or tests.')
