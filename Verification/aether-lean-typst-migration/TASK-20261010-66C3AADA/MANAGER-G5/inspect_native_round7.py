"""Inspect terminal exact original007/008 correction without native reruns."""
from team import *

w = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE/'
rr = ref(w + 'result-round7.json')
assert rr['sha256'] == '8526000092789f74273c9e9be875b62940f3de6d4654ec7d1c3ec70489130d2d'
r = json.loads((ROOT / rr['path']).read_text())
def refs(x):
    if isinstance(x, dict):
        if set(x) == {'path', 'sha256'}:
            yield x
        else:
            for y in x.values(): yield from refs(y)
    elif isinstance(x, list):
        for y in x: yield from refs(y)
def check(x):
    assert ref(x['path']) == x, x['path']
direct = {x['path']: x for x in refs(r)}
for x in direct.values(): check(x)
p = json.loads((ROOT / r['preservation']['path']).read_text())
for x in p['unchanged']: check(x)
for x in p['changed_live_preimages']:
    check(x['current']); check(x['exact_preimage'])
    assert x['read_sha256'] == x['exact_preimage']['sha256']
for x in p['frozen_profiles']: check(x)
assert set(x['path'] for x in p['frozen_profiles']) == set(str(x.relative_to(ROOT)) for x in (ROOT / 'control_records/physics/native-profiles').glob('*.json'))
stage = json.loads((BASE / 'native-round7-staged-manager-inspection.json').read_text())
manifest = json.loads((ROOT / stage['manifest']['path']).read_text())
for x in manifest['changes']:
    assert ref(x['live_path'])['sha256'] == x['candidate']['sha256']
assert r['changes'] == json.loads((ROOT / (w + 'round7-adoption.json')).read_text())['live']
assert r['test_count'] == 20
focused = json.loads((ROOT / r['test_applicability']['path']).read_text())
current = json.loads((ROOT / (w + 'round7-current-result.json')).read_text())
assert current['status'] == 'passed' and current['pure_native_calls'] == 0
assert current['old_exporter_qualification_rejection'] == 'changed_reference:aether-flow-ontology/lean/Tools/Export.lean'
assert current['qualification_only_proof_rejection'] == 'formal_probe_export_not_proof'
iq = json.loads((ROOT / current['import_qualification']['path']).read_text())
assert iq['exporter'] == ref('aether-flow-ontology/lean/Tools/Export.lean')
observations = []
for x in [current[k] for k in ['proof_compile', 'template_compile', 'actual_export', 'trusted_export', 'replay']] + [iq['export_run']]:
    check(x); execution = json.loads((ROOT / x['path']).read_text())
    check(execution['observation']); run = json.loads((ROOT / execution['observation']['path']).read_text())
    assert execution['qualification'] is None
    assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal']
    assert not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
    observations.append({'execution': x, 'observation': execution['observation'], 'phase': execution['phase'],
        'elapsed_seconds': run['elapsed_seconds'], 'qualification': None})
for expected, key in [('compilation', 'R5_import_compilation'), ('control_run', 'R5_import_control'), ('replay_run', 'R5_import_replay')]:
    assert iq[expected] == current['reuse'][key]; check(iq[expected])
assert [x['requirement'] for x in r['criteria']] == state()['orchestration']['subtasks']['NATIVE-TRUST']['baseline']['criteria']
inspection = ref(save('native-round7-inspection.json', {
    'status': 'passed', 'result': rr, 'exact_changes': r['changes'],
    'direct_refs_checked': len(direct), 'direct_bytes_checked': sum((ROOT / x).stat().st_size for x in direct),
    'unchanged_preserved_refs_checked': len(p['unchanged']), 'protected_profiles': len(p['frozen_profiles']),
    'exact_preimages': [x['exact_preimage'] for x in p['changed_live_preimages']],
    'staged_source_review': ref(str((BASE / 'native-round7-staged-manager-inspection.json').relative_to(ROOT))),
    'exact_adoption_release': ref(str((BASE / 'native-round7-adoption-release.json').relative_to(ROOT))),
    'current_observations': observations, 'current_result': ref(w + 'round7-current-result.json'),
    'import_qualification': r['import_qualification'], 'test_applicability': r['test_applicability'],
    'guide': r['producer_documentation'],
    'findings': [
        'Complete final result/guide/source diff/test and check harnesses read. Adopted bytes equal independently reviewed candidates; unchanged _compare_environment retains explicit absence and protected semantics; Name/Expr/Level trees preserved.',
        'Twenty exact-source focused tests retained; genuine current producer records use no descriptor substitution. Eight synthetic helpers have distinct exact structures, complete closure/empty axioms, frozen missing and identical selected True type; fresh R7 replay passes.',
        'Root independently reopened current compilation/import qualification/actual and trusted exports, unchanged comparison and replay with NativeSession.run forbidden: exit0, zero native calls. Manager directly reopened exact records and terminal observations; no duplicate native or fixture test.',
        'New exporter-bound import qualification retains only exact current-validator-supported R5 compiler/control/replay. Old exporter-bound qualification and qualification-only proof use reject. Qualification=None engineering is not independent scientific acceptance.',
        'Original011 implementation files and R5 OS/PDF/native profiles are unchanged; its verified delivery correction can be revalidated after this dependency. Proper independent target owner must refresh exporter/adapter-bound graph before all original009 participants receive current frozen inputs.'],
    'required_next': 'Record bounded original007/008 verification and current board dispositions, restore affected dependency tracking without native reruns, then same independent target owner refresh and full original009 team.',
    'native_commands_launched_by_manager': False, 'limits': r['limits']}))
print(json.dumps({'inspection': inspection, 'direct_refs': len(direct), 'preserved': len(p['unchanged']), 'observations': len(observations)}), flush=True)
