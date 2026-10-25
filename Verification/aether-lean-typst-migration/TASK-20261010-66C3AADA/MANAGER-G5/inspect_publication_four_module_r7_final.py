"""Inspect current source result and real stopped writer evidence without native replay."""
from team import *
s=state();assert s['revision']==1246
w=BASE.parent/'work/G5-PUBLICATION-INPUTS/round7';a=s['orchestration']['assignments']['G5-PUBLICATION-INPUTS'];st=s['orchestration']['subtasks']['PUBLICATION-INPUTS']
def read(name):return json.loads((w/name).read_bytes())
r=read('result.json');leaf=read('result-leaf.json');terminal=read('final-terminal-receipt.json');c=json.loads((BASE/'contract-G5-PUBLICATION-INPUTS-four-module-r7.json').read_bytes())
assert ref(w/'result.json')['sha256']=='c42b1d93685d2b67914317908eb29f386b925c8952f9f11b7c6b2d20495cc759'
assert ref(w/'result-leaf.json')['sha256']=='ecb6c9e78ccc10aae381f1cd23eb2121ad83379de26b783588525dc80220f668'
assert ref(w/'final-terminal-receipt.json')['sha256']=='17b466d69436accd36df27afa60a21fd0e822faaa09cd569c237341689afeb66'
assert [x['criterion'] for x in r['criteria']]==c['criteria']==st['baseline']['criteria'] and leaf['criteria']==r['criteria']
assert r['round']==st['round']==7 and r['assignment_id']==a['assignment_id'] and r['native_id']==a['native_id']
assert len(r['changes'])==1 and all(r['actual_operations'][x]==0 for x in ['native','render','PDF','proof','qualification','provisioning']) and not r['failures']['current']
change=c['installed_change'];before=(ROOT/change['preimage']['path']).read_bytes();after=(ROOT/change['path']).read_bytes();old=json.loads(before)['runtime_selection'];new=json.loads(after)['runtime_selection']
assert after==before.replace(old['path'].encode(),new['path'].encode()).replace(old['sha256'].encode(),new['sha256'].encode())==(w/'candidate/pins.json').read_bytes()
assert hashlib.sha256(after).hexdigest()==change['postimage_sha256'] and new==ref('control_records/physics/runtime-selection-four-module-r7.json')
assert json.loads((ROOT/old['path']).read_bytes())['typst']==json.loads((ROOT/new['path']).read_bytes())['typst']
assert r['scope_preserved']==dict(requirements=33,units=34,papers=9,foundations_functions=6,native_export_ceiling_decimal_bytes=2000000000,other_source_and_numerical_limits='unchanged exact protected inputs')
refs={}
def collect(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
        for x in v.values():collect(x)
    elif isinstance(v,list):
        for x in v:collect(x)
for n in ['result.json','result-leaf.json','adoption.json','source-applicability.json','source-applicability-preflight.json','execution-terminals.json','final-terminal-receipt.json','admission-checkpoint-observation.json','admission-checkpoint-receipt.json','final-checkpoint-summary.json']:
    collect(ref(w/n));collect(read(n))
preflight=read('source-applicability-preflight.json')
assert preflight['checked_context']==a['context'] and len(preflight['checked_context'])==52 and len(preflight['checked_protected_sources_fonts'])==44
originals=json.loads((w.parent/'preserved-before.json').read_bytes())['files'];assert len(originals)==22
copies=json.loads((w.parent/'round3/preservation-before.json').read_bytes())['pilot_inputs'];assert len(copies)==42
for rr in originals+[x['preserved'] for x in copies]:collect(rr)
assert (TASKDIR/'task.json').read_bytes()==(ROOT/r['retained_provider_snapshot']['reference']['path']).read_bytes()
ops=read('execution-terminals.json')['actual_outer_returns']
assert [x['chunk_id'] for x in ops]==['9361a9','211c16','fee640','a638b2','502ea5','43275a']
assert all(x['exit_code']==0 and 'session_id' not in x for x in ops)
assert terminal['result_writer']['actual_tool_return']['chunk_id']=='195b31' and terminal['result_writer']['actual_tool_return']['exit_code']==0 and 'session_id' not in terminal['result_writer']['actual_tool_return']
assert terminal['result_writer']['pid']==99677 and terminal['terminal_state']['collaboration_helpers_joined']==terminal['terminal_state']['collaboration_helpers_exit_zero']==8
assert not terminal['terminal_state']['owned_live_shell_handles_before_this_receipt_writer'] and not terminal['terminal_state']['owned_live_native_processes']
children=[]
for rr in r['collaboration']['actual_executions']:
    e=json.loads((ROOT/rr['path']).read_bytes());assert e['exit_code']==0 and e['joined']
    for k in ['stdout','stderr']:collect(e[k])
    assert (ROOT/e['stderr']['path']).read_bytes()==b''
    children.append(dict(reference=rr,pid=e['pid'],exit_code=e['exit_code'],joined=e['joined']))
assert len(children)==8
final=json.loads((w/'checkpoint-final-handoff-page0.stdout.json').read_bytes());assert final['returned']==6 and final['remaining']==0
for x in final['items']:collect(x['source'])
# Exact message bytes are current; targets inside historical messages retain their old versions.
assert read('final-checkpoint-summary.json')['source_refs']==[x['source'] for x in final['items']]
for rr in refs.values():assert ref(rr['path'])==rr,rr
pidlist=sorted({x['pid'] for x in children}|{99291,99435,99540,99566,99677,99726})
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,pidlist)),'-o','pid=,ppid=,stat=,command='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout.strip() and not ps.stderr
no=dict(native_id=a['native_id'],receipt=dict(tool='collaboration.list_agents',result=dict(agents=[dict(agent_name=a['native_id'],agent_status='completed')])),observation='Manager directly observed same native completed after actual final. Result writer99677/195b31 exit0, receipt writer99726/669a8e exit0 and final read-only hash68930b exit0 separately reported by original native; no handles/writes. Numeric PID absence is supplementary only.',final_terminal=ref(w/'final-terminal-receipt.json'),actual_receipt_writer=dict(pid=99726,chunk='669a8e',exit_code=0),known_pid_absence=dict(argv=ps.args,returncode=ps.returncode,stdout=ps.stdout,stderr=ps.stderr))
np=BASE/'publication-four-module-r7-final-native-observation.json'
with np.open('x') as f:json.dump(no,f,indent=2);f.write('\n')
v=dict(status='passed',task_revision=1246,baseline=st['digest'],round=7,result=ref(w/'result.json'),leaf=ref(w/'result-leaf.json'),native_observation=ref(np),terminal=ref(w/'final-terminal-receipt.json'),criteria=r['criteria'],source_delta=change,exact_two_field_replacement=True,original_files=22,historical_pilot_copies=42,reference_count=len(refs),reference_bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),references=list(refs.values()),mismatches=[],actual_operations=r['actual_operations'],actual_children=children,actual_outer_terminals=ops,inspection='f02ed2 complete final result/leaf/receipt;1aefae complete final checkpoint/terminal set;827166 complete adoption/applicability and exact notice;167e61 full diff and complete bounded preflight fields;8e5f5d complete reconcile/board sources. Every selected current reference and all originals/preserved copies hash-match. No native or validator replay.',historical_limits='R5 pages retain original producer/profile identity; R6/R7 source applicability is not current PDF/scientific acceptance. Historical live pins are scalar attributions paired with exact immutable preimages.',remaining=r['remaining'],scope=r['scope_preserved'])
p=BASE/'publication-four-module-r7-final-manager-inspection.json'
with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
assert state()['revision']==1246
print(json.dumps(dict(inspection=ref(p),native_observation=ref(np),references=len(refs),bytes=v['reference_bytes'])),flush=True)
