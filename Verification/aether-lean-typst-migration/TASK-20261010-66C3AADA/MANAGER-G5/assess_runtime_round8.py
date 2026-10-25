"""Attribute five exact material targets to the genuine current runtime verification."""
from team import *
import time
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2); stream.write('\n')
    return ref(path)

s = state()
assert s['revision'] == 1235 and s['orchestration']['writer'] == '/root/migration_manager_g5'
verified = owner.verified_current(s['orchestration'], 'RUNTIME', s, ROOT, TASKDIR)
assert verified['round'] == 8 and verified['result_id'] == 'G5-RESULT-RUNTIME-R8'
assert s['orchestration']['assignments']['G5-RUNTIME']['state'] == 'completed'
inspection_path = BASE / 'runtime-four-module-adoption-r8-final-manager-inspection.json'
inspection = json.loads(inspection_path.read_bytes())
assert ref(inspection_path)['sha256'] == '90a288ff7055f6b4d666256901d4a199a0f80a7a634c53f5c326a7154d9210d6'
rows = inspection['material_target_dispositions']
assert len(rows) == 5
reasons = [
    'The exact R7 staged handoff was installed by its same R8 owner: all4410 cache additions,69 records and87 directories match the accepted finite publisher data; the original67909 files and74 richer traces were preserved, and the pointer changed only to the selected four-module successor. Actual publisher, installed inspection and separate four-import compatibility support current RUNTIME R8 verification. Staging alone was not treated as installation.',
    'The exact current adoption manifest was separately released under actual Task1230 admission and its closed grant. The genuine publisher completed with child exit0, coherent committed journal, exact4410/69 outcome, preserved immutable inputs/current authority and actual outer exit0. The manifest is addressed by this observed execution and current verification, not by source review alone.',
    'The exact adoption policy retained the proved4569-destination set and was the actual policy used by the successful bounded publisher. The verified journal/path state and live pointer/record comparison establish the selected transaction outcome. No broad write grant, qualification claim or future timing/headroom guarantee follows from that outcome.',
    'The exact compatibility manifest was separately released after adoption. The pinned offline Lean invocation imported all four selected roots, exited0 with the child joined and group empty, and preserved the53313 dependency rows plus9 explicit support files and the snapshot bytes. This addresses runtime availability under its unchanged limits; scientific proof/export/confinement qualification remains with later distinct owners.',
    'The immutable final handoff and bounded leaf support all three original runtime criteria under actual current canonical RUNTIME R8 verification. Manager inspected246 selected references with zero mismatches and observed the actual final writer exit0 and same native completion. Affected native/PDF/target/scientific owners, the original solver complete export and every later plan unit remain explicit; the human-authorized2000000000 ceiling is preserved.',
]
assessments = []
for row, reason in zip(rows, reasons):
    assert row['owner'] == 'MANAGER-G5'
    assert ref(ROOT / row['source']['path']) == row['source']
    assert ref(ROOT / row['target']['path']) == row['target']
    evidence = [{key: entry[key] for key in ('path', 'sha256')} for entry in row['evidence']]
    evidence.append(ref(inspection_path))
    for entry in evidence:
        assert ref(ROOT / entry['path']) == entry
    assessments.append(dict(message_id=row['message_id'], target=row['target'],
        disposition='addressed', owner='MANAGER-G5', decision_kind='verification',
        decision_id='RUNTIME', evidence=evidence, reason=reason))
payload = keep('runtime-r8-current-material-assessment-payload.json', dict(subtask='RUNTIME', assessments=assessments))
policy = artifact_ref('G5-POLICY-RUNTIME')
argv = [PYTHON, '-B', '.agents/skills/collaborate/scripts/collaborate.py', '--project-root', str(ROOT),
        '--task-path', str((TASKDIR / 'task.json').relative_to(ROOT)), '--assignment', 'MANAGER-G5',
        '--actor', '/root/migration_manager_g5', '--execution', 'EXEC-LEAN-TYPST-20261010',
        '--generation', '5', '--policy-path', policy['path'], '--policy-sha256', policy['sha256'],
        'assess', '--payload-file', payload['path']]
start = time.monotonic()
result = subprocess.run(argv, capture_output=True, text=True)
receipt = keep('runtime-r8-current-material-assessment-execution.json', dict(argv=argv,
    returncode=result.returncode, seconds=time.monotonic()-start, stdout=result.stdout, stderr=result.stderr))
assert result.returncode == 0, receipt
value = json.loads(result.stdout)
assert value['eligible'] is True and value['pending'] == [] and value['assessments'] == assessments
assert state()['revision'] == 1235
output = keep('runtime-r8-current-material-assessment.json', value)
print(json.dumps(dict(status='all_five_material_targets_addressed_current', assessment=output,
    execution=receipt, canonical_mutations=0)), flush=True)
