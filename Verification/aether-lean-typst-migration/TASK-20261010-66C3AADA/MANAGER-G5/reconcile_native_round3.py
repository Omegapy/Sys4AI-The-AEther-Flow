from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE'
r=json.loads((w/'result-round3.json').read_text());p=BASE/'native-round3-inspection.json';inspection=json.loads(p.read_text())
assert inspection['status']=='passed' and state()['revision']==403
# Report only fields actually supplied by the structural declaration map.
for value in inspection['measured_template_export']['selected'].values():value.pop('module',None)
save(p.name,inspection);ir=ref(str(p.relative_to(ROOT)))
pages=json.loads((BASE/'native-round3-digest-pages.json').read_text());items=[i for p in pages for i in p['items']]
assert len(items)==22 and pages[-1]['remaining']==0
for i in items:assert ref(i['source']['path'])==i['source']
snap=collab('G5-POLICY-NATIVE-TRUST','snapshot',{'operation_id':'native_final_review03','selected_ids':[i['message']['message_id'] for i in items]})
save('native-round3-snapshot-receipt.json',snap)
sp=str((BASE/'boards/NATIVE-TRUST/collaboration/snapshots/native_final_review03.json').relative_to(ROOT));sr=ref(sp)
event('artifact.register',{'artifact_id':'G5-NATIVE-R3-RESULT','assignment_id':'G5-NATIVE','source_path':str((w/'result-round3.json').relative_to(ROOT))})
event('artifact.register',{'artifact_id':'G5-NATIVE-R3-REVIEW-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':sp})
event('result.record',{'result_id':'G5-RESULT-NATIVE-R3','assignment_id':'G5-NATIVE','acceptance_id':None,'baseline':r['baseline']['sha256'],'round':3,'artifact_ids':['G5-NATIVE-R3-RESULT'],'changes':r['changes'],'checks':r['checks']+[ir],'limitations':r['limits']})
criteria=[{'criterion':x['requirement'],'evidence':x['observation']+' Manager independently reopened exact current pure qualification/execution/export consumers with NativeSession.run forbidden;59 direct refs and144 preserved refs match. The complete final change diff is limited to selected output capacity and affected fixtures. Earlier evidence remains history where runner binding changed; real009 acceptance is outstanding.'} for x in r['criteria']]
event('subtask.verify',{'subtask_id':'NATIVE-TRUST','baseline':r['baseline']['sha256'],'round':3,'result_id':'G5-RESULT-NATIVE-R3','acceptance_id':None,'artifacts':['G5-NATIVE-R3-RESULT','G5-NATIVE-R3-REVIEW-SNAPSHOT'],'criteria':criteria,'inspection':[ir,ref(str((w/'result-round3.json').relative_to(ROOT))),sr,*r['checks']]})
assessments=[]
for i in items:
 m=i['message'];assessments.append({'message_id':m['message_id'],'target':m['targets'][0],'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'NATIVE-TRUST','evidence':[ir,i['source']],'reason':'Current round3 verification407 follows exact final-source and current pure-reader checks. Prior377/393 dispositions remain historical; unchanged correction logic persists and fresh runner-bound qualification/operational observations replace stale execution applicability. '+m['title']+'. No unresolved implementation defect remains in this material thread. Interim output measurement does not accept independent targets, scientific proofs/models or final009 production calibration; all stated observation limits remain.'})
a=collab('G5-POLICY-NATIVE-TRUST','assess',{'subtask':'NATIVE-TRUST','assessments':assessments})
save('native-round3-manager-assessment.json',a)
assert a['eligible'] and not a['pending']
print(json.dumps({'revision':state()['revision'],'inspection':ir,'assessment':ref(str((BASE/'native-round3-manager-assessment.json').relative_to(ROOT))),'eligible':a['eligible'],'messages':len(assessments)}))
