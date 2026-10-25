from team import *
s=state();assert s['revision']==981
p=copy.deepcopy(json.loads((BASE/'inputs-handoff-G5-PILOT-DELIVERY-round3-pending.json').read_bytes()))
for r in p['context']:assert ref(r['path'])==r
p['receipt']={'tool':'collaboration.send_message','native_id':'/root/migration_manager_g5/pilot_delivery','artifact_sha256s':sorted(set(r['sha256'] for r in p['context'])),'evidence':'Actual non-waking material send named exact round3 contractb4829e8e/pending6de054ad/currentbaseline25b1518c with6orderedcontexts/58sources/10Researchpreimages, genuine original009verification980 and Plan294 transition. Same original identity/settings/grants; no newscience or unchangednativeproofcampaign. Empty actual tool return is not a recipient acknowledgement. Input commitment precedes followup/read/checkpoint/newrelease.'}
def keep(n,v):
 q=BASE/n
 with q.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(q)
mr=keep('pilot-delivery-round3-material-message.json',{'receipt':p['receipt'],'exact_pending':ref(BASE/'inputs-handoff-G5-PILOT-DELIVERY-round3-pending.json'),'actual_tool_return':'empty output','definition':ref(BASE/'native-reader-stage-pilot-delivery-round3-definition-execution.json'),'definition_helper_actual_terminal':{'session_id':35202,'exit_code':0,'chunk_id':'202c87'}})
req=keep('pilot-delivery-round3-inputs-request.json',{'label':'pilot-delivery-round3-inputs','kind':'assignment.inputs','data':p,'summary':'Same stopped pilot owner receives exact current round3 contract and sources after actual original009verification and original012activation.','evidence':[mr['path']+' SHA256 '+mr['sha256'],'All6originalcriteria/tworoots/full33requirements34units9papers unchanged; oldcompletedsource/output/recoveryhistory preserved.'],'current_summary':'Original012 current source/correspondence/delivery refresh then original013 remains; same generic owner, no new science or team reduction.','next_step':'Follow up same pilot for fresh exact role/input reads, admitted participant checkpoints and NEW release; maintain original012then013 stage gate.'})
r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/req['path'])],cwd=ROOT);raise SystemExit(r.returncode)
