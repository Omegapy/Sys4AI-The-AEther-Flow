from team import *
import datetime
letter=sys.argv[1];assert letter in 'AB'
aid='G5-PROJECTOR-R'+letter;s=state();p=BASE/f'projector-R{letter}-four-module-round8-handoff-prepared.json';prep=json.loads(p.read_bytes());a=s['orchestration']['assignments'][aid]
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/projector_r'+letter.lower()
cr=ref(BASE/f'contract-{aid}-four-module-round8.json');c=json.loads((ROOT/cr['path']).read_bytes());assert c['round']==8 and c['baseline']['sha256']==s['orchestration']['subtasks']['PROJECTOR']['digest']
for r in prep['context']:assert ref(r['path'])==r
packet={'kind':'exact_material_input_before_wake','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task_revision':s['revision'],'assignment':aid,'native_id':a['native_id'],'baseline':c['baseline'],'contract':cr,'common_packet':ref(BASE/'inputs-G5-PROJECTOR-round8.json'),'assigned_current_candidate':artifact_ref('G5-PROJECTOR-'+letter+'-R8-CANDIDATE'),'own_prior_review':artifact_ref(aid+'-R7-REVIEW'),'context':prep['context'],'admission':'Actual nonwaking exact material message, committed assignment.inputs, same-native required reading/ack, current admitted checkpoints and NEW substantive release remain serial gates.','sealing':'Only the assigned current candidate and own prior review. Preserve substantive immutable first assessment before other current verdicts. Do not display embedded assignment native receipts or peer runtime history. Current Foundations remains sealed.'}
q=BASE/f'projector-R{letter}-four-module-round8-material-inputs.json'
with q.open('x') as f:json.dump(packet,f,indent=2);f.write('\n')
print(json.dumps({'packet':ref(q),'context_sha256s':list(dict.fromkeys(x['sha256'] for x in prep['context'])),'task_revision':s['revision']}))
