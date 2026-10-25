"""Bounded final staging inspection; no replay of provisioning or runtime traversal."""
from operate import *
import hashlib

W=BASE.parent/'work/G5-RUNTIME/four-module-runtime-r7'
def read(p):return json.loads(pathlib.Path(p).read_bytes())
def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)
s=state();o=s['orchestration'];a=o['assignments']['G5-RUNTIME'];st=o['subtasks']['RUNTIME']
assert s['revision']==1218 and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert a['state']=='active' and a['round']==st['round']==7
r=read(W/'result.json');leaf=read(W/'result-leaf.json');terminal=read(W/'final-handoff-terminal.json')
assert ref(W/'result.json')['sha256']=='e71a428bb051d453dff66c86eb78f4098b3df69ef49161b244dec69164f8c6e7'
assert ref(W/'final-handoff-terminal.json')['sha256']=='a0228255c2808ff5dac1bf3d21815bfbbe9ef7ac9fd2fa562ea9cfa20746f739'
assert r['native_id']==a['native_id']=='/root/migration_manager_g5/runtime_revalidation'
assert r['baseline']['sha256']==st['digest'] and [x['criterion'] for x in r['original_criteria']]==st['baseline']['criteria']
assert r['current_installed_changes']==[] and r['current_four_import_compatibility_invoked'] is False
assert leaf['result']==terminal['result'] and terminal['actual_final_packaging']['exit_code']==0 and 'session_id' not in terminal['actual_final_packaging']
pack=json.loads(terminal['actual_final_packaging']['output']);assert pack['result']==terminal['result'] and pack['leaf']==terminal['leaf'] and pack['writer_pid']==77452
native=read(BASE/'runtime-four-modules-r7-native-terminal-observation.json')
agents=native['result']['agents'];assert len(agents)==1 and agents[0]['agent_name']==a['native_id']
final=agents[0]['agent_status']['completed'];assert all(x in final for x in ['45a84c','77474','exit 0',r['artifacts']['installation/installation-handoff.json']['sha256'][:0]])
assert terminal['no_live_helper_or_session_known'] and terminal['all_released_workload_helpers_have_actual_terminals']
cp=read(W/'final-checkpoint-packet.json');ad=read(W/'final-public-admission.json');ct=read(W/'final-checkpoint-outer-terminal.json')
assert cp['task_revision']==ad['task_revision']==1218 and ad['status']=='passed' and cp['subprocesses_terminal']
assert ct['tool_returns']['checkpoint_terminal']['exit_code']==0 and ct['actual_checkpoint_outer_exit']==0
assert (ROOT/ad['public_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
assert (ROOT/ad['raw_integrity_copy']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes() and ad['raw_copy_is_admission'] is False
assert cp['start_coverage']['items']==[] and len(cp['interface_coverage']['items'])==1
assert cp['interface_coverage']['items'][0]['message']['message_id']=='G5-RUNTIME.runtime_r7_staged_handoff'
assert len(cp['pending_summary']['requests'])==1
assert ct['tool_returns']['sender_receipt_first_failure']['exit_code']==1 and ct['tool_returns']['sender_receipt_second_failure']['exit_code']==1
assert read(W/'final-native-delivery-return.json')['returncode']==2
for name in ['runtime_r7_notice_observed.json','runtime_r7_notice_read.json']:
    q=read(BASE/'boards/RUNTIME/collaboration/receipts'/name)['payload'];assert q['message_sha256']=='f810ffd82bac4eb25c90aafb54d4f48c7ffadd544b9d3fdc7efe755018305c07'
    assert q['state']==('notified' if 'observed' in name else 'acknowledged')
ip=read(W/'installation-preparation-outer-terminals.json')
assert all(ip[k]['terminal']['exit_code']==0 and 'session_id' not in ip[k]['terminal'] for k in ['full_preservation','projection','publisher'])
assert all(ip[k]['exit_code']==0 for k in ['finite_write_proof','installation_handoff'])
refs={}
def collect(x):
    if isinstance(x,dict):
        if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str) and len(x['sha256'])==64:
            pair=(x['path'],x['sha256']);refs[pair]=x
        for v in x.values():collect(v)
    elif isinstance(x,list):
        for v in x:collect(v)
for x in [r,leaf,terminal,cp,ad,ct,ip,read(W/'installation/installation-handoff.json'),read(W/'large-provisioning-data-binding.json')]:collect(x)
manifest=read(W/'installation/publisher-operation-manifest.json');assert manifest['authority_mode']=='production_pending_owner_release'
collect(manifest['immutable_inputs']);collect(manifest['data'])
inspections=['coverage-result','reuse','acquisition-result','extraction-result','publisher-data']
for name in inspections:collect(ref(BASE/('runtime-four-modules-r7-'+name+'-inspection.json')))
verified=[];total=0
for (path,sha),rr in sorted(refs.items()):
    p=pathlib.Path(path);p=p if p.is_absolute() else ROOT/p
    h=hashlib.sha256();size=0
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block);size+=len(block)
    assert h.hexdigest()==sha,(path,h.hexdigest(),sha)
    if 'bytes' in rr:assert rr['bytes']==size,path
    verified.append(dict(path=path,sha256=sha,bytes=size));total+=size
assert ref('tools/physics/run_confined.py')['sha256']=='e720f6208c94694c849551772ace5b7cfdf476b65e247a3ae82c007e64d063fe'
assert ref('tools/runtime/runtime-inputs.json')['sha256']=='9af01a7882ea85343210be640a05469d61a968fc77d299ce9993052c5c247714'
assert state()['revision']==1218
ir=keep('runtime-four-modules-r7-final-inspection.json',dict(status='passed_at_staged_scope',task_revision=1218,result=ref(W/'result.json'),leaf=ref(W/'result-leaf.json'),terminal=ref(W/'final-handoff-terminal.json'),native_observation=ref(BASE/'runtime-four-modules-r7-native-terminal-observation.json'),criteria=r['original_criteria'],counts=r['counts'],references=verified,reference_count=len(verified),reference_bytes=total,mismatches=[],actual_terminals={'packaging':'77452 / 92ec6d exit0','receipt_writer':'77474 / 45a84c exit0 in actual completed native receipt','checkpoint':'77301 / 48dc4c exit0'},limitations=['Staging only; original runtime criteria require actual installed adoption and four-import offline compatibility.','Complete prior successful coverage/acquisition/extraction and full-runtime preservation inspections reused; no operation or 5.79GB runtime traversal repeated.','Two historical installation-preparation inline returns retain observed chunk/exit/PID but no fabricated lost output body.','Both sender-receipt failures preserved separately from actual recipient-owned notice/read receipts.','Finite write proof is exact source-language evidence; current executable policy/apply remains pending.'],inspection_probe_failures=[{'chunk':'d0ba96','exit':1,'reason':'Read-only inspection guessed final-terminal.json; actual named final-handoff-terminal.json recovered via rg. No evidence or canonical mutation.'},{'chunk':'functions combined e10fb6/88656a/cf7c2e','reason':'Combined helper display exceeded outer output budget; no claim that truncated historical helper body was fully read.'}]))
common=dict(evidence=[ir['path']+' SHA256 '+ir['sha256']],current_summary='Four-module runtime staging is complete and stopped: 2,806 keys, 294 new deliveries/extractions and 4,410 verified additions. Installed adoption, four-import compatibility, original-consumer complete export and all later 33/34/nine-paper work remain pending.',next_step='After actual serial stop/artifact terminals, bind the same runtime owner to exact closed installed destinations and immutable pointer preimage through material inputs, current reads/admission/checkpoints and new releases.')
keep('runtime-four-modules-r7-stop-request.json',dict(common,label='runtime-four-modules-r7-stop',kind='assignment.observe',data=dict(assignment_id='G5-RUNTIME',receipt=native,changes=[ref(W/'result.json'),ref(W/'final-handoff-terminal.json')]),summary='Reconcile actual same runtime owner completion and final writer terminals after finite four-module staging.'))
keep('runtime-four-modules-r7-register-request.json',dict(common,label='runtime-four-modules-r7-register',kind='artifact.register',data=dict(artifact_id='G5-RUNTIME-R7-STAGING',assignment_id='G5-RUNTIME',source_path=str((W/'result-leaf.json').relative_to(ROOT))),summary='Register the exact bounded R7 staged installation handoff; original runtime verification remains pending actual adoption and offline compatibility.'))
print(json.dumps(dict(inspection=ir,reference_count=len(verified),reference_bytes=total,canonical_mutations=0)),flush=True)
