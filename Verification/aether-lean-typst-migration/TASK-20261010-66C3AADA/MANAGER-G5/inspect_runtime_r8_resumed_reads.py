"""Inspect actual R8 acknowledgement shape and prepare only its read commitment."""
from operate import *
import collections
w=BASE.parent/'work/G5-RUNTIME/four-module-adoption-v1';ack=ref(w/'read-acknowledgement.json')
assert ack['sha256']=='3cc2187de502d866ef3568acf1d84fcc41fd418cedb1ce22d5e0a1d5e4cf1c79'
x=json.loads((ROOT/ack['path']).read_bytes());s=state();a=s['orchestration']['assignments']['G5-RUNTIME'];st=s['orchestration']['subtasks']['RUNTIME']
assert s['revision']==1229 and a['state']=='active' and x['native_id']==a['native_id'] and x['round']==a['round']==8 and x['generation']==5 and x['role']==a['role']
assert x['baseline']['sha256']==a['baseline']==st['digest'] and x['criteria']==st['baseline']['criteria']
assert x['concrete_input_issues']==[] and all(x['current_binding_comparisons'].values())
assert [{k:r[k] for k in ['path','sha256']} for r in x['selected_inputs']]==a['context']
old=json.loads((BASE.parent/'work/G5-RUNTIME/four-module-runtime-r7/read-acknowledgement.json').read_bytes());oldmap={r['path']:r for r in old['selected_inputs']};retained=0
for r in x['selected_inputs']:
    if r['mode']=='retained_exact_prior_read':assert r['prior_read']==oldmap[r['path']];retained+=1
assert retained==55 and dict(collections.Counter(r['mode'] for r in x['selected_inputs']))==x['read_mode_counts']
refs={}
for r in x['selected_inputs']+x['guidance_reads']:
    assert r['current_hash_matches'] and r['current_sha256']==r['sha256'];refs[r['path']]={k:r[k] for k in ['path','sha256','bytes']}
for name in ['material_packet','contract','instructions','baseline','policy','catalog_read','partial_stop_preserved','large_provisioning_data']:
    r=x[name]['reference'] if name=='catalog_read' else x[name]
    assert isinstance(r.get('path'),str) and len(r['sha256'])==64;refs[r['path']]=r
for path,r in refs.items():
    data=(ROOT/path).read_bytes();assert hashlib.sha256(data).hexdigest()==r['sha256'],path
    if 'bytes' in r:assert len(data)==r['bytes'],path
assert ref(TASKDIR/'task.json')['sha256']==x['current_raw_task_metadata']['sha256'] and x['current_raw_task_metadata']['revision']==1229 and not x['current_raw_task_metadata']['raw_read_is_public_admission']
contract=json.loads((ROOT/x['contract']['path']).read_bytes());scope=json.loads((BASE.parent/'work/G5-RUNTIME/four-module-runtime-r7/installation/proposed-write-scope.json').read_bytes())
assert a['fit']['writes']==st['baseline']['writes']==contract['writes']==scope['write_paths'] and len(scope['write_paths'])==482
assert x['installed_scope']['closed_destinations']==4569 and x['selected_native_output_bytes_preserved']==2000000000
assert not any(x['effects'][k] for k in ['public_owner_or_collaboration_calls','canonical_mutation','substantive_preparation_or_native_execution','installed_mutation','network_or_provisioning_or_inventory_rerun'])
report=dict(status='passed_for_current_read_commit',task_revision=1229,acknowledgement=ack,actual_owner_writer=dict(pid=86591,chunk_id='ec5fcd',exit_code=0,source='Actual current same-native mailbox return; not self-assertion inside acknowledgement.'),role=a['role'],baseline=x['baseline'],reference_count=len(refs),reference_bytes=sum((ROOT/p).stat().st_size for p in refs),mismatches=[],all92context_exact=True,retained_prior_rows_exact=55,read_modes=x['read_mode_counts'],required_guidance_coverage=x['guidance_reads'],read_provenance_disposition=x['read_source_disposition'],before_use_requirements=x['before_use_requirements'],preserved_read_failures=x['display_disclosure'],historical_registry_disclosure=x['historical_registry_disclosure'],all_original_criteria=x['criteria'],scope=x['installed_scope'],limitations='Read acknowledgement/current integrity only. Actual public admission and four participant checkpoints then NEW substantive release remain. Large structured equality is separate from fresh manual display; no proof/native/provisioning or full-runtime rerun.',references=[{'path':r['path'],'sha256':r['sha256']} for r in refs.values()],manager_caller_correction=dict(failed_inspection='1b47c9 exit1: catalogue entry is a reference/coverage wrapper, not a direct path object.',failed_dependent_invocation='a93eec exit1: request file absent; native_reader_event refused before payload creation or owner invocation.',diagnosis='933c8a: all55 retained rows and mode counts match; exact catalog_read.reference shape recovered.',correction='Only unwrap catalog_read.reference. Worker evidence unchanged; original Task1229 unchanged. Subsequent functions authoring SyntaxError occurred before any nested tool ran.'))
p=BASE/'runtime-r8-resume-r1226-read-inspection.json'
with p.open('x') as f:json.dump(report,f,indent=2);f.write('\n')
ir=ref(p);reads=dict(agents_sha256=a['role']['agents_sha256'],role_sha256=a['role']['role_sha256'],evidence=ir['path']+' SHA256 '+ir['sha256']+'; actual86591/ec5fcdexit0; exact92context/11guidance and55priorreadrow equality. Complete governing prose/retained own source/before-use API limits explicit; no public admission/native or installation claim.')
q=BASE/'runtime-r8-resume-r1226-reads-request.json';request=dict(label='runtime-r8-resume-r1226-reads',kind='assignment.reads',data=dict(assignment_id='G5-RUNTIME',role_reads=reads),summary='Record genuine same runtime R8 required-read acknowledgement after exact current bindings and retained reading provenance inspection.',evidence=[ir['path']+' SHA256 '+ir['sha256']],current_summary='Same runtime R8 resumed. Required reads complete at declared fresh/retained scope; current admission/checkpoints and NEW preparation/executable releases remain before installed apply/four-import compatibility. Full33/34/ninepapers and representative complete export retained.',next_step='After actual read-commit terminal, authorize checkpoint-only current public admission/snapshot and collaboration start/shared-interface/pending calls; inspect actual receipts then issue NEW preparation release. No installed or native operation yet.')
with q.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
print(json.dumps(dict(inspection=ir,request=ref(q),refs=len(refs),bytes=report['reference_bytes'],retained_rows=retained)),flush=True)
