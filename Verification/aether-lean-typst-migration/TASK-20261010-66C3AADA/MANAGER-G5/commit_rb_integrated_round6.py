from team import *
s=state();assert s['revision']==970
p=copy.deepcopy(json.loads((BASE/'inputs-handoff-G5-PROJECTOR-RB-integrated-round6-pending.json').read_bytes()))
for r in p['context']:assert ref(r['path'])==r
obs=ref(BASE/'projector-rb-integrated-r6-oct20-native-settings.json');aw=ref(BASE/'projector-rb-integrated-r6-oct20-awareness.json')
p['runtime']['available_slots']=2;p['runtime']['evidence']=[obs,p['role']['catalog'],aw]
p['receipt']={'tool':'collaboration.send_message','native_id':'/root/migration_manager_g5/projector_rb','artifact_sha256s':sorted(set(r['sha256'] for r in p['context'])),'evidence':'Actual non-waking native send_message named exact contract2b73c277/instructions457d5089/pending7dd30dab binding all20contexts, actual stopped IMPL, and current acceptance. Actual tool returned empty output; no recipient read or acknowledgement inferred. Same native/settings, genuine retained completion separated from current omission. Followup only after this input commit; fresh reads/checkpoints and new substantive release remain required.'}
def keep(n,v):
 q=BASE/n
 with q.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(q)
mr=keep('projector-rb-integrated-r6-oct20-material-message.json',{'receipt':p['receipt'],'exact_pending':ref(BASE/'inputs-handoff-G5-PROJECTOR-RB-integrated-round6-pending.json'),'actual_tool_return':'empty output','current_native_settings':obs,'awareness':aw})
req=keep('projector-rb-integrated-r6-inputs-oct20-request.json',{'label':'projector-rb-integrated-r6-inputs-oct20','kind':'assignment.inputs','data':p,'summary':'Same designated RB receives exact stopped integrated-source R6 typed evidence for genuine final scientific/nonvacuity review and native draft handoff; current mapped proposal pass and prior first assessments preserved.','evidence':['Actual material send '+mr['path']+' SHA256 '+mr['sha256'],'Current native/settings '+obs['sha256'],'Exact contract '+p['context'][-1]['sha256']],'current_summary':'Original unit009 current integrated-source reviewer handoff follows actual accepted R6 synthesis and stopped positive implementer. All33requirements/34units/ninepapers retained.','next_step':'Follow up the same RB for fresh required reads/checkpoints, then commit reads and issue a new substantive release after actual grant exclusion.'})
r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/req['path'])],cwd=ROOT)
raise SystemExit(r.returncode)
