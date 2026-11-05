"""Conditional preparation only; requires actual target R10 verification/adoption."""
from team import *

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def main():
    # Bind the actual future adoption by caller-supplied exact identity, never a
    # guessed pending target or a successful preparation claim.
    assert len(sys.argv) == 3, 'Provide actual manager adoption path and SHA-256.'
    adoption_ref = ref(sys.argv[1])
    assert adoption_ref['sha256'] == sys.argv[2]
    assert (ROOT/adoption_ref['path']).parent == BASE
    adoption = json.loads((ROOT/adoption_ref['path']).read_bytes())
    s = state(); o = s['orchestration']; old = o['subtasks']['PROJECTOR']
    assert o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
    assert old['round'] == 7 and old['baseline']['category'] == 'extra-complex'
    actors = ['G5-PROJECTOR-' + x for x in ('A','B','RA','RB','SEN','IMPL')]
    assert len(old['baseline']['slots']) == 6 and all(o['assignments'][a]['state'] == 'completed' for a in actors)
    assert o['assignments']['G5-PROJECTOR-TARGETS']['state'] == 'completed'
    assert o['subtasks']['PROJECTOR-TARGETS']['round'] == 10
    expected = {'PROJECTOR-TARGETS':'G5-RESULT-PROJECTOR-TARGETS-R10', 'NATIVE-TRUST':'G5-RESULT-NATIVE-R12',
                'RUNTIME':'G5-RESULT-RUNTIME-R8', 'PUBLICATION-INPUTS':'G5-RESULT-PUBLICATION-INPUTS-R7',
                'NATIVE-DELIVERY':'G5-RESULT-NATIVE-DELIVERY-R9', 'DELIVERY-CHECK':'G5-RESULT-DELIVERY-CHECK-R6'}
    verifications = {}
    for sid in dict.fromkeys([*old['baseline']['dependencies'], *expected]):
        v = owner.verified_current(o, sid, s, ROOT, TASKDIR)
        if sid in expected: assert v['result_id'] == expected[sid], sid
        verifications[sid] = v
    assert adoption_ref in verifications['PROJECTOR-TARGETS']['inspection'], 'Adoption must be bound by actual current target verification.'
    assert adoption['owner']['binding']['actor'] == '/root/migration_manager_g5'
    assert adoption['owner']['binding']['assignment'] == 'MANAGER-G5'
    assert adoption['native_calls'] == 0
    assert adoption['trusted_closure_refs'] == len(adoption['trusted_closure']) > 0
    assert set(adoption['actual_current_grants']) == {'G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-IMPL'}
    for aid, grants in adoption['actual_current_grants'].items(): assert grants == o['assignments'][aid]['fit']['writes']
    for key in ('trust_review','axiom_policy','frozen_target','target_approval','environment','native_inventory','manager_inspection'):
        assert ref(adoption[key]['path']) == adoption[key]
    target = json.loads((ROOT/adoption['frozen_target']['path']).read_bytes())
    approval = json.loads((ROOT/adoption['target_approval']['path']).read_bytes())
    assert approval['target'] == adoption['frozen_target'] and approval['decision'] == 'approved'
    assert target['trust_policy'] == adoption['axiom_policy']
    plan_path = ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
    plan = json.loads(plan_path.read_bytes())
    assert len(plan['tasks']) == 34 and len(plan['requirements']) == 33
    unit = next(t for t in plan['tasks'] if t['task_id'] == 'TASK-009')
    assert plan['status'] == 'in_progress' and unit['status'] == 'in_progress'
    assert unit['acceptance_criteria'] == old['baseline']['criteria']
    prior = json.loads((BASE/'inputs-G5-PROJECTOR-round7.json').read_bytes())
    previous = json.loads((BASE/'projector-target-adoption-runtime-r9.json').read_bytes())
    replacements = {}
    for before, after in [('G5-NATIVE-R10-RESULT','G5-NATIVE-R12-RESULT'), ('G5-RUNTIME-R6-RESULT','G5-RUNTIME-R8-RESULT'),
                          ('G5-PUBLICATION-INPUTS-R6-RESULT','G5-PUBLICATION-INPUTS-R7-RESULT'),
                          ('G5-NATIVE-DELIVERY-R8-RESULT','G5-NATIVE-DELIVERY-R9-RESULT'), ('G5-DELIVERY-CHECK-R5-RESULT','G5-DELIVERY-CHECK-R6-RESULT')]:
        replacements[artifact_ref(before)['path']] = artifact_ref(after)
    for key in ('trust_review','axiom_policy','frozen_target','target_approval','environment','native_inventory',
                'shared_compile','trusted_template_export','question','source_model','admissibility','witness_source','witness_compile','witness_replay'):
        replacements[previous[key]['path']] = adoption[key]
    for path in ('tools/physics/run_confined.py','tools/physics/native_pdf.py','aether-flow-ontology/publication/shared/pins.json'):
        replacements[path] = ref(path)
    work = BASE.parent/'work'
    for before, after in [
        (work/'G5-NATIVE/round10/guide.md', work/'G5-NATIVE/round12/guide.md'),
        (work/'G5-NATIVE/round10/boundary-qualification.json', work/'G5-NATIVE/round12/boundary-qualification.json'),
        (work/'G5-NATIVE/round10/import-qualification.json', work/'G5-NATIVE/round12/import-qualification.json'),
        (work/'G5-NATIVE-DELIVERY/round8/guide.md', work/'G5-NATIVE-DELIVERY/round9/guide.md'),
        (work/'G5-NATIVE-DELIVERY/round8/qualification.json', work/'G5-NATIVE-DELIVERY/round9/qualification.json'),
        (ROOT/'control_records/physics/native-profiles/pilot-calibrated-v1-r10.json', ROOT/'control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json'),
        (ROOT/'control_records/physics/native-delivery-profiles/delivery-r8.json', ROOT/'control_records/physics/native-delivery-profiles/delivery-r9.json')]:
        replacements[ref(before)['path']] = ref(after)
    conditional = BASE/'projector-four-module-round8-conditional-instructions.md'
    assert ref(conditional)['sha256'] == 'ac934d2311de3754d0b2e55c598a9dbf73529caa75aab73269769ebf258aeb21'
    text = conditional.read_text()
    text = text.replace('Preparation only: no assignment, current target approval or native operation is granted here.',
        'Actual same-team round 8 handoff prepared after genuine current Target R10 verification and exact manager adoption at Task revision '+str(s['revision'])+' and Plan revision '+str(plan['revision'])+'. The later actual material-input/read/checkpoint/release gates still precede each participant operation.', 1)
    text = text.replace('This conditional preparation supplies no current common packet, target acceptance, native invocation or proof credit.',
        'This packet records the current approved target prerequisites; each actual participant still requires its committed current assignment and new release. The packet itself supplies no native invocation or proof credit.', 1)
    def keep(name, value, raw=False):
        p = BASE/name
        with p.open('x') as f:
            f.write(value if raw else json.dumps(value, indent=2)+'\n')
        return ref(p)
    instruction_ref = keep('projector-team-instructions-round8.md', text, True)
    replacements[str((BASE/'projector-team-instructions-round7.md').relative_to(ROOT))] = instruction_ref
    prior_paths = {r['path'] for r in prior['selected_inputs']}
    assert set(replacements) <= prior_paths
    selected = [replacements.get(r['path'], r) for r in prior['selected_inputs']]
    assert len(selected) == 51 and len({r['path'] for r in selected}) == 51
    selected.append(ref(BASE/'export-ceiling-2000000000-human-authority.json'))
    assert len({r['path'] for r in selected}) == 52
    for r in selected: assert ref(r['path']) == r, r
    original_unit = copy.deepcopy(prior['original_unit'])
    assert original_unit['acceptance_criteria'] == unit['acceptance_criteria']
    original_unit.update(dependencies=unit['dependencies'], phase_id=unit['phase_id'], pause_reason=None, status='in_progress')
    packet = keep('inputs-G5-PROJECTOR-round8.json', dict(
        original_unit=original_unit, selected_inputs=selected, target_approval=adoption['target_approval'], frozen_target=adoption['frozen_target'],
        target_adoption=adoption_ref, current_prerequisite_verifications=verifications, instructions=text,
        scope='All original TASK-009 criteria and six functions retained. Exact current Runtime R8, Native R12, Target R10, Publication R7, Delivery R9 and independent Consumer R6 bind the affected renewal. Full 33 requirements, 34 units and nine papers retained.',
        history='Same originating-team current-version renewal, not new independent initial passes. Exact source/types/meaning remain; old executions and page results stay historical. Native operations affected by new selection/profile require genuine successors. Only each solver own prior candidate is later additional proposal context.',
        retained_guides='Unchanged earlier producer/Name-interface guides remain API-history context. Current R12 and R9 guides/qualified profiles control runtime use; old guide references supply no current execution or profile acceptance.'))
    baseline = copy.deepcopy(old['baseline'])
    prior_packet = str((BASE/'inputs-G5-PROJECTOR-round7.json').relative_to(ROOT))
    assert sum(r['path'] == prior_packet for r in baseline['inputs']) == 1
    baseline['inputs'] = [packet if r['path'] == prior_packet else r for r in baseline['inputs']]
    assert {k:v for k,v in baseline.items() if k != 'inputs'} == {k:v for k,v in old['baseline'].items() if k != 'inputs'}
    assert state()['revision'] == s['revision']
    prepared = keep('projector-team-round8-definition-prepared.json', dict(prior_task=ref(TASKDIR/'task.json'), packet=packet, baseline=baseline,
        plan_revision=plan['revision'], source_count=len(selected), replacements=replacements, target_adoption=adoption_ref,
        gate='Preparation only; actual canonical definition event, current native identity/terminal/settings/capacity, exact material handoff, reads and release remain required.'))
    request = keep('projector-team-round8-definition-request.json', dict(label='projector-four-module-round8-definition', kind='subtask.revise',
        data=dict(subtask_id='PROJECTOR', baseline=baseline, reason='Current runtime/profile/native/PDF owners and independent target R10 are verified. Renew only affected exact execution/typed/review/delivery evidence through the same six originating functions; preserve every original criterion, source meaning and prior record.'),
        summary='Bind the original complete projector team to current approved targets and qualified runtime evidence.',
        evidence=['All 52 selected input identities reopened, including exact human output-ceiling authority; genuine current prerequisite verifications and exact adopted target graph bound. Original category, criteria, six slots and read/write/protected scopes are unchanged.'],
        current_summary='Current delivery and independent target prerequisites are verified; the original projector team requires genuine affected native/current-review renewal before pilot, corpus and Foundations work.',
        next_step='Prepare same-originator contracts, observe current role/settings/native/capacity, commit exact material inputs before same-native continuations, then current reads/checkpoints and new releases.'))
    owner.validate_event_data('subtask.revise', {'subtask_id':'PROJECTOR','baseline':baseline,'reason':'Current runtime refresh.'})
    print(json.dumps(dict(prepared=prepared, request=request, packet=packet)), flush=True)

if __name__ == '__main__': main()
