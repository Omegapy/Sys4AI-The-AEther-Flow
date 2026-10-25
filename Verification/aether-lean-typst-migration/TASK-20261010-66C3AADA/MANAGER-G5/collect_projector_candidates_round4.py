"""Observe actual stops and register sealed current candidates without parsing bodies."""
from team import *
s=state();assert s['revision']==694
expected={'G5-PROJECTOR-A':'cc9e0639e351db5eccd52bf24dff7df3f20702a3db560dc07f8c65b5c716595f','G5-PROJECTOR-B':'5887d9b242f1afbdd5658a959e3e2f4f366ae7c36083472baa249b38ef4ab4f5'}
receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},*({'agent_name':s['orchestration']['assignments'][aid]['native_id'],'agent_status':'completed'} for aid in expected)]}}
save('projector-r4-actual-terminal-roster.json',{'receipt':receipt,'provenance':'Actual direct collaboration.list_agents(path_prefix=/root/migration_manager_g5) observed both exact A/B native handles completed after their final path/hash/terminal-write reports. Completed text normalized to supported completed status; no absence inference.','reported_candidates':expected})
refs={aid:ref(str((TASKDIR/'artifacts/orchestration/work'/aid/'candidate-round4.json').relative_to(ROOT))) for aid in expected}
for aid,r in refs.items():assert r['sha256']==expected[aid]
for aid in expected:event('assignment.observe',{'assignment_id':aid,'receipt':receipt,'changes':[refs[aid]]})
for aid in expected:
 letter=aid[-1];artifact=aid+'-R4-CANDIDATE'
 event('artifact.register',{'artifact_id':artifact,'assignment_id':aid,'source_path':refs[aid]['path']})
 event('candidate.record',{'candidate_id':'G5-CANDIDATE-PROJECTOR-'+letter+'-R4','assignment_id':aid,'artifact_id':artifact,'baseline':state()['orchestration']['subtasks']['PROJECTOR']['digest'],'round':4,'supersedes':'G5-CANDIDATE-PROJECTOR-'+letter+'-R3','findings':None,'revalidation':'Same originating proposal and exact preserved proof source under common R4 inputs; worker reports fresh qualified R8 compilation/export/trusted lookup/replay, current pure lower-evidence validation and actual reviewed/promoted delivery-r5 research draft. Sealed current candidate registration only; mapped current review, senior, separate implementation, intended negatives and measured final sufficiency remain pending.'})
print(json.dumps({'revision':state()['revision'],'status':'complete_current_canonical_candidate_set','sealed':True,'candidates':refs}),flush=True)
