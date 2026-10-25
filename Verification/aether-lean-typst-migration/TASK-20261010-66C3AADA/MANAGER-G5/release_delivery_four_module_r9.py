"""Inspect completed current reads/admission and release the fixed R9 renewal."""
from operate import *
import datetime

w = BASE.parent/'work/G5-NATIVE-DELIVERY/round9'
s = state()
assert s['revision'] == 1254
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
a = s['orchestration']['assignments']['G5-NATIVE-DELIVERY']
st = s['orchestration']['subtasks']['NATIVE-DELIVERY']
assert a['state'] == 'active' and a['round'] == st['round'] == 9
assert a['native_id'] == '/root/migration_manager_g5/native_delivery'
assert a['baseline'] == st['digest'] == '7b3a310caf32256841fa06ccbb77e418b88fda96fc72139aa96bc6141ceab697'
def read(p): return json.loads(p.read_bytes())
contract = read(BASE/'contract-G5-NATIVE-DELIVERY-four-module-r9.json')
ack = read(w/'read-acknowledgement.json')
coverage = read(w/'read-completion-addendum.json')
receipt = read(w/'checkpoint-read-acknowledgement.json')
obs = read(w/'read-stage-observation.json')
adm = read(w/'current-admission.json')
assert contract['criteria'] == st['baseline']['criteria']
assert not coverage['required_before_use_reads_outstanding'] and not coverage['context_hash_mismatches']
expected = [x['reference'] for x in ack['context_reads'] if 'deferred' in x['read_scope']]
assert [x['reference'] for x in coverage['completed_deferred_scope']] == expected and len(expected) == 16
assert sum(x['read_scope'] == 'fresh_complete_content' for x in coverage['completed_deferred_scope']) == 11
assert sum(x['read_scope'] == 'fresh_bounded_manager_record_content' for x in coverage['completed_deferred_scope']) == 4
assert obs['task_before'] == obs['task_after'] == ref(TASKDIR/'task.json')
assert adm['status'] == 'passed' and adm['current_revision'] == adm['captured_revision'] == 1254
assert adm['binding']['actor'] == a['native_id']
assert (ROOT/adm['snapshot']['path']).read_bytes() == (TASKDIR/'task.json').read_bytes()
assert adm['raw_copy_is_admission'] is False
assert adm['routes'] == ['source_records.admitted_scope','native_delivery.snapshot','source_records.retained_scope','source_records.task_record']
refs = {}
def check(rr):
    expected = {k:rr[k] for k in ('path','sha256')}
    assert ref(rr['path']) == expected, rr['path']
    refs[rr['path']] = expected
for n in ('read-acknowledgement.json','read-completion-addendum.json','checkpoint-read-acknowledgement.json','read-stage-observation.json','current-admission.json'):
    check(ref(w/n))
for rr in (receipt['admission'],receipt['observation'],receipt['read_completion'],adm['snapshot']): check(rr)
for rr in contract['sources']: check(rr)
for x in ack['context_reads']: check(x['reference'])
profiles = read(BASE/'delivery-four-module-r9-preserved-profiles.json')['files']
assert len(profiles) == 83
for rr in profiles: check(rr)
outputs = []
for rr in obs['checkpoint_executions']:
    check(rr); e = read(ROOT/rr['path'])
    assert e['exit_code'] == 0 and e['joined'] is True
    check(e['stdout']); check(e['stderr'])
    assert (ROOT/e['stderr']['path']).read_bytes() == b''
    outputs.append(read(ROOT/e['stdout']['path']))
assert len(outputs) == 5 and outputs[0] == outputs[2] and outputs[1] == outputs[3]
assert [(x['offset'],x['returned'],x['remaining'],x['total']) for x in outputs[:2]] == [(0,5,2,7),(5,2,0,7)]
assert outputs[0]['checkpoint'] == outputs[1]['checkpoint'] == '975cf1afdda3dca6916c9ca2a33f38fd0c907abef75e4f66462cc004206e55c2'
for x in outputs[0]['items'] + outputs[1]['items']:
    check(x['source'])
    assert read(ROOT/x['source']['path'])['payload'] == x['message']
