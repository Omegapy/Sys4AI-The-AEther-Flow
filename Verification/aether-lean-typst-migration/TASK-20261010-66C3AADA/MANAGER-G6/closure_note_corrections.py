"""Route exact Closure Note corrections to their originating mapped pairs."""

from datetime import datetime, timezone
from functools import partial
import json
import sys

from collect_consistency_corrections import inspect as inspect_corrections
from collect_dynamics_corrections import collect
from collect_dynamics_reviews import collect as reviews, inspect as inspect_reviews
from collect_geometry_reviews import references
from consistency_mapped_corrections import bind, release
from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from paper_evidence import bounded_record, shard_refs
from prepare_exact_closure_note import SID, UNIT, SOLVER_PROCEDURE
from prepare_geometry import PLAN, deduplicate, load, rel
from relativistic_mapped_corrections import original_span
from task_operations import MANAGER, TASK, artifact, read, ref, state


SOURCE_CHECKS = (
    ('effective_action_scope', 26, 54, 'Check both actual source action conventions and field-equation normalizations, with physical matter and the stated coordinate convention.'),
    ('equivalence_premises', 57, 61, 'Check all original observational equivalence premises and its exact effective-model scope.'),
    ('clock_light_domains', 64, 78, 'Check the original clock, ray and neutral free-fall premises and their stated exclusions and measurement domains.'),
    ('cosmological_model_boundary', 81, 92, 'Check the vacuum-stress identity, generic dark energy boundary, and qualified FLRW total acceleration sign. Bind the actual comoving proper-time and matter/pressure premises through the exact G28 owner.'),
    ('weak_field_domain', 94, 112, 'Check grouped potential and supremum ratios, both exact approximation orders and their original error budgets, the separate cosmological acceleration scale and the original slow-motion, units and sign conventions.'),
    ('observer_split_scope', 114, 125, 'Check the exact congruence split, normalization, derivative slots, and the original observer rates. Bind local TT shear, tidal response and strain to the actual observer, linearization and small-separation scope through Geometry.'),
    ('open_source_derivation', 128, 135, 'Check the original schematic source action, missing variational structure and distinct causal, clock, metric and dynamics derivation gates.'),
    ('ai_assessment_scope', 139, 151, 'Check the original distinction between physical outcome and independently assessable reasoning. Bind a recovery claim to an admissible model of its full premises or keep the result conditional, and retain the original evaluation limits.'),
)


def source_checks(paper):
    rows = [{'id': name, 'frozen_source_spans': [original_span(paper['source'], first, last)], 'check': check}
            for name, first, last, check in SOURCE_CHECKS]
    original_bibliography = ref('aether-flow-ontology/aether_flow_manuscript-sets/TeX/shared/references.bib')
    rows.append({'id': 'gourgoulhon_citation_edition', 'frozen_source_spans': [original_span(paper['source'], 123, 123),
                 original_span(original_bibliography, 12, 16)],
                 'check': 'Check that the original citation preserves the visibly identified revised preprint version 2, 2011 and the original key and URL. Use a local source-faithful note if needed.'})
    return rows


def prepared(phase, fixed, actions, earlier, *, scope=SID):
    exact = preserve(f'{scope.lower()}-mapped-{phase}-prepared-r{fixed}.json', {
        'task': ref(TASK), 'plan': ref(PLAN), 'at': datetime.now(timezone.utc).isoformat(), 'earlier': earlier, 'actions': actions,
    })
    print(json.dumps({'prepared': exact, 'actions': {slot: {'native': row['native'], 'packet': row['packet'],
          'context': [item['sha256'] for item in row['context']]} for slot, row in actions.items()}}), flush=True)


def action(owner, packet, context, extra, identity=None):
    refs = deduplicate([*owner['context'], *context, packet])
    for item in [*refs, *extra]:
        read(item)
    paths = list(dict.fromkeys([*owner['fit']['reads'], *[item['path'] for item in [*refs, *extra]]]))
    paths = [item for item in paths if not any(item != parent and item.startswith(parent.rstrip('/') + '/') for parent in paths)]
    return {'assignment': owner['assignment_id'], 'native': owner['native_id'], 'role': owner['role'],
            'packet': packet, 'context': refs, 'fit': {**owner['fit'], 'reads': paths},
            **({'stop_identity': identity} if identity else {})}


