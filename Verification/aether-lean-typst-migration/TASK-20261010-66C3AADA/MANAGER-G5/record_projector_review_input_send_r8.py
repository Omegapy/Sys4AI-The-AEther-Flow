from team import *
import datetime
letter=sys.argv[1];assert letter in 'AB'
aid='G5-PROJECTOR-R'+letter;prefix=f'projector-R{letter}-four-module-round8-';s=state();prep=json.loads((BASE/(prefix+'handoff-prepared.json')).read_bytes());packet=ref(BASE/(prefix+'material-inputs.json'));a=s['orchestration']['assignments'][aid]
assert a['state']=='completed';hashes=list(dict.fromkeys(x['sha256'] for x in prep['context']))
for r in prep['context']:assert ref(r['path'])==r
message={'kind':'actual_nonwaking_material_send_observation','tool':'collaboration.send_message','target':a['native_id'],'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'packet':packet,'exact_context':prep['context'],'artifact_sha256s':hashes,'actual_return':None,'observation':'Actual nonwaking send_message invoked before this record. Message identified this exact packet and all11 context hashes in order, assigned current candidate only, own prior review, same settings, required-read/input/checkpoint/new-release sequence and first-assessment isolation. Empty sender result is not an acknowledgement or notification proof.','record_scope':'Bounded exact-source and identity metadata of the actual send; not a verbatim transcript or a worker reading receipt.'}
mp=BASE/(prefix+'material-message.json')
with mp.open('x') as f:json.dump(message,f,indent=2);f.write('\n')
data=copy.deepcopy(prep);data['receipt']={'tool':'collaboration.send_message','native_id':a['native_id'],'artifact_sha256s':hashes,'evidence':'Actual nonwaking exact material packet '+packet['sha256']+' sent with all11 context hashes before input commitment. Empty sender return is not acknowledgement. Manager message metadata '+ref(mp)['sha256']+'.'}
spec={'label':prefix+'inputs','kind':'assignment.inputs','data':data,'summary':'Commit same mapped reviewer '+letter+' exact current R8 context before continuation.','evidence':[packet['path']+' SHA256 '+packet['sha256'],ref(mp)['path']+' SHA256 '+ref(mp)['sha256']],'current_summary':'Original009 current complete A/B R8 candidates are canonically registered and both solvers stopped. Same mapped reviewers continue through exact own candidate/own prior context, required reading/admission and immutable first assessments. All33 requirements,34units,ninepapers remain.','next_step':'Observe actual input commit terminal, follow up same native for required reads only, then commit reads/current admission/checkpoints/NEW release. Preserve first-assessment isolation.'}
p=BASE/(prefix+'inputs-request.json')
with p.open('x') as f:json.dump(spec,f,indent=2);f.write('\n')
print(json.dumps({'message':ref(mp),'request':ref(p),'revision':s['revision']}))
