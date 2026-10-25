from team import *
s=state();assert s['revision']==974
p=copy.deepcopy(json.loads((BASE/'inputs-handoff-G5-PROJECTOR-IMPL-final-round6-pending.json').read_bytes()))
for r in p['context']:assert ref(r['path'])==r
obs=ref(BASE/'projector-impl-final-r6-oct20-native-settings.json');aw=ref(BASE/'projector-impl-final-r6-oct20-awareness.json');p['runtime']['available_slots']=2;p['runtime']['evidence']=[obs,p['role']['catalog'],aw]
p['receipt']={'tool':'collaboration.send_message','native_id':'/root/migration_manager_g5/projector_impl','artifact_sha256s':sorted(set(r['sha256'] for r in p['context'])),'evidence':'Actual non-waking material send named exact contract7fd46b03/instructions38e6ece0/pending34b68012 binding all35contexts and genuine registered stopped RB80a49178/current leaves. Actual return empty; no recipient read/ack inferred. Same native/settings/own grant, actual present completed state. Followup only after commit; fresh reads/checkpoints/new release required.'}
def keep(n,v):
 q=BASE/n
 with q.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(q)
mr=keep('projector-impl-final-r6-oct20-material-message.json',{'receipt':p['receipt'],'exact_pending':ref(BASE/'inputs-handoff-G5-PROJECTOR-IMPL-final-round6-pending.json'),'actual_tool_return':'empty output','current_native_settings':obs,'awareness':aw})
req=keep('projector-impl-final-r6-inputs-oct20-request.json',{'label':'projector-impl-final-r6-inputs-oct20','kind':'assignment.inputs','data':p,'summary':'Same distinct IMPL receives exact genuine stopped final RB review and leaves for current positive and causal-negative formal acceptance using retained native evidence.','evidence':[mr['path']+' SHA256 '+mr['sha256'],'Actual stopped RB80a49178 and current original acceptanceR6;35context hashes exact.'],'current_summary':'Original009 final current formal acceptance is pending sameIMPL owner work; original3criteria and all33requirements/34units/ninepapers remain intact.','next_step':'Follow up sameIMPL for fresh exact reads, actual current grant exclusion, admitted checkpoints and NEW substantive release; no new native campaign.'})
r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/req['path'])],cwd=ROOT);raise SystemExit(r.returncode)
