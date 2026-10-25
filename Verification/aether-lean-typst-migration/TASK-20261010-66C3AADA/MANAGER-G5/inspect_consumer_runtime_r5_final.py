"""Verify the stopped independent consumer's exact returned evidence."""
from team import *
s=state();assert s['revision']==1095
a=s['orchestration']['assignments']['G5-DELIVERY-CHECK'];st=s['orchestration']['subtasks']['DELIVERY-CHECK'];w=BASE.parent/'work/G5-DELIVERY-CHECK/round5'
r=json.loads((w/'result.json').read_bytes());t=json.loads((w/'final-writer-terminal.json').read_bytes());p=json.loads((w/'final-preservation.json').read_bytes())
assert ref(w/'result.json')['sha256']=='27acffd47b58c258c3efd0aeef00c1edcb8f6736e16f1918f13c791aca660a16'
assert ref(w/'result-leaf.json')['sha256']=='06ea77011913dd06321d582d5afad193654ace34871c5d4c2bb2b3ba441d2207'
assert t['exec_session_id']==71849 and t['terminal_chunk']=='c3666a' and t['exit_code']==0 and t['writer_pid']==18227 and not t['active_handles']
assert t['full_result']==ref(w/'result.json') and t['leaf']==ref(w/'result-leaf.json')
assert r['native_id']==a['native_id'] and r['round']==5 and r['baseline']==baseline_ref('DELIVERY-CHECK')
assert [x['criterion'] for x in r['criteria']]==st['baseline']['criteria'] and all(x['status'].startswith('passed_') for x in r['criteria'])
assert json.loads((w/'criteria.json').read_bytes())['criteria']==r['criteria'] and not r['failures']
assert p['exact_context']==a['context'] and p['context_paths_checked']==54 and p['old_files_checked']==132
assert p['all_context_file_bytes_unchanged'] and p['all_old_files_unchanged']
assert ref(TASKDIR/'task.json')['sha256']==p['held_task']['sha256'] and p['held_task']['revision']==1095
fresh=json.loads((w/'freshness-result.json').read_bytes());prom=json.loads((w/'promote-result.json').read_bytes());pointer=json.loads((w/'delivery/current.json').read_bytes())
assert fresh['result']['status']=='current' and fresh['result']['checkpoint']=='final_delivery' and fresh['result']['record']==prom['result']['record']==r['accepted_record']==pointer['record']
assert fresh['before']==fresh['after'] and fresh['unchanged'] and fresh['exact_promoted_record'] and not fresh['native_attempts']
candidate=json.loads((ROOT/r['candidate']['path']).read_bytes());accepted=json.loads((ROOT/r['accepted_record']['path']).read_bytes());expected=copy.deepcopy(candidate);expected.update(state='accepted',candidate=r['candidate'],layout_review=r['layout_review']);assert accepted==expected
assert len(r['actual_native_runs'])==3
for x in r['actual_native_runs']:assert x['status']=='passed' and x['exit_code']==0 and x['terminal_reaped'] and x['descendants_terminal'] and not x['descendant_inventory_unknown'] and not x['remaining_processes'] and not x['errors']
ops=json.loads((w/'observed-operation-terminals.json').read_bytes());expected_ops={'admission':(62995,'739060'),'pure_runtime':(33750,'34b5ed'),'build':(91706,'15bfd6'),'promotion':(11744,'2858a9'),'pure_freshness':(16932,'748fcf')}
assert set(ops)==set(expected_ops)|{'current_active_handles','observation'} and not ops['current_active_handles']
for name,(session,chunk) in expected_ops.items():assert ops[name]['session']==session and ops[name]['terminal_chunk']==chunk and ops[name]['exit_code']==0
account=json.loads((w/'retained-accounting.json').read_bytes());assert account['external_metadata_bytes']+account['retained_bytes']+account['reserved_bytes']==account['total_bytes']==4454730 and account['total_bytes']<account['limit']==134217728
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for n in ['result.json','result-leaf.json','criteria.json','final-writer-terminal.json','final-preservation.json','file-inventory.json','prior-own-files.json','observed-operation-terminals.json','runtime-consumption.json','qualification-grant-separation.json','freshness-result.json','build-result.json','promote-result.json']:
 collect(ref(w/n));collect(json.loads((w/n).read_bytes()))
assert json.loads((w/'prior-own-files.json').read_bytes())['count']==132
for key in ['start','interface','before_candidate','final']:
 cp=json.loads((ROOT/r['collaboration'][key]['path']).read_bytes());assert cp['exit_code']==0 and cp['result']['returned']==3 and cp['result']['remaining']==0
 if 'stderr' in cp:assert cp['stderr']==''
 for item in cp['result']['items']:collect(item['source']);assert json.loads((ROOT/item['source']['path']).read_bytes())['payload']==item['message']
for key in ['initial_pending','final_pending']:
 cp=json.loads((ROOT/r['collaboration'][key]['path']).read_bytes());assert cp['exit_code']==0 and cp['result']['requests']==[] and cp['result']['remaining']==0
for rr in refs.values():assert hashlib.sha256((ROOT/rr['path']).read_bytes()).hexdigest()==rr['sha256'],rr
native={'native_id':a['native_id'],'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':'completed'}]}},'final_writer_return':ref(w/'final-writer-terminal.json'),'observation':'Manager directly observed same consumer completed after actual native final. Separate writer71849/c3666a exit0 is owner-attributed and preserved; receipt writer0fa6b5 exit0 separately reported. No handles/native processes/writes remaining; no completion inferred from file emission or PID absence.','known_handles':[]}
np=BASE/'consumer-runtime-r5-final-native-observation.json'
with np.open('x') as f:json.dump(native,f,indent=2);f.write('\n')
criteria=[dict(criterion=x['criterion'],evidence=x['finding']) for x in r['criteria']]
v=dict(status='passed_current_independent_engineering_delivery',task_revision=1095,baseline=st['digest'],round=5,result=ref(w/'result.json'),leaf=ref(w/'result-leaf.json'),native_observation=ref(np),terminal=ref(w/'final-writer-terminal.json'),criteria=criteria,admission_inspection=ref(BASE/'consumer-runtime-r5-admission-inspection.json'),build_page_inspection=ref(BASE/'consumer-runtime-r5-build-page-inspection.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],old_files_preserved=132,context_paths_preserved=54,accounting=account,operations=r['operations'],timings=r['timings'],inspection='Complete full result/leaf/criteria/terminal records read; current source/native/page/promotion/freshness evidence inspected at exact versions. Manager directly viewed the complete sole rendered page. All selected reference arrays machine rehashed; real current public readers not repeated. Four checkpoints and pending outputs inspected; final checkpoint does not provide a separate stderr field, so none is invented.',limits=r['limitations'],remaining='Manager canonical verification and original 011 tracking, then same independent target and full originating scientific team; all later 33/34/nine-paper work remains.')
out=BASE/'consumer-runtime-r5-final-manager-inspection.json'
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps(dict(inspection=ref(out),native_observation=ref(np),references=len(refs),bytes=v['reference_bytes'])),flush=True)
