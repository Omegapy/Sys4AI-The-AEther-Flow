"""Reserve the approved focused regression after the exact family release."""
from compact_g2_exact_read_fit import checked, remove_redundant_paths
from coordinate_g3 import DELEGATION, policy as current_policy
from coordinate_g2 import *
from prepare_g3_native_builds import HEALTH


SID = 'FAMILY-FOCUSED-REGRESSION'
AID = 'family-focused-regression'
PREREQUISITE = 'FAMILY-LOCAL-PUBLICATION'
OUTPUT = 'Verification/aether-human-readable-workflow/final/verification'
SUPPORT = 'edition-admission-worker'
SHEETS = ('001-015-r631-v2', '016-r640', '017-018-r665', '019', '020', '021')


def latest(state, name):
    subtask = state['subtasks'][name]
    revision = subtask['verified'][-1]
    assert (revision['baseline'], revision['round']) == (subtask['digest'], subtask['round'])
    return revision


def main():
    roster, = sys.argv[1:]
    task = current()
    state = task['orchestration']
    manager_scope = state['assignments'][MANAGER]['fit']['reads']
    plan, trd = DELEGATION['approved_plan'], DELEGATION['approved_requirements']
    step, = (row for row in read(plan['path'])['tasks'] if row['task_id'] == 'TASK-025')
    assert step['dependencies'] == ['TASK-024']
    release = latest(state, PREREQUISITE)
    release_result = state['results'][release['result_id']]
    report, = (artifact(identifier) for identifier in release_result['artifact_ids'] if identifier.endswith('-report'))
    pilot = latest(state, 'PILOT-LOCAL-PUBLICATION')
    worksheet = [ref(HERE / f'g2-plan-observed-verification-{name}.json') for name in SHEETS]
    reading_updates = ref(HERE / 'g3-plan-observed-early-package-closures-r1556.json')
    test_paths = [
        'tests/physics/test_changed_delivery_adapter.py',
        'tests/physics/test_changed_research_adapter.py',
        'tests/physics/test_edition_continuation_review.py',
        'tests/physics/test_edition_publication.py',
        str(HERE / 'staged_g2_required_semantic_controls.py'),
        str(HERE / 'staged_g2_publication_changed_operands.py'),
        str(worker_area(SUPPORT) / 'test_staged_admission.py'),
        str(worker_area(SUPPORT) / 'active-task-r79.json'),
    ]
    test_sources = [ref(checked(path, manager_scope)) for path in test_paths]
    prior_observations = {}
    for item in [*worksheet, reading_updates]:
        sheet = read(item['path'])
        assert (sheet['plan'], sheet['trd']) == (plan, trd)
        for row in sheet['observations']:
            for evidence in row['evidence']:
                path = checked(evidence['path'], manager_scope)
                assert ref(path) == evidence
                prior_observations[path.as_posix()] = evidence
    native_owner = latest(state, 'EDITION-CAPACITY-LAYOUT-LIMIT-STAGE')['inspection']
    old_native = latest(state, 'EDITION-CAPACITY-FAMILY-READBACK')['inspection']
    live = AREA / 'director/g3-family-capacity-r1406'
    current_capacity = [ref(live / 'installed-provider-and-collaboration.json'),
                        ref(live / 'live-collaboration-and-physics-r1414.json'),
                        ref(live / 'live-project-app-r1414.json')]
    fixtures = [
        ref(AREA / 'director/g3-focused-physics-regression-fixtures.json'),
        ref(AREA / 'director/g3-family-capacity-r1406/collaboration-regression-fixtures.json'),
    ]
    assert [item['sha256'] for item in fixtures] == [
        'e9fd9f412e3eca4bd9fe544f1b02095b0d9d71a095e2ce4212790ab05106f32d',
        '9ed191d520093fcf9c0e086ffa5737832502d00a6f78a4e81ebf8547d335ab23',
    ]
    physics, collaboration = (read(item['path']) for item in fixtures)
    assert physics['status'] == collaboration['status'] == 'passed'
    assert collaboration['active_generation'] == GENERATION
    authorization = ref(AREA / 'director/g3-final-preservation-director-scope.json')
    assert authorization['sha256'] == 'afc473e76ef1a4a50d527f36e29f84a7a9c4577b53976914cabc439c90719407'
    selected_installation = read(authorization['path'])['selected_current_installation']
    assert selected_installation == collaboration['current_installation']
    unchanged_inputs = [physics[key] for key in ('current_owner_provider', 'publication_owner',
                                                  'technical_review_owner', 'exact_runner')]
    unchanged_inputs.extend({'path': path, 'sha256': digest} for path, digest in physics['run']['test_files'].items())
    unchanged_inputs.extend([collaboration['current_adapter'], selected_installation, *collaboration['test_inputs']])
    for item in unchanged_inputs:
        assert ref(checked(item['path'], [*manager_scope, selected_installation['path']])) == item
    live_profile = ref(AREA / 'director/g3-admitted-scope-profile-r1430.json')
    source = write(HERE / 'g3-final-focused-regression-operands.json', {
        'plan': plan, 'trd': trd, 'family': report, 'family_owner': release['inspection'],
        'pilot_owner': pilot['inspection'], 'earlier_verification': worksheet,
        'current_reading_verification': reading_updates,
        'focused_test_sources': test_sources, 'output': OUTPUT,
        'native_owner': native_owner, 'retained_native_owner': old_native,
        'current_capacity_and_consumers': current_capacity,
        'previous_exact_fixture_observations': fixtures, 'bounded_actual_runtime_profile': live_profile,
    })
    scope = worker_area(AID)
    notice = current_policy(SID, {AID: scope}, 'integration',
                    'Return the current focused controls and consolidation, or the precise first blocker with the actual retained results.')
    inputs = [plan, trd, notice, source, report, ref(HERE / 'g2-final-focused-regression-format.md'),
              ref(HERE / 'g2-final-focused-control-selectors.json'), *test_sources, *fixtures, *current_capacity,
              live_profile, reading_updates]
    reads = remove_redundant_paths([
        'SOUL.md', 'AGENTS.md', 'ROLE.md', 'project.json', 'Policies/physics-publication.md', 'Roles',
        'tools/physics', '.agents/skills/task/SKILL.md', '.agents/skills/agent-task/SKILL.md',
        '.agents/skills/agent-task/scripts', '.agents/skills/agent-task/assets',
        '.agents/skills/collaborate', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
        '.agents/skills/communication/SKILL.md',
        str(TASK_PATH), str(scope), OUTPUT, *[item['path'] for item in [*inputs, *worksheet]],
        *[item['path'] for item in [*release['inspection'], *pilot['inspection'], *native_owner, *old_native]],
        *prior_observations,
        str(HERE / 'g3-boards' / SID / 'collaboration'),
    ])
    assert all(path == OUTPUT or checked(path, manager_scope) for path in reads)
    assert len(reads) < 500
    baseline = {
        'objective': step['action'], 'requirements': ['PLAN-20261115-1065D00E r2 / TASK-025', *step['requirement_ids']],
        'inputs': inputs, 'dependencies': [PREREQUISITE], 'criteria': step['acceptance_criteria'],
        'category': 'generic', 'rationale': 'One distinct engineering worker runs the remaining selected checks and maps the bounded evidence.',
        'reads': reads, 'writes': [str(scope), OUTPUT],
        'protected': ['Tasks', 'Roles', 'TRDs', 'Implementation_Plans', 'control_records', 'MEMORY', 'tools/physics',
                      '.agents/skills', 'tests/physics', 'Research', 'aether-flow-ontology'],
        'authority': 'Run only the selected isolated remaining controls and reopen the exact retained outcomes in your read fit. Confine every test artifact to your stated evidence roots.',
        'implementation_required': True,
        'deliverable': 'Exact focused command receipts, scoped failure-mode dispositions, and verification rows tied to current pilot and family owner evidence.',
        'stop': 'Return the actual scoped results and any explicit gaps. Preserve failed attempts and the released pointer.',
        'slots': [{'slot': 'verification', 'function': 'worker', 'solver_slot': None,
                   'perspective': 'Independent native engineering regression and evidence reconciliation'}],
    }
    if SID not in state['subtasks']:
        event('subtask.define', 'g3-family-focused-regression-defined', {'subtask_id': SID, 'baseline': baseline},
              'Defined the affected regression checks after the observed family release.',
              'Reserve one independent native worker for the exact controls.', [source['path']])
    else:
        assert state['subtasks'][SID]['baseline'] == baseline
    fit = {key: baseline[key] for key in ('objective', 'writes', 'authority', 'deliverable', 'stop', 'rationale')}
    fit.update(reads=[*reads, baseline_ref(SID)['path']],
               capabilities=['Run isolated owner controls and reopen current native evidence'],
               tools=['exec_command', 'send_message'], skills=['collaborate', 'communication'],
               risk='Preserve live source, edition, registry and owners while distinguishing observed fixture and actual delivery results.')
    reserve(SID, AID, 'verification', 'physics-delivery-engineer', fit, roster, health_path=HEALTH)
    print(json.dumps({'assignment': AID, 'subtask': SID, 'operands': source, 'read_scopes': len(fit['reads'])}), flush=True)


if __name__ == '__main__':
    main()
