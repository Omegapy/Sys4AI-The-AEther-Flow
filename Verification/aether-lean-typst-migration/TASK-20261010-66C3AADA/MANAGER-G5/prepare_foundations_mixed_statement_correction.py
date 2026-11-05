"""Manager assembly disposition using existing independently typed declarations.

No worker file, mathematical statement, native output or installed reader changes.
The mixed target is for statement locators only; proof targets remain theorem-only.
"""
from operate import *
import copy
import datetime


def exact(reference):
    assert ref(reference['path']) == reference, reference
    return json.loads((ROOT / reference['path']).read_bytes())


def save_new(name, value):
    p = BASE / name
    with p.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(p)


s = state()
assert s['revision'] == 1417 and s['orchestration']['stage'] == 'active'
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5
assert s['orchestration']['assignments']['G5-FOUNDATIONS-TARGETS']['state'] == 'completed'
old_inspection_ref = {
    'path': str((BASE / 'foundations-target-r1-final-manager-inspection.json').relative_to(ROOT)),
    'sha256': 'ab3fce2584342e3af11c3e23d0599bd5ee757104c2b4106ed45a196c5e56cc3d',
}
old_inspection = exact(old_inspection_ref)
old_assembly_ref = old_inspection['assembly']
assert old_assembly_ref['sha256'] == '17fe3e312a8c34308ea261045322fa7bca789e0d333536db65fd607f5f271dab'
assembly = exact(old_assembly_ref)
logic = next(row for row in assembly['components'] if row['component'] == 'logic')
proposals = [(reference, exact(reference)) for reference in logic['manager_target_proposals']]
theorem_ref, theorem_proposal = next((r, v) for r, v in proposals
    if {d['declaration_kind'] for d in v['fixed_fields']['declarations']} == {'theorem'})
definition_ref, definition_proposal = next((r, v) for r, v in proposals
    if {d['declaration_kind'] for d in v['fixed_fields']['declarations']} == {'definition'})
t = theorem_proposal['fixed_fields']
d = definition_proposal['fixed_fields']
assert len(t['declarations']) == 8 and len(d['declarations']) == 4
assert {k: v for k, v in t.items() if k not in ('target_id', 'declarations')} == {
    k: v for k, v in d.items() if k not in ('target_id', 'declarations')}
typed = exact(logic['typed_inventory'])['declarations']
assert sorted(t['declarations'] + d['declarations'], key=lambda row: row['declaration']) == sorted(
    typed, key=lambda row: row['declaration'])
assert len({row['declaration'] for row in typed}) == 12
for row in typed:
    exact(row['elaborated_type'])
    exact(row['serializer'])

