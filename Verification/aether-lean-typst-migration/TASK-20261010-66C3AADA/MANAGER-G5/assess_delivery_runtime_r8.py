from team import *
assert state()['revision']==1092
inspection=ref(BASE/'delivery-runtime-r8-final-manager-inspection.json')
items=[]
for p in sorted(BASE.glob('delivery-runtime-r8-final-manager-digest-*.json')):
 items.extend(json.loads(p.read_bytes())['items'])
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
reasons={
 'native_delivery_dependency_round4':'Historical dependency notice remains attributable; subsequent native/PDF owners adopted the supported changes. Current R8 reopens only the affected PDF source/profile chain; no old pass is relabeled.',
 'native_delivery_round2':'Original explicit v2 lifecycle and historical/family boundaries remain byte-preserved with exact retained tests. Current R8 renews the changed PDF dependency and leaves independent consumer use separate.',
 'owner_traversal_round3':'The measured owner traversal and associated adopted correction remain historical with exact source/evidence applicability. No new timeout or limit change follows from that prior observation.',
 'pdf_qualification_round5':'Original four-case PDF qualification remains preserved under its old profile. Current R8 supplies genuine successor cases and actual old-profile refusal instead of claiming old currentness.',
 'publication_applicability_round6':'Historical publication source applicability is preserved; current Publication R6 verified the exact successor pins, while R8 renews PDF bindings. Scientific page/corpus acceptance remains separate.',
 'supervisor_extraction_proposal':'Prior scoped supervisor proposal retains its later owner-disposition history. Current source body equality, actual affected qualification and separate consumer route cover the adopted interface without additional refactoring.',
 'delivery_pilot_timing_round3':'Historical pilot timing and its bounded measured-cost disposition are retained. Reader/supervisor changes passed their originating owners; no unchanged campaign or new deadline is inferred.',
 'runtime_pdf_round8':'Exact three-reference adapter successor, four affected PDF cases, actual refusal gates, page inspection and 62 preserved old files verify this engineering scope. Original 011 completion still requires the distinct current consumer.'}
rows=[]
for x in items:
 mid=x['message']['message_id'];why=reasons[mid.split('.')[-1]]
 for target in x['message']['targets'] or [None]:rows.append({'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'NATIVE-DELIVERY','evidence':[inspection],'reason':why})
assessment=collab('G5-POLICY-NATIVE-DELIVERY','assess',{'subtask':'NATIVE-DELIVERY','assessments':rows});ar=keep('delivery-runtime-r8-manager-assessment.json',assessment);assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'task_revision':state()['revision'],'inspection':inspection,'assessment':ar,'message_count':len(items),'target_dispositions':len(rows),'plan':'011 remains active pending distinct consumer'}),flush=True)
