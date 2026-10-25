from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE';r=json.loads((w/'result-round4.json').read_text());ir=ref(str((BASE/'native-round4-inspection.json').relative_to(ROOT)))
assert state()['revision']==416 and json.loads((ROOT/ir['path']).read_text())['status']=='passed'
event('assignment.observe',{'assignment_id':'G5-NATIVE','changes':r['changes'],'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/native_trust','agent_status':'completed'}]}}})
pages=json.loads((BASE/'native-round4-digest-pages.json').read_text());items=[i for p in pages for i in p['items']];assert len(items)==26 and pages[-1]['remaining']==0
for i in items:assert ref(i['source']['path'])==i['source']
snapshot=collab('G5-POLICY-NATIVE-TRUST','snapshot',{'operation_id':'native_final_review04','selected_ids':[i['message']['message_id'] for i in items]});save('native-round4-snapshot-receipt.json',snapshot)
sp=str((BASE/'boards/NATIVE-TRUST/collaboration/snapshots/native_final_review04.json').relative_to(ROOT))
event('artifact.register',{'artifact_id':'G5-NATIVE-R4-RESULT','assignment_id':'G5-NATIVE','source_path':str((w/'result-round4.json').relative_to(ROOT))})
event('artifact.register',{'artifact_id':'G5-NATIVE-R4-REVIEW-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':sp})
event('result.record',{'result_id':'G5-RESULT-NATIVE-R4','assignment_id':'G5-NATIVE','acceptance_id':None,'baseline':r['baseline']['sha256'],'round':4,'artifact_ids':['G5-NATIVE-R4-RESULT'],'changes':r['changes'],'checks':r['checks']+[ir],'limitations':r['limits']})
criteria=[{'criterion':x['requirement'],'evidence':x['observation']+' Manager independently checked56direct and252preserved refs, exactfinaldiff/three changedfunctions and identical productionpredicate; actualschema nowtraverses, malformed/stalerefs failclosed. Sixteen currenttests pass. This verifies boundedimplementation; exactproperowner environment/targetrefresh and fullcurrentgraph remain required before scientificteam dispatch.'} for x in r['criteria']]
event('subtask.verify',{'subtask_id':'NATIVE-TRUST','baseline':r['baseline']['sha256'],'round':4,'result_id':'G5-RESULT-NATIVE-R4','acceptance_id':None,'artifacts':['G5-NATIVE-R4-RESULT','G5-NATIVE-R4-REVIEW-SNAPSHOT'],'criteria':criteria,'inspection':[ir,ref(str((w/'result-round4.json').relative_to(ROOT))),ref(sp),*r['checks']]})
assessments=[]
for i in items:
 m=i['message']
 for target in m['targets'] or [None]:
  assessments.append({'message_id':m['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'NATIVE-TRUST','evidence':[ir,i['source']],'reason':'Current bounded correction verified421 after exact source/check inspection. Prior dispositions retain history/applicability limits. '+m['title']+'. Schema/owner property data are distinguished from genuine refs; production exclusion shares its existing predicate. Earlier newly-added wording is corrected. No old adapter-bound graph accepted; proper target/manager refresh and complete current graph remain before original009 dispatch/scientific acceptance.'})
a=collab('G5-POLICY-NATIVE-TRUST','assess',{'subtask':'NATIVE-TRUST','assessments':assessments});save('native-round4-manager-assessment.json',a);assert a['eligible'] and not a['pending']
print(json.dumps({'revision':state()['revision'],'inspection':ir,'assessment':ref(str((BASE/'native-round4-manager-assessment.json').relative_to(ROOT))),'messages':len(items),'dispositions':len(assessments),'eligible':a['eligible']}))
