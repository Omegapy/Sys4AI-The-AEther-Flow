"""One bounded read-only snapshot profile; no decision, mutation or retry."""
from operate import *
import cProfile
import pstats
import time
import datetime

sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
import ontology_guards as guards

before = ref(TASKDIR / 'task.json')
assert state()['revision'] == 1379
assert before['sha256'] == 'e300e124e4d255c7c62eddc9e3066016f7f4cc77c944ff6f10491abd149f4a24'
implementation = ref('.agents/skills/ontology/scripts/ontology_guards.py')
assert implementation['sha256'] == '8788af189da2a0bad97f527ebc4b913b0dfcd1f45bf5f6be7df7273126bc7199'


def actual_arguments(execution_path):
    execution = json.loads(execution_path.read_bytes())
    argv = execution['argv']
    payload_path = ROOT / argv[argv.index('--payload-file') + 1]
    revision = int(argv[argv.index('--expected-revision') + 1])
    source_names = {
        'native-reader-stage-foundations-round3-G5-FOUNDATIONS-A-stop-execution.json': 'foundations-round3-G5-FOUNDATIONS-A-stop-request.json',
        'native-reader-stage-foundations-A-round3-reads-execution.json': 'foundations-A-round3-reads-spec.json',
        'native-reader-stage-foundations-B-round3-reads-execution.json': 'foundations-B-round3-reads-spec.json',
    }
    spec_path = BASE / source_names[execution_path.name]
    spec = json.loads(spec_path.read_bytes())
    # This reproduces the unchanged wrapper's argument VALUE for path selection only.
    # The consumed original payload is not recreated, reread or dispatched.
    payload = {'event': {'event_id': 'G5-' + str(revision + 1),
        'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010',
        'generation': 5, 'kind': spec['kind'], 'data': spec['data']},
        'response': {'work_completed': [spec['summary']], 'verification_evidence': spec['evidence'],
        'user_response_summary': spec['summary'],
        'current_summary': spec.get('current_summary', 'Original unit 008 reader correction and affected current-owner evidence refresh are in progress; Foundations waits on current prerequisites. All 33 requirements, 34 units and nine papers remain in scope.'),
        'next_step': spec['next_step'], 'blockers': [], 'open_questions': [], 'relevant_files': []}}
    provenance = dict(kind='reconstructed_argument_value_for_read_only_path_comparison',
        retained_request=ref(spec_path), wrapper=ref(BASE / 'native_reader_event.py'),
        consumed_original_payload_path=str(payload_path.relative_to(ROOT)),
        original_file_currently_present=payload_path.exists(),
        boundary='Exact retained request and unchanged wrapper construction; no original-payload byte reread or redispatch claimed.')
    arguments = dict(command='orchestrate', project_root=ROOT, tasks_root=ROOT / 'Tasks',
                     selector=TASK, expected_revision=revision, raw_payload=payload)
    paths = sorted(guards._argument_paths(ROOT, guards.normalize(arguments)))
    return execution, json.loads(execution['stdout']), provenance, paths

failure_path = BASE / 'native-reader-stage-foundations-round3-G5-FOUNDATIONS-A-stop-execution.json'
failure, failed_result, failed_payload, candidate_paths = actual_arguments(failure_path)
assert failure['returncode'] == 2 and failed_result['mutated'] is False
assert failed_result['recovery_required'] is False
assert len(failed_result['errors']) == 1 and failed_result['errors'][0]['code'] == 'guard_timeout'

comparisons = []
for name in ['native-reader-stage-foundations-A-round3-reads-execution.json',
             'native-reader-stage-foundations-B-round3-reads-execution.json']:
    path = BASE / name
    execution, result, payload, paths = actual_arguments(path)
    assert execution['returncode'] == 0
    guard = result['ontology_guard']
    comparisons.append(dict(source=ref(path), payload=payload, selected_paths=paths,
        same_selected_paths=paths == candidate_paths,
        actual_guard_seconds=guard['evaluation_seconds'],
        actual_guard_budget=guard['evaluation_budget_seconds'],
        semantic_status=guard['semantic_status'], lock_rechecked=guard['lock_rechecked']))

prior_ref = ref(BASE / 'guard-r1343-read-only-diagnosis.json')
prior = json.loads((ROOT / prior_ref['path']).read_bytes())
profiler = cProfile.Profile()
start = time.monotonic()
snapshot = profiler.runcall(guards._snapshot, ROOT, ['Tasks'], task_store=True)
elapsed = time.monotonic() - start
stats = pstats.Stats(profiler)
selected = []
for (filename, line, name), (primitive, calls, own, cumulative, callers) in stats.stats.items():
    if filename.endswith(('ontology_guards.py', 'task_state.py', 'orchestration_state.py', 'ontology_core.py')) or name in (
            '<built-in method posix.lstat>', '<built-in method posix.stat>', '<built-in method posix.open>'):
        selected.append(dict(source=filename.replace(str(ROOT) + '/', ''), line=line, function=name,
                             primitive_calls=primitive, calls=calls, own_seconds=own, cumulative_seconds=cumulative))
selected.sort(key=lambda x: x['cumulative_seconds'], reverse=True)
assert ref(TASKDIR / 'task.json') == before
assert ref(implementation['path']) == implementation

out = dict(kind='bounded_read_only_guard_diagnosis', at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    task=before, task_revision=1379, guard_implementation=implementation,
    actual_failed_execution=ref(failure_path), failed_argument_provenance=failed_payload,
    failed_argument_paths=candidate_paths, actual_failed_condition=failed_result['errors'][0],
    actual_successful_comparisons=comparisons,
    snapshot=dict(calls=1, targets=['Tasks'], task_store=True, returned_entries=len(snapshot),
                  digest=guards.digest(snapshot), elapsed_profiled_seconds=elapsed,
                  selected_function_measurements=selected[:24]),
    prior_snapshot=dict(source=prior_ref, task_revision=prior['task_revision'],
                        returned_entries=prior['snapshot']['returned_entries'],
                        elapsed_profiled_seconds=prior['snapshot']['elapsed_profiled_seconds']),
    canonical_writes=0, new_owner_event_attempts=0, worker_wakes=0,
    limitation='This is one profiled snapshot, including profiler overhead. It is not a whole Decision timing, phase attribution of the failed call, proof of transient load, or guarantee of a future append. Current and prior actual guard outcomes remain separately attributable. No candidate/private body is emitted, semantic validation invoked, guard modified, coverage dropped, timeout increased or prior acceptance reused.',
    decision_boundary='Any eligible missing-only normal owner event must still pass its own unchanged complete guard and exact current owner checks. No retry, repair, source change or acceptance is authorized by a timing number alone.')
path = BASE / 'guard-r1379-read-only-diagnosis.json'
with path.open('x') as handle:
    json.dump(out, handle, indent=2)
    handle.write('\n')
print(json.dumps(dict(result=ref(path), snapshot_entries=len(snapshot), profiled_seconds=elapsed,
    failed_argument_paths=candidate_paths,
    successful_comparison_seconds=[x['actual_guard_seconds'] for x in comparisons],
    same_selected_paths=[x['same_selected_paths'] for x in comparisons],
    prior_snapshot=out['prior_snapshot'], top_functions=selected[:10],
    task_unchanged=True, canonical_writes=0, new_owner_event_attempts=0)), flush=True)
