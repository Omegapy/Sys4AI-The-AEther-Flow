"""Prepare exact current originating-team inputs; canonical writes stay separate."""
from team import *

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

mode = sys.argv[1]
s = state()
o = s['orchestration']
old = o['subtasks']['PROJECTOR']
assert o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5'
actors = ['G5-PROJECTOR-' + x for x in ('A', 'B', 'RA', 'RB', 'SEN', 'IMPL')]
assert all(o['assignments'][a]['state'] == 'completed' for a in actors)
for dep in old['baseline']['dependencies']:
    owner.verified_current(o, dep, s, ROOT, TASKDIR)
for sid, rid in [('NATIVE-TRUST', 'G5-RESULT-NATIVE-R9'), ('PROJECTOR-TARGETS', 'G5-RESULT-PROJECTOR-TARGETS-R8'), ('NATIVE-DELIVERY', 'G5-RESULT-NATIVE-DELIVERY-R7'), ('DELIVERY-CHECK', 'G5-RESULT-DELIVERY-CHECK-R4')]:
    assert owner.verified_current(o, sid, s, ROOT, TASKDIR)['result_id'] == rid
plan = json.loads((ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_bytes())
unit = next(x for x in plan['tasks'] if x['task_id'] == 'TASK-009')
assert plan['status'] == 'in_progress' and unit['status'] == 'in_progress'
assert unit['acceptance_criteria'] == old['baseline']['criteria']

def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)

if mode == 'prepare':
    assert old['round'] == 5 and old['verified'][-1]['result_id'] == 'G5-RESULT-PROJECTOR-R5'
    prior = json.loads((BASE / 'inputs-G5-PROJECTOR-round5.json').read_bytes())
    adoption = json.loads((BASE / 'projector-target-adoption-reader-r8.json').read_bytes())
    old_adoption = json.loads((BASE / 'projector-target-adoption-round7.json').read_bytes())
    replacements = {}
    for before, after in [('G5-NATIVE-R8-RESULT', 'G5-NATIVE-R9-RESULT'), ('G5-NATIVE-DELIVERY-R6-RESULT', 'G5-NATIVE-DELIVERY-R7-RESULT'), ('G5-DELIVERY-CHECK-R3-RESULT', 'G5-DELIVERY-CHECK-R4-RESULT')]:
        replacements[artifact_ref(before)['path']] = artifact_ref(after)
    for key in ('trust_review', 'axiom_policy', 'frozen_target', 'target_approval', 'environment', 'native_inventory'):
        replacements[old_adoption[key]['path']] = adoption[key]
    replacements['tools/physics/formal_check.py'] = ref('tools/physics/formal_check.py')
    replacements[str((BASE / 'projector-team-instructions-round5.md').relative_to(ROOT))] = ref(BASE / 'projector-team-instructions-round6.md')
    assert set(replacements) <= {r['path'] for r in prior['selected_inputs']}
    selected = [replacements.get(r['path'], r) for r in prior['selected_inputs']]
    assert len(selected) == 51 and len({r['path'] for r in selected}) == 51
    for r in selected:
        assert ref(r['path']) == r, r
    original_unit = copy.deepcopy(prior['original_unit'])
    assert original_unit['acceptance_criteria'] == unit['acceptance_criteria']
    original_unit.update(dependencies=unit['dependencies'], phase_id=unit['phase_id'], pause_reason=None, status='in_progress')
    packet = keep('inputs-G5-PROJECTOR-round6.json', {
        'original_unit': original_unit, 'selected_inputs': selected,
        'target_approval': adoption['target_approval'], 'frozen_target': adoption['frozen_target'],
        'instructions': (BASE / 'projector-team-instructions-round6.md').read_text(),
        'scope': 'All original TASK-009 criteria and six distinct originating roles remain. Current Native R9 adapter and Target R8 approval successors, Delivery R7 and distinct Consumer R4 replace only affected exact inputs. Mathematics, source model, type trees, qualified native operations and resource limits remain unchanged.',
        'history': 'Original R5 completion and earlier actual proof/negative/restoration/resource observations remain attributable history. Same-originator current-version refresh, not new independent initial passes. Each solver receives only its own prior candidate as additional proposal context; historical Director timing remains preserved for later reviewer/senior disposition.'
    })
    baseline = copy.deepcopy(old['baseline'])
    prior_packet = str((BASE / 'inputs-G5-PROJECTOR-round5.json').relative_to(ROOT))
    assert sum(r['path'] == prior_packet for r in baseline['inputs']) == 1
    baseline['inputs'] = [packet if r['path'] == prior_packet else r for r in baseline['inputs']]
    assert baseline['category'] == 'extra-complex' and len(baseline['slots']) == 6
    prepared = keep('projector-team-round6-definition-prepared.json', {'prior_task': ref(TASKDIR / 'task.json'), 'packet': packet, 'baseline': baseline, 'plan_revision': plan['revision'], 'source_count': len(selected), 'replacements': replacements})
    request = keep('projector-team-round6-definition-request.json', {
        'label': 'projector-round6-definition-oct18', 'kind': 'subtask.revise',
        'data': {'subtask_id': 'PROJECTOR', 'baseline': baseline, 'reason': 'Genuine Native R9, target R8 and delivery/consumer current evidence verified. Preserve all six original roles and all three criteria while rebinding the changed whole-adapter environment/target/review/formal chain; exact science and actual native history remain unchanged.'},
        'summary': 'Rebind the original complete PROJECTOR team to exact current reader and target inputs.',
        'evidence': ['All 51 selected inputs rehashed; original criteria, category, six slots and write/protected scopes retained. All dependency verifications current and prior owners canonically completed. Actual native roster/settings and material input receipts remain required before wake.'],
        'current_summary': 'Original delivery dependencies are current. The full originating proof team now requires current adapter-bound typed evidence and authentic reviews before later pilot and corpus refresh.',
        'next_step': 'Create exact same-owner solver contracts, observe current native/settings/capacity, send material inputs, commit bindings and only then wake the same solvers.'
    })
    print(json.dumps({'prepared': prepared, 'request': request, 'packet': packet}), flush=True)
