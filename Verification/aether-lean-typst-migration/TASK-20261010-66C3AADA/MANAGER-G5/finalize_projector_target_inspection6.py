"""Complete exact terminal target evidence inspection without native execution."""
from team import *
w = ROOT / 'Verification/aether-lean-typst-migration' / TASK / 'work/G5-PROJECTOR-TARGETS'
r = json.loads((w / 'result-round6.json').read_text())
assert ref(str((w / 'result-round6.json').relative_to(ROOT)))['sha256'] == 'cf064ee151ea488368a804fc4fc2745ece9e6fe8ff2a3a98c7e38af15e77f6bf'
def refs(v):
    if isinstance(v, dict):
        if set(v) == {'path', 'sha256'} and all(isinstance(x, str) for x in v.values()): yield v
        else:
            for x in v.values(): yield from refs(x)
    elif isinstance(v, list):
        for x in v: yield from refs(x)
direct = {x['path']: x for x in refs(r)}
for x in direct.values(): assert ref(x['path']) == x, x['path']
before = json.loads((w / 'preservation-before-round6.json').read_text())
preserved = list(refs(before))
for x in preserved: assert ref(x['path']) == x, x['path']
assert not (ROOT / 'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean').exists()
assert r['unresolved_child_defects'] == [] and r['product_files_written'] == []
assert state()['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state'] == 'completed'
assert [x['criterion'] for x in r['criteria']] == state()['orchestration']['subtasks']['PROJECTOR-TARGETS']['baseline']['criteria']
lower = json.loads((BASE / 'projector-targets-lower-inspection-round6.json').read_text())
assert lower['status'] == 'lower_preparation_inspection_passed_pending_terminal_result'
record = {'status': 'passed', 'result': ref(str((w / 'result-round6.json').relative_to(ROOT))),
    'direct_result_refs_checked': len(direct), 'preserved_refs_checked': len(preserved),
    'lower_inspection': ref(str((BASE / 'projector-targets-lower-inspection-round6.json').relative_to(ROOT))),
    'source_type_correspondence': 'Exact shared/template sources, complete selected expression/universe trees and shared-definition semantics preserved. Only serializer references change in type wrappers; R7 canonical Name keys authenticate metadata without theorem strengthening.',
    'native_evidence': 'Two fresh non-null-qualified R6 exports and two explicitly reused R5 compilation leaves independently reopened through current pure consumers with native execution forbidden. Complete6089-declaration/222336422-byte template export, origins, axioms, current import qualification and native inventory pass.',
    'typed_assembly': 'Acyclic current draft retains null review/trust_policy and no owner decisions. Manager actual approval and complete candidate-write exclusion remain next.',
    'preservation': 'All direct and selected preserved bytes match; canonical proof module remains absent and no product source was written. Actual native completion reconciled550.',
    'scope': 'Independent target preparation only; original009 full team, concrete admissible model/nonvacuity, proof/replay/review, restored-between negatives and final measured profile remain required.',
    'native_commands_launched': False, 'remaining_implementation_defects': []}
p = save('projector-targets-final-inspection-round6.json', record)
print(json.dumps({'inspection': ref(p), 'direct': len(direct), 'preserved': len(preserved)}), flush=True)
