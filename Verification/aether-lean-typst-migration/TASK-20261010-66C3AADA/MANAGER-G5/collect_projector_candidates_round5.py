"""Use actual terminal metadata to register the sealed complete current set."""
from team import *
s=state();assert s['revision']==778 and s['orchestration']['subtasks']['PROJECTOR']['round']==5
meta=json.loads((BASE/'projector-r5-actual-terminal-roster.json').read_bytes())
receipt=meta['receipt'];assert receipt['tool']=='collaboration.list_agents'
reported=meta['reported_candidates'];assert set(reported)=={'G5-PROJECTOR-A','G5-PROJECTOR-B'}
for aid,r in reported.items():
 a=s['orchestration']['assignments'][aid];assert a['state']=='active' and a['round']==5
 row=next(x for x in receipt['result']['agents'] if x['agent_name']==a['native_id'])
 status=row['agent_status'];assert status=='completed' or isinstance(status,dict) and set(status)=={'completed'}
 assert r['path']==str((TASKDIR/'artifacts/orchestration/work'/aid/'candidate-round5.json').relative_to(ROOT))
 assert ref(r['path'])==r
for aid,r in reported.items():
 event('assignment.observe',{'assignment_id':aid,'receipt':receipt,'changes':[r]})
for aid,r in reported.items():
 letter=aid[-1];artifact=aid+'-R5-CANDIDATE'
 event('artifact.register',{'artifact_id':artifact,'assignment_id':aid,'source_path':r['path']})
 event('candidate.record',{'candidate_id':'G5-CANDIDATE-PROJECTOR-'+letter+'-R5','assignment_id':aid,'artifact_id':artifact,'baseline':state()['orchestration']['subtasks']['PROJECTOR']['digest'],'round':5,'supersedes':'G5-CANDIDATE-PROJECTOR-'+letter+'-R4','findings':None,'revalidation':'Same originating proposal and exact preserved proof source under identical R5 common inputs. Worker reports current pure applicability of retained R8/R7 qualified formal evidence and genuine current reviewed/promoted native draft with corrected publication inputs. No repeated formal native campaign. Sealed registration only; current mapped review, senior and separate implementation applicability of retained integrated positive/negative/resource evidence remain pending.'})
print(json.dumps({'revision':state()['revision'],'status':'complete_current_canonical_candidate_set','sealed':True,'candidates':reported}),flush=True)
