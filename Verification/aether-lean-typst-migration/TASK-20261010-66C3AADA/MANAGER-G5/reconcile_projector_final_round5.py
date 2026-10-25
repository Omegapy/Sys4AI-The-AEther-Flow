from team import *
assert state()['revision']==802
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-IMPL/round5/'
r=ref(w+'terminal-handoff.json');assert r['sha256']=='f0cf0aef0c6c3f14293a3c2053f53e525f1cecbf239685271b8015a2a3a83335'
ir=ref(str((BASE/'projector-final-manager-inspection-round5.json').relative_to(ROOT)));assert ir['sha256']=='61f9bf0e94980a71b8ce611cf25a753b113f5287eeff2274572b10ec22491235'
roster=json.loads((BASE/'projector-implementer-round5-terminal-roster.json').read_bytes())
event('assignment.observe',{'assignment_id':'G5-PROJECTOR-IMPL','receipt':roster['receipt'],'changes':[r,ref(w+'pure-current-result.json')]},evidence=['Actual original native completed directly observed after full terminal handoff; pure73110 exit0, allhandles terminal/writesstopped. No new native/source/reviewer work.',ir['path']+' SHA256 '+ir['sha256']])
event('artifact.register',{'artifact_id':'G5-PROJECTOR-IMPL-R5-RESULT','assignment_id':'G5-PROJECTOR-IMPL','source_path':r['path']},evidence=['Full final source/criterion/ownership/actualchecks inspected;254refs1551551450bytes hashmatch. Original actual campaign reopens through three real current pure validators.',ir['path']+' SHA256 '+ir['sha256']])
digest=collab('G5-POLICY-PROJECTOR','digest',extra=('--items','20'));assert digest['remaining']==0 and digest['total']==1
dr=ref(save('projector-final-manager-digest-round5.json',digest))
for item in digest['items']:assert ref(item['source']['path'])==item['source'] and item['message']['message_id']=='MANAGER-G5.projector_r4_timing_disposition'
print(json.dumps({'revision':state()['revision'],'digest':dr,'next':'Current original009 result and criterion verification'}),flush=True)
