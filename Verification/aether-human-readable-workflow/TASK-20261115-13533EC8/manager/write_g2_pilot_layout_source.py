"""Stage the scoped immutable local spacing source under its actual native lease."""
from stat import S_IMODE

from pilot_layout_source_transport import *

sys.path.insert(0,str(Path.cwd()/'tools/physics'))
import edition_records as edition
import records_v2 as legacy
from source_records import ROOT, admitted_scope, task_record


binding = json.loads(sys.argv[1])
aid = 'pilot-analytical-layout-author'
sid = 'PILOT-ANALYTICAL-LAYOUT-SOURCE'
work = worker_area(aid)
assert (binding['task_path'],binding['assignment'],binding['execution'],binding['generation']) == (
    str(TASK_PATH),aid,EXECUTION,GENERATION)
scope = admitted_scope(binding)
assert scope == ROOT/work
state = task_record(binding)
owner = state['orchestration']['assignments'][aid]
assert owner['subtask_id'] == sid and owner['round'] == 1 and owner['native_id'] == binding['actor']
ticket = ref(HERE/'g2-pilot-analytical-layout-source-selection.json')
assert ticket in owner['context']
selection = read(ticket['path'])
old_root, new_root = (Path(selection[key]) for key in ('old_root','new_root'))
assert selection['new_work'] == str(work)
assert set(owner['fit']['writes']) == {str(work),str(new_root)}
reads = owner['fit']['reads']
for item in selection['inputs']:
    assert any(Path(item['path']).is_relative_to(grant) for grant in reads)
expected = expected_transport(selection)
for path, data in expected.items():
    assert any(path.is_relative_to(grant) for grant in owner['fit']['writes'])
    assert not any(part.is_symlink() for part in (path,*path.parents))
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        assert path.is_file() and path.stat().st_nlink == 1 and path.read_bytes() == data
    else:
        with path.open('xb') as handle:
            handle.write(data)
assert set(closed_inputs(new_root)) == {path for path in expected if path.parent == new_root}
assert set(closed_inputs(work/'records')) == {path for path in expected if path.parent == work/'records'}
old_file = old_root/'idempotence-and-dynamics.typ'
changed_file = new_root/old_file.name
assert changed_file.read_bytes().count(b'S_(m)[g,psi]') == 2
handoff = ref(work/'build-inputs.json')
release = ref(work/'release-input-crosswalk.json')
source = read(handoff['path'])
assert source['edition_id'] == new_root.name
edition._refs(source,reads)
scope_bound = edition._record_binding(handoff)
verified = edition.inspect_explanation(source['explanation'],source['logical_composition'],reads)
assert verified['reader_profile'] == source['reader_profile']
parts = list(edition.iter_rows(source['parts'],scope_bound,reads=reads,row_kind='part',
                              subject=source['logical_composition'],required=True))
formal = ref(worker_area('pilot-source-successor-check')/'formal-owner-read.json')
assert formal in owner['context']
retained = read(formal['path'])['record']
assert ref(retained['path']) == retained and read(formal['path'])['status'] == 'current'
destination = edition.package_root(source['work_kind'],source['work_id'],source['edition_id'])
assert not Path(destination).exists() and [part['position'] for part in parts] == [1,2]
for part in parts:
    edition._part_identity(part,root=destination)
    current_part = legacy.composition(part['composition'],reads)
    assert current_part['label_inventory'] == part['label_inventory']
    for label in read(part['label_inventory']['path'])['labels']:
        legacy.span(label['span'],reads)
    inputs = list(edition.iter_rows(part['inputs'],scope_bound,reads=reads,row_kind='input',
                                   subject=part['composition'],required=True))
    assert inputs[-1]['role'] == 'formal_evidence' and inputs[-1]['source'] == retained
edition._source_table(source['companions'],scope_bound,reads,subject=source['logical_composition'])
protected = ref(HERE/'g2-publication-protected-live-preimages.json')
assert protected in owner['context']
live = read(protected['path'])
assert not Path(live['expected_absent']).exists()
for row in live['prior_active_files']:
    path = Path(row['path'])
    assert ref(path)['sha256'] == row['sha256'] and path.stat().st_size == row['bytes']
    assert S_IMODE(path.stat().st_mode) == row['mode']
assert task_record(binding) == state
readback = write(work/'source-owner-readback.json',{
    'task':TASK,'revision':state['revision'],'binding':binding,'baseline':owner['baseline'],
    'selection':ticket,'outputs':[ref(path) for path in sorted(expected)],
    'previous_source':ref(old_file),'current_source':ref(changed_file),
    'author_handoff':handoff,'release_crosswalk':release,'parts':parts,
    'retained_formal':retained,'protected_preimages':protected,
    'result':'same_line_local_spacing_staged_native_build_still_pending'})
print(json.dumps({'handoff':handoff,'release':release,'readback':readback,'new_source':ref(changed_file)}))