elif mode == 'contracts':
    assert old['round'] == 6
    prepared = json.loads((BASE / 'projector-team-round6-definition-prepared.json').read_bytes())
    assert old['baseline'] == prepared['baseline']
    catalog = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', str(ROOT), 'list', '--format', 'json'], text=True))
    catalog_ref = keep('catalog-projector-round6.json', catalog)
    instructions = (BASE / 'projector-team-instructions-round6.md').read_text()
    for aid in ('G5-PROJECTOR-A', 'G5-PROJECTOR-B'):
        a = o['assignments'][aid]
        r = next(x for x in catalog['valid_roles'] if x['name'] == a['role']['name'])
        assert r['agents_sha256'] == a['role']['agents_sha256'] and r['role_sha256'] == a['role']['role_sha256']
        role = copy.deepcopy(a['role']); role['catalog'] = catalog_ref
        contract = json.loads((BASE / ('contract-' + aid + '-round5.json')).read_bytes())
        own_prior = artifact_ref(aid + '-R5-CANDIDATE')
        assert ref(own_prior['path']) == own_prior
        contract.update(role=role, baseline=baseline_ref('PROJECTOR'), inputs=old['baseline']['inputs'], additional_context=[own_prior], deliverable='Complete candidate-round6.json with unchanged own Lean source/argument, necessary genuine current typed successors and pure formal applicability, current context-sufficient draft and all original criteria with later owner gates explicit.', instructions=instructions + '\nFunction boundary: same originating solver; only its own prior candidate is additional proposal context. Preserve source bytes and prepare exact current typed evidence within the existing root. No other current candidate/verdict reads, new native formal operation, new qualification or source change without a concrete affected gate reported to the manager. Read acknowledgement, committed reads, checkpoints and explicit release precede substantive work.\n')
        cp = keep('contract-' + aid + '-round6.json', contract)
        fit = copy.deepcopy(a['fit'])
        fit['deliverable'] = contract['deliverable']
        fit['stop'] = 'Complete exact current own proposal/evidence/draft handoff or preserved concrete current gate. No repeated unchanged formal campaign.'
        pending = keep('inputs-handoff-' + aid + '-round6-pending.json', {'assignment_id': aid, 'role': role, 'fit': fit, 'runtime': copy.deepcopy(a['runtime']), 'context': [baseline_ref('PROJECTOR'), *old['baseline']['inputs'], own_prior, cp], 'reason': 'Same originating solver and unchanged science; current whole-adapter target, typed evidence and delivery inputs require a genuine material rebind. Actual current native/settings/capacity evidence and sent receipt must be supplied before commit.'})
        print(json.dumps({'assignment': aid, 'contract': cp, 'pending': pending, 'packet': prepared['packet'], 'baseline': baseline_ref('PROJECTOR')}), flush=True)
else:
    raise SystemExit('Unknown finite preparation mode')
