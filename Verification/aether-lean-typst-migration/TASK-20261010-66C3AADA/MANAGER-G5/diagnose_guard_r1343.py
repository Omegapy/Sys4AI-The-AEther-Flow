"""One read-only current snapshot profile and exact argument-path comparison."""
from operate import *
import cProfile, pstats, time, datetime
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
import ontology_guards as guards

before = ref(TASKDIR / 'task.json')
assert state()['revision'] == 1343
implementation = ref('.agents/skills/ontology/scripts/ontology_guards.py')
assert implementation['sha256'] == '8788af189da2a0bad97f527ebc4b913b0dfcd1f45bf5f6be7df7273126bc7199'
spec = json.loads((BASE / 'corpus-B-round4-reads-retry1-spec.json').read_bytes())
payload = {'event': {'event_id': 'G5-1344', 'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'kind': spec['kind'], 'data': spec['data']}, 'response': {'work_completed': [spec['summary']], 'verification_evidence': spec['evidence'], 'user_response_summary': spec['summary'], 'current_summary': spec['current_summary'], 'next_step': spec['next_step'], 'blockers': [], 'open_questions': [], 'relevant_files': []}}
def arguments(raw, revision, command):
    return dict(command=command, project_root=ROOT, tasks_root=ROOT / 'Tasks', selector=TASK, expected_revision=revision, raw_payload=raw)
candidate_paths = sorted(guards._argument_paths(ROOT, guards.normalize(arguments(payload, 1343, 'orchestrate'))))
comparisons = []
for name in ['resume-r1341-execution-exec.json', 'resume-r1341-task-exec.json']:
    retained = json.loads((BASE / name).read_bytes())
    actual = json.loads(retained['stdout']); guard = actual['ontology_guard']
    revision = 1341 if 'execution-exec' in name else 1342
    command = 'orchestrate' if 'execution-exec' in name else 'record-response'
    paths = sorted(guards._argument_paths(ROOT, guards.normalize(arguments(retained['payload'], revision, command))))
    comparisons.append(dict(source=ref(BASE / name), paths=paths, same_selected_paths=paths == candidate_paths, actual_guard_seconds=guard['evaluation_seconds'], actual_guard_budget=guard['evaluation_budget_seconds'], semantic_status=guard['semantic_status'], lock_rechecked=guard['lock_rechecked']))
assert all(x['same_selected_paths'] for x in comparisons)
profiler = cProfile.Profile()
start = time.monotonic()
snapshot = profiler.runcall(guards._snapshot, ROOT, ['Tasks'], task_store=True)
elapsed = time.monotonic() - start
stats = pstats.Stats(profiler)
selected = []
for (filename, line, name), (primitive, calls, own, cumulative, callers) in stats.stats.items():
    if filename.endswith(('ontology_guards.py', 'task_state.py', 'orchestration_state.py', 'ontology_core.py')) or name in ('<built-in method posix.lstat>', '<built-in method posix.stat>', '<built-in method posix.open>'):
        selected.append(dict(source=filename.replace(str(ROOT) + '/', ''), line=line, function=name, primitive_calls=primitive, calls=calls, own_seconds=own, cumulative_seconds=cumulative))
selected.sort(key=lambda x: x['cumulative_seconds'], reverse=True)
assert ref(TASKDIR / 'task.json') == before
assert ref(implementation['path']) == implementation
out = dict(kind='bounded_read_only_guard_diagnosis', at=datetime.datetime.now(datetime.timezone.utc).isoformat(), task=before, task_revision=1343, guard_implementation=implementation, preserved_B_spec=ref(BASE / 'corpus-B-round4-reads-retry1-spec.json'), selected_B_argument_paths=candidate_paths, actual_successful_comparisons=comparisons, snapshot=dict(calls=1, targets=['Tasks'], task_store=True, returned_entries=len(snapshot), digest=guards.digest(snapshot), elapsed_profiled_seconds=elapsed, selected_function_measurements=selected[:24]), canonical_writes=0, actual_B_attempts=0, worker_wakes=0, limitation='Profiled snapshot elapsed includes profiler overhead; it is not a whole Decision timing or proof of remaining margin. Successful actual resume guard durations are separately attributed. No candidate/private body emitted, guard modified, coverage dropped, timeout raised or acceptance decision reused.', conclusion='B selected no additional explicit source paths compared with the actual successful same-owner resume calls. The enabled decision retains full initial and recheck Task/context snapshots under one5s deadline. Current successful decisions4.7605/4.6413s establish recent operation with limited margin; previous5.0088/5.1147s refusals remain real. This comparison does not identify transient load as the proven cause or guarantee a future append. Future normal owner events must pass their own unchanged guard and exact owner eligibility.')
path = BASE / 'guard-r1343-read-only-diagnosis.json'
with path.open('x') as handle:
    json.dump(out, handle, indent=2); handle.write('\n')
print(json.dumps(dict(result=ref(path), snapshot_entries=len(snapshot), profiled_seconds=elapsed, selected_B_argument_paths=candidate_paths, successful_comparison_seconds=[x['actual_guard_seconds'] for x in comparisons], top_functions=selected[:10], task_unchanged=ref(TASKDIR / 'task.json') == before, canonical_writes=0, B_attempts=0)), flush=True)
