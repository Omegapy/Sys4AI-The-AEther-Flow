"""Conditional common packet only, after genuine stopped R11 target verification."""
from team import *
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner


def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2); f.write('\n')
    return ref(p)


def main():
    assert len(sys.argv) == 3, 'Actual approved adoption path and SHA256 required.'
    adoption_ref = ref(sys.argv[1])
    assert adoption_ref['sha256'] == sys.argv[2]
    assert (ROOT / adoption_ref['path']).parent == BASE
    adoption = json.loads((ROOT / adoption_ref['path']).read_bytes())
    s = state(); task_before = ref(TASKDIR / 'task.json'); o = s['orchestration']
    assert o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
    old = o['subtasks']['PROJECTOR']; target = o['subtasks']['PROJECTOR-TARGETS']
    assert old['round'] == 8 and old['baseline']['category'] == 'extra-complex'
    assert len(old['baseline']['slots']) == 6 and len(old['baseline']['criteria']) == 3
    assert target['round'] == 11 and o['assignments']['G5-PROJECTOR-TARGETS']['state'] == 'completed'
    assert all(o['assignments']['G5-PROJECTOR-' + a]['state'] == 'completed' for a in ('A','B','RA','RB','SEN','IMPL'))
    expected = {'PROJECTOR-TARGETS':'G5-RESULT-PROJECTOR-TARGETS-R11',
                'NATIVE-TRUST':'G5-RESULT-NATIVE-R13', 'RUNTIME':'G5-RESULT-RUNTIME-R8',
                'PUBLICATION-INPUTS':'G5-RESULT-PUBLICATION-INPUTS-R7',
                'NATIVE-DELIVERY':'G5-RESULT-NATIVE-DELIVERY-R10', 'DELIVERY-CHECK':'G5-RESULT-DELIVERY-CHECK-R7'}
    verifications = {}
    for sid in dict.fromkeys([*old['baseline']['dependencies'], *expected]):
        v = owner.verified_current(o, sid, s, ROOT, TASKDIR)
        if sid in expected: assert v['result_id'] == expected[sid], sid
        verifications[sid] = v
    assert adoption_ref in verifications['PROJECTOR-TARGETS']['inspection']
    assert adoption['owner']['binding']['actor'] == '/root/migration_manager_g5'
    assert adoption['owner']['binding']['assignment'] == 'MANAGER-G5' and adoption['native_calls'] == 0
    assert adoption['trusted_closure_refs'] == len(adoption['trusted_closure']) > 0
    assert {'G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-IMPL'} <= set(adoption['actual_current_grants'])
    assert all(k.startswith('G5-PROJECTOR-') and k != 'G5-PROJECTOR-TARGETS' for k in adoption['actual_current_grants'])
    for aid, grants in adoption['actual_current_grants'].items(): assert grants == o['assignments'][aid]['fit']['writes']
    for key in ('trust_review','axiom_policy','frozen_target','target_approval','environment','native_inventory','manager_inspection'):
        assert ref(adoption[key]['path']) == adoption[key]
    t = json.loads((ROOT/adoption['frozen_target']['path']).read_bytes())
    ap = json.loads((ROOT/adoption['target_approval']['path']).read_bytes())
    assert ap['target'] == adoption['frozen_target'] and ap['decision'] == 'approved'
    assert t['trust_policy'] == adoption['axiom_policy']
    prior_refs = [r for r in old['baseline']['inputs'] if r['path'].endswith('/inputs-G5-PROJECTOR-round8.json')]
    assert len(prior_refs) == 1 and ref(prior_refs[0]['path']) == prior_refs[0]
    prior = json.loads((ROOT/prior_refs[0]['path']).read_bytes())
    previous_ref = prior['target_adoption']; assert ref(previous_ref['path']) == previous_ref
    previous = json.loads((ROOT/previous_ref['path']).read_bytes())
    plan_path = ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
    plan_before = ref(plan_path); plan = json.loads(plan_path.read_bytes())
    assert plan['status'] == 'in_progress' and len(plan['requirements']) == 33 and len(plan['tasks']) == 34
    units = {u['task_id']:u for u in plan['tasks']}
    assert units['TASK-015']['status'] == 'in_progress'
    assert units['TASK-009']['acceptance_criteria'] == old['baseline']['criteria'] == prior['original_unit']['acceptance_criteria']
    replacements = {}
    for before, after in [('G5-NATIVE-R12-RESULT','G5-NATIVE-R13-RESULT'),
                          ('G5-NATIVE-DELIVERY-R9-RESULT','G5-NATIVE-DELIVERY-R10-RESULT'),
                          ('G5-DELIVERY-CHECK-R6-RESULT','G5-DELIVERY-CHECK-R7-RESULT')]:
        replacements[artifact_ref(before)['path']] = artifact_ref(after)
    for key in ('trust_review','axiom_policy','frozen_target','target_approval','environment','native_inventory',
                'shared_compile','trusted_template_export','question','source_model','admissibility','witness_source','witness_compile','witness_replay'):
        replacements[previous[key]['path']] = adoption[key]
    replacements['tools/physics/formal_check.py'] = ref('tools/physics/formal_check.py')
    instruction_ref = ref(BASE/'projector-reader-round9-conditional-instructions.md')
    assert instruction_ref['sha256'] == '9c279a3629375053c14bcfb0bf3c0ca8f7c0effd93cc48e54664ce943997cabd'
    replacements[str((BASE/'projector-team-instructions-round8.md').relative_to(ROOT))] = instruction_ref
    paths = {r['path'] for r in prior['selected_inputs']}
    assert set(replacements) <= paths, set(replacements) - paths
    selected = [replacements.get(r['path'], r) for r in prior['selected_inputs']]
    assert len(selected) == len(prior['selected_inputs']) == len({r['path'] for r in selected})
    for r in selected: assert ref(r['path']) == r, r
    dispositions = [{'predecessor':a, 'selected':b, 'disposition':'unchanged_exact' if a == b else 'affected_successor',
                     'scope':'Exact reference applicability; no native/public invocation inferred.'}
                    for a,b in zip(prior['selected_inputs'],selected)]
    packet = keep('inputs-G5-PROJECTOR-round9.json', dict(original_unit=copy.deepcopy(units['TASK-009']),
        selected_inputs=selected, target_approval=adoption['target_approval'], frozen_target=adoption['frozen_target'],
        target_adoption=adoption_ref, current_prerequisite_verifications=verifications,
        instructions=(ROOT/instruction_ref['path']).read_text(), instructions_ref=instruction_ref,
        prior_packet=prior_refs[0], prior_target_adoption=previous_ref, input_dispositions=dispositions,
        observed_plan=plan_before, observed_task=task_before,
        scope='Adapter-only current-round renewal; same six functions/three criteria, exact unchanged mathematics and applicable native/page history. Current public scientific/formal and causal-negative gates remain. Full33/34/ninepaper scope.',
        history='No new initial-independent-context claim. Existing exposure disclosures remain attributable. Only own prior proposal enters each solver additional context.',
        lease='Observed Task/Plan refs are construction provenance only; actual current assignment/admission/new release remains required.'))
    baseline = copy.deepcopy(old['baseline'])
    baseline['inputs'] = [packet if r == prior_refs[0] else r for r in baseline['inputs']]
    assert {k:v for k,v in baseline.items() if k != 'inputs'} == {k:v for k,v in old['baseline'].items() if k != 'inputs'}
    assert ref(TASKDIR/'task.json') == task_before and ref(plan_path) == plan_before
    prepared = keep('projector-team-round9-definition-prepared.json', dict(packet=packet, baseline=baseline,
        target_adoption=adoption_ref, prior_baseline=old['digest'], source_count=len(selected),
        task=task_before, plan=plan_before, canonical_mutations=0, native_dispatches=0))
    request = keep('projector-team-round9-definition-request.json', dict(label='projector-reader-round9-definition', kind='subtask.revise',
        data=dict(subtask_id='PROJECTOR', baseline=baseline, reason='Genuine current reader-dependent target and engineering prerequisites verified; renew affected evidence through original six functions without changed mathematics or automatic native replay.'),
        summary='Bind original complete projector round9 to verified reader-dependent targets and unchanged qualified runtime.',
        evidence=[prepared['path']+' SHA256 '+prepared['sha256']],
        current_summary='Original015 remains active; affected projector scientific/public acceptance and downstream current delivery still due. All33/34/ninepapers retained.',
        next_step='Missing-only definition, same stopped original solver input-before-wake/current read/admission/release sequence; preserve complete-set and mapped first-assessment barriers.'))
    print(json.dumps(dict(prepared=prepared, request=request, packet=packet)), flush=True)


if __name__ == '__main__': main()
