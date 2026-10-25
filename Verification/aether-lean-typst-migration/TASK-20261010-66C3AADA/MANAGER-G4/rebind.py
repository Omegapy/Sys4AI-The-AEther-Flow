from team import *
def prepare_rebind(aid, extra_context, instruction):
 s=state();a=s['orchestration']['assignments'][aid];sid=a['subtask_id'];bl=s['orchestration']['subtasks'][sid]['baseline']
 assert a['state']=='completed'
 cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True));cp=save('catalog-rebind-'+aid+'-'+str(s['revision'])+'.json',cat);r=next(x for x in cat['valid_roles'] if x['name']==a['role']['name']);role=dict(a['role']);role['catalog']=ref(cp)
 assert r['agents_sha256']==role['agents_sha256'] and r['role_sha256']==role['role_sha256']
 context=[baseline_ref(sid),*bl['inputs'],*extra_context]
 data={'assignment_id':aid,'role':role,'fit':a['fit'],'runtime':dict(a['runtime'],available_slots=2),'context':context,'receipt':{'tool':'collaboration.send_message','native_id':a['native_id'],'artifact_sha256s':[x['sha256'] for x in context],'evidence':'PLACEHOLDER_NOT_SUBMITTED'},'reason':instruction}
 p=save('rebind-'+aid+'.json',data)
 print(json.dumps({'payload':p,'native_id':a['native_id'],'refs':context},indent=2));return data
