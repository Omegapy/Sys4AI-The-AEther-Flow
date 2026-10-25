"""Commit only the three reviewed existing-owner successor definitions."""
from operate import *

if __name__ == '__main__':
    assert state()['revision'] == 896
    plan = json.loads((ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_bytes())
    assert plan['revision'] == 275
    choices = [('targets-reader-r8', 'PROJECTOR-TARGETS', 'projector-targets-reader-r8-prepared.json'),
               ('delivery-reader-r7', 'NATIVE-DELIVERY', 'G5-NATIVE-DELIVERY-reader-r7-prepared.json'),
               ('consumer-reader-r4', 'DELIVERY-CHECK', 'G5-DELIVERY-CHECK-reader-r4-prepared.json')]
    for label, sid, filename in choices:
        prepared = json.loads((BASE / filename).read_bytes())
        request = dict(label='definition-' + label, kind='subtask.revise',
            data=dict(subtask_id=sid, baseline=prepared['baseline'],
                      reason='Genuine current Native round 9 verification changes the dependency binding. Preserve the same original owner, category, criteria and exact protected evidence; refresh only affected pure applicability or typed environment references.'),
            summary='Rebind the existing ' + sid + ' definition to the verified reader correction and its exact current input packet.',
            evidence=['Native R9 verified at Task 896; exact contract ' + prepared['contract']['path'] + ' SHA256 ' + prepared['contract']['sha256'],
                      'Fresh role/settings/source preflight 6082f28b496f6652fbcfc55615fbb363ffcba442e9199a53961e959556cda91b; all original criteria and own-root-only write grants preserved.'],
            current_summary='Original unit 008 engineering is complete; current target and original unit 011 delivery applicability are being refreshed before the remaining scientific chain. All 33 requirements, 34 units and nine papers remain in scope.',
            next_step='Commit exact material inputs before waking the same owner, then require actual reads and collaboration checkpoints before release.')
        path = BASE / ('reader-refresh-' + label + '-definition-request.json')
        with path.open('x') as handle:
            json.dump(request, handle, indent=2)
            handle.write('\n')
        result = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'), str(path.relative_to(ROOT))], capture_output=True, text=True)
        print(result.stdout, result.stderr, flush=True)
        assert result.returncode == 0, (result.stdout, result.stderr)
