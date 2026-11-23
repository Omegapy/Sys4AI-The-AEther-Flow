"""Make the native manifest for the selected layout-only source revision."""
from coordinate_g2 import *

sys.path.insert(0,str(Path.cwd()/'tools/physics'))
import edition_delivery as delivery
import edition_records as edition
from source_records import ROOT, admitted_scope, task_record


binding = json.loads(sys.argv[1])
aid = 'pilot-analytical-layout-builder'
area = worker_area(aid)
assert (binding['task_path'],binding['assignment'],binding['execution'],binding['generation']) == (
    str(TASK_PATH),aid,EXECUTION,GENERATION)
scope = admitted_scope(binding)
assert scope == ROOT/area
owner = task_record(binding)['orchestration']['assignments'][aid]
assert owner['subtask_id']=='PILOT-NATIVE-BUILD' and owner['round']==10 and owner['native_id']==binding['actor']
reads = owner['fit']['reads']
inspected = ref(HERE/'g2-pilot-analytical-layout-source-verification.json')
handoff = read(inspected['path'])['author_handoff']
assert inspected in owner['context'] and handoff in owner['context'] and ref(handoff['path'])==handoff
source = read(handoff['path'])
retained = read(HERE/'g2-pilot-proof-scope-r3.json')['retained_proof']
formal = ref(worker_area('pilot-source-successor-check')/'formal-owner-read.json')
assert formal in owner['context'] and ref(retained['path'])==retained
assert read(formal['path'])['status']=='current' and read(formal['path'])['record']==retained
logical = source['logical_composition']
authored = edition._record_binding(handoff)
fixture = area/'fixture'
parts = []
for part in edition.iter_rows(source['parts'],authored,reads=reads,row_kind='part',subject=logical,required=True):
    composition = part['composition']
    inputs = list(edition.iter_rows(part['inputs'],authored,reads=reads,row_kind='input',subject=composition,required=True))
    assert inputs[-1]['role']=='formal_evidence' and inputs[-1]['source']==retained
    assert all(row['role']!='formal_evidence' for row in inputs[:-1])
    # The exact unchanged formal record remains in the explanatory and release closure.
    render_inputs = delivery._write_table(ROOT/fixture/part['part_id']/'inputs','input',composition,inputs[:-1])
    parts.append({**part,'inputs':render_inputs})
assert [row['position'] for row in parts]==[1,2]
transport = delivery._write_table(ROOT/fixture/'parts','part',logical,parts)
runtime = read(HERE/'g2-task008-qualification-owner-read.json')['runtime']
assert runtime in owner['context'] and ref(runtime['path'])==runtime
manifest = {**source,'parts':transport,'owner':binding,'stage_root':str(area/'stage'),
            'runtime_profile':runtime,'schema_version':3,'kind':'edition_manifest','schema':edition.schema_ref('artifact')}
edition.shape(manifest,'edition_manifest',family='artifact')
selected = write(fixture/'artifact-manifest.json',manifest)
opened, owned = edition.load_manifest(ROOT/selected['path'],binding,scope=scope,reads=reads)
assert opened==manifest and owned==scope
print(json.dumps({'manifest':selected,'source_handoff':handoff,'retained_formal_owner':formal,'part_count':len(parts)}))
