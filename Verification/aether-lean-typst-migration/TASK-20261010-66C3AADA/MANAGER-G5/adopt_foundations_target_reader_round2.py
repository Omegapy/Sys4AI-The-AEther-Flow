"""Conditional genuine manager decisions for the inspected independent first layer.

No native producer is invoked. Run only after the real target owner has stopped,
its final inspection is complete, and the canonical stopped observation is saved.
"""
from operate import *
import copy
import datetime
import time

sys.path.insert(0, str(ROOT / 'tools/physics'))
import formal_check as formal
import records_v2 as records
from source_records import task_record, task_provider


def exact(reference):
    assert ref(reference['path']) == reference, reference
    return ROOT / reference['path']


def load(reference):
    return json.loads(exact(reference).read_bytes())


def write(name, value, shape):
    (formal._shape if shape[0] == 'formal' else records.shape)(value, shape[1])
    return formal._write_once(BASE / name, value)


assert len(sys.argv) == 5, (
    'Expected CURRENT_REVISION INSPECTION_PATH INSPECTION_SHA256 ASSEMBLY_SHA256'
)
expected_revision = int(sys.argv[1])
inspection_ref = {'path': sys.argv[2], 'sha256': sys.argv[3]}
inspection = load(inspection_ref)
assert inspection['status'] == 'passed_exact_target_preparation_pending_manager_adoption'
assert inspection['current_inputs_preserved'] and inspection['all_owned_handles_closed']
assert inspection['native_completed'] and inspection['final_writer_exit_code'] == 0
assert inspection['assignment_id'] == 'G5-FOUNDATIONS-TARGETS'
assembly_ref = inspection['assembly']
assert assembly_ref['sha256'] == sys.argv[4]
assembly = load(assembly_ref)
assert assembly['kind'] == 'current_R13_two_component_independent_target_assembly'
assert assembly['no_current_manager_approval_or_integrated_proof_acceptance']
exact(inspection['registry_addendum'])
exact(inspection['canonical_logic_support'])
assert [row['component'] for row in assembly['components']] == ['logic', 'decomposition']
assert inspection['eligible_components'] == ['logic', 'decomposition']
assert inspection['environment_and_closure_checks_passed']
exact(inspection['result'])
exact(inspection['terminal'])
exact(inspection['closure_check'])

