"""Independent exact producer inspection; leaves full delivery acceptance pending."""
from team import *
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE-DELIVERY/round5/'
expected={'result.json':'25e7e3a6c494ba62be43a42ffec2e3564322033e7feb7bc2f22476197e6f7a7c','result-leaf.json':'bcfaedccb4ecb9c42334a8b94e4a9c2516e770deb1055ed0081add0d5b8e4632'}
for p,h in expected.items():assert ref(w+p)['sha256']==h
r=json.loads((ROOT/(w+'result.json')).read_bytes());refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
   rr={k:v[k] for k in ('path','sha256')};assert rr['path'] not in refs or refs[rr['path']]==rr;refs[rr['path']]=rr
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for name in ['result','result-leaf','preservation','qualification','qualification-result','current-reader-result','visual-observation','admission-check']:
 collect(json.loads((ROOT/(w+name+'.json')).read_bytes()))
for rr in [r['profile'],r['runtime'],ref(str((BASE/'delivery-r5-protected-profiles.json').relative_to(ROOT)))]:collect(json.loads((ROOT/rr['path']).read_bytes()))
for rr in refs.values():assert hashlib.sha256((ROOT/rr['path']).read_bytes()).hexdigest()==rr['sha256'],rr['path']
assert [c['requirement'] for c in r['criteria']]==state()['orchestration']['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
assert r['source_changes']==[] and r['failure_history']['new_failed_gate'] is None
assert r['current_native_calls']==4 and r['pure_reader_native_calls']==0
assert r['terminal_state']['open_exec_sessions']==[] and r['terminal_state']['all_native_terminal_reaped']
q=json.loads((ROOT/r['qualification']['path']).read_bytes())
for name,rr in q['checks'].items():
 row=json.loads((ROOT/rr['path']).read_bytes());expected_status={'timeout':'timeout','cancel':'cancelled'}.get(name,'passed')
 assert row['status']==expected_status and row['qualification'] is None
 assert row['terminal_reaped'] and row['descendants_terminal'] and not row['descendant_inventory_unknown'] and not row['remaining_processes'] and not row['errors']
 if name=='boundary':assert json.loads(row['stdout'])==dict(allowed=True,read=True,write=True,network=True,hardlink=True)
pure=json.loads((ROOT/r['current_reader']['path']).read_bytes());assert pure['native_entry_attempts']==[] and pure['negative_checks']==dict(old_profile='pdf_profile_source_changed',own_consumer='pdf_consumer_qualification_overlap')
old=json.loads((BASE/'delivery-r5-protected-profiles.json').read_bytes())['files'];new=r['new_inventory_files']
assert len(old)==41 and len(new)==21
assert sorted(x['path'] for x in old+new)==sorted(str(p.relative_to(ROOT)) for p in (ROOT/'control_records/physics/native-delivery-profiles').rglob('*') if p.is_file())
p=ref(save('delivery-r5-producer-inspection.json',dict(status='passed_producer_qualification_pending_independent_delivery',result=ref(w+'result.json'),leaf=ref(w+'result-leaf.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/p).stat().st_size for p in refs),criteria=r['criteria'],manager_visual=ref(str((BASE/'delivery-r5-manager-page-observation.json').relative_to(ROOT))),direct_inspection='Complete final result/leaf/guide, qualify.py and check_current.py read. Four exact actual observations reopened, timeout/cancel statuses preserved, source/sentinel/profile closure exact. Pure real provider/owner/runtime validation with native entry/process creation forbidden passes and rejects stale profile/own consumer overlap. Current and retained admission explicitly separated. Earlier exact reviewed source deltas and19 unchanged lifecycle fixtures remain attributed history.',native_observation='Actual collaboration.list_agents returned same native_delivery completed after its final result; both19566/52440 exit0 and all children reaped.',pending='Original011 final current acceptance requires distinct current compile/query/PDF/all-page promotion. No scientific or corpus acceptance, no native qualification rerun or source mutation by manager.',limits=r['limits'])))
print(json.dumps({'inspection':p,'references':len(refs),'pending':'independent current production consumer'}),flush=True)
