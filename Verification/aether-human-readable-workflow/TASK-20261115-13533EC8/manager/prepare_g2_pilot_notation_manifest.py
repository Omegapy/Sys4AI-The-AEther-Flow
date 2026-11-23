"""Prepare a qualified manifest using the exact corrected authored source and render rows."""
from coordinate_g2 import *

sys.path.insert(0, str(Path.cwd()/'tools/physics'))
import edition_delivery as delivery
import edition_records as edition
from source_records import ROOT, admitted_scope, task_record


binding = json.loads(sys.argv[1])
aid = 'pilot-notation-builder'
assert binding['task_path'] == str(TASK_PATH) and binding['assignment'] == aid
assert (binding['execution'],binding['generation']) == (EXECUTION,GENERATION)
area = worker_area(aid)
scope = admitted_scope(binding)
assert scope == ROOT/area
owner = task_record(binding)['orchestration']['assignments'][aid]
assert owner['native_id'] == binding['actor'] and owner['subtask_id'] == 'PILOT-NATIVE-BUILD'
reads = owner['fit']['reads']
corrected = ref(HERE/'g2-pilot-notation-source-completion-verification.json')
assert corrected in owner['context']
source = read(corrected['path'])['author_handoff']
assert source in owner['context'] and ref(source['path']) == source
original = read(source['path'])
proof = read(HERE/'g2-pilot-proof-scope-r3.json')['retained_proof']
formal = ref(worker_area('pilot-source-successor-check')/'formal-owner-read.json')
assert formal in owner['context'] and ref(proof['path']) == proof
assert read(formal['path'])['status'] == 'current' and read(formal['path'])['record'] == proof
logical = original['logical_composition']
authored_scope = edition._record_binding(source)
owned = area/'fixture'
new_parts = []
for part in edition.iter_rows(original['parts'],authored_scope,reads=reads,row_kind='part',
                               subject=logical,required=True):
    composition = part['composition']
    inputs = list(edition.iter_rows(part['inputs'],authored_scope,reads=reads,row_kind='input',
                                    subject=composition,required=True))
    assert inputs[-1]['role'] == 'formal_evidence' and inputs[-1]['source'] == proof
    assert all(row['role'] != 'formal_evidence' for row in inputs[:-1])
    new_parts.append({**part,'inputs':delivery._write_table(ROOT/owned/part['part_id']/'inputs',
                      'input',composition,inputs[:-1])})
assert [item['position'] for item in new_parts] == [1,2]
parts = delivery._write_table(ROOT/owned/'parts','part',logical,new_parts)
profile = read(HERE/'g2-task008-qualification-owner-read.json')['runtime']
assert profile in owner['context'] and ref(profile['path']) == profile
manifest = {**original,'parts':parts,'owner':binding,'stage_root':str(area/'stage'),
            'runtime_profile':profile,'schema_version':3,'kind':'edition_manifest','schema':edition.schema_ref('artifact')}
edition.shape(manifest,'edition_manifest',family='artifact')
selected = write(owned/'artifact-manifest.json',manifest)
loaded, exact_scope = edition.load_manifest(ROOT/selected['path'],binding,scope=scope,reads=reads)
assert loaded == manifest and exact_scope == scope
print(json.dumps({'manifest':selected,'source_handoff':source,'retained_formal_owner':formal,'part_count':len(new_parts)}))
