"""Finite manager inspection of the actual sealed adoption handoff; no validators rerun."""
from operate import *
import datetime

Q = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE/reader-adoption-r9')

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for data in iter(lambda: stream.read(1 << 20), b''):
            h.update(data)
    return h.hexdigest()

def read(name):
    return json.loads((Q / name).read_bytes())

if __name__ == '__main__':
    expected_result, terminal_path = sys.argv[1:]
    assert digest(Q / 'result.json') == expected_result
    terminal = json.loads((ROOT / terminal_path).read_bytes())
    assert terminal['actual_native_completed'] and terminal['final_writer']['exit_code'] == 0
    s = state()
    st = s['orchestration']['subtasks']['NATIVE-TRUST']
    assert st['round'] == 9 and st['digest'] == 'c19ee0900b9a7156034905d6bc8f720154da2af52557048399a00753cc823cf6'
    result, leaf = read('result.json'), read('result-leaf.json')
    assert result['round'] == 9 and result['native_id'] == '/root/migration_manager_g5/native_trust'
    assert [x['requirement'] for x in result['criteria']] == st['baseline']['criteria']
    assert not result['native_calls'] and not result['native_handles_remaining'] and not result['test_or_inspection_handles_remaining']
    assert not result['canonical_task_or_plan_mutations'] and not result['profiles_or_scientific_sources_changed']
    expected = {'tools/physics/formal_check.py': 'fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe',
                'tests/physics/test_formal_reader_reuse.py': '4bcbb985f389294358ef3f2c7d93d5e83f1a290fff6271ebb37b1bab667bf5b1'}
    assert {r['path']: r['sha256'] for r in result['changes']} == expected
    assert digest(Q / 'preimage-formal_check.py') == '34f63a46886099fe572bedbbcc61271169c2aff4024fdf3ab67ba552a075146c'
    for path, checksum in expected.items():
        assert digest(ROOT / path) == checksum
    commands = {mode: read(mode + '-execution.json') for mode in ['installed', 'qualification', 'positive', 'incomplete', 'changed']}
    assert all(row['returncode'] == 0 and not row['timed_out'] for row in commands.values())
    assert json.loads(commands['installed']['stdout'])['tests'] == 7
    qualification, positive, incomplete, changed = [read(mode + '-result.json') for mode in ['qualification', 'positive', 'incomplete', 'changed']]
    for row in [qualification, positive, incomplete, changed]:
        assert row['status'] == 'passed' and row['native_calls'] == 0
    assert qualification['observed_stale_gate'] == 'changed_reference:tools/physics/formal_check.py'
    assert qualification['retained_boundary_rows'] == 8 and qualification['retained_import_phases'] == 4
    assert len(positive['reads']) == 4
    assert [row['declaration_parses'] for row in positive['reads']] == [6667, 6658, 0, 0]
    assert all(row['execution_checks'] == 4 and row['formal_reference_checks'] == 114 for row in positive['reads'])
    assert positive['structural_comparison_error'] is None and positive['axioms_allowed']
    assert all(all(row.values()) for row in positive['type_comparison'].values())
    assert incomplete['structural_comparison_error'] is None and not incomplete['axioms_allowed']
    assert incomplete['forbidden_axioms'] == ['sorryAx']
    assert changed['structural_comparison_error'] == 'formal_dependency_semantics_changed'
    assert changed['axioms_allowed'] and not changed['forbidden_axioms']
    differences = [name for name, row in changed['type_comparison'].items() if not row['expression_matches']]
    assert differences == ['AEtherFlow.GRBenchmark.restProjector_idempotent']
    refs = {}
    def collect(value):
        if isinstance(value, dict):
            if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
                refs[(value['path'], value['sha256'])] = {'path': value['path'], 'sha256': value['sha256']}
            for item in value.values():
                collect(item)
        elif isinstance(value, list):
            for item in value:
                collect(item)
    for name in ['result.json', 'result-leaf.json', 'preservation.json', 'direct-reference-check.json',
                 'adoption-result.json', 'adoption-intent.json', 'adoption-step-1.json', 'adoption-step-2.json',
                 'qualification-result.json', 'positive-result.json', 'incomplete-result.json', 'changed-result.json']:
        collect(read(name))
    total = 0
    for row in refs.values():
        path = ROOT / row['path']
        assert digest(path) == row['sha256'], row
        total += path.stat().st_size
    preservation = read('preservation.json')
    assert len(preservation['all_existing_native_profiles']) == 20
    assert preservation['status'] == 'passed'
    assert leaf['result'] == ref(Q / 'result.json')
    assert (Q / 'result-leaf.json').stat().st_size <= 2000
    final = read('final-checkpoint.json')
    assert final['remaining'] == final['unread_peer'] == 0 and final['same_visible_sources_as_start']
    assert all(row['returncode'] == 0 for row in final['pages'])
    inspected = {'status': 'passed_for_exact_adoption_and_affected_engineering_scope',
        'at': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'result': ref(Q / 'result.json'),
        'leaf': ref(Q / 'result-leaf.json'), 'terminal': ref(ROOT / terminal_path),
        'references': list(refs.values()), 'reference_count': len(refs), 'reference_bytes': total,
        'criteria': result['criteria'], 'changes': result['changes'], 'metrics': result['raw_metrics'],
        'semantic_outcomes': result['semantic_outcomes'], 'qualification': result['genuine_qualification_applicability'],
        'inspection': 'Full actual adoption driver/intent/steps, installed loader/result, complete genuine pure reader driver, qualification/positive/negative results and command records, finalizer and sealed handoff read. Exact stage02 source/diff and failed stage01 retained in prior manager/root technical reviews. No competing native or full formal validator was run by the manager.',
        'preservation': result['preservation'], 'collaboration': result['collaboration'],
        'scope': 'Six original Native engineering criteria only. Current whole-adapter environment rejection remains effective. Genuine originating-owner environment/target/approval, original proof team, pilot and corpus-link refresh remain mandatory; no current full scientific acceptance or end-to-end timing inferred.',
        'failure_history': result['failure_history'], 'original_scope': {'requirements': 33, 'units': 34, 'papers': 9}}
    output = BASE / 'native-reader-r9-manager-inspection.json'
    with output.open('x') as handle:
        json.dump(inspected, handle, indent=2)
        handle.write('\n')
    print(json.dumps({'inspection': ref(output), 'references': len(refs), 'bytes': total}), flush=True)
