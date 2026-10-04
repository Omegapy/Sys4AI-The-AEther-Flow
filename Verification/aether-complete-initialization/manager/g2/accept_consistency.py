from collab_ops import *
rp='Verification/aether-complete-initialization/work/W-CONSISTENCY-G2/result.json';r=json.loads((ROOT/rp).read_text());assert ref(rp)['sha256']=='1b791d7b06f6bc3595415f17c9a2d3f03050089fcb12334cd753fa7629c5e919'
changes=[]
for x in r['changed_files']:
 actual=ref(x['path']);assert actual['sha256']==x['after_sha256'];changes.append(actual)
for x in r['evidence']:assert ref(x['path'])==x
inspection=save(OUT/'consistency-inspection.json',{'result':ref(rp),'changes':changes,'evidence':r['evidence'],'direct_inspection':'Full patch reviewed. Exact overrides only; complete/ok/trusted mandatory. Seven focused checks and actual selected-backend full closure diagnostic pass; full proof API retains output_limit. Manager current saved candidate revalidation and publication completed after helper freeze.','owner_revalidation':ref(OUT/'knowledge-validation-current-summary.json'),'owner_publication':ref(OUT/'knowledge-published.json')})
event('assignment.observe',dict(assignment_id='W-CONSISTENCY-G2',receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':ACTOR+'/candidate_consistency','agent_status':'completed'}]}},changes=[ref(rp)]),'Observed completed consistency worker and verified exact final evidence.')
register('CONSISTENCY-G2-RESULT',rp,'W-CONSISTENCY-G2');st=state()['orchestration']['subtasks']['S-CONSISTENCY-G2']
event('result.record',dict(result_id='RESULT-CONSISTENCY-G2',assignment_id='W-CONSISTENCY-G2',acceptance_id=None,baseline=st['digest'],round=st['round'],artifact_ids=['CONSISTENCY-G2-RESULT'],changes=changes,checks=r['evidence'][:3],limitations=r['limits']),'Recorded complete bounded consistency repair and actual runtime qualification.')
policy='POL-CONSISTENCY-G2';mid='W-CONSISTENCY-G2.consistency_repair_complete'
save(OUT/'consistency-final-checkpoint.json',board(policy,'list',extra=('--unread',)))
board(policy,'delivery',{'operation_id':'consistency-observed','mid':mid,'state':'notified','recipient':'MGR-COMPLETE-INIT-G2','evidence':'Actual native notice and final response received with exact path and SHA256.','native_receipt':None,'receipt_version':2})
board(policy,'acknowledge',{'operation_id':'consistency-read','mid':mid,'state':'acknowledged','evidence':'Directly read exact result, patch, seven-test evidence and actual diagnostic, then revalidated and published through current owner.'})
save(OUT/'consistency-final-snapshot-result.json',board(policy,'snapshot',{'operation_id':'consistency-final-snapshot','selected_ids':[mid]}))
event('subtask.verify',dict(subtask_id='S-CONSISTENCY-G2',baseline=st['digest'],round=st['round'],result_id='RESULT-CONSISTENCY-G2',acceptance_id=None,artifacts=['CONSISTENCY-G2-RESULT'],criteria=[{'criterion':c,'evidence':[inspection,r['evidence'][i]]} for i,c in enumerate(st['baseline']['criteria'])],inspection=[inspection,ref(OUT/'consistency-final-snapshot-result.json')]),'Verified all three consistency criteria with exact source checks and current manager owner revalidation.')
