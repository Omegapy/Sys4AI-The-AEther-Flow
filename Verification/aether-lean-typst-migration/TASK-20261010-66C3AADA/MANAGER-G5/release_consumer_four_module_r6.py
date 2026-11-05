"""Inspect the actual current admission return and release the existing scope."""
from team import *
from datetime import datetime, timezone
sys.path.insert(0,str(ROOT/'.agents/skills/collaborate/scripts'))
from collaboration_task import Context

def read(p): return json.loads(p.read_bytes())
def save(name,value):
    p=BASE/name
    with p.open('x') as f: json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

ctx=Context(ROOT,str((TASKDIR/'task.json').relative_to(ROOT)),'MANAGER-G5','/root/migration_manager_g5','EXEC-LEAN-TYPST-20261010',5,artifact_ref('G5-POLICY-DELIVERY-CHECK'))
ctx.current();s=state();assert ctx.manager and s['revision']==1267
before=ref(TASKDIR/'task.json');a=s['orchestration']['assignments']['G5-DELIVERY-CHECK'];st=s['orchestration']['subtasks']['DELIVERY-CHECK']
assert a['state']=='active' and a['native_id']=='/root/migration_manager_g5/delivery_consumer' and st['round']==6
w=BASE.parent/'work/G5-DELIVERY-CHECK/round6'
c=read(BASE/'contract-G5-DELIVERY-CHECK-four-module-r6.json')
r=read(w/'admission-stage-result.json');terminal=read(w/'admission-stage-terminal.json');adm=read(w/'admission.json');sep=read(w/'qualification-grant-separation.json');runtime=read(w/'runtime-consumption.json')
assert ref(w/'admission-stage-result.json')['sha256']=='d4cfbda3fa41447d993171c22a660462fe12237226bcd74ee4255bb7296638a9'
assert ref(w/'admission-stage-terminal.json')['sha256']=='ff44098b0e56dd1bd5f823fa9a6e93d5e96ef2feb34021692eec420afa43dadb'
assert r['status']=='current_admission_and_checkpoints_passed' and not r['native_attempts'] and r['no_manifest_or_native_preparation'] and r['awaiting_NEW_release']
assert terminal['actual_exit_code']==0 and terminal['exec_session_id']==84650 and terminal['terminal_chunk']=='96a955' and terminal['writer_pid']==r['writer_pid']==41617 and not terminal['active_handles']
assert terminal['stage_result']==ref(w/'admission-stage-result.json')
assert adm['task_revision']==1267 and adm['status']=='admitted' and adm['actual_write_grants']==a['fit']['writes']==c['writes']
assert (ROOT/adm['snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
assert r['task_snapshot']==adm['snapshot']==sep['snapshot']
assert sep['status']=='current_independent_write_separation' and not sep['overlap'] and sep['actual_grants']==a['fit']['writes']
assert sep['checked_paths']==len(sep['all_contained_reference_paths'])==60
assert runtime['status']=='qualified_current_consumer' and runtime['native_attempts']==[] and runtime['runtime']==c['runtime']
assert st['baseline']['criteria']==c['criteria'] and st['digest']==a['baseline']
refs={}
def collect(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str): refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
        for x in v.values(): collect(x)
    elif isinstance(v,list):
        for x in v: collect(x)
for obj in (r,terminal,adm,sep,runtime):collect(obj)
for x in sep['all_contained_reference_paths']:
    p=ROOT/x['path'];assert not any(p==ROOT/g or p.is_relative_to(ROOT/g) for g in a['fit']['writes'])
prior=read(w/'prior-own-files.json');assert prior['count']==len(prior['files'])==188;collect(prior)
message_rows=[]
for name in ['start','interface']:
    checkpoint=read(w/(name+'-checkpoint.json'));assert checkpoint['returned_total']==checkpoint['total']==4 and checkpoint['remaining']==0
    pages=[read(ROOT/x['path']) for x in checkpoint['pages']]
    assert all(p['exit_code']==0 and p['stderr']=='' for p in pages)
    assert sum(p['result']['returned'] for p in pages)==4 and pages[-1]['result']['remaining']==0
    assert all(p['result']['checkpoint']=='3c10b04b03cca6a5f2f7037ac5e1f45adc97091caa4331adf517ce992672f5f3' for p in pages)
    for p in pages:
        for x in p['result']['items']:
            assert read(ROOT/x['source']['path'])['payload']==x['message']
            if name=='start': message_rows.append({'message_id':x['message']['message_id'],'version':x['message']['version'],'source':x['source'],'disposition':'Retained original or R2/R3/R5 engineering observation only; no current runtime credit or new incoming work. Current R6 must complete its own three-criterion engineering run.'})
            collect(x['source'])
    collect(checkpoint)
pending=read(w/'pending-checkpoint.json');assert pending['exit_code']==0 and pending['result']['requests']==[] and pending['result']['remaining']==0 and pending['result']['wake'] is False
for n in ['admission-stage-result.json','admission-stage-terminal.json','admission.json','runtime-consumption.json','qualification-grant-separation.json','before-use-reading-addendum.json','prior-own-files.json','start-checkpoint.json','interface-checkpoint.json','pending-checkpoint.json']:collect(ref(w/n))
for rr in refs.values():
    p=ROOT/rr['path']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==rr['sha256'],rr
ctx.current();assert ref(TASKDIR/'task.json')==before
inspection=save('consumer-four-module-r6-admission-inspection.json',{'status':'passed_for_substantive_release','task_revision':1267,'baseline':st['digest'],'stage':ref(w/'admission-stage-result.json'),'terminal':ref(w/'admission-stage-terminal.json'),'current_snapshot':adm['snapshot'],'runtime_consumption':ref(w/'runtime-consumption.json'),'qualification_separation':ref(w/'qualification-grant-separation.json'),'before_use_reading':ref(w/'before-use-reading-addendum.json'),'reference_count':len(refs),'reference_bytes':sum((ROOT/x['path']).stat().st_size for x in refs.values()),'references':list(refs.values()),'mismatches':[],'prior_own_files_preserved':188,'qualification_paths_disjoint':60,'messages':message_rows,'pending':pending['result'],'actual_helper_terminal':{'session':84650,'chunk':'96a955','exit_code':0,'basis':'Actual addressed owner report and exact separate receipt; manager did not consume owner session.'},'inspection':'Complete current stage/script/admission/runtime/terminal and all four message bodies read. Large reference arrays integrity-checked, not claimed as fresh full linked semantic reading. Initial oversized separation display fe0a18 recovered by bounded metadata/body read deee70. Genuine installed runtime consumption belongs to owner receipt; no replay performed.','limits':'Admission and independent qualified-input consumption only; no build, page, promotion, scientific or original011 completion inferred.'})
release=save('consumer-four-module-r6-NEW-release.json',{'kind':'new_substantive_release','at':datetime.now(timezone.utc).isoformat(),'task_revision':1267,'assignment':'G5-DELIVERY-CHECK','native_id':a['native_id'],'baseline':st['digest'],'contract':ref(BASE/'contract-G5-DELIVERY-CHECK-four-module-r6.json'),'input_packet':ref(BASE/'consumer-four-module-r6-material-inputs.json'),'read_inspection':ref(BASE/'consumer-four-module-r6-read-inspection.json'),'read_commit_terminal':ref(BASE/'consumer-four-module-r6-reads-terminal.json'),'admission_inspection':inspection,'current_snapshot':adm['snapshot'],'runtime':c['runtime'],'criteria':c['criteria'],'writes':c['writes'],'instructions':'Execute the complete existing R6 contract now. Use genuine current admitted public producer/runtime checks, one source-preserved provisional engineering compile/query/PDF build, fresh every-page visual review, supported local promotion and separate native-forbidden public freshness. Preserve all188 prior own files and exact source punctuation. Keep remaining before-candidate/final collaboration checkpoints and actual producer/helper/writer terminals; stop writes at immutable three-criterion handoff. Native selected output is exactly2000000000 decimal under initial_qualification; separate128MiB PDF/delivery and unchanged whole-document/time/memory/cancellation limits remain. No qualification replay, source/tool/profile/provisioning change, sealed Foundations/scientific access or external distribution. No additional Root approval gate.','scope':'All33 requirements/34 units/nine papers/six Foundations functions remain. Original011 completion awaits actual final current consumer result. Original solver COMPLETE export and later scientific/target/pilot/corpus work remain separate.'})
print(json.dumps({'inspection':inspection,'release':release,'reference_count':len(refs),'task_revision':1267}),flush=True)
