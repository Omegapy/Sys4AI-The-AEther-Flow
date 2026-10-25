"""Inspect actual admission/checkpoints, then seal one substantive release."""
from team import *
import datetime
s=state();assert s['revision']==1095
a=s['orchestration']['assignments']['G5-DELIVERY-CHECK'];st=s['orchestration']['subtasks']['DELIVERY-CHECK'];w=BASE.parent/'work/G5-DELIVERY-CHECK/round5'
assert a['state']=='active' and a['round']==5 and a['baseline']==st['digest']
r=json.loads((w/'admission-stage-result.json').read_bytes());ad=json.loads((w/'admission.json').read_bytes());sep=json.loads((w/'qualification-grant-separation.json').read_bytes());term=json.loads((w/'admission-stage-terminal.json').read_bytes())
assert ref(w/'admission-stage-result.json')['sha256']=='3dd0e1940b4fbf82e92549dccf06101a2d38e560185c17f4bc2f9e9bc7487c54'
assert r['status']=='admission_and_checkpoint_stage_passed' and r['awaiting_new_substantive_release'] and not r['build_preparation'] and r['native_calls']==0
assert ad['status']=='admitted' and ad['task_revision']==1095 and ad['binding']['actor']==a['native_id'] and ad['binding']['assignment']==a['assignment_id']
assert ad['current_grant']==a['fit']['writes']==sep['actual_write_grants']
assert (TASKDIR/'task.json').read_bytes()==(ROOT/ad['snapshot']['path']).read_bytes() and ad['snapshot']==r['task_snapshot']==sep['task_snapshot']
assert term['exec_session_id']==62995 and term['terminal_chunk']=='739060' and term['exit_code']==0 and not term['active_handles'] and term['checkpoints_subprocess_exit_codes']==[0,0,0]
assert sep['status']=='metadata_scope_disjoint' and sep['overlap']==[] and sep['checked_reference_paths']==len(sep['all_observed_reference_paths'])==60
assert sep['runtime']==ref('control_records/physics/native-delivery-profiles/delivery-r8.json')
refs={}
def add(rr):
 path=pathlib.Path(rr['path'])
 if path.is_absolute():assert rr['path']=='/usr/bin/sandbox-exec'
 assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==rr['sha256'],rr
 refs[(rr['path'],rr['sha256'])]={k:rr[k] for k in ['path','sha256']}
for rr in sep['all_observed_reference_paths']:
 add(rr);target=(ROOT/rr['path']).resolve()
 for grant in a['fit']['writes']:
  base=(ROOT/grant).resolve();assert target!=base and base not in target.parents
for rr in sep['loaded_profile_qualification_check_records']+ad['helper_sources']+a['context']:add(rr)
old=json.loads((w/'prior-own-files.json').read_bytes());assert old['count']==len(old['files'])==132
for rr in old['files']:add(rr)
digests=[]
for name in ['start-checkpoint.json','interface-checkpoint.json']:
 cp=json.loads((w/name).read_bytes());assert cp['exit_code']==0 and cp['stderr']=='' and cp['result']['returned']==3 and cp['result']['remaining']==0;digests.append(cp['result'])
 for item in cp['result']['items']:add(item['source']);assert json.loads((ROOT/item['source']['path']).read_bytes())['payload']==item['message']
assert digests[0]==digests[1]
pending=json.loads((w/'pending-checkpoint.json').read_bytes());assert pending['exit_code']==0 and pending['stderr']=='' and pending['result']['requests']==[] and pending['result']['remaining']==0
for name in ['admission-stage-result.json','admission-stage-terminal.json','admission.json','qualification-grant-separation.json','admission-task.json','prior-own-files.json','start-checkpoint.json','interface-checkpoint.json','pending-checkpoint.json','read-acknowledgement.json']:add(ref(w/name))
def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
inspection=keep('consumer-runtime-r5-admission-inspection.json',dict(status='passed_for_substantive_release',task_revision=1095,baseline=st['digest'],admission=ref(w/'admission.json'),stage=ref(w/'admission-stage-result.json'),terminal=ref(w/'admission-stage-terminal.json'),qualification_separation=ref(w/'qualification-grant-separation.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],prior_own_files_preserved=132,qualification_reference_paths_disjoint=60,actual_helper_terminal=dict(session=62995,chunk='739060',exit_code=0,attribution='Actual owner message and immutable terminal receipt; not a manager-consumed session.'),checkpoint_summary=dict(visible=3,remaining=0,digest=digests[0]['checkpoint'],pending=0),historical_messages='Original engineeringdelivery01 and manager R2/R3 notices remain exact historical observations; neither old runtime nor old currentness is credited to R5. No new material blocker.',inspection='Complete admission/stage/terminal/checkpoint metadata and separation scope read, bounded message bodies read, all selected refs and prior files machine checked. Large reference arrays are integrity coverage, not a new full linked semantic audit.',limits='Metadata/write separation and current admission are established; genuine installed runtime semantics/inventory consumption remains mandatory before actual native use. No producer, build, page or scientific result inferred.'))
c=json.loads((BASE/'contract-G5-DELIVERY-CHECK-runtime-r5.json').read_bytes())
release=keep('consumer-runtime-r5-NEW-release.json',dict(kind='new_substantive_release',at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=1095,assignment=a['assignment_id'],native_id=a['native_id'],baseline=st['digest'],contract=ref(BASE/'contract-G5-DELIVERY-CHECK-runtime-r5.json'),input_packet=ref(BASE/'consumer-runtime-r5-material-inputs.json'),read_inspection=ref(BASE/'consumer-runtime-r5-read-inspection.json'),read_commit_execution=ref(BASE/'native-reader-stage-consumer-runtime-r5-reads-execution.json'),admission_inspection=inspection,current_snapshot=ad['snapshot'],runtime=sep['runtime'],criteria=c['criteria'],writes=c['writes'],instructions='Execute the complete bounded same-consumer R5 contract now. Before native use, genuine installed runtime(binding), profile/qualification/inventory and current admission checks remain mandatory. One declared source-preserved provisional engineering build with actual compile/query/PDF/all-page review, supported local promotion and separate native-forbidden public freshness; preserve all 132 prior own files, exact limits and source punctuation. Keep remaining before-candidate/final checkpoints and actual helper/writer terminals; stop writes at the immutable three-criterion handoff. No qualification replay, source/tool/profile change, sealed Foundations/scientific access or external distribution. No further root approval gate.',scope='All 33 requirements, 34 units and nine papers retained. Original 011 completion awaits this actual final current consumer result; later scientific work remains separate.'))
print(json.dumps(dict(inspection=inspection,release=release,references=len(refs),bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()))),flush=True)
