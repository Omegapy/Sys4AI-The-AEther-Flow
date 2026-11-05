from operate import *
from pathlib import Path
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE-DELIVERY/reader-r10'
seen={}
def check(r):
 p=ROOT/r['path']; b=p.read_bytes(); assert hashlib.sha256(b).hexdigest()==r['sha256'],r['path']; seen[r['path']]={'path':r['path'],'sha256':r['sha256'],'bytes':len(b)}; return b
def read(r):return json.loads(check(r))
def rr(p):return ref(p)
ackr=rr(W/'checkpoint-read-acknowledgement.json');assert ackr['sha256']=='cd4cdaba270cc647789ef2e6c0bed1e7189f5d646bbd36c0168e469600ef3e25';ack=read(ackr)
obs=read(ack['observation']);ad=read(ack['admission']);s=state();tr=rr(TASKDIR/'task.json')
assert s['revision']==1454 and s['status']=='open' and s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['generation']==5
assert tr==ack['task_before']==ack['task_after']==obs['task_before']==obs['task_after']==ad['task_before']
assert check(ad['snapshot'])==check(tr)
a=s['orchestration']['assignments']['G5-NATIVE-DELIVERY'];assert a['state']=='active' and a['round']==10 and a['native_id']=='/root/migration_manager_g5/native_delivery'
pr=rr(BASE/'native-delivery-reader-r10-input-packet.json');packet=read(pr);assert a['context']==packet['context']
for r in packet['context']:check(r)
assert ad['status']=='passed' and ad['current_revision']==ad['captured_revision']==1454 and ad['context_equal']
assert ad['routes']==['source_records.admitted_scope','native_delivery.snapshot','source_records.retained_scope','source_records.task_record']
assert ad['scope']==ad['retained_scope']==str(W.parent.relative_to(ROOT))
readinspection=rr(BASE/'native-delivery-reader-r10-read-inspection.json');read(readinspection)
assert ack['known_live_exec_handles']==[] and ack['native_calls']==ack['substantive_delivery_calls']==0 and ack['source_changes']==[]
assert ack['actual_outer_terminal']=={'exit_code':0,'initial_chunk':'5ea916','pid':4788,'session_id':54447,'terminal_chunk':'b82cb0'}
children=[]
for er in obs['executions']:
 e=read(er);assert e['exit_code']==0 and e['joined'] is True;check(e['stdout']);assert check(e['stderr'])==b'';children.append(e['pid'])
assert children==ack['joined_child_pids'] and len(children)==5
oldcp=rr(W.parent/'round9/final-handoff-checkpoint.json');old=read(oldcp);olditems=[]
for p in old['pages']:olditems+=read(p)['items']
assert len(olditems)==8
oldmap={x['message']['message_id']:x for x in olditems}
allitems=[]
for name,cap in obs['captures'].items():
 assert cap==ack['captures'][name] and cap['remaining']==0 and cap['total']==cap['returned']==8
 offset=0;items=[]
 for p in cap['pages']:
  page=read(p);assert page['offset']==offset and page['total']==8 and page['checkpoint']==cap['checkpoint'];assert page['returned']==len(page['items']);items+=page['items'];offset+=page['returned']
 assert offset==8 and page['remaining']==0
 for item in items:
  oi=oldmap[item['message']['message_id']];assert item['source']==oi['source'] and item['message']==oi['message'];assert read(item['source'])['payload']==item['message']
 if allitems:assert allitems==items
 allitems=items
assert obs['pending']==ack['pending']=={'persistence_is_delivery':False,'remaining':0,'requests':[],'wake':False}
changed=[]
for item in allitems:
 oi=oldmap[item['message']['message_id']]
 new=[x for x in item['handling'] if x not in oi['handling']]
 if new:changed.append({'source':item['source'],'fresh_handling':new})
assert len(changed)==1 and len(changed[0]['fresh_handling'])==3
assert {x['operation_id'] for x in changed[0]['fresh_handling']}=={'delivery_four_module_r9_manager_evidence_read','delivery_four_module_r9_manager_read','delivery_four_module_r9_recipient_notified'}
assert rr(TASKDIR/'task.json')==tr
inspection={'status':'passed','task_revision':1454,'task_snapshot':ad['snapshot'],'assignment':'G5-NATIVE-DELIVERY','round':10,'acknowledgement':ackr,'admission':ack['admission'],'observation':ack['observation'],'required_read_inspection':readinspection,'reference_count':len(seen),'reference_bytes':sum(x['bytes'] for x in seen.values()),'references':list(seen.values()),'actual_terminals':{'outer':ack['actual_outer_terminal'],'children_joined_exit0':children,'receipt_writer':{'pid':4865,'chunk':'de4a29','exit_code':0,'provenance':'Actual owner tool result retained from this same continuation.'}},'checkpoint_scope':{'messages':8,'pages_per_capture':2,'remaining':0,'unchanged_source_payloads':8,'fresh_handling_read':changed,'reading_attribution':'Retained exact prior R9 complete source/payload reads; current three handling records freshly read in f6ff5d and 4ea7a5. No sender-success inference or new substantive approval from those receipts.'},'source_review':'Retained complete checkpoint_stage.py read63be34; genuine current admission/snapshot/retained_scope/task_record and actual five public collaboration child calls; no delivery/PDF/native producer call. Current acknowledgement/admission/observation reopened c9e11a and exact page/source comparison performed here.','release_eligible':True,'limits':'Inspection is current authority/input/checkpoint reconciliation only, not R10 criterion or scientific acceptance.'}
ip=save('native-delivery-reader-r10-admission-inspection.json',inspection)
release={'kind':'new_substantive_release','status':'released','assignment':'G5-NATIVE-DELIVERY','native_id':a['native_id'],'execution':'EXEC-LEAN-TYPST-20261010','generation':5,'round':10,'task_revision':1454,'task_snapshot':ad['snapshot'],'baseline':packet['baseline'],'contract':packet['contract'],'input_packet':pr,'inspection':rr(Path(ip)),'instructions':rr(BASE/'native-delivery-reader-r10-conditional-instructions.md'),'writes':[ad['scope']],'authorized_work':'Perform the already contracted affected current delivery evidence revalidation. Retain exact R9 native/PDF qualification, page and process observations as history where dependencies remain exact. Inspect actual selected engineering-draft and originating consumer formal/problem/result dependency sets and current implementation/profile applicability. Perform only genuinely affected real public reader checks with actual retained producer and current owner bindings; produce the four-criterion current engineering handoff, preservation and actual terminals.','boundaries':'No source/adapter/runner/profile/runtime/scientific/Research/Task/Plan/Git write; no native qualification/production/rendering merely for round change; no private science-disabled validator, cap change, broader scientific validation campaign or distinct-consumer self-acceptance. Any real discrepancy follows its existing owner route. All original limits, checkpoints and full later plan remain.','stopping_condition':'Return exact current four-criterion evidence and actual final checkpoint/writer terminals, then stop all handles and writes for manager inspection.'}
rp=save('native-delivery-reader-r10-substantive-release.json',release)
print(json.dumps({'inspection':rr(Path(ip)),'release':rr(Path(rp)),'references':len(seen),'bytes':inspection['reference_bytes'],'task_revision':1454}))
