"""Open exact unchanged pilot source and retained proof with the current source reader's scope."""
from coordinate_g2 import *

sys.path.insert(0, str(Path.cwd()/'tools/physics'))
import edition_records as edition
import formal_check
import records_v2 as legacy
from source_records import ROOT, admitted_scope, reference, task_record

binding, = (json.loads(value) for value in sys.argv[1:])
aid = 'pilot-source-successor-check'
sid = 'PILOT-EXPLANATORY-SOURCES'
assert binding['task_path'] == str(TASK_PATH) and binding['assignment'] == aid
assert (binding['execution'], binding['generation']) == (EXECUTION, GENERATION)
scope = admitted_scope(binding)
assert scope == ROOT/worker_area(aid)
state = task_record(binding)
owner = state['orchestration']['assignments'][aid]
assert owner['native_id'] == binding['actor'] and owner['subtask_id'] == sid
assert owner['state'] == 'active' and owner['role_reads']
reads = owner['fit']['reads']


def selected(path):
    result = ref(path)
    assert result in owner['context']
    reference(result, reads)
    return result, read(path)


comparison_ref, comparison = selected(HERE/'g2-pilot-corrected-source-owner-read.json')
correction_ref, correction = selected(HERE/'g2-pilot-correction-verification.json')
proof_scope, trusted = selected(HERE/'g2-pilot-proof-scope-r3.json')
logical_scope, logical = selected(HERE/'g2-pilot-builder-logical-read-scope.json')
handoff = correction['author_handoff']
crosswalk = correction['release_crosswalk']
assert comparison['corrected_inputs'] == handoff and comparison['release_crosswalk'] == crosswalk
for source_ref in (handoff, crosswalk, comparison['original_inputs'], comparison['correction']):
    reference(source_ref, reads)
old = read(comparison['original_inputs']['path'])
new = read(handoff['path'])
exact_fix = read(comparison['correction']['path'])['exact_correction']
for pair in comparison['source_comparison']:
    previous, current_source = (reference(pair[key], reads) for key in ('previous', 'current'))
    before = previous.read_bytes().replace(old['edition_id'].encode(), new['edition_id'].encode())
    if previous.name == exact_fix['relative_source']:
        wanted = exact_fix['old'].encode()
        assert before.count(wanted) == 1 and wanted in before.splitlines()[exact_fix['line']-1]
        before = before.replace(wanted, exact_fix['new'].encode())
    assert before == current_source.read_bytes()
edition._refs(new, reads)
composition = new['logical_composition']
explanation = edition.inspect_explanation(new['explanation'], composition, reads)
assert new['reader_profile'] == explanation['reader_profile']
current_binding = edition._record_binding(new['explanation'])
for field, kind, identifier in [('argument_map','argument','claim_id'),
                                ('correspondence','correspondence','assertion_id'),
                                ('content_map','content','unit_id')]:
    rows = edition.indexed_rows(explanation[field], current_binding, reads=reads,
                                row_kind=kind, key=identifier, subject=composition)
    assert [row[identifier] for row in rows] == comparison['stable_keys'][field]
parts = list(edition.iter_rows(new['parts'], edition._record_binding(handoff), reads=reads,
                               row_kind='part', subject=composition, required=True))
assert parts == comparison['exact_parts'] and [entry['position'] for entry in parts] == [1,2]
for part in parts:
    source = legacy.composition(part['composition'], reads)
    assert source['label_inventory'] == part['label_inventory'] and source['document_id'] == new['work_id']
release = read(crosswalk['path'])
retained = read(reference(new['predecessor_edition'], reads))
assert release['document']['composition'] == composition and release['previous_pointer'] == retained['family_snapshot']
reference(retained['family_snapshot'], reads)
dynamic = logical['required_exact_ref']
dynamic_record = read(reference(dynamic, reads))
assert dynamic_record['public_acceptance'] == 'unverified'
for operand in trusted['direct_reviews'] + trusted['required_extended_reads']:
    reference({key:operand[key] for key in ('path','sha256')}, reads)
proof = trusted['retained_proof']
assert ref(proof['path']) == proof
outcome = formal_check.validate_record(proof, reads)
assert outcome['status'] == 'current' and outcome['record'] == proof
assert task_record(binding) == state
formal_ref = write(scope.relative_to(ROOT)/'formal-owner-read.json', outcome)
details = write(scope.relative_to(ROOT)/'checked-source-bytes.json', {
    'task': TASK, 'generation': GENERATION, 'execution': EXECUTION, 'revision': state['revision'],
    'reader': binding, 'baseline': owner['baseline'], 'round': owner['round'],
    'public_sources': handoff, 'math_source_inspection': comparison_ref,
    'correction_inspection': correction_ref, 'exact_source_pairs': comparison['source_comparison'],
    'claim_assertion_content_ids': comparison['stable_keys'], 'crosswalk': crosswalk,
    'formal_scope': proof_scope, 'exact_retained_formal_read': formal_ref,
    'dynamics_scope': logical_scope, 'dynamics_selection': dynamic,
    'dynamics_public_acceptance': dynamic_record['public_acceptance'],
    'lean_runs_started': 0, 'source_writes': 0,
})
print(json.dumps({'source': details, 'formal': formal_ref}))
