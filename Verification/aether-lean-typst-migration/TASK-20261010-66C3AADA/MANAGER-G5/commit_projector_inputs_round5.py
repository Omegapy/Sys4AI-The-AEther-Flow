from operate import *
import copy,tomllib
s=state();assert s['revision']==774
config=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=config.read_bytes();assert hashlib.sha256(raw).hexdigest()=='90a8c5584d7a8262584e77af75a4d5f9b44ba2092309ffa0d4861825fb51215e';assert not tomllib.loads(raw.decode()).get('agents',{})
obs=ref(save('projector-round5-native-inheritance-observation.json',{'task_revision':774,'actual_observation':{'tool':'collaboration.list_agents','path_prefix':'/root/migration_manager_g5','agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/delivery_consumer','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/native_delivery','agent_status':'completed'}]},'interpretation':'Root remains active coordinator outside filtered subtree. Original A/B omitted; omission is not a fresh stopped observation. Their actual prior terminal observations and canonical completed assignments are retained. Same native identities restored through exact material inputs, never replaced.','slots':{'total':4,'active_root_and_manager':2,'available':2},'configuration':{'path':str(config),'sha256':hashlib.sha256(raw).hexdigest(),'agent_overrides':{}},'inheritance':'Same native identities and exact original inherited model/effort; no spawn, override or new context fork. Supported same-ID followup retains their settings.'}))
for tag in ['A','B']:
 aid='G5-PROJECTOR-'+tag;a=state()['orchestration']['assignments'][aid];assert a['state']=='completed'
 p=json.loads((BASE/('inputs-handoff-'+aid+'-round5-pending.json')).read_bytes())
 for r in p['context']:assert ref(r['path'])==r
 p['runtime']['evidence']=[obs]
 p['receipt']={'tool':'collaboration.send_message','native_id':a['native_id'],'artifact_sha256s':[r['sha256'] for r in p['context']],'evidence':'Actual send_message delivered the exact eight ordered context digests and current contract/common packet to this same stopped native identity before this event. Both tools returned normally without waking. No source or candidate work released; fresh read admission and explicit release still required.'}
 save('inputs-handoff-'+aid+'-round5.json',p)
 result=event('assignment.inputs',p);save('inputs-handoff-'+aid+'-round5-receipt.json',result)