assert outputs[-1]['requests'] == [] and outputs[-1]['remaining'] == 0 and outputs[-1]['wake'] is False
assert receipt['actual_outer_terminal'] == {'exit_code':0,'initial_chunk':'1a3211','joined_checkpoint_children':[1916,1919,1920,1926,1927],'pid':1908,'session_id':31838,'terminal_chunk':'4b9a4a'}
assert receipt['receipt_writer_pid'] == 1950
assert ref(contract['installed_change']['path'])['sha256'] == contract['installed_change']['preimage_sha256']
assert obs['native_calls'] == obs['profile_operations'] == receipt['native_calls'] == receipt['profile_operations'] == 0
assert obs['adapter_changes'] == receipt['source_changes'] == []
for n in ('pdf-delivery-r9.json','delivery-r9.json'):
    assert not (ROOT/'control_records/physics/native-delivery-profiles'/n).exists()
for n in ('delivery-four-module-r9-provider-binding-inspection.json','delivery-four-module-r9-manager-start-digest.json','delivery-four-module-r9-manager-start-disposition.json','native-reader-stage-delivery-four-module-r9-reads-execution.json'):
    check(ref(BASE/n))
interpretation = 'Seven exact own historical notices and the retained manager timing notice preserve their original source versions, existing acknowledgements and attributable handling. The R9 stage does not rewrite reported_reading=false as a producer-certified read. Existing adopted supervisor/owner traversal and R5/R6/R8 engineering outcomes remain historical. The current R9 release renews only affected adapter/profile/runtime bindings; distinct current consumer and scientific work remain separate.'
inspection = {'status':'passed','task_revision':1254,'task':ref(TASKDIR/'task.json'),'admission':ref(w/'current-admission.json'),'read_completion':ref(w/'read-completion-addendum.json'),'checkpoint_receipt':ref(w/'checkpoint-read-acknowledgement.json'),'reference_count':len(refs),'references':list(refs.values()),'mismatches':[],'read_scope':'11 deferred complete reads, complete current runner delta against retained complete preimage, four explicitly bounded manager records; no transitive scientific or binary-page reading inferred.','actual_outer_terminal':receipt['actual_outer_terminal'],'actual_receipt_writer_terminal':{'pid':1950,'chunk_id':'0091ca','exit_code':0,'attribution':'Same native owner reported its actual returned exec receipt and no open handle in the received completion message.'},'historical_disposition':interpretation,'limitations':'Admission and source identity do not establish native qualification or independent consumer success.'}
p = BASE/'delivery-four-module-r9-admission-inspection.json'
with p.open('x') as f: json.dump(inspection,f,indent=2); f.write('\n')
release = {'kind':'new_substantive_release','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task_revision':1254,'baseline':st['digest'],'assignment':'G5-NATIVE-DELIVERY','native_id':a['native_id'],'contract':ref(BASE/'contract-G5-NATIVE-DELIVERY-four-module-r9.json'),'read_acknowledgement':ref(w/'read-acknowledgement.json'),'read_commit':ref(BASE/'native-reader-stage-delivery-four-module-r9-reads-execution.json'),'completed_read_coverage':ref(w/'read-completion-addendum.json'),'admission_inspection':ref(p),'provider_binding_inspection':ref(BASE/'delivery-four-module-r9-provider-binding-inspection.json'),'manager_start_disposition':ref(BASE/'delivery-four-module-r9-manager-start-disposition.json'),'criteria':contract['criteria'],'installed_change':contract['installed_change'],'instructions':'Execute the complete exact R9 contract now. Preserve the old adapter and all 83 profile/inventory files; adopt only the three contracted reference strings with actual live pre/postimage and genuine admission checks. Through real public APIs prepare the new PDF profile, run exactly the four affected qualification cases with actual terminals and all-page review, prepare the combined runtime using actual Native R12, and perform the required pure current/refusal checks. Preserve decimal 2000000000 native export and separate 128MiB PDF output, all other protections and four original criteria. Reuse only applicable unchanged historical evidence, with no repeated Native R12 campaign or unaffected 19 lifecycle cases. Preserve actual failures; correct only affected owned work. Finish remaining participant checkpoints and immutable four-criterion stopped handoff. No additional root/user approval gate.','scope':'Full 33 requirements, 34 units and nine papers retained. No sealed Foundations, new scientific claims, original sources, other installed/profile changes, canonical Task/Plan/role/knowledge writes, Git mutation or external distribution. Original-consumer complete export and distinct delivery consumer remain pending.'}
p = BASE/'delivery-four-module-r9-NEW-release.json'
with p.open('x') as f: json.dump(release,f,indent=2); f.write('\n')
assert ref(TASKDIR/'task.json') == obs['task_before']
print(json.dumps({'inspection':release['admission_inspection'],'references':len(refs),'release':ref(p)}),flush=True)
