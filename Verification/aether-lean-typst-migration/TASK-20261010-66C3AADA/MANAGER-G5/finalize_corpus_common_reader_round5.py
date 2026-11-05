"""Package an actual completed public observation without rerunning its validator."""
from team import *
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--terminal-sha256', required=True)
args = parser.parse_args()
out = BASE / 'corpus-reader-round5-common-reader'
operation_ref = ref(out / 'operation.json')
operation = json.loads((ROOT / operation_ref['path']).read_bytes())
result_ref = ref(out / 'result.json')
result = json.loads((ROOT / result_ref['path']).read_bytes())
terminal_ref = ref(out / 'terminal.json')
assert terminal_ref['sha256'] == args.terminal_sha256
terminal = json.loads((ROOT / terminal_ref['path']).read_bytes())
assert terminal['actual_returns'][-1] == terminal['actual_terminal']
assert terminal['actual_terminal']['exit_code'] == 0 and 'session_id' not in terminal['actual_terminal']
assert result['operation_manifest'] == operation_ref
assert result['release'] == ref(out / 'release.json')
assert result['operation'] == 'records_v2.validate'
assert result['arguments'] == operation['arguments'] == ['Research/Problems/observer-rest-projector/research-manifest.json']
assert result['binding'] == operation['binding']
assert result['status'] == 'passed' and result['exit_code'] == 0
assert result['native_jobs_requested'] == 0
assert result['pre_identity_check'] == result['post_identity_check']
assert result['pre_identity_check']['mismatches'] == []
value = result['result']
assert value['status'] == 'valid_source_linked_records' and value['schema_version'] == 2
assert value['documents'] == 2 and len(value['results']) == 2
assert {row['result_id'] for row in value['results']} == {'observer-projector-orthogonal', 'observer-projector-idempotent'}
assert all(row['formal_observation'] == row['statement_observation'] == row['build_observation'] == 'current' for row in value['results'])
assert all(row['task_observation']['revision'] == operation['observed_task_revision'] for row in value['results'])
root_ref = operation['root_manifests'][0]
assert ref(root_ref['path']) == root_ref
rows = []
for shard in operation['immutable_identity_shards']:
    assert ref(shard['path']) == shard
    rows.extend(json.loads((ROOT / shard['path']).read_bytes()))
assert len(rows) == operation['identity_count'] == result['pre_identity_check']['refs']
# Immutable own evidence remains bound transitively by the complete recorded identity shards.
# Select live shared sources/implementations and exact pointers explicitly for
# ordinary consumer applicability. Any changed covered dependency invalidates
# that portion of retained coverage, irrespective of this short selection.
selected = [r for r in rows if r['path'].startswith((
    'Research/Problems/observer-rest-projector/', 'tools/physics/',
    'aether-flow-ontology/', 'control_records/physics/'))]
stage = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PILOT-DELIVERY/round6/stage013')
for p in [stage / 'manifest.json', stage / 'delivery/current.json']:
    selected.append(ref(p))
pointer = json.loads((stage / 'delivery/current.json').read_bytes())
selected += [pointer['record'], ref(BASE / 'projector-frozen-target-reader-r11.json'),
             ref(BASE / 'projector-target-approval-reader-r11.json')]
selected = list({r['path']: r for r in selected}.values())
for r in selected: assert ref(r['path']) == r
evidence = [operation_ref, result_ref, terminal_ref, result['release'],
            operation['current_manager_admission'], *operation['checkpoint_outputs'],
            *operation['immutable_identity_shards']]
record = {
    'status': 'actual_common_public_research_observation_passed',
    'binding': operation['binding'], 'root_manifest': root_ref,
    'operation': operation['operation'], 'arguments': operation['arguments'],
    'result': result_ref, 'terminal': terminal_ref, 'evidence': evidence,
    'observed_task_revision': operation['observed_task_revision'],
    'actual_public_call_seconds': result['public_call_seconds'],
    'actual_wrapper_seconds': result['wrapper_seconds'],
    'full_identity_scope': {'shards': operation['immutable_identity_shards'],
        'refs': operation['identity_count'], 'pre_post_check': result['pre_identity_check'],
        'scope': 'Complete union of exact pilot final and projector final inspected references, current physics implementation/schema identities and their pinned dependency records. Immutable runtime inventory/shards retain their complete declared file identities; this packaging does not independently replay their validator.'},
    'current_reuse_bindings': selected,
    'coverage': [
        {'check': 'Manifest/schema/path/root/owner/read grant and question/register identity', 'basis': 'Actual records_v2.validate -> manifest_record for the one declared root'},
        {'check': 'Both documents, composition, native delivery, accepted channel, correspondence and labels', 'basis': 'Actual document loop and installed current_delivery/formal/correspondence readers'},
        {'check': 'Both result statements, formal evidence, scientific/nonvacuity bindings, lifecycle and dependency graph', 'basis': 'Actual result loop plus complete combined dependency_graph'},
        {'check': 'Related-work and cross-document uniqueness within supplied roots', 'basis': 'Actual public uniqueness/related-work checks, limited to the exact supplied manifest set'}],
    'not_covered': operation['outside_coverage'],
    'reuse_rule': operation['reuse'],
    'consumer_duties': [
        'Reopen this exact observation, operation, actual result and terminal; attribute it to G5, not an unperformed solver call.',
        'Check current shared source, implementation, profile, pointer and affected full dependency identities against the bound shards. Immutable files and retained admissions remain historical provenance, never a current consumer lease.',
        'Treat the raw manager Task capture and retained producer admissions as provenance-only leaves. Hash their exact bytes and inspect only needed identity/status fields; do not expand embedded native receipt history, unrelated assignments or private partials. They are not worker required full-body reads.',
        'Perform each current owner admission and all four checkpoints, new inventory semantics/relations/obligations, required affected or uncovered checks and own draft/page/freshness duties.',
        'Any material dependency change or explicit new-invocation requirement still requires its normal affected public check; the API has no cached-receipt parameter.'
    ],
    'limitations': [value['scientific_limit'], value['owner_limit'],
        'No new proof, scientific qualification, corpus acceptance, legacy-schema validation, Foundations export or full-plan completion follows from this common read.'],
    'packaging_native_calls': 0, 'packaging_validator_calls': 0
}
path = out / 'common-observation.json'
with path.open('x') as stream:
    json.dump(record, stream, indent=2); stream.write('\n')
assert path.stat().st_size <= 250000
print(json.dumps({'common_observation': ref(path), 'current_reuse_bindings': len(selected),
                  'source_result': result_ref, 'native_calls': 0, 'validator_calls': 0}), flush=True)
