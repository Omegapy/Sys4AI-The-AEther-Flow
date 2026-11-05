"""Inspect exact stopped R6 evidence without replaying any public producer/reader."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/collaborate/scripts'))
from collaboration_task import Context
ctx=Context(ROOT,str((TASKDIR/'task.json').relative_to(ROOT)),'MANAGER-G5','/root/migration_manager_g5','EXEC-LEAN-TYPST-20261010',5,artifact_ref('G5-POLICY-DELIVERY-CHECK'))
ctx.current();s=state();assert ctx.manager and s['revision']==1267
a=s['orchestration']['assignments']['G5-DELIVERY-CHECK'];st=s['orchestration']['subtasks']['DELIVERY-CHECK'];w=BASE.parent/'work/G5-DELIVERY-CHECK/round6'
def read(p):return json.loads(p.read_bytes())
r=read(w/'result.json');t=read(w/'final-writer-terminal.json');p=read(w/'final-preservation.json');leaf=read(w/'result-leaf.json')
assert ref(w/'result.json')['sha256']=='daa3d182acff71213a11d75a0ea90e69c881287fe7dcb3fa43f8357aa377fc99'
assert ref(w/'result-leaf.json')['sha256']=='7cf982ed7adfba6856a74546817b9d4fd0c81b9059791ac675e521175ece0234'
assert ref(w/'final-writer-terminal.json')['sha256']=='718039f02e969f913ac4c5e6552f0d167bfa80bf7d014326c584020145761847'
assert t['final_writer']=={'exec_session_id':3673,'exit_code':0,'initial_chunk_id':'b9dada','observed_terminal':True,'pid':42189,'terminal_chunk_id':'c646ed'}
assert not t['remaining_live_producer_or_result_writer_handles']
for name,rr in t['immutable_outputs'].items():assert ref(w/name)==rr
assert leaf['full_result']==ref(w/'result.json') and r['native_id']==a['native_id'] and r['round']==6 and r['baseline']==st['digest']==a['baseline']
assert [x['criterion'] for x in r['criteria']]==st['baseline']['criteria'] and all(x['status'].startswith('passed_') for x in r['criteria'])
assert read(w/'criteria.json')['criteria']==r['criteria'] and not r['substantive_failures']
assert p['exact_context']==a['context'] and p['context_paths_checked']==65 and p['old_files_checked']==188
assert p['all_context_file_bytes_unchanged'] and p['all_old_files_unchanged']
current=ref(TASKDIR/'task.json');assert current['sha256']==p['held_task']['sha256'] and p['held_task']['revision']==1267
fresh=read(w/'freshness-result.json');prom=read(w/'promote-result.json');pointer=read(w/'delivery/current.json')
assert fresh['result']['status']=='current' and fresh['result']['checkpoint']=='final_delivery' and fresh['result']['record']==prom['result']['record']==r['accepted_record']==pointer['record']
assert fresh['before']==fresh['after'] and fresh['unchanged'] and fresh['exact_promoted_record'] and not fresh['native_attempts']
assert fresh['native_execution_forbidden'] and fresh['public_reader']=='validate_delivery.freshness'
candidate=read(ROOT/r['candidate']['path']);accepted=read(ROOT/r['accepted_record']['path']);expected=copy.deepcopy(candidate);expected.update(state='accepted',candidate=r['candidate'],layout_review=r['layout_review']);assert accepted==expected
page=read(BASE/'consumer-four-module-r6-build-page-inspection.json')
assert page['candidate']==r['candidate'] and page['pdf']==r['pdf'] and page['pages']==r['pages'] and page['status']=='passed_current_engineering_build_and_page'
assert len(r['actual_native_runs'])==3
for x in r['actual_native_runs']:
    actual=read(ROOT/x['record']['path'])
    for key in ['status','exit_code','terminal_reaped','descendants_terminal','descendant_inventory_unknown','remaining_processes','errors','elapsed_seconds']:assert x[key]==actual[key]
    assert x['status']=='passed' and x['exit_code']==0 and x['terminal_reaped'] and x['descendants_terminal'] and not x['descendant_inventory_unknown'] and not x['remaining_processes'] and not x['errors']
ops=read(w/'observed-operation-terminals.json');assert not ops['active_producer_handles']
for name,session,chunk in [('admission_and_pure_runtime',84650,'96a955'),('build',67159,'dd882f'),('promotion',36365,'1c59e5'),('pure_public_freshness',36948,'0467b0')]:
    assert ops[name]['session']==session and ops[name]['terminal_chunk']==chunk and ops[name]['exit_code']==0
assert ops['read_ack']['terminal_chunk']=='e861a5' and ops['read_ack']['exit_code']==0
account=read(w/'retained-accounting.json');assert account['external_metadata_bytes']+account['retained_bytes']+account['reserved_bytes']==account['total_bytes']==5455059 and account['total_bytes']<account['limit']==134217728
assert r['limits']['native']['staging_output_bytes']==2000000000 and r['limits']['native_purpose']=='initial_qualification' and r['limits']['pdf']['staging_output_bytes']==134217728
assert r['full_plan_scope']=={'complete_export_pending':True,'foundations_functions':6,'papers':9,'requirements':33,'units':34}
refs={}
def collect(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
        for x in v.values():collect(x)
    elif isinstance(v,list):
        for x in v:collect(x)
for n in ['result.json','result-leaf.json','criteria.json','final-writer-terminal.json','final-preservation.json','file-inventory.json','prior-own-files.json','observed-operation-terminals.json','runtime-consumption.json','qualification-grant-separation.json','freshness-result.json','build-result.json','promote-result.json','layout-review.json','visual-observation.json']:
    collect(ref(w/n));collect(read(w/n))
assert read(w/'prior-own-files.json')['count']==188 and read(w/'file-inventory.json')['count']==59
for key in ['start','interface','before_candidate','final']:
    cp=read(ROOT/r['collaboration'][key]['path']);assert cp['returned_total']==cp['total']==4 and cp['remaining']==0
    for pr in cp['pages']:
        q=read(ROOT/pr['path']);assert q['exit_code']==0 and q['result']['remaining']==0 and q['result']['returned']==4 and q['result']['checkpoint']=='3c10b04b03cca6a5f2f7037ac5e1f45adc97091caa4331adf517ce992672f5f3'
        for item in q['result']['items']:collect(item['source']);assert read(ROOT/item['source']['path'])['payload']==item['message']
    collect(cp)
for key in ['initial_pending','final_pending']:
    cp=read(ROOT/r['collaboration'][key]['path']);assert cp['exit_code']==0 and cp['result']['requests']==[] and cp['result']['remaining']==0
assert not r['collaboration']['worker_board_post_created']
for rr in refs.values():assert hashlib.sha256((ROOT/rr['path']).read_bytes()).hexdigest()==rr['sha256'],rr
ctx.current();assert ref(TASKDIR/'task.json')==current
native={'native_id':a['native_id'],'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':'completed'}]}},'final_writer_return':ref(w/'final-writer-terminal.json'),'actual_result_writer':{'pid':42189,'session':3673,'chunk':'c646ed','exit_code':0},'actual_receipt_writer':{'pid':42232,'chunk':'fd68f6','exit_code':0},'observation':'Manager actual narrow collaboration.list_agents returned same consumer completed after actual addressed immutable handoff; both separate writer returns were reported and final result writer exact receipt verified. No owner session consumed. No completion inferred from file emission or PID absence.','known_handles':[]}
np=BASE/'consumer-four-module-r6-final-native-observation.json'
with np.open('x') as f:json.dump(native,f,indent=2);f.write('\n')
criteria=[dict(criterion=x['criterion'],evidence=x['finding']) for x in r['criteria']]
v=dict(status='passed_current_independent_engineering_delivery',task_revision=1267,baseline=st['digest'],round=6,result=ref(w/'result.json'),leaf=ref(w/'result-leaf.json'),native_observation=ref(np),terminal=ref(w/'final-writer-terminal.json'),criteria=criteria,admission_inspection=ref(BASE/'consumer-four-module-r6-admission-inspection.json'),build_page_inspection=ref(BASE/'consumer-four-module-r6-build-page-inspection.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],old_files_preserved=188,context_paths_preserved=65,accounting=account,operations=r['operations'],timings=r['timings'],inspection='Full immutable result/leaf/criteria and separate terminal fields read at1a5794/b74857; remaining preservation/checkpoint metadata readfddd1d and exact arrays hashed. Actual source/native/page/promotion/freshness inspection retained at exact versions; sole page directly viewed. All selected references and prior files rehashed; no public/native reader replay. Exact four checkpoint pages equal fully read admission messages, pending empty. Native notice and no worker-board-post distinction preserved.',limits=r['limitations'],remaining='Canonical verification and original011 transition, then same independent target/full originating scientific team and all later scope, including original Foundations COMPLETE export.')
out=BASE/'consumer-four-module-r6-final-manager-inspection.json'
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps(dict(inspection=ref(out),native_observation=ref(np),references=len(refs),bytes=v['reference_bytes'])),flush=True)