fixed = copy.deepcopy(d)
fixed['target_id'] = 'foundations-logic-statements-r1'
fixed['declarations'] = copy.deepcopy(d['declarations'] + t['declarations'])
mixed_proposal = {
    'kind': 'unapproved_manager_mixed_statement_target_payload',
    'fixed_fields': fixed,
    'required_manager_parameter': copy.deepcopy(definition_proposal['required_manager_parameter']),
    'definition_statement_names': [row['declaration'] for row in d['declarations']],
    'theorem_body_comparison_context': [row['declaration'] for row in t['declarations']],
    'use': 'Statement validation only. Never pass this mixed target to formal_check.validate_record; '
           'the separate unchanged eight-theorem target governs proof acceptance.',
    'no_approval_or_formal_check_created': True,
    'independent_definition_proposal': definition_ref,
    'independent_theorem_proposal': theorem_ref,
}
mixed_ref = save_new('foundations-logic-mixed-statements-r1-proposal.json', mixed_proposal)
correction = {
    'kind': 'manager_disposition_of_statement_target_comparison_context',
    'task_revision': 1417, 'task': ref(TASKDIR / 'task.json'),
    'attribution': 'Root identified the complete-export consumer mismatch after the original '
                   'manager final inspection and before any adoption. The earlier manager '
                   'definition/theorem separation guidance was necessary but insufficient.',
    'original_inspection': old_inspection_ref,
    'original_worker_assembly': old_assembly_ref,
    'original_definition_only_proposal': definition_ref,
    'unchanged_theorem_proof_proposal': theorem_ref,
    'corrected_statement_proposal': mixed_ref,
    'existing_reader_sources': [ref('tools/physics/formal_check.py'), ref('tools/physics/records_v2.py')],
    'source_semantics': [
        'formal_check._statement derives theorem_targets from target declarations and compares '
        'the entire candidate export, even for a definition locator.',
        'A definition-only target has no allowed theorem-body changes and would reject the '
        'eight genuine proofs replacing frozen placeholders in the same Logic module.',
        'The mixed statement target includes the same eight independently frozen theorem '
        'entries as comparison context, while the same four definitions remain byte/type protected.',
        'formal_check._validate_record requires every selected proof-target row to be a theorem; '
        'the mixed target is therefore explicitly excluded from proof records.',
    ],
    'root_structural_observation': {
        'attribution': 'Actual read-only Root tool result reported directly to G5; not a G5 invocation.',
        'tool_chunk': '1db05c', 'exit_code': 0, 'seconds': 0.167,
        'method': 'Exact public _compare_environment extracted from the unchanged source; '
                  'actual twelve-owned frozen Logic rows with explicitly synthetic theorem-body differences.',
        'outcomes': ['Definition-only context rejects theorem-body differences.',
                     'Mixed statement context permits only the same eight theorem-body differences.',
                     'A changed definition body still rejects with formal_dependency_semantics_changed.'],
        'native_calls': 0, 'files_written': 0,
        'scope': 'Narrow structural regression only; no proof, type, model or target acceptance.',
    },
    'unchanged': ['All twelve independent declaration/type/serializer/source bindings.',
                  'Both qualified environments and all native/strict/witness results.',
                  'The original eight-theorem Logic and four-theorem Decomposition proof sets.',
                  'Every imported-row, axiom, write-exclusion and resource protection.'],
    'manager_authority': 'This is the genuine manager-owned target composition/adoption scope. '
                         'No worker evidence is edited and no new independent mathematical '
                         'statement or source is supplied. Original proposals remain preserved.',
    'validation_boundary': 'Actual typed target and full final approval-graph checks remain due '
                           'during adoption. The later genuine integrated definition-statement '
                           'and proof checks remain required; no synthetic proof is claimed.',
    'native_calls': 0, 'installed_changes': 0, 'worker_writes': 0,
    'source': ref(pathlib.Path(__file__)),
    'created_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
}
correction_ref = save_new('foundations-target-r1-mixed-statement-disposition.json', correction)

successor = copy.deepcopy(assembly)
successor['kind'] = 'manager_corrected_finite_eligible_foundations_target_assembly'
successor['worker_assembly'] = old_assembly_ref
successor['worker_source'] = assembly['source']
successor['source'] = ref(pathlib.Path(__file__))
successor['manager_assembly_disposition'] = correction_ref
successor['created_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
next(row for row in successor['components'] if row['component'] == 'logic')[
    'manager_target_proposals'] = [theorem_ref, mixed_ref]
successor['environment_and_union_closure_validation'] = (
    'The actual worker 303-reference operative union is unchanged: all source, type, '
    'model, environment and execution leaves are identical. The statement-target grouping '
    'is corrected explicitly; actual final manager target/approval validation remains due.')
successor['outer_terminal'] = 'Actual external manager preparation tool result required.'
successor_ref = save_new('foundations-target-r1-manager-assembly.json', successor)

inspection = copy.deepcopy(old_inspection)
inspection['assembly'] = successor_ref
inspection['worker_assembly'] = old_assembly_ref
inspection['prior_inspection'] = old_inspection_ref
inspection['manager_assembly_disposition'] = correction_ref
inspection['retained_reference_check'] = {
    'source': old_inspection['source'], 'task': old_inspection['task'],
    'task_revision': old_inspection['task_revision'], 'seconds': old_inspection['seconds'],
    'meaning': 'Actual original identity traversal retained as history; not repeated by this correction.',
}
inspection['source'] = ref(pathlib.Path(__file__))
inspection.pop('seconds')
inspection['task_revision'] = 1417
inspection['task'] = ref(TASKDIR / 'task.json')
inspection['manager_dispositions'].append(
    'Root complete-export consumer finding resolved by the exact mixed statement target; '
    'the old definition-only proposal is superseded for adoption, without changing its '
    'independent typed rows or the separate theorem-only proof target.')
inspection['correction_scope'] = (
    'Original 765-reference integrity and terminal/criterion evidence remains retained. '
    'This successor adds the explicit manager composition correction; it does not claim '
    'a new native/strict operation or repeat the original reference traversal.')
inspection['created_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
inspection_ref = save_new('foundations-target-r1-final-manager-inspection-v2.json', inspection)
assert state() == s
print(json.dumps({'statement_proposal': mixed_ref, 'disposition': correction_ref,
                  'assembly': successor_ref, 'inspection': inspection_ref}), flush=True)