s = state()
assert s['revision'] == expected_revision
o = s['orchestration']
assert o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5'
assert o['execution_id'] == 'EXEC-LEAN-TYPST-20261010' and o['generation'] == 5
provider = task_provider()
provider.orch.current_subtask(o, 'FOUNDATIONS-TARGETS', s, ROOT, TASKDIR)
# R3 remains exact specification provenance; it is not a current upstream lease.
accepted = o['acceptances']['G5-ACCEPTANCE-FOUNDATIONS-R3']
assert accepted['synthesis_id'] == 'G5-SYNTHESIS-FOUNDATIONS-R3'
selected_contract = {'path': 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-FOUNDATIONS-SEN/round3/implementer-contract-selected.json', 'sha256': '6740fd956445c3641ede691b2d7b99d326c039f8c2e2fb82b54734223f091a93'}
assert selected_contract in accepted['inspection']; exact(selected_contract)
target_owner = o['assignments']['G5-FOUNDATIONS-TARGETS']
assert target_owner['state'] == 'completed'
assert target_owner['native_id'] == '/root/migration_manager_g5/foundations_targets'
assert target_owner['baseline'] == inspection['assignment_baseline']
assert target_owner['round'] == 2 and target_owner['observations']
assert target_owner['context'] == inspection['assignment_context']
for reference in target_owner['context']:
    exact(reference)

binding = {
    'task_path': str((TASKDIR / 'task.json').relative_to(ROOT)),
    'assignment': 'MANAGER-G5',
    'actor': '/root/migration_manager_g5',
    'execution': 'EXEC-LEAN-TYPST-20261010',
    'generation': 5,
}
assert task_record(binding) == s
manager = o['assignments']['MANAGER-G5']
assert o['manager_id'] == 'MANAGER-G5'
assert manager['function'] == 'manager' and manager['state'] == 'active'
assert manager['native_id'] == binding['actor'] and manager['generation'] == 5
assert manager['native_receipt'] and manager['role_reads']
assert sum(BASE == ROOT / grant for grant in manager['fit']['writes']) == 1
for key, digest_key in [('agents_path', 'agents_sha256'), ('role_path', 'role_sha256')]:
    assert ref(manager['role'][key])['sha256'] == manager['role'][digest_key]
    assert manager['role_reads'][digest_key] == manager['role'][digest_key]
for reference in manager['context']:
    exact(reference)

raw_task = (TASKDIR / 'task.json').read_bytes()
assert json.loads(raw_task) == s
task_hash = hashlib.sha256(raw_task).hexdigest()
admission_path = BASE / ('foundations-target-reader-r2-manager-admission-' + task_hash + '.json')
if admission_path.exists():
    assert not admission_path.is_symlink() and admission_path.read_bytes() == raw_task
else:
    with admission_path.open('xb') as stream:
        stream.write(raw_task)
owner = {'binding': binding, 'admission': ref(admission_path), 'baseline': manager['baseline']}
records.manager_owner(owner)

baseline_writes = o['subtasks']['FOUNDATIONS']['baseline']['writes']
assert len(baseline_writes) == 16  # Original fifteen source homes plus IMPL evidence root.
future_grants = sorted(set(baseline_writes + [
    str((TASKDIR / 'artifacts/orchestration/work/G5-FOUNDATIONS-IMPL').relative_to(ROOT)),
]))
actual_candidate_grants = {
    key: assignment['fit']['writes']
    for key, assignment in o['assignments'].items()
    if assignment['subtask_id'] == 'FOUNDATIONS'
    and assignment['function'] in ('solver', 'implementer')
}

limitations = [
    'Approval fixes only the exact independently prepared statements, definitions, '
    'current qualified environments and bounded model constructions. It awards no '
    'integrated theorem or scientific acceptance.',
    'Logic has an eight-theorem proof target and a separate mixed statement target '
    'containing four definitions plus those same eight theorem entries as comparison '
    'context. Decomposition has four theorem targets. The mixed statement target '
    'must never be used as a theorem-proof record.',
    'The twelve theorem bodies in these templates remain unaccepted sorry carriers. '
    'They may not supply proof or model evidence. Candidate complete closure must '
    'reject sorryAx, unsafe/partial rows and every axiom outside the permitted three.',
    'The Boolean witness is an abstract logical interpretation, not a physical source '
    'model. The real two-dimensional projector witness supports dimension-free ordered '
    'bilinear algebra, not rank three, a four-dimensional GR model or source recovery.',
    'Arena retains its actual 4 GiB complete-export refusal. Signature retains its '
    'actual R2 8 MiB strict-line refusal after one bounded source correction and complete output production. Their source '
    'and mathematical obligations remain individually recorded; no target approval '
    'for either is issued here.',
    'All eleven components, fifteen original source homes, 63 selected claims, '
    '41 home-owner claims, 21 open-owner obligations, 134 qualifications and '
    '239 donor dispositions remain in scope. This is not completion of original 015.',
    'The native ceiling remains decimal 2,000,000,000 bytes, with unchanged '
    '4 GiB/300 second/16 process/64 KiB diagnostic/4096 entry protections and '
    'separate 128 MiB PDF bounds. Pinned kernel replay is not an independent verifier.',
    'Current R13 preparation retains exact prior template/witness native runs and actual new reader observations. Historical R3 public acceptance remains pending genuine renewal. Later operative predecessor imports require genuinely independent target-owned '
    'support records from exact already accepted canonical sources. The same '
    'implementer root cannot remain writable over imported earlier evidence. '
    'Retain earlier acceptance separately and exclude predecessor homes from later grants.',
]

decisions = []
started = time.monotonic()
for component in assembly['components']:
    name = component['component']
    policy_proposal = load(component['manager_trust_policy_proposal'])
    assert policy_proposal['no_manager_owner_or_decision_fabricated']
    review = copy.deepcopy(policy_proposal['trust_review_fixed_fields'])
    assert 'owner' not in review and 'decision' not in review
    assert review['environment'] == component['environment']
    assert review['native_inventory'] == component['native_inventory']
    review.update(owner=owner, decision='approved')
    review['limitations'] = list(review['limitations']) + limitations
    review_ref = write('foundations-' + name + '-trust-review-reader-r2.json', review,
                       ('formal', 'trust_review'))
    records.manager_owner(owner, record=review_ref)

    policy = copy.deepcopy(policy_proposal['axiom_policy_fixed_fields'])
    assert 'review' not in policy
    assert set(policy['permitted']) == {'propext', 'Classical.choice', 'Quot.sound'}
    assert policy['forbidden'] == ['sorryAx'] and policy['native_trust'] == 'forbidden'
    assert policy['trusted_execution_closure'] == component['environment']
    policy['review'] = review_ref
    policy_ref = write('foundations-' + name + '-axiom-policy-reader-r2.json', policy,
                       ('records', 'axiom_policy'))

    independent_rows = load(component['typed_inventory'])['declarations']
    for proposal_ref in component['manager_target_proposals']:
        proposal = load(proposal_ref)
        assert proposal['proof_use'] in ('theorem_only', 'definition_statement_comparison_only_never_a_proof_target')
        target = copy.deepcopy(proposal['fixed_fields'])
        assert 'trust_policy' not in target
        assert target['environment_closure'] == component['environment']
        assert target['source_model'] == component['source_model']
        assert target['question'] == component['question']
        assert target['toolchain'] == policy['toolchain'] == review['toolchain']
        assert target['exporter'] == review['exporter'] and target['rechecker'] == review['rechecker']
        kinds = {row['declaration_kind'] for row in target['declarations']}
        if kinds == {'theorem'}:
            kind, suffix = 'theorem', 'theorems'
            expected_rows = [row for row in independent_rows if row['declaration_kind'] == 'theorem']
            assert len(expected_rows) == (8 if name == 'logic' else 4)
        else:
            assert name == 'logic' and kinds == {'definition', 'theorem'}
            kind, suffix = 'mixed_statement', 'statements'
            expected_rows = independent_rows
            assert len(expected_rows) == 12
            assert sum(row['declaration_kind'] == 'definition' for row in expected_rows) == 4
            assert sum(row['declaration_kind'] == 'theorem' for row in expected_rows) == 8
        assert sorted(target['declarations'], key=lambda row: row['declaration']) == sorted(
            expected_rows, key=lambda row: row['declaration'])
        assert target['target_id'] == 'foundations-' + name + '-' + suffix + '-reader-r2'
        target['trust_policy'] = policy_ref
        target_ref = write('foundations-' + name + '-' + suffix + '-frozen-target-reader-r2.json',
                           target, ('records', 'frozen_target'))
        records.target(target_ref)
        evidence = component['operative_seeds']
        for reference in evidence:
            exact(reference)
        # Check the complete known operative graph before writing its approval.
        preliminary_closure = formal._trusted_references([
            target_ref, review_ref, component['native_inventory'], *evidence,
        ])
        formal._exclude_trusted_writes({'fit': {'writes': future_grants}}, preliminary_closure)
        for grants in actual_candidate_grants.values():
            formal._exclude_trusted_writes({'fit': {'writes': grants}}, preliminary_closure)
        approval = {'schema_version': 2, 'target': target_ref, 'owner': owner,
                    'decision': 'approved', 'evidence': evidence, 'limitations': limitations}
        approval_ref = write('foundations-' + name + '-' + suffix + '-target-approval-reader-r2.json',
                             approval, ('records', 'target_approval'))
        records.manager_owner(owner, record=approval_ref)
        closure = formal._trusted_references([
            target_ref, approval_ref, review_ref, component['native_inventory'],
        ])
        formal._exclude_trusted_writes({'fit': {'writes': future_grants}}, closure)
        for grants in actual_candidate_grants.values():
            formal._exclude_trusted_writes({'fit': {'writes': grants}}, closure)
        assert (TASKDIR / 'task.json').read_bytes() == raw_task
        row = {'component': name, 'declaration_kind': kind,
               'declarations': [entry['declaration'] for entry in target['declarations']],
               'trust_review': review_ref, 'axiom_policy': policy_ref,
               'frozen_target': target_ref, 'target_approval': approval_ref,
               'environment': component['environment'], 'source_model': component['source_model'],
               'question': component['question'], 'admissibility': component['admissibility'],
               'trusted_closure': closure, 'trusted_closure_refs': len(closure)}
        decisions.append(row)
        print(json.dumps({'phase': 'target_approved', 'component': name, 'kind': kind,
                          'target': target_ref, 'closure_refs': len(closure)}), flush=True)

assert len(decisions) == 3
assert (TASKDIR / 'task.json').read_bytes() == raw_task
result = {
    'status': 'three_exact_first_layer_targets_approved_not_integrated_proof_acceptance',
    'task_revision': expected_revision, 'manager_owner': owner,
    'assembly': assembly_ref, 'manager_inspection': inspection_ref,
    'decisions': decisions, 'prescribed_future_write_exclusions': future_grants,
    'actual_current_candidate_grants': actual_candidate_grants,
    'prepared_canonical_logic_support': inspection['canonical_logic_support'],
    'registry_applicability_addendum': inspection['registry_addendum'],
    'historical_selected_specification': selected_contract,
    'historical_acceptance_not_current_lease': accepted,
    'native_calls': 0, 'seconds': time.monotonic() - started,
    'limitations': limitations, 'source': ref(pathlib.Path(__file__)),
    'outer_terminal': 'External actual tool terminal is required.',
    'created_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
}
destination = BASE / 'foundations-target-reader-r2-manager-adoption.json'
with destination.open('x') as stream:
    json.dump(result, stream, indent=2)
    stream.write('\n')
print(json.dumps({'adoption': ref(destination), 'targets': len(decisions)}), flush=True)
