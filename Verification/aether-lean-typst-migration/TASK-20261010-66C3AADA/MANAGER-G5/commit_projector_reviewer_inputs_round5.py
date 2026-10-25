from team import *
s=state();assert s['revision']==784
aware=json.loads((BASE/'projector-reviewers-round5-awareness.json').read_bytes());assert aware['awareness']['state']=='clear' and not aware['canonical_writes']
config=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');assert hashlib.sha256(config.read_bytes()).hexdigest()=='90a8c5584d7a8262584e77af75a4d5f9b44ba2092309ffa0d4861825fb51215e'
for tag in ['A','B']:
 aid='G5-PROJECTOR-R'+tag;a=state()['orchestration']['assignments'][aid];assert a['state']=='completed'
 p=json.loads((BASE/('inputs-handoff-'+aid+'-round5-pending.json')).read_bytes())
 for r in [*p['context'],*p['runtime']['evidence']]:assert ref(r['path'])==r
 p['receipt']={'tool':'collaboration.send_message','native_id':a['native_id'],'artifact_sha256s':[r['sha256'] for r in p['context']],'evidence':'Actual send_message delivered all nine ordered exact context digests and current contract to this same completed mapped reviewer before this commit; returned normally without wake. Complete current canonical candidate set784 exists. No candidate body or comparative/scientific finding entered the manager launch context. Same exact inherited settings retained.'}
 save('inputs-handoff-'+aid+'-round5.json',p)
 r=event('assignment.inputs',p);save('inputs-handoff-'+aid+'-round5-receipt.json',r)
