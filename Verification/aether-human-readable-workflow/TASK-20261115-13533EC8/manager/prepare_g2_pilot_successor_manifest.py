"""Prepare the exact current pilot manifest from unchanged admitted renderer inputs."""
from coordinate_g2 import *

sys.path.insert(0, str(Path.cwd()/'tools/physics'))
import edition_delivery as delivery
import edition_records as edition
from source_records import ROOT, admitted_scope, task_record

binding, formal_read_path = json.loads(sys.argv[1]), Path(sys.argv[2])
aid='pilot-native-builder-successor'
assert binding['task_path']==str(TASK_PATH) and binding['assignment']==aid
assert (binding['execution'],binding['generation'])==(EXECUTION,GENERATION)
scope=admitted_scope(binding)
assert scope==ROOT/worker_area(aid)
task=task_record(binding); orchestration=task['orchestration']; owner=orchestration['assignments'][aid]
assert owner['native_id']==binding['actor'] and owner['subtask_id']=='PILOT-NATIVE-BUILD'
reads=owner['fit']['reads']
comparison=ref(HERE/'g2-pilot-rebuild-render-evidence-separation.json')
assert comparison['sha256']=='9cb9ae070305c596cf862ef5984def68f9e065814cc872f6c70ed19a1ab95485'
assert comparison in owner['context']
exact=read(comparison['path'])
formal=ref(formal_read_path)
selection=read(formal_read_path)
assert selection['status']=='current' and selection['record']==exact['proof_record']
assert formal in owner['context'] and ref(exact['proof_record']['path'])==exact['proof_record']
handoff=exact['author_handoff']
assert ref(handoff['path'])==handoff
original=read(handoff['path'])
logical=original['logical_composition']
current_binding=edition._record_binding(handoff)
assert original['explanation']==exact['current_explanation']
owned=scope.relative_to(ROOT)/'fixture'
new_parts=[]
part_rows=edition.iter_rows(original['parts'],current_binding,reads=reads,row_kind='part',subject=logical,required=True)
for part, evidence in zip(part_rows,exact['part_render_inputs_exact'],strict=True):
    assert part['position']==evidence['position'] and part['inputs']==evidence['declared_inputs']
    rows=list(edition.iter_rows(part['inputs'],current_binding,reads=reads,row_kind='input',
                                subject=part['composition'],required=True))
    assert rows[-1]==evidence['original_scope_evidence'] and rows[-1]['source']==exact['proof_record']
    assert all(row['role']!='formal_evidence' for row in rows[:-1]) and rows[-1]['role']=='formal_evidence'
    new_parts.append({**part,'inputs':delivery._write_table(ROOT/owned/part['part_id']/'inputs',
                      'input',part['composition'],rows[:-1])})
parts=delivery._write_table(ROOT/owned/'parts','part',logical,new_parts)
profile=read(HERE/'g2-task008-qualification-owner-read.json')['runtime']
assert ref(profile['path'])==profile
manifest={**original,'parts':parts,'owner':binding,'stage_root':str(scope.relative_to(ROOT)/'stage'),
          'runtime_profile':profile,'schema_version':3,'kind':'edition_manifest','schema':edition.schema_ref('artifact')}
edition.shape(manifest,'edition_manifest',family='artifact')
selected=write(owned/'artifact-manifest.json',manifest)
confirmed, exact_scope=edition.load_manifest(ROOT/selected['path'],binding,scope=scope,reads=reads)
assert exact_scope==scope and confirmed==manifest
print(json.dumps({'manifest':selected,'source_handoff':handoff,'render_inputs':comparison,
                  'independently_verified_formal_support':formal,'part_count':len(new_parts)}))