def stage_corrections(fixed, version=2, *, scope=SID, procedure=SOLVER_PROCEDURE, common_checks=source_checks):
    task = state()
    assert task['revision'] == fixed
    head, plan = ref(TASK), ref(PLAN)
    orchestration = task['orchestration']
    name = scope.lower()
    review_ref = ref(MANAGER / f'{name}-mapped-reviews-r{fixed}.json')
    record = load(review_ref)
    assert record['task'] == head and record['plan'] == plan
    actions = {}
    for reviewer, decision in record['reviews'].items():
        if decision['outcome'] != 'rejected':
            continue
        slot = reviewer[-1]
        owner = orchestration['assignments'][aid(slot, scope)]
        details = load(contract(slot, scope))
        assert owner['state'] == 'completed' and owner['native_id'] == details['native_id']
        mapped = artifact(task, orchestration['candidates'][decision['candidate_id']]['artifact_id'])
        verdict = load(decision['artifact'])
        assert verdict['outcome'] == 'rejected' and verdict['mapped_candidate'] == mapped
        first = load(verdict['first_assessment'])
        assert first['criteria_findings'] == verdict['criteria_findings'] and first['mapped_candidate'] == mapped
        corrections = verdict.get('required_corrections') or [item for finding in first['criteria_findings']
                        if finding['outcome'] == 'rejected' for item in finding.get('required_corrections', finding.get('corrections', []))]
        assert corrections
        unique = []
        for correction in corrections:
            if correction not in unique:
                unique.append(correction)
        corrections = unique
        candidate = load(mapped)
        initial_release = load(candidate['release'])
        common = load(details['common_packet'])
        paper = load(common['paper_packet'])
        source = candidate['selected_sources'][paper['native_entrypoint']]['source']
        draft = candidate['current_draft']
        document, = load(draft['record'])['documents']
        claim_aggregate = load(candidate['claim_dispositions'])
        detail = load(document['detail'])
        shared = list(common_checks(paper) if scope == SID else common_checks(paper, common=common))
        if scope != SID and 'packet' in candidate:
            prior_shared = load(candidate['packet'])['shared_source_obligations']
            shared = list({row['id']: row for row in [*prior_shared, *shared]}.values())
        lineage = deduplicate([candidate['release'], candidate['retained_admission'], candidate['terminal'],
                   candidate['claim_dispositions'], *claim_aggregate['claim_shards'], claim_aggregate['source_coverage'],
                   *references(draft), document['detail'], *document['page_previews'],
                   *(detail[key] for key in ('compile_run', 'query_run', 'pdf_run')), *references(corrections), *references(shared)])
        if scope == 'COMPREHENSIVE-MANUSCRIPT':
            lineage = deduplicate([*lineage, *shard_refs(bounded_record(claim_aggregate['source_coverage']), key='coverage_shards')])
        directory = details['release_directory'].removeprefix(rel(MANAGER) + '/')
        work = details['work'] + f'/round1/mapped-correction-v{version}'
        packet_value = {
            'kind': f'exact_{name.replace("-", "_")}_mapped_correction', 'task_before_binding': head, 'plan': plan,
            'assignment': owner['assignment_id'], 'slot': slot, 'baseline': details['baseline'], 'policy': details['policy'],
            'candidate': mapped, 'supersedes': decision['candidate_id'], 'mapped_review': decision['artifact'],
            'first_assessment': verdict['first_assessment'], 'required_corrections': corrections,
            'shared_source_obligations': shared, 'source_preimage': source, 'draft_preimage': draft['record'],
            'retained_formal_evidence': candidate['formal_module_pairs'], 'source_scope': details['work'],
            'evidence_scope': work, 'handoff': work + f'/{scope}-{slot}-R1-V{version}-HANDOFF.json',
            'exact_operational_lineage': lineage, 'handoff_schema': procedure,
            'additional_handoff_fields': ['status', 'packet', 'supersedes', 'originating_candidate', 'source_delta', 'shared_source_checks'],
            'status': 'sealed_and_stopped', 'additional_terminal_fields': ['new_lean_runs'],
            'shared_checks_fields': ['source', 'draft', 'checks'],
            'shared_check_row_fields': ['id', 'outcome', 'evidence', 'native_source_spans'],
            'verification': ('Apply the exact mapped corrections. Directly verify each common check from the frozen original on your own '
                             'version and record passed or precise not_applicable with evidence. Keep unrelated science/layout unchanged. '
                             'Use fresh qualified Typst/PDF, inspect all pages and return exact stopped evidence. No Lean runs. The current '
                             'handoff binds the new fixed Task and Plan and uses the exact current retained admission and four board checkpoints.'),
        }
        if scope != SID:
            packet_value['candidate_sources'] = candidate['selected_sources']
            packet_value['source_delta_fields'] = ['previous_sources', 'selected_sources', 'changed_destinations', 'retained_draft']
            packet_value['additional_terminal_fields'].extend(('retained_terminal', 'new_native_runs'))
            packet_value['verification'] = (
                'Apply the exact mapped corrections in new immutable evidence. Directly check each original shared source obligation against '
                'your own version and record passed, or a precise not_applicable with evidence if justified. Keep previously accepted claims '
                'and all unmodified source and delivery bytes. In the source_delta ref include the exact old and new selected_sources maps '
                'and the ordered sorted list of changed destination paths. Set retained_draft to the previous exact draft record ref for '
                'an evidence-only correction. Keep the entire current_draft object byte-bound in that case and run zero native operations. '
                'If source bytes require correction, preserve unchanged source refs, refresh affected labels and correspondence, use fresh '
                'qualified compile/query/PDF, open all current pages, and set retained_draft to null. Use no new Lean. In the new terminal, '
                'retain the old terminal reference as retained_terminal, list only newly observed runs in native_runs, set new_native_runs '
                'to their count and new_lean_runs to zero. Use actual PID/start reconciliation for the empty current_matching array. '
                'Use a byte-identical current retained Task and the four genuine board checkpoints. Verify the fixed Task and Plan before '
                'working. Use the actual release binding with installed admitted_scope and then retained_scope before writes or native '
                'work. Follow the already fitted role_protocol checkpoint invocation, with the current task, assignment, policy and slot.'
            )
        packet = preserve(f'{directory}/{name}-mapped-correction-v{version}-r{fixed}.json', packet_value)
        identity = initial_release.get('native_identity')
        actions[slot] = action(owner, packet, [mapped, decision['artifact'], verdict['first_assessment']], lineage, identity)
    assert actions and ref(TASK) == head and ref(PLAN) == plan
    prepared('corrections', fixed, actions, review_ref, scope=scope)


def stage_rechecks(fixed, first_revision, version=2, *, scope=SID, unit=UNIT):
    task = state()
    assert task['revision'] == fixed
    head, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    name = scope.lower()
    prior = load(ref(MANAGER / f'{name}-mapped-reviews-r{first_revision}.json'))
    current_ref = ref(MANAGER / f'{name}-current-corrected-candidate-set-r{fixed}.json')
    current = load(current_ref)
    assert current['task'] == head and current['plan'] == plan
    correction_inspection = load(current['inspection'])
    retained_plan = correction_inspection.get('retained_admitted_plan')
    if retained_plan:
        assert prior['plan']['sha256'] == retained_plan['sha256']
        prior_unit = next(row for row in load(retained_plan)['tasks'] if row['task_id'] == unit)
        current_unit = next(row for row in load(plan)['tasks'] if row['task_id'] == unit)
        assert prior_unit == current_unit
    else:
        assert prior['plan'] == plan
    actions = {}
    for origin, edition in current['candidates'].items():
        slot = f'R{origin}'
        decision = prior['reviews'][slot]
        owner = o['assignments'][aid(slot, scope)]
        details = load(contract(slot, scope))
        assert owner['state'] == 'completed' and owner['native_id'] == details['native_id']
        previous = load(decision['artifact'])
        assert decision['outcome'] == 'rejected' and previous['mapped_candidate'] == edition['previous_candidate']
        revised = load(edition['artifact'])
        assert revised['originating_candidate'] == edition['previous_candidate'] and revised['supersedes'] == decision['candidate_id']
        assert artifact(task, o['candidates'][edition['candidate_id']]['artifact_id']) == edition['artifact']
        correction = load(revised['packet'])
        draft = revised['current_draft']
        document, = load(draft['record'])['documents']
        detail = load(document['detail'])
        claims = load(revised['claim_dispositions'])
        exact = deduplicate([edition['artifact'], revised['release'], revised['packet'], revised['retained_admission'],
                             *([retained_plan] if retained_plan else []),
                             revised['claim_dispositions'], *claims['claim_shards'], claims['source_coverage'],
                             revised['shared_source_checks'], revised['source_delta'], revised['terminal'], *references(draft),
                             document['detail'], *document['page_previews'], *(detail[key] for key in ('compile_run', 'query_run', 'pdf_run'))])
        if scope != SID:
            exact = deduplicate([*exact, *references(correction['required_corrections']),
                                 *references(correction['shared_source_obligations'])])
        if scope == 'COMPREHENSIVE-MANUSCRIPT':
            exact = deduplicate([*exact, *shard_refs(bounded_record(claims['source_coverage']), key='coverage_shards')])
        directory = details['release_directory'].removeprefix(rel(MANAGER) + '/')
        protocol = details['review_protocol']
        verification = (
            'Check your one exact revised candidate against every mapped correction and common frozen source point, independently '
            'opening all current pages. Preserve exact earlier independent first assessment, distinct formal statuses and original '
            'three criteria. The candidate and its first-assessment lineage remain bound to the older exact Task/Plan admitted '
            'bytes. Use the separately bound retained copies for those historical references. Use the new current Task/Plan '
            'for your own handoff and admission. Report each actual current check and citation. Use four genuine current '
            'checkpoints and zero new runs.'
        )
        if scope != SID:
            verification += (' Use the actual release binding with installed admitted_scope and then retained_scope. Follow the already '
                             'fitted role_protocol checkpoint invocation with the current Task, assignment, policy and slot.')
        packet = preserve(f'{directory}/{name}-mapped-recheck-v{version}-r{fixed}.json', {
            'kind': f'exact_{name.replace("-", "_")}_mapped_recheck', 'task_before_binding': head, 'plan': plan,
            'assignment': owner['assignment_id'], 'slot': slot, 'baseline': details['baseline'], 'policy': details['policy'],
            'mapped_candidate_id': edition['candidate_id'], 'mapped_candidate': edition['artifact'],
            'previous_candidate': edition['previous_candidate'], 'previous_review': decision['artifact'],
            'previous_review_id': decision['review_id'],
            'first_assessment': previous['first_assessment'], 'exact_evidence': exact,
            **({'retained_candidate_plan': retained_plan, 'retained_candidate_admission': revised['retained_admission']} if retained_plan else {}),
            'required_corrections': correction['required_corrections'], 'shared_source_obligations': correction['shared_source_obligations'],
            'scope': details['work'], 'handoff': details['work'] + f'/round1/mapped-recheck-v{version}/{scope}-{slot}-R1-V{version}-REVIEW-HANDOFF.json',
            'required_handoff_fields': [*protocol['handoff_fields'], 'packet', 'previous_first_assessment', 'shared_source_checks'],
            'required_terminal_fields': protocol['terminal_fields'], 'shared_source_checks_fields': ['mapped_candidate', 'checks'],
            'source_check_row_fields': ['id', 'outcome', 'evidence', 'native_source_spans'],
            **({'source_coverage_shards': protocol['source_coverage_shards']} if 'source_coverage_shards' in protocol else {}),
            'verification': verification + ('' if scope == SID else
                ' Use new_native_runs: 0 and current_matching: [] in terminal after verifying no matching PID/start pairs. '
                'Keep the exact previous_first_assessment ref and preserve your new fixed-head assessment separately.'),
        })
        identity = load(previous['release']).get('native_identity')
        actions[slot] = action(owner, packet, [decision['artifact'], previous['first_assessment'], edition['artifact']], exact, identity)
    assert actions and ref(TASK) == head and ref(PLAN) == plan
    prepared('rechecks', fixed, actions, current_ref, scope=scope)


if __name__ == '__main__':
    command, value, *rest = sys.argv[1:]
    if command.startswith('release'):
        release(ref(value), json.load(sys.stdin), phase='rechecks' if command.endswith('rechecks') else 'corrections', scope_id=SID)
    elif command.startswith('bind'):
        bind(int(value), phase='rechecks' if command.endswith('rechecks') else 'corrections', version=int(rest[0]) if rest else 2, scope=SID)
    elif command == 'prepare':
        stage_corrections(int(value), int(rest[0]) if rest else 2)
    elif command == 'prepare-rechecks':
        stage_rechecks(int(value), int(rest[0]), int(rest[1]) if len(rest) > 1 else 2)
    elif command == 'collect-resumed':
        checkpoint = ref(value)
        selected = load(checkpoint)['closure_note']
        fixed = selected['admitted_revision']
        collect(partial(inspect_corrections, fixed=fixed, actions=('A', 'B'), scope_id=SID, unit=UNIT, paused_checkpoint=checkpoint),
                scope=SID, version=2, inspection_name=f'{SID.lower()}-resumed-correction-inspection-r{fixed}.json')
    else:
        fixed, version, slots = int(value), int(rest[0]), rest[1:]
        assert slots
        if command == 'collect':
            collect(partial(inspect_corrections, fixed=fixed, actions=slots, scope_id=SID, unit=UNIT), scope=SID, version=version,
                    inspection_name=f'{SID.lower()}-mapped-correction-stop-inspection-r{fixed}.json')
        else:
            assert command == 'collect-rechecks'
            reviews(recheck=True, scope=SID, version=version, inspection_name=f'{SID.lower()}-mapped-recheck-stop-inspection-r{fixed}.json',
                    inspect_reviews=partial(inspect_reviews, recheck=True, scope=SID, fixed=fixed, paper_protocol=True, slots=slots))
